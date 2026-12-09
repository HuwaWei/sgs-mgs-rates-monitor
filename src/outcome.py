"""What happened to the primary trade after the pitch (daily FMIP closes from 3 Nov 2026).

Exit rule, as pitched: the first close at which 5s10s >= the 28bp target or <= the 16bp stop;
otherwise a time exit after three months. Two entries are reported, because the pitch was re-based:
  as published  10Y at 3.90% (the intraday print in the 3 Nov pitch): entry 23bp, bracket +5 / -7bp
  at the close  10Y at 3.88% (the 3 Nov close; the 14 Nov re-base):     entry 21bp, bracket +7 / -5bp
P&L is a full revaluation of both bonds on the pitch notionals (output/tables/trade_legs.csv), from the
entry yields to the exit-day closes, plus the 3M carry (not roll) accrued for the calendar days held.
Bond ageing over the holding period is ignored. Market holidays (every benchmark flagged as last
traded, FMIP repeating the previous print) are dropped.
"""
import pandas as pd

from .bonds import pnl_reprice
from .carry import HORIZON
from .data import DATA

PATH_CSV = DATA / "mgs_closes_after_pitch.csv"
ENTRY_DATE = pd.Timestamp("2026-11-03")
ENTRIES = {"as published (10Y 3.90%)": 3.90, "at the 3 Nov close (10Y 3.88%)": 3.88}


def load_path(path=PATH_CSV) -> pd.DataFrame:
    p = pd.read_csv(path, parse_dates=["date"])
    p = p[p.last_traded == 0].set_index("date")
    p["s"] = ((p.mgs_10y - p.mgs_5y) * 100).round(6)
    return p


def run_outcome(res: dict) -> dict:
    p = load_path()
    lt = res["live_trade"]
    target, stop = lt["target_bp"], lt["stop_bp"]
    primary = res["trades"][0]
    long5, short10 = primary.legs
    legs = res["trade_legs"][primary.name]
    carry_3m = float(legs.carry_3m.sum())
    after = p[p.index > ENTRY_DATE]
    hit_t = after.index[after.s >= target - 1e-9]
    hit_s = after.index[after.s <= stop + 1e-9]
    first_t = hit_t[0] if len(hit_t) else None
    first_s = hit_s[0] if len(hit_s) else None
    if first_t is not None and (first_s is None or first_t < first_s):
        exit_date, reason = first_t, "target"
    elif first_s is not None:
        exit_date, reason = first_s, "stop"
    else:
        exit_date, reason = after.index[-1], "open"
    x = p.loc[exit_date]
    days = (exit_date - ENTRY_DATE).days
    rows = []
    for label, y10_entry in ENTRIES.items():
        entry_bp = (y10_entry - long5.yld * 100) * 100
        p5 = pnl_reprice(long5.notional, long5.coupon, long5.yld, x.mgs_5y / 100, long5.tenor)
        p10 = pnl_reprice(short10.notional, short10.coupon, y10_entry / 100, x.mgs_10y / 100, short10.tenor)
        carry = carry_3m * days / 365 / HORIZON
        rows.append({"entry": label, "entry_bp": round(entry_bp, 6), "exit_date": exit_date.date().isoformat(),
                     "exit_bp": x.s, "move_bp": x.s - entry_bp, "days": days, "pnl_5y_leg": p5,
                     "pnl_10y_leg": p10, "carry": carry, "pnl_total": p5 + p10 + carry,
                     "pnl_bp_of_dv01": (p5 + p10 + carry) / lt["dv01_rm"]})
    return {"path": p, "target_bp": target, "stop_bp": stop, "reason": reason,
            "exit_date": exit_date.date().isoformat(), "exit_bp": float(x.s),
            "min_bp_before_exit": float(after.loc[:exit_date].s.min()),
            "min_bp_date": after.loc[:exit_date].s.idxmin().date().isoformat(),
            "stop_touched": first_s is not None and (first_t is None or first_s <= first_t),
            "last_date": p.index[-1].date().isoformat(), "last_bp": float(p.s.iloc[-1]),
            "pnl": pd.DataFrame(rows)}
