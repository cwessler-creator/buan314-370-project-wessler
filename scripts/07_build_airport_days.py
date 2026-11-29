"""Step 07: build one row per airport per day, with outcomes and history
(cleaning plan steps 12-16 and 21).

History looks back by CALENDAR date, never by row: the latest day used is two
days before the flight date. It is built on the full 2018-2022 timeline before
any month is left out. Output: data/processed/airport_days_all.parquet.

Run: python3 scripts/07_build_airport_days.py
"""
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
IN = ROOT / "data" / "processed" / "flights_clean.parquet"
OUT = ROOT / "data" / "processed" / "airport_days_all.parquet"
CUTOFF = 0.30

parts = []
src = pq.ParquetFile(IN)
for g in range(src.num_row_groups):
    d = src.read_row_group(g, columns=["flight_date", "origin", "arr_delay_min", "arr_late15", "cancelled", "diverted"]).to_pandas()
    parts.append(d.groupby(["origin", "flight_date"], observed=True).agg(
        flights_scheduled=("cancelled", "size"), flights_cancelled=("cancelled", "sum"),
        flights_diverted=("diverted", "sum"), flights_with_result=("arr_late15", "count"),
        late=("arr_late15", "sum"), delay=("arr_delay_min", "sum")).reset_index())
    del d
a = pd.concat(parts, ignore_index=True)
a["origin"] = a.origin.astype(str)
a = a.groupby(["origin", "flight_date"], as_index=False).sum()
a["flight_date"] = pd.to_datetime(a.flight_date)
n = a.flights_with_result.where(a.flights_with_result > 0)
a["share_late"] = a.late / n
a["mean_delay"] = a.delay / n
a["cancel_share"] = a.flights_cancelled / a.flights_scheduled
a["bad_day"] = (a.share_late >= CUTOFF).astype("Int8").where(a.share_late.notna())
a = a.drop(columns=["late", "delay"])

cal = pd.date_range(a.flight_date.min(), a.flight_date.max())
wide = {c: a.pivot(index="flight_date", columns="origin", values=c).reindex(cal) for c in ("share_late", "mean_delay", "cancel_share")}
hist = {"share_late_7d_lag2": wide["share_late"].rolling(7, min_periods=7).mean().shift(2),
        "share_late_lag2": wide["share_late"].shift(2),
        "mean_delay_lag2": wide["mean_delay"].shift(2),
        "cancel_share_lag2": wide["cancel_share"].shift(2)}
for name, f in hist.items():
    f.index.name, f.columns.name = "flight_date", "origin"
    s = f.stack().rename(name).dropna()
    a = a.merge(s.reset_index(), on=["origin", "flight_date"], how="left", validate="one_to_one")
a = a.sort_values(["origin", "flight_date"]).reset_index(drop=True)
assert int(a.flights_scheduled.sum()) == src.metadata.num_rows, "STOP: flights lost"
a.to_parquet(OUT, index=False)
print(f"flight rows before {src.metadata.num_rows:,} | airport-day rows after {len(a):,} | flights counted {int(a.flights_scheduled.sum()):,}")
print("airport-days with no arrival result:", int(a.share_late.isna().sum()))
