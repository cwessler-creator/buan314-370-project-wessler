"""Step 11: validate the analysis table. ONLY CHECKS; changes and saves nothing.

Runs every test, prints PASS or FAIL beside each, then stops with a message
(exit code 1) if any is false. Limits (the observed ranges and the stated
limits) are read from documentation/codebook.md and documentation/wrangling_log.md exactly as written there, with no tolerance.

Run: python3 scripts/11_validate.py [another parquet file, to test the tests]
"""
import re
import sys
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "processed" / "airport_days.parquet"
EXPECTED_ROWS = 58_534  # wrangling log, last step
c = pd.read_parquet(FILE)
results = []


def test(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def first_number(s):
    return int(re.search(r"[\d,]*\d", s)[0].replace(",", ""))


# ---- codebook: the first table (the analysis table) --------------------------
book = (ROOT / "documentation" / "codebook.md").read_text()
section = book.split("## Analysis table")[1].split("## Flight table")[0]
table = [[x.strip() for x in r.strip("|").split(" | ")] for r in section.split("\n") if r.startswith("| ")]
head, table = table[0], table[1:]
col = {h.strip(): i for i, h in enumerate(head)}
book_rows = {r[0].strip(): r for r in table if r[0].strip() != "---"}

test("1. Identifier origin + flight_date has no blanks", c[["origin", "flight_date"]].notna().all().all())
dup = int(c.duplicated(["origin", "flight_date"]).sum())
test("2. Identifier origin + flight_date is unique", dup == 0, f"{dup:,} repeated")
test(f"3. Row count equals {EXPECTED_ROWS:,}", len(c) == EXPECTED_ROWS, f"{len(c):,} rows")
missing = [x for x in c.columns if x not in book_rows] + [x for x in book_rows if x not in c.columns]
test("4. Codebook variables are exactly the file's columns", not missing, f"{len(book_rows)} codebook rows, {len(c.columns)} columns {missing or ''}".strip())

n = 5
for name, r in book_rows.items():
    if name not in c.columns:
        continue
    s, observed, typ = c[name].dropna(), r[col["Allowed values or range (observed)"]], r[col["Type"]]
    m = re.fullmatch(r"(-?[\d.]+) to (-?[\d.]+)", observed)
    if typ.startswith(("whole number", "decimal")):
        if not m:
            test(f"{n}. {name} (numeric) inside its codebook range", False, f"codebook gives no numeric range: {observed!r}")
        else:
            lo, hi = float(m[1]), float(m[2])
            x = s.astype(float)
            out = int((~x.between(lo, hi)).sum())
            test(f"{n}. {name} (numeric) inside its codebook range {observed}", out == 0, f"{out:,} values outside; data run {float(x.min())!r} to {float(x.max())!r}")
    elif typ == "date":
        lo, hi = (pd.Timestamp(v) for v in observed.split(" to "))
        out = int((~s.between(lo, hi)).sum())
        test(f"{n}. {name} (date) inside its codebook range {observed}", out == 0, f"{out:,} outside")
    elif typ == "text":
        listed = re.fullmatch(r"[\d,]+ values: (.+)", observed)
        if listed:
            allowed = {v.strip() for v in listed[1].split(",")}
            out = sorted(set(s) - allowed)
            test(f"{n}. {name} (categorical) takes only its codebook values", not out, f"{len(out)} values not listed {out[:5] or ''}".strip())
        else:
            test(f"{n}. {name} (categorical) takes only its codebook values", False, f"cannot be checked: the codebook does not list the values, it says {observed!r}")
    else:
        test(f"{n}. {name} has a testable type", False, f"type in codebook: {typ!r}")
    n += 1

# ---- wrangling log: the row accounting --------------------------------------
log = (ROOT / "documentation" / "wrangling_log.md").read_text()
raw_rows = sum(pq.ParquetFile(ROOT / "data" / "raw" / f"Combined_Flights_{y}.parquet").metadata.num_rows for y in range(2018, 2023))


def rows_of(pattern):
    out = []
    for line in log.split("\n"):
        if re.match(pattern, line):
            f = [x.strip() for x in line.strip("|").split(" | ")]
            out.append((f[0].strip(), f[1], first_number(f[3]), first_number(f[4])))
    return out


def chain(label, rows):
    global n
    bad = [f"step {b[0]} starts at {b[2]:,}, step before ends at {a[3]:,}" for a, b in zip(rows, rows[1:]) if a[3] != b[2]]
    test(f"{n}. {label}: rows after each step equal rows before the next", bool(rows) and not bad, "; ".join(bad) or f"{len(rows)} steps")
    n += 1
    test(f"{n}. {label}: starts at the {raw_rows:,} raw rows", bool(rows) and rows[0][2] == raw_rows, f"log starts at {rows[0][2]:,}" if rows else "no rows found")
    n += 1
    test(f"{n}. {label}: ends at the rows in the file", bool(rows) and rows[-1][3] == len(c), f"log ends at {rows[-1][3]:,}, file has {len(c):,}" if rows else "no rows found")
    n += 1


first_run = rows_of(r"\| \d+ \|")
single = rows_of(r"\| Plan \d+ \|")
chain("Wrangling log rows 1-9", first_run)
chain("Wrangling log plan steps 1-21", single)
left = [first_number(m) for m in re.findall(r"([\d,]+) flights left out", log)]
flights = int(c.flights_scheduled.sum()) if "flights_scheduled" in c else -1
test(f"{n}. Raw flights minus flights left out in the log equal flights in the file", len(left) == 2 and raw_rows - sum(left) == flights,
     f"{raw_rows:,} - {' - '.join(f'{x:,}' for x in left)} = {raw_rows - sum(left):,}; file has {flights:,}")
n += 1

# ---- codebook: the "Stated limit" column (added 2026-11-30) ------------------
def outside_stated(s, limit):
    """Values of s that break the limit; None if the limit is written in a way this script cannot read."""
    if pd.api.types.is_datetime64_any_dtype(s) or re.match(r"\d{4}-\d{2}", limit):
        spans = re.findall(r"(\d{4}-\d{2}(?:-\d{2})?) to (\d{4}-\d{2}(?:-\d{2})?)", limit)
        if not spans:
            return None
        ok = pd.Series(False, index=s.index)
        for lo, hi in spans:
            ok |= s.between(pd.Timestamp(lo), pd.Timestamp(hi)) if pd.api.types.is_datetime64_any_dtype(s) else s.between(lo, hi)
        return s[~ok]
    x = s.astype(float)
    if m := re.fullmatch(r"(-?[\d.]+) to (-?[\d.]+)", limit):
        return s[~x.between(float(m[1]), float(m[2]))]
    if m := re.fullmatch(r"(-?[\d.]+) or more", limit):
        return s[x < float(m[1])]
    if re.fullmatch(r"[\d.]+(, [\d.]+)* or [\d.]+", limit):
        return s[~x.isin([float(v) for v in re.findall(r"[\d.]+", limit)])]
    return None


for name, r in book_rows.items():
    stated = r[col["Stated limit (where it comes from)"]]
    limit = re.sub(r"\s*\([^)]*\)\s*$", "", stated)
    if name not in c.columns or limit == "none stated":
        continue
    out = outside_stated(c[name].dropna(), limit)
    test(f"{n}. {name} keeps to its stated limit: {limit}", out is not None and len(out) == 0,
         "the limit could not be read" if out is None else f"{len(out):,} values outside {sorted(set(map(str, out)))[:3] or ''}".strip())
    n += 1

width = max(len(r[0]) for r in results)
for name, ok, detail in results:
    print(f"{name.ljust(width)}  {'PASS' if ok else 'FAIL'}  {detail}")
failed = [r for r in results if not r[1]]
print(f"\n{len(results) - len(failed)} of {len(results)} tests passed, {len(failed)} failed")
if failed:
    sys.exit("STOP: validation failed:\n" + "\n".join(f"  - {name}: {detail}" for name, _, detail in failed))
print("All tests passed.")
