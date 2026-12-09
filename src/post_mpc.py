"""Realised mark-to-market of the two pitched trades on the closes after the 5 Nov 2026 MPC.

Data: data/post_mpc_closes.csv (BNM FMIP benchmark closes for MGS 5Y/7Y/10Y and the 3M MTB; MAS SGS
closes). Positions, entry yields and notionals are the pitch's (output/tables/trade_legs.csv).

Primary   full revaluation of both benchmark bonds from their 3 Nov closes to the close of each date.
Alt       MGS 7Y leg: the pitch's par 7Y bond moved by the change in the FMIP 7Y benchmark since 3 Nov.
          SGS 7Y leg: from the pitch level (30 Oct) to the SGS 7Y interpolated between 5Y and 10Y.
          Hedge: 3M forward marked to the change in the MYR - SGD money-market differential since the
          pitch (MYR: 3M MTB; SGD: 20-day average SORA published by each date, as in the pitch).
Carry     each trade's 3M carry (not roll) accrued for the calendar days since 3 Nov.
The two-day ageing of the bonds is ignored.
"""
import pandas as pd

from .bonds import pnl_reprice
from .carry import HORIZON
from .data import DATA, load_sora, sgd_mm_rate

ENTRY_DATE = pd.Timestamp("2026-11-03")


def run_post_mpc(res: dict) -> pd.DataFrame:
    px = pd.read_csv(DATA / "post_mpc_closes.csv", parse_dates=["date"]).set_index("date")
    e = px.loc[ENTRY_DATE]
    curves, funding = res["curves"], res["funding"]
    primary, alt = res["trades"]
    legs_p, legs_a = res["trade_legs"][primary.name], res["trade_legs"][alt.name]
    long5, short10 = primary.legs
    mgs7, sgs7 = alt.legs
    sgs7_entry = sgs7.yield_(curves)
    sora = load_sora()
    rows = []
    for d, r in px.iterrows():
        days = (d - ENTRY_DATE).days
        acc = days / 365 / HORIZON
        p5 = pnl_reprice(long5.notional, long5.coupon, long5.yld, r.mgs_5y / 100, long5.tenor)
        p10 = pnl_reprice(short10.notional, short10.coupon, short10.yld, r.mgs_10y / 100, short10.tenor)
        y_m = mgs7.yield_(curves)
        a_m = pnl_reprice(mgs7.notional, y_m, y_m, y_m + (r.mgs_7y - e.mgs_7y) / 100, mgs7.tenor)
        sgs7_now = (r.sgs_5y + 0.4 * (r.sgs_10y - r.sgs_5y)) / 100
        a_s = pnl_reprice(sgs7.notional, sgs7_entry, sgs7_entry, sgs7_now, sgs7.tenor)
        d_diff = ((r.mtb_3m / 100 - funding["MGS"]) - (sgd_mm_rate(d, sora=sora) - funding["SGS"]))
        a_h = mgs7.notional * d_diff * HORIZON
        c_p, c_a = float(legs_p.carry_3m.sum()) * acc, float(legs_a.carry_3m.sum()) * acc
        rows.append({"date": d.date().isoformat(), "days": days,
                     "mgs_5s10s_bp": (r.mgs_10y - r.mgs_5y) * 100,
                     "primary_5y_leg": p5, "primary_10y_leg": p10, "primary_carry": c_p,
                     "primary_total": p5 + p10 + c_p,
                     "alt_mgs7_leg": a_m, "alt_sgs7_leg": a_s, "alt_hedge": a_h, "alt_carry": c_a,
                     "alt_total": a_m + a_s + a_h + c_a, "sgs_7y_pct": sgs7_now * 100})
    return pd.DataFrame(rows)
