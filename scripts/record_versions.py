"""Record the Python version and the version of every package the project's scripts load.

Finds the packages by reading the import lines of every script in scripts/ (standard-library modules and
the project's own figure_style are left out), so the record cannot miss one. Stops if a package the
scripts load is not installed. Also records every package those packages need in turn (found from each
installed package's own list of requirements), so a reinstall gets the same versions all the way down.

Writes:
  requirements.txt                          pinned versions, for: python3 -m pip install -r requirements.txt
  documentation/software_versions.txt       plain-text copy with the Python version
  documentation/software_versions.md        the same as a table
Run by scripts/run_all.py, or alone: python3 scripts/record_versions.py
"""
import ast
import importlib.metadata as md
import platform
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OWN = {"figure_style"}
DIST = {"sklearn": "scikit-learn", "PIL": "pillow", "yaml": "pyyaml"}  # import name -> package name, where they differ

mods = {}
for f in sorted((ROOT / "scripts").glob("*.py")):
    for n in ast.walk(ast.parse(f.read_text())):
        names = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module] if isinstance(n, ast.ImportFrom) and n.level == 0 else []
        for name in names:
            top = name.split(".")[0]
            if top not in sys.stdlib_module_names and top not in OWN:
                mods.setdefault(top, set()).add(f.name)

versions, missing = {}, []
for m in sorted(mods):
    try:
        versions[DIST.get(m, m)] = md.version(DIST.get(m, m))
    except md.PackageNotFoundError:
        missing.append(m)
if missing:
    sys.exit("Loaded by the scripts but not installed: " + ", ".join(missing))

# Packages the six need in turn (requirements that apply only to optional extras are skipped).
NAME = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)")
deps, todo = {}, list(versions)
while todo:
    for req in md.requires(todo.pop()) or []:
        if "extra ==" in req.replace("extra==", "extra =="):
            continue
        name = NAME.match(req).group(1)
        key = name.lower().replace("_", "-")
        if key in {k.lower() for k in versions} or key in deps:
            continue
        try:
            deps[key] = md.version(name)
            todo.append(name)
        except md.PackageNotFoundError:
            pass  # not needed on this platform or Python version
deps = dict(sorted(deps.items()))

py = platform.python_version()
pins = "".join(f"{p}=={v}\n" for p, v in versions.items())
dep_pins = "".join(f"{p}=={v}\n" for p, v in deps.items())
(ROOT / "requirements.txt").write_text("# Loaded by the scripts\n" + pins + "# Needed by those packages\n" + dep_pins)
how = ("To restore: install Python " + py + " from python.org, then in a terminal in the project folder run\n"
       "    python3 -m pip install -r requirements.txt\n"
       "which installs exactly these package versions, including the packages they need in turn\n"
       "(requirements.txt holds the same list). The README shows how to do this in a virtual environment.\n")
(ROOT / "documentation" / "software_versions.txt").write_text(
    f"Software used to produce the results (written by scripts/record_versions.py)\n\nPython {py}\n"
    f"Operating system: {platform.system()} {platform.release()} ({platform.machine()})\n\nPackages loaded by the scripts:\n{pins}\nPackages those packages need in turn:\n{dep_pins}\n{how}")
(ROOT / "documentation" / "software_versions.md").write_text(
    "# Software versions\n\nWritten by scripts/record_versions.py (run by scripts/run_all.py). Packages are found by reading the import lines of every script.\n\n"
    f"| Software | Version | Loaded by |\n|---|---|---|\n| Python | {py} | all scripts |\n"
    + "".join(f"| {p} | {v} | {', '.join(sorted(mods[m]))} |\n" for m, (p, v) in zip(sorted(mods), versions.items()))
    + "".join(f"| {p} | {v} | needed by the packages above |\n" for p, v in deps.items())
    + f"\nOperating system: {platform.system()} {platform.release()} ({platform.machine()}). Plain-text copy: software_versions.txt.\n\n" + how.replace("    ", "    "))
print(f"Python {py}; " + ", ".join(f"{p} {v}" for p, v in versions.items()) + f"; plus {len(deps)} packages they need")
