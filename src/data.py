"""Load the single-date market snapshot and scenario assumptions."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def load_snapshot(path: Path = DATA / "market_snapshot.csv") -> pd.DataFrame:
    return pd.read_csv(path)


def curve(snap: pd.DataFrame, instrument: str) -> tuple[np.ndarray, np.ndarray]:
    """Return (tenors in years, yields in decimal) sorted by tenor."""
    d = snap[snap.instrument == instrument].sort_values("tenor_years")
    return d.tenor_years.to_numpy(float), d.value.to_numpy(float) / 100.0


def scalar(snap: pd.DataFrame, instrument: str, tenor_label: str | None = None) -> float:
    d = snap[snap.instrument == instrument]
    if tenor_label is not None:
        d = d[d.tenor_label == tenor_label]
    if len(d) != 1:
        raise KeyError(f"{instrument} {tenor_label}: expected 1 row, got {len(d)}")
    return float(d.value.iloc[0])


def load_scenarios(path: Path = DATA / "mpc_scenarios.csv") -> pd.DataFrame:
    return pd.read_csv(path)


def scenario_shift(scen: pd.DataFrame, name: str, curve_name: str, tenor: float) -> float:
    """Shift in bp at a tenor, linearly interpolated (flat extrapolation) between nodes."""
    d = scen[(scen.scenario == name) & (scen.curve == curve_name)].sort_values("tenor_years")
    return float(np.interp(tenor, d.tenor_years, d.shift_bp))


SORA_WINDOW = 20   # business days


def load_sora(path: Path = DATA / "sora_daily.csv") -> pd.DataFrame:
    """Daily SORA (MAS), with value and publication dates."""
    return pd.read_csv(path, parse_dates=["value_date", "publication_date"])


def sgd_mm_rate(asof, n: int = SORA_WINDOW, sora: pd.DataFrame | None = None) -> float:
    """SGD 3M money-market proxy (decimal): mean of the last `n` daily SORA prints published on or
    before `asof` (a print for value date d is published on the next business day).

    Why an average and not the latest print: daily SORA swings by 10-40bp from day to day. On the
    9 days with MAS US$/S$ swap points (23 Nov - 4 Dec 2026), the 20-day average tracked the
    CIP-implied 3M SGD rate with a mean absolute error of 4bp (bias -1bp), against 11bp (bias -10bp)
    for the latest print. The 6M T-bill previously used here sat about 58bp above this rate.
    """
    s = load_sora() if sora is None else sora
    avail = s[s.publication_date <= pd.Timestamp(asof)].sort_values("value_date")
    if len(avail) < n:
        raise ValueError(f"fewer than {n} SORA prints published by {asof}")
    return float(avail.sora_pct.tail(n).mean()) / 100


def load_benchmarks(path: Path = DATA / "benchmarks.csv") -> pd.DataFrame:
    """Benchmark bond terms; adds `years`, the Actual/365 year fraction from as-of date to maturity."""
    b = pd.read_csv(path, parse_dates=["maturity", "as_of"])
    b["years"] = (b.maturity - b.as_of).dt.days / 365.0
    return b.set_index("name")
