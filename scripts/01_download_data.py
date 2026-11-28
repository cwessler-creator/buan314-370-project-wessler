"""Step 01: download the raw data and its data dictionary, and record provenance.

- Files come from Kaggle, dataset version 4. No sign-in or key is used.
- A file already in data/raw with the same checksum is not downloaded again.
- A file in data/raw that does NOT match is never overwritten: the script stops.
- Writes the generated section of documentation/data_provenance.md and
  output/tables/01_first_five_rows.csv (the first five rows of the 2018 file).

Run from anywhere: python3 scripts/01_download_data.py
"""
import base64
import csv
import hashlib
import io
import re
import shutil
import sys
import tempfile
import zipfile
import zlib
from datetime import datetime
from pathlib import Path

import pyarrow.parquet as pq
import requests

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROVENANCE = ROOT / "documentation" / "data_provenance.md"
FIRST_ROWS = ROOT / "output" / "tables" / "01_first_five_rows.csv"

LANDING = "https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022"
VERSION = 4
FILE_URL = ("https://www.kaggle.com/api/v1/datasets/download/robikscube/"
            "flight-delay-dataset-20182022/{name}?datasetVersionNumber=" + str(VERSION))
DICTIONARY = "readme.html"
# Kaggle prints no total row count. These are the sums of the 50 FlightDate
# histogram counts shown for each year's CSV file, read on 2026-11-28.
KAGGLE_COUNTS = {2018: 5689512, 2019: 8091684, 2020: 5022397, 2021: 6311871, 2022: 4078318}
DATA_FILES = {y: f"Combined_Flights_{y}.parquet" for y in KAGGLE_COUNTS}
START, END = "<!-- BEGIN script 01 -->", "<!-- END script 01 -->"


def local_checks(path):
    sha, md5, crc = hashlib.sha256(), hashlib.md5(), 0
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            sha.update(block)
            md5.update(block)
            crc = zlib.crc32(block, crc)
    return {"size": path.stat().st_size, "sha256": sha.hexdigest(),
            "md5": md5.hexdigest(), "crc32": f"{crc:08x}"}


def remote_checks(name):
    """Read size and checksum from Kaggle without downloading the whole file."""
    # Ask for the last 64 KB: for a zip, that holds its index.
    r = requests.get(FILE_URL.format(name=name), headers={"Range": "bytes=-65536"}, timeout=120)
    r.raise_for_status()
    if r.status_code != 206 and len(r.content) > 1 << 20:
        sys.exit(f"STOP: the server ignored the partial request for {name}.")
    md5 = re.search(r"md5=([^,\s]+)", r.headers.get("x-goog-hash", ""))
    if "zip" not in r.headers.get("content-type", ""):
        if not md5:
            sys.exit(f"STOP: no checksum available from Kaggle for {name}.")
        return {"kind": "md5", "value": base64.b64decode(md5.group(1)).hex(),
                "size": int(r.headers["x-goog-stored-content-length"]), "zipped": False}
    # Python's zipfile tolerates missing leading bytes, so the tail is enough.
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        info = {i.filename: i for i in z.infolist()}[name]
    return {"kind": "crc32", "value": f"{info.CRC:08x}", "size": info.file_size, "zipped": True}


def matches(local, remote):
    return local["size"] == remote["size"] and local[remote["kind"]] == remote["value"]


def download(name, remote):
    with tempfile.TemporaryDirectory() as tmp:
        got = Path(tmp) / "download"
        with requests.get(FILE_URL.format(name=name), stream=True, timeout=120) as r:
            r.raise_for_status()
            with got.open("wb") as fh:
                for block in r.iter_content(1 << 20):
                    fh.write(block)
        if remote["zipped"]:
            plain = Path(tmp) / "plain"
            with zipfile.ZipFile(got) as z, z.open(name) as src, plain.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            got = plain
        checks = local_checks(got)
        if not matches(checks, remote):
            sys.exit(f"STOP: the download of {name} does not match Kaggle's checksum.")
        target = RAW / name
        if target.exists():
            sys.exit(f"STOP: {name} appeared in data/raw during the download.")
        shutil.move(str(got), target)
    return checks


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    FIRST_ROWS.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in [*DATA_FILES.values(), DICTIONARY]:
        path, remote = RAW / name, remote_checks(name)
        if path.exists():
            checks, action = local_checks(path), "already present, not downloaded"
            if not matches(checks, remote):
                sys.exit(f"STOP: data/raw/{name} differs from Kaggle version {VERSION}. Nothing was overwritten.")
        else:
            checks, action = download(name, remote), "downloaded by this script"
        modified = datetime.fromtimestamp(path.stat().st_mtime).astimezone()
        rows.append((name, checks, remote, action, modified))
        print(f"{name}: {checks['size']:,} bytes, {remote['kind']} matches Kaggle, {action}")

    now = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %z")
    out = [START, "## Files, sizes and checksums", "",
           f"Written by scripts/01_download_data.py. Checked: {now}.", "",
           f"- Landing page: {LANDING} (dataset version {VERSION})",
           f"- Data dictionary: {FILE_URL.format(name=DICTIONARY)}",
           "- No sign-in is needed. Kaggle serves the parquet files zipped; the script unzips them.",
           "", "| File | Address | Size (bytes) | SHA-256 | Match with Kaggle | File's own modified time | Last run |",
           "|---|---|---|---|---|---|---|"]
    for name, c, remote, action, modified in rows:
        out.append(f"| {name} | {FILE_URL.format(name=name)} | {c['size']:,} | `{c['sha256']}` | "
                   f"size and {remote['kind'].upper()} `{remote['value']}` match | "
                   f"{modified:%Y-%m-%d %H:%M} | {action} |")
    out += ["", "## Rows and columns", "",
            "Kaggle prints no total row count. The comparison is the sum of the 50 `FlightDate` "
            "histogram counts shown on the Kaggle page for each year's CSV file (read 2026-11-28). "
            "Column counts include the leftover index `__index_level_0__`.", "",
            "| File | Rows in file | Kaggle page (CSV histogram sum) | Difference | Columns |", "|---|---|---|---|---|"]
    total = 0
    for year, name in DATA_FILES.items():
        m = pq.ParquetFile(RAW / name).metadata
        total += m.num_rows
        line = (name, m.num_rows, KAGGLE_COUNTS[year], m.num_rows - KAGGLE_COUNTS[year], m.num_columns)
        print("{}: rows {:,} | Kaggle {:,} | difference {} | columns {}".format(*line))
        out.append("| {} | {:,} | {:,} | {} | {} |".format(*line))
    kaggle_total = sum(KAGGLE_COUNTS.values())
    out.append(f"| Total | {total:,} | {kaggle_total:,} | {total - kaggle_total} | |")
    out.append(END)

    text = PROVENANCE.read_text()
    block = "\n".join(out)
    if START in text:
        head, rest = text.split(START, 1)
        text = head + block + rest.split(END, 1)[1]
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    PROVENANCE.write_text(text)

    batch = next(pq.ParquetFile(RAW / DATA_FILES[2018]).iter_batches(batch_size=5))
    with FIRST_ROWS.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(batch.schema.names)
        w.writerows(zip(*[col.to_pylist() for col in batch.columns]))


if __name__ == "__main__":
    main()
