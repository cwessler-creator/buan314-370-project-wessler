"""Step 02: checks before appending the five yearly files. REPORT ONLY.

Combines nothing and changes no data. Writes output/tables/02_append_check.csv
and output/tables/02_append_column_types.csv.

Run: python3 scripts/02_check_append.py
"""
import csv
from pathlib import Path

import pyarrow.compute as pc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "tables"
YEARS = range(2018, 2023)
KEY = ["FlightDate", "Operating_Airline", "Flight_Number_Operating_Airline",
       "Origin", "Dest", "CRSDepTime"]


def path(year):
    return ROOT / "data" / "raw" / f"Combined_Flights_{year}.parquet"


schemas = {y: pq.ParquetFile(path(y)).schema_arrow for y in YEARS}
names = schemas[2018].names
print("Same column names in the same order:", all(s.names == names for s in schemas.values()))
differ = [n for n in names if len({str(s.field(n).type) for s in schemas.values()}) > 1]
with (OUT / "02_append_column_types.csv").open("w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["column", *YEARS])
    for n in names:
        w.writerow([n, *[str(schemas[y].field(n).type) for y in YEARS]])
for n in differ:
    print("Type differs:", n, {y: str(schemas[y].field(n).type) for y in YEARS})

rows = []
for y in YEARS:
    t = pq.read_table(path(y), columns=KEY)
    d = t["FlightDate"]
    mm = pc.min_max(d).as_py()
    wrong_year = pc.sum(pc.not_equal(pc.year(d), y)).as_py() or 0
    null_key = sum(t[c].null_count for c in KEY)
    for c in ("Operating_Airline", "Origin", "Dest"):
        t = t.set_column(t.schema.get_field_index(c), c, t[c].dictionary_encode())
    distinct = t.to_pandas().drop_duplicates().shape[0]
    rows.append([y, t.num_rows, len(names), mm["min"].date(), mm["max"].date(),
                 wrong_year, null_key, distinct, t.num_rows - distinct])
    print(rows[-1], flush=True)
    del t

overlap = sum(a[4] >= b[3] for a, b in zip(rows, rows[1:]))
total = [sum(r[i] for r in rows) for i in (1, 5, 6, 7, 8)]
rows.append(["Total", total[0], len(names), rows[0][3], rows[-1][4], *total[1:]])
print(rows[-1])
print("Neighboring files with overlapping dates:", overlap)
with (OUT / "02_append_check.csv").open("w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["file_year", "rows", "columns", "first_date", "last_date", "rows_dated_in_another_year",
                "missing_key_values", "distinct_flight_identifiers", "rows_repeating_an_identifier"])
    w.writerows(rows)
