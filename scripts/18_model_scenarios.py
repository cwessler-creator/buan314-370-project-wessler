"""Step 18: scenario predictions (Prompt 8.4). Applies the two fitted equations (estimates saved by
scripts/16_model_regression.py and 17_model_classification.py) to three cases an operations control
manager might ask about. Predictions are not adjusted. Any predictor value outside the range seen in the
58,456 rows used to fit the models is flagged.

The three cases were drafted by the assistant at the analyst's request on 2026-12-17. Their values sit
inside the observed ranges (10th, 50th, 90th and 99th percentiles are printed for comparison).

Writes output/tables/model_scenarios.csv. Changes no data. Run: python3 scripts/18_model_scenarios.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "output" / "tables"
NUMERIC = ["share_late_7d_lag2", "share_late_lag2", "mean_delay_lag2", "flights_scheduled"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

CASES = [
    {"case": "1. Busiest hub after a rough week", "description": "A hub the size of ORD (980 scheduled departures) on a Friday in June, after a week at about the 90th percentile of lateness",
     "share_late_7d_lag2": 0.30, "share_late_lag2": 0.35, "mean_delay_lag2": 22.0, "flights_scheduled": 980, "day_of_week": 5, "month": 6},
    {"case": "2. Typical mid-size airport", "description": "An airport the size of BNA (236 scheduled departures) on a Wednesday in October, after an ordinary week (about the median)",
     "share_late_7d_lag2": 0.18, "share_late_lag2": 0.17, "mean_delay_lag2": 3.0, "flights_scheduled": 236, "day_of_week": 3, "month": 10},
    {"case": "3. Large airport two days after a storm", "description": "An airport the size of EWR (430 scheduled departures) on a Thursday in December, after a week near the 99th percentile",
     "share_late_7d_lag2": 0.43, "share_late_lag2": 0.60, "mean_delay_lag2": 56.0, "flights_scheduled": 430, "day_of_week": 4, "month": 12},
]

d = pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet")
used = d.dropna(subset=["share_late"] + NUMERIC + ["day_of_week", "month"])
assert len(used) == 58456
for v in NUMERIC:
    print(f"{v:20s} min {used[v].min():9.4f}  p10 {used[v].quantile(.1):9.4f}  p50 {used[v].median():9.4f}  p90 {used[v].quantile(.9):9.4f}  p99 {used[v].quantile(.99):9.4f}  max {used[v].max():9.4f}")

models = {"regression": pd.read_csv(TABLES / "model_regression_estimates.csv"), "classification": pd.read_csv(TABLES / "model_classification_estimates.csv")}


def terms(case):
    """Value of every term in the fitted equations for one case (1 for the intercept and the case's day and month, 0 for other days and months)."""
    x = {"const": 1.0}
    x.update({v: float(case[v]) for v in NUMERIC})
    x.update({f"day_of_week={k}": float(case["day_of_week"] == k) for k in range(2, 8)})
    x.update({f"month={k}": float(case["month"] == k) for k in range(2, 13)})
    return x


rows = []
for c in CASES:
    x = terms(c)
    out = {k: c[k] for k in ("case", "description")}
    out.update({v: c[v] for v in NUMERIC})
    out["day_of_week"] = DAYS[c["day_of_week"] - 1]
    out["month"] = MONTHS[c["month"] - 1]
    for name, est in models.items():
        assert set(est.term) == set(x), name
        out[f"pred_{name}"] = float(sum(e * x[t] for t, e in zip(est.term, est.estimate)))
    out["predicted_share_late_pct"] = out["pred_regression"] * 100
    out["predicted_probability_bad_day"] = out["pred_classification"]
    flags = [f"{v} {c[v]} outside {used[v].min():.4g} to {used[v].max():.4g}" for v in NUMERIC if not used[v].min() <= c[v] <= used[v].max()]
    flags += [f"{v} {c[v]} not seen" for v in ("day_of_week", "month") if c[v] not in set(used[v])]
    out["outside_data_range"] = "; ".join(flags) if flags else "none"
    rows.append(out)
tab = pd.DataFrame(rows).drop(columns=["pred_regression", "pred_classification"])
tab.to_csv(TABLES / "model_scenarios.csv", index=False, float_format="%.6f")
print("\n" + tab.drop(columns="description").to_string(index=False))

# ---- arithmetic for case 1 ---------------------------------------------------------------------
c = CASES[0]
x = terms(c)
for name, est in models.items():
    print(f"\n{c['case']}: {name} model")
    total = 0.0
    for t, lab, e in zip(est.term, est.label, est.estimate):
        if x[t] == 0:
            continue
        total += e * x[t]
        print(f"  {lab:<62s} {e: .8f} x {x[t]:<6g} = {e * x[t]: .6f}")
    print(f"  {'Sum':<62s} {total: .6f}")
