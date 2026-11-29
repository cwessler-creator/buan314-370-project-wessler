"""Step 06: rename the 10 columns and set types (cleaning plan steps 1-2).

Steps 3-11 of the plan were decided as "keep" or "no action", so no row, value
or blank changes here. Input: data/processed/flights_all_years.parquet.
Output: data/processed/flights_clean.parquet (not on GitHub: over 50 MB).

Run: python3 scripts/06_rename_and_types.py
"""
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
IN = ROOT / "data" / "processed" / "flights_all_years.parquet"
OUT = ROOT / "data" / "processed" / "flights_clean.parquet"
TEMP = OUT.with_suffix(".tmp")
CAT = pa.dictionary(pa.int32(), pa.string())
NEW = [("FlightDate", "flight_date", pa.date32()), ("Origin", "origin", CAT), ("Dest", "dest", CAT),
       ("Operating_Airline", "airline_code", CAT), ("Flight_Number_Operating_Airline", "flight_number", pa.string()),
       ("CRSDepTime", "sched_dep_hhmm", pa.int64()), ("ArrDelay", "arr_delay_min", pa.float64()),
       ("ArrDel15", "arr_late15", pa.int8()), ("Cancelled", "cancelled", pa.bool_()), ("Diverted", "diverted", pa.bool_())]

src = pq.ParquetFile(IN)
schema = pa.schema([(new, t) for _, new, t in NEW])
with pq.ParquetWriter(TEMP, schema, compression="snappy") as w:
    for g in range(src.num_row_groups):
        t = src.read_row_group(g)
        w.write_table(pa.table([t[o].cast(ty) if ty != CAT else t[o].dictionary_encode() for o, _, ty in NEW],
                               names=[n for _, n, _ in NEW]).cast(schema))
out = pq.ParquetFile(TEMP)
if out.metadata.num_rows != src.metadata.num_rows:
    TEMP.unlink()
    sys.exit("STOP: row count changed")
for o, n, ty in NEW:  # every value, converted back, must equal the original
    a, b = src.read(columns=[o])[o], out.read(columns=[n])[n]
    back = pa.chunked_array([c.dictionary_decode() for c in b.chunks]) if ty == CAT else b
    same = back.cast(a.type).equals(a) and back.null_count == a.null_count
    print(f"{o} -> {n}: blanks {a.null_count} -> {b.null_count}, all values match: {same}")
    if not same:
        TEMP.unlink()
        sys.exit(f"STOP: {o} changed")
TEMP.replace(OUT)
print(f"rows before {src.metadata.num_rows:,} | rows after {out.metadata.num_rows:,}")
