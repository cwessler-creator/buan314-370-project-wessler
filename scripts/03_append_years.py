"""Step 03: append the five yearly files into one table, keeping 10 columns.

Keeps every row, in file order (2018 to 2022). Changes no values and fills no
blanks. The 10 columns have the same type in all five files, so no type changes
either; the script stops if that is ever untrue. It stops without saving if any
check fails, and never touches data/raw.

Writes data/processed/flights_all_years.parquet (not on GitHub: over 50 MB)
and output/tables/03_append_check.csv.

Run: python3 scripts/03_append_years.py
"""
import csv
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "processed" / "flights_all_years.parquet"
TEMP = OUT.with_suffix(".tmp")  # *.tmp is ignored by Git
CHECK = ROOT / "output" / "tables" / "03_append_check.csv"
YEARS = range(2018, 2023)
COLUMNS = ["FlightDate", "Origin", "Dest", "Operating_Airline", "Flight_Number_Operating_Airline",
           "CRSDepTime", "ArrDelay", "ArrDel15", "Cancelled", "Diverted"]
EXPECTED = 29_193_782  # from scripts/02_check_append.py


def raw(year):
    return pq.ParquetFile(ROOT / "data" / "raw" / f"Combined_Flights_{year}.parquet")


def plain(schema):
    return pa.schema([pa.field(c, schema.field(c).type) for c in COLUMNS])


def stop(message):
    TEMP.unlink(missing_ok=True)
    sys.exit(f"STOP: {message}. No combined file was saved.")


schema = plain(raw(2018).schema_arrow)
for y in YEARS:
    if plain(raw(y).schema_arrow) != schema:
        stop(f"column types in {y} differ from 2018")

rows_in, nulls_in = {}, {}
with pq.ParquetWriter(TEMP, schema, compression="snappy") as writer:
    for y in YEARS:
        f = raw(y)
        rows_in[y], nulls_in[y] = 0, dict.fromkeys(COLUMNS, 0)
        for g in range(f.num_row_groups):
            t = f.read_row_group(g, columns=COLUMNS).select(COLUMNS).replace_schema_metadata(None)
            writer.write_table(t.cast(schema))
            rows_in[y] += t.num_rows
            for c in COLUMNS:
                nulls_in[y][c] += t[c].null_count

# Compare the saved table with the raw files, value by value, one column at a time.
saved = pq.ParquetFile(TEMP)
rows_out = saved.metadata.num_rows
before = sum(rows_in.values())
if not rows_out == before == EXPECTED:
    stop(f"rows before {before}, after {rows_out}, expected {EXPECTED}")
results = []
for c in COLUMNS:
    column, start = saved.read(columns=[c])[c], 0
    for y in YEARS:
        piece = raw(y).read(columns=[c])[c]
        if not piece.equals(column.slice(start, len(piece))):
            stop(f"{c} in {y} does not match the raw file")
        start += len(piece)
    blanks = sum(nulls_in[y][c] for y in YEARS)
    if column.null_count != blanks:
        stop(f"blank count changed in {c}")
    results.append([c, str(schema.field(c).type), blanks, column.null_count, "yes"])
    print(c, "| blanks before", blanks, "| after", column.null_count, "| all values match raw")
TEMP.replace(OUT)

print(f"rows before {before:,} | rows after {rows_out:,} | expected {EXPECTED:,}")
with CHECK.open("w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["item", "type", "before", "after", "expected_or_matches_raw"])
    for y in YEARS:
        w.writerow([f"rows {y}", "", rows_in[y], "", ""])
    w.writerow(["rows total", "", before, rows_out, EXPECTED])
    for r in results:
        w.writerow([f"blanks {r[0]}", *r[1:]])
