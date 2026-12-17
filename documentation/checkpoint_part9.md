# Checkpoint, Part 9 (replication package), checked 2026-12-17

## 1. The fresh copy runs from start to finish with no edits, and every output matches — MET, with one note
A copy downloaded from GitHub and set up by the README alone ran all 19 steps with no edits and no failures in 4.1 minutes (documentation/reproducibility_check.md). Of 119 outputs, 107 are identical byte for byte, including all 5 processed data files, all 80 tables and all 12 PNG figures. The 10 figure PDFs draw exactly the same pixels but are not byte-identical, because requirements.txt does not pin the packages the six main packages depend on (a newer fonttools stored the font differently). Two logs differ only in dates and times, as they always will. Open problems from that check: unpinned dependencies; no virtual environment in the README.

### Fixed on 2026-12-17 (the analyst chose "Fix them")
requirements.txt now pins the 14 packages the six main packages need in turn (scripts/record_versions.py finds them from each package's own requirements). A new, empty virtual environment built from it matched requirements.txt exactly, and running scripts/run_all.py in it (3.4 minutes) rewrote all 112 outputs with no change to any committed output, the 10 figure PDFs included.

## 2. A classmate can follow the README without asking a question — NOT MET (needs a person)
This needs a real classmate; the assistant cannot do it. The assistant read the README as a newcomer would. Questions a classmate might still ask:
- How to "open a terminal in the unzipped folder" (the `cd` command is not shown).
- How much disk space is needed (about 1.8 GB: 1.0 GB raw data, 0.4 GB processed files, plus outputs).
- How long the first run takes (measured: 4.1 minutes including the download; the README gives about 3 minutes without it).
- Whether to use a virtual environment (problem 2 of the reproducibility check).
- The Software section says requirements.txt installs "exactly the recorded package versions"; that is true for the six main packages only (problem 1).
- Windows: the steps include Windows notes but were tested only on a Mac.
- The links to the reports, slides and recording are not there yet (they do not exist yet).

Fixed on 2026-12-17: the README now shows the `cd` step (type `cd ` and drag the folder in), states the disk space (about 2 GB), the first-run time (about 4 minutes, measured) and the later-run time, uses a virtual environment in step 3 (with Mac and Windows commands, and .venv/ added to .gitignore), says the pins cover the packages the six need in turn, and says Windows was not tested. The steps are still five. Still open: the report links (not yet produced), and the test itself, which needs a classmate.

## 3. No passwords, keys or personal data, and no file GitHub will reject — MET
Checked on all 166 tracked files and the full history (105 commits):
- Passwords and keys: none. The only matches for words such as "password", "secret" and "token" are the .gitignore rules that block such files, the CLAUDE.md rule, and prompt text in the prompt log. No Kaggle key is used or stored (kaggle.json is ignored).
- Personal data: no email address except GitHub's no-reply address (used by every commit, author and committer), no phone numbers, no home-folder paths. The author's name appears where intended (README, title). The data are flights, airports and airlines, with no information about people.
- File sizes: largest tracked file 11.9 MB (data/processed/airport_days_all.parquet), largest ever in history 11.9 MB; GitHub rejects files over 100 MB and warns over 50 MB. The three large local files (raw data and the two flight-level files) are ignored by .gitignore, and the 50 MB pre-commit check is on (core.hooksPath = .githooks).
