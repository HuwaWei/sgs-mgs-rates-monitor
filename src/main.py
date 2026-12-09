"""Reproduce all analytics, tables and charts: `python -m src.main`."""
import json

import pandas as pd

from .analysis import run
from .charts import make_all
from .data import ROOT
from .outcome import run_outcome
from .post_mpc import run_post_mpc

OUT = ROOT / "output"


def main():
    res = run()
    tab = OUT / "tables"
    tab.mkdir(parents=True, exist_ok=True)
    res["zeros"].round(5).to_csv(tab / "zeros_forwards.csv", index=False)
    res["key_fwds"].round(3).to_csv(tab / "key_forwards.csv", index=False)
    res["rich_cheap"].round(2).to_csv(tab / "rich_cheap.csv", index=False)
    res["carry_roll"].round(3).to_csv(tab / "carry_roll_risk.csv", index=False)
    res["xmkt"].round(2).to_csv(tab / "cross_market.csv", index=False)
    res["credit"].round(2).to_csv(tab / "credit_spreads.csv", index=False)
    res["xmkt_same_date"].round(2).to_csv(tab / "cross_market_same_date.csv", index=False)
    res["hedge_sensitivity"].round(2).to_csv(tab / "hedge_cost_sensitivity.csv", index=False)
    res["scenario_pnl"].round(0).to_csv(tab / "scenario_pnl.csv", index=False)
    pd.concat([d.assign(trade=k) for k, d in res["trade_legs"].items()]).round(2).to_csv(tab / "trade_legs.csv", index=False)
    h = res["history"]
    h["trades"].round(2).to_csv(tab / "backtest_trades.csv", index=False)
    h["grid"].round(2).to_csv(tab / "backtest_grid.csv", index=False)
    h["daily"][["y5", "y10", "bill3m", "s", "m", "switch", "in_pos", "pnl_spread", "pnl_carry",
                "cum_pnl"]].round(4).to_csv(tab / "history_5s10s_daily.csv")
    h["crosscheck"].round(2).to_csv(tab / "history_crosscheck_abo.csv")
    pd.DataFrame(h["latest_pair"]["regimes"]).round(2).to_csv(tab / "history_benchmark_pairs.csv", index=False)
    summary = {
        "levels_bp": {k: round(v, 2) for k, v in res["levels"].items()},
        "hedge_cost_bp": {"3m_rolling": round(res["hedge_3m"] * 1e4, 1),
                          "sgd_money_market_pct": round(res["r_sgd_mm"] * 100, 4),
                          "sensitivity": res["hedge_sensitivity"].round(2).to_dict("records")},
        "nelson_siegel": {k: {"lambda": round(f["lam"], 2), "beta_pct": [round(b * 100, 3) for b in f["beta"]],
                              "rmse_bp": round(f["rmse_bp"], 2)} for k, f in res["ns"].items()},
        "trades": {k: {"net_dv01_rm": round(float(d.dv01.sum()), 1),
                       "carry_roll_3m_rm": round(float((d.carry_3m + d.roll_3m).sum()), 0),
                       "net_cash_rm": round(float(d.cash.sum()), 0),
                       "legs": d[["bond", "notional", "yield_pct", "dv01"]].round(2).to_dict("records")}
                   for k, d in res["trade_legs"].items()},
    }
    hist = {"stats": h["stats"], "params": h["params"], "signal_today": h["signal_today"],
            "backtest": h["headline"], "live_setup_odds": h["live_setup"], "below_line_odds": h["below_line"],
            "all_days_odds": h["all_days"],
            "latest_pair": {k: v for k, v in h["latest_pair"].items() if k != "regimes"}}
    summary["history_5s10s"] = json.loads(json.dumps(hist, default=float), parse_float=lambda x: round(float(x), 3))
    summary["live_trade"] = {k: round(v, 2) for k, v in res["live_trade"].items()}
    summary["expected_pnl_rm"] = res["expected_pnl"].round(0).to_dict("index")
    mtm = run_post_mpc(res)
    mtm.round(2).to_csv(tab / "post_mpc_mtm.csv", index=False)
    summary["post_mpc_mtm_rm"] = mtm.set_index("date")[["mgs_5s10s_bp", "primary_total", "alt_total"]].round(0).to_dict("index")
    oc = run_outcome(res)
    oc["pnl"].round(2).to_csv(tab / "outcome_primary.csv", index=False)
    oc["path"][["mgs_5y", "mgs_10y", "s"]].round(4).to_csv(tab / "outcome_path_5s10s.csv")
    summary["outcome_primary"] = {k: v for k, v in oc.items() if k not in ("path", "pnl")}
    summary["outcome_primary"]["pnl_rm"] = oc["pnl"].set_index("entry")[["entry_bp", "exit_bp", "pnl_total"]].round(0).to_dict("index")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, default=float))
    make_all(res, OUT, outcome=oc)
    pd.set_option("display.width", 160)
    print(json.dumps(summary, indent=2))
    print(res["scenario_pnl"].round(0).to_string(index=False))


if __name__ == "__main__":
    main()
