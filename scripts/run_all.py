"""Master script: runs every numbered script in order, each in a fresh Python process, and reports each
step as it finishes. Stops at the first step that fails.

Also records the Python and package versions in documentation/software_versions.md, and writes the
run's timings and the list of files it wrote to output/run_log.md.

Run from the project folder or anywhere: python3 scripts/run_all.py
"""
import importlib.metadata as md
import platform
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
ORDER = [
    "01_download_data.py",          # raw data (skips files already present and correct)
    "02_check_append.py",
    "03_append_years.py",
    "04_data_audit.py",
    "05_cleaning_plan_counts.py",
    "06_rename_and_types.py",
    "07_build_airport_days.py",
    "08_scope_and_calendar.py",
    "09_clean_data.py",             # the whole cleaning plan from raw; same table as 03-08
    "10_codebook.py",
    "11_validate.py",
    "12_eda_tables.py",
    "13_eda_checks.py",
    "14_compare_correlations.py",
    "figure_style.py",              # palette file and style sample
    "15_figures.py",
    "16_model_regression.py",
    "17_model_classification.py",
    "18_model_scenarios.py",
]
PACKAGES = ["pandas", "pyarrow", "numpy", "matplotlib", "scipy", "requests"]
WATCH = ["data/processed", "output", "documentation", "docs"]


def snapshot():
    return {p: p.stat().st_mtime_ns for d in WATCH for p in (ROOT / d).rglob("*") if p.is_file() and p.name != ".DS_Store"}


versions = {p: md.version(p) for p in PACKAGES}
(ROOT / "documentation" / "software_versions.md").write_text(
    "# Software versions\n\nWritten by scripts/run_all.py on every run. These are the versions the results were produced with.\n\n"
    f"| Software | Version |\n|---|---|\n| Python | {platform.python_version()} |\n| Operating system | {platform.system()} {platform.release()} ({platform.machine()}) |\n"
    + "".join(f"| {p} | {v} |\n" for p, v in versions.items()))

before = snapshot()
start = time.time()
timings = []
print(f"Python {platform.python_version()}; " + ", ".join(f"{p} {v}" for p, v in versions.items()))
for k, name in enumerate(ORDER, start=1):
    t0 = time.time()
    r = subprocess.run([sys.executable, str(SCRIPTS / name)], cwd=ROOT, capture_output=True, text=True)
    secs = time.time() - t0
    timings.append((name, secs, r.returncode))
    print(f"[{k:2d}/{len(ORDER)}] {name:32s} {'done' if r.returncode == 0 else 'FAILED'} in {secs:6.1f} s", flush=True)
    if r.returncode != 0:
        print(r.stdout[-3000:], r.stderr[-3000:], sep="\n")
        sys.exit(f"Stopped: {name} failed (exit code {r.returncode}).")
total = time.time() - start
after = snapshot()
written = sorted(str(p.relative_to(ROOT)) for p, t in after.items() if before.get(p) != t)

log = ROOT / "output" / "run_log.md"
log.write_text(f"# Run log\n\nRun finished {datetime.now():%Y-%m-%d %H:%M}; total {total / 60:.1f} minutes ({total:.0f} seconds).\n\n"
               "| Step | Script | Seconds |\n|---|---|---|\n" + "".join(f"| {k} | {n} | {s:.1f} |\n" for k, (n, s, _) in enumerate(timings, 1)) +
               f"\n## Files written or rewritten ({len(written)})\n\n" + "".join(f"- {w}\n" for w in written))
print(f"\nAll {len(ORDER)} steps finished in {total / 60:.1f} minutes. {len(written)} files written or rewritten; list in output/run_log.md.")
