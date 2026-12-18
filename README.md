# Where and when U.S. flights arrive late: staging reserve crews at large airports

**Author:** Caden Wessler
**Course:** BUAN 314, University of San Diego

An exploratory analysis, in Python, of U.S. flight delays at large airports, written for an airline's operations control manager who decides each afternoon where to stage reserve crews for the next day. One row is one large airport on one day: 74 airports, 2019 and June 2021-July 2022, 58,534 airport-days, built from the Bureau of Transportation Statistics on-time data. Every number and figure is produced by the scripts in `scripts/`, run in order by one master script.

## Problem statements

**Descriptive.** An airline's operations control manager needs to compare the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay (minutes, early arrivals counted as negative) across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data for all reporting carriers from 2019 and June 2021 through July 2022, to identify which airports, days and months have the highest percentages, as a guide for staging reserve crews.

**Predictive.** The day before each flight date, an airline's operations control manager wants to use the number of flights scheduled, the day of week, the month, and each large U.S. airport's delay history through two days before the flight date (7-day average percentage late, and the percentage late, average delay and cancellation percentage two days before) to forecast two outcomes for each airport on the following day: the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late (regression) and whether 30% or more of them will arrive 15 or more minutes late (bad day: yes or no; classification), so that reserve crews can be staged a day ahead. The analysis covers all reporting carriers' departures from large U.S. airports averaging 50 or more scheduled departures per day, in 2019 and June 2021 through July 2022.

**Prescriptive.** Using the regression's predicted percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late, how many reserve crews should an airline's operations control manager stage at each large U.S. airport (averaging 50 or more scheduled departures per day) for the following day to minimize the number of forecast late-arriving departures remaining after crews are staged? The forecasts cover all reporting carriers in 2019 and June 2021 through July 2022, one airport on one day at a time. The manager has a maximum pool of 20 reserve crews available nationwide and can stage no more than 3 crews at any one airport. For planning purposes, assume the first crew at an airport prevents 10% of its forecast late-arriving departures, the second 6% and the third 3%, where forecast late-arriving departures are the predicted percentage times the flights scheduled (which include flights that are later cancelled or diverted).

(From [documentation/proposal.md](documentation/proposal.md), with the data viability scorecard.)

## Reports and recording

| Deliverable | Where |
|---|---|
| Static report (PDF, LaTeX in Overleaf) | Not yet produced; will be in `report/static/` |
| Interactive report | Not yet built; will be `docs/index.html`, served at https://cwessler-creator.github.io/buan314-370-project-wessler/ once GitHub Pages is turned on |
| Recorded presentation | Not yet recorded; the link will be added here |
| Slides (PDF) | Not yet produced; will be in `presentation/` |
| Postmortem | [documentation/postmortem.md](documentation/postmortem.md) |

## Data

- **Source:** Kaggle, "Flight Status Prediction" by Rob Mulla, version 4: https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022. Originally published by the U.S. Bureau of Transportation Statistics (TranStats, Marketing Carrier On-Time Performance, from January 2018).
- **License:** CC0: Public Domain.
- **Files used:** `Combined_Flights_2018.parquet` to `Combined_Flights_2022.parquet` (29,193,782 flights, about 1.0 GB) and the data dictionary `readme.html`.
- **How to obtain them:** you do not need to download anything by hand. The first script, `scripts/01_download_data.py`, downloads any missing file into `data/raw/` with no sign-in and checks each against its recorded checksum. Addresses, checksums and dates are in [documentation/data_provenance.md](documentation/data_provenance.md). The raw files are not on GitHub because of their size.

## Software

Python 3.11 or later and the packages pinned in [requirements.txt](requirements.txt): the six the scripts load (pandas, pyarrow, numpy, matplotlib, scipy, requests) and the 14 packages those need in turn, each at the exact version used. The versions the results were produced with (Python 3.11.5, pandas 3.0.1, pyarrow 26.0.1, numpy 2.4.3, matplotlib 3.10.8, scipy 1.17.1, requests 2.32.5, and the rest) are recorded on every run in [documentation/software_versions.txt](documentation/software_versions.txt) (plain text) and [software_versions.md](documentation/software_versions.md). Step 3 below installs exactly those versions into a virtual environment: a separate package folder inside the project, so the rest of your computer is not changed.

**What you need:** an internet connection, about 2 GB of free disk space (1.0 GB of raw data, 0.4 GB of processed files, plus the packages and outputs), and 8 GB of memory, which is enough because the scripts read only the columns they need. Tested on a Mac; the Windows commands are given but were not tested.

## How to run everything

1. **Install Python** 3.11 or later from https://www.python.org/downloads/. On Windows, tick "Add python.exe to PATH" on the first screen of the installer.
2. **Download the project and open a terminal in it.** On this project's GitHub page click **Code**, then **Download ZIP**, and unzip it (double-click the ZIP file). Open a terminal (Mac: the Terminal app; Windows: Command Prompt), type `cd ` (with a space after it), drag the unzipped folder `buan314-370-project-wessler-main` into the terminal window, and press Return.
3. **Install the packages** into a virtual environment, copying these lines one at a time:
   - Mac: `python3 -m venv .venv`, then `source .venv/bin/activate`, then `python -m pip install -r requirements.txt`
   - Windows: `python -m venv .venv`, then `.venv\Scripts\activate`, then `python -m pip install -r requirements.txt`

   The line in the terminal now starts with `(.venv)`. If you close the terminal, repeat step 2's `cd` and the middle (`activate`) command before step 4.
4. **Run everything:** `python scripts/run_all.py`. The first time, it downloads the raw data (about 1.0 GB), then runs the 20 steps in order and prints each one as it finishes, ending with "All 20 steps finished".
5. **Check the results:** `output/run_log.md` lists the time of each step and every file written; the tables are in `output/tables/`, the figures in `output/figures/`, and the documentation in `documentation/`.

**Expected run time:** about 4 minutes the first time, including the download (4.1 minutes measured on 2026-12-17 on a fresh copy; the download took about 1 minute), and about 3 minutes after that (2.9-3.1 minutes measured), on the author's laptop (Apple Mac, 8 GB memory). Download time depends on your connection.

## Folder map

| Folder | Contents |
|---|---|
| `data/raw/` | The five raw files and `readme.html`, exactly as downloaded; never edited. Not on GitHub (size). |
| `data/processed/` | Tables written by the scripts. `airport_days.parquet` (and `.csv`) is the analysis table. The two flight-level files are over 50 MB and not on GitHub; the scripts rebuild them. |
| `scripts/` | The numbered scripts, `figure_style.py` and the master script `run_all.py` |
| `output/tables/` | Every summary table, model estimate and check, as CSV (and `eda_tables.md`, `check_tables.md`) |
| `output/figures/` | Every figure, as PNG and PDF |
| `output/run_log.md` | Timings and the list of files written by the last run |
| `documentation/` | Proposal, provenance, data audit, cleaning plan, wrangling log, codebook, exploration plan, figure standards and review, interactive plan, model plan and results, checkpoints, software versions, prompt log, postmortem |
| `docs/` | The interactive report (`index.html`) and the palette file it uses |
| `report/static/` | LaTeX source and compiled PDF of the static report |
| `presentation/` | Slides and the link to the recording |
| `scratch/` | Quick trials; ignored by Git |

## Script table

Run order is the order below; `run_all.py` runs them in this order, each in a fresh Python process. "Raw" means `data/raw/Combined_Flights_2018-2022.parquet`; "the table" means `data/processed/airport_days.parquet`.

| Order | Script | What it does | Reads | Writes | Packages |
|---|---|---|---|---|---|
| 1 | `01_download_data.py` | Downloads any missing raw file and the data dictionary from Kaggle (version 4), checks checksums, records provenance | Kaggle; raw (if present) | raw files, `readme.html`; `documentation/data_provenance.md` (generated part); `output/tables/01_first_five_rows.csv` | requests, pyarrow |
| 2 | `02_check_append.py` | Checks the five yearly files before they are appended (report only) | raw | `output/tables/02_append_check.csv`, `02_append_column_types.csv` | pyarrow |
| 3 | `03_append_years.py` | Appends the five years, keeping 10 columns | raw | `data/processed/flights_all_years.parquet`; `output/tables/03_append_check.csv` | pyarrow |
| 4 | `04_data_audit.py` | Profiles all 62 raw columns and lists problems (report only) | raw; `readme.html`; `data_provenance.md` | `documentation/data_audit.md` | pandas, pyarrow, numpy |
| 5 | `05_cleaning_plan_counts.py` | Counts the rows each cleaning option would affect (report only) | `flights_all_years.parquet`; raw | `output/tables/05_cleaning_plan_counts.csv` | pandas, pyarrow, numpy |
| 6 | `06_rename_and_types.py` | Renames the 10 columns and sets types (cleaning steps 1-2) | `flights_all_years.parquet` | `data/processed/flights_clean.parquet` | pyarrow |
| 7 | `07_build_airport_days.py` | Builds one row per airport per day with outcomes and two-day-old history (steps 12-16, 21) | `flights_clean.parquet` | `data/processed/airport_days_all.parquet` | pandas, pyarrow |
| 8 | `08_scope_and_calendar.py` | Keeps the modeling period and large airports, adds calendar variables (steps 17-20) | `airport_days_all.parquet` | the table (`.parquet` and `.csv`) | pandas |
| 9 | `09_clean_data.py` | Runs the whole approved cleaning plan (steps 1-21) from raw in one script, checking each step's row count against the plan; gives the same table as steps 3-8 | raw; `documentation/cleaning_plan.md` | the table; `output/tables/09_cleaning_accounting.csv`; `documentation/wrangling_log.md` (generated part) | pandas, pyarrow |
| 10 | `10_codebook.py` | Builds the codebook with ranges and missing shares; definitions from the data dictionary or UNDOCUMENTED | the table; processed files; `readme.html`; `data_provenance.md`; `wrangling_log.md` | `documentation/codebook.md` | pandas, pyarrow |
| 11 | `11_validate.py` | Validates the table against the codebook and wrangling log; stops if any check fails | the table; raw; `codebook.md`; `wrangling_log.md` | nothing (prints PASS/FAIL) | pandas, pyarrow |
| 12 | `12_eda_tables.py` | Summary tables for the 12 exploration sub-questions and the correlation heat map | the table; `codebook.md`; `eda_plan.md` | `output/tables/eda_*.csv`, `eda_tables.md`; `output/figures/eda_12c_correlation_heatmap.png/.pdf` | pandas, matplotlib |
| 13 | `13_eda_checks.py` | Checks on the interpretations of sub-questions 5, 6, 7 and 10 | the table; `flights_clean.parquet` | `output/tables/check_*.csv`, `check_tables.md` | pandas, pyarrow |
| 14 | `14_compare_correlations.py` | Compares correlations before and after cleaning, and with the Prompt 2.3 matrices | raw; `airport_days_all.parquet`; the table; `documentation/prompt_2_3_matrix_*.md` | `output/tables/compare_01` to `compare_05*.csv` | pandas, pyarrow, numpy |
| 15 | `figure_style.py` | Defines the figure style and fixed palette; checks the palette for color-vision deficiency | nothing | `docs/figure_colors.json`; `output/tables/palette_check.csv`; `output/figures/style_sample.png/.pdf` | matplotlib, numpy |
| 16 | `15_figures.py` | The six report figures (4, 5, 6, 7, 10, 12) and their tables | the table; `codebook.md`; `figure_style.py` | `output/figures/fig_04` to `fig_12*.png/.pdf`; `output/tables/fig_*.csv` | pandas, numpy, matplotlib |
| 17 | `16_model_regression.py` | Regression of share late on the six chosen predictors (all rows); estimates, fit, two figures, three worked rows | the table; `codebook.md` | `output/tables/model_regression_*.csv`; `output/figures/fig_m1_*.png/.pdf` | pandas, numpy, scipy, matplotlib |
| 18 | `17_model_classification.py` | Linear probability model of bad day on the same predictors; estimates, fit, 0.5-cutoff table, figure | the table; `codebook.md` | `output/tables/model_classification_*.csv`; `output/figures/fig_m2_probability.png/.pdf` | pandas, numpy, scipy, matplotlib |
| 19 | `18_model_scenarios.py` | Predictions from both models for three cases, with out-of-range flags | the table; both estimate tables | `output/tables/model_scenarios.csv` | pandas, numpy |
| 20 | `19_report_tables.py` | Builds the generated parts of the static report: numbers, tables, equations, captions, problem statements, codebook and wrangling-log appendices, and copies of the figures | model, fit, scenario, cleaning and figure tables in `output/tables`; the table; `proposal.md`, `codebook.md`, `wrangling_log.md`; `output/figures/*.pdf`; `airport_days_all.parquet` | `report/static/generated/*.tex`; `report/static/figures/*.pdf`; `output/tables/report_01`-`report_05` (the numbers quoted in the text that no earlier table holds) | pandas, pyarrow |
| — | `run_all.py` | Runs `record_versions.py`, then steps 1-20 in order, and writes the run log | all of the above | `output/run_log.md` | standard library |
| — | `record_versions.py` | Finds every package the scripts import and records its installed version and the Python version (run first by `run_all.py`) | the import lines of every script | `requirements.txt`; `documentation/software_versions.txt` and `.md` | standard library |

## One-time setup after cloning with Git

Turn on the check that blocks files over 50 MB from being committed: `git config core.hooksPath .githooks`

## Use of AI

*Draft written by the assistant at the author's request; the author should check and rewrite it in their own words.*

I used Anthropic's Claude as an assistant throughout: in a claude.ai chat for Parts 1-2 (problem statements, first data inspection, viability scorecard), and in Claude Code for Part 3 onward. Claude wrote and ran all of the Python code, drafted most of the documentation, and explained each step in plain English. I made the decisions: the decision-maker and problem statements, the rescope to airport-days, each of the 21 cleaning steps, the exploration plan, the figure choices and the predictors in both models.

Some text was drafted by Claude at my request and is marked as such where it appears: the "What I found" cells of the exploration plan, the figure titles, the expected direction of each slope, the three scenario cases and the first draft of the model interpretation. I rewrote the model interpretation and the explanation of the opposite signs in my own words.

The work was checked by: rechecking tables 5a and 8a by hand in a spreadsheet; a validation script (`11_validate.py`) that tests the analysis table against the codebook and wrangling log; comparing every plotted value with a table written by a different script; working three model predictions out by hand; and comparing the correlations with the original Prompt 2.3 matrices. Every prompt, a summary of what Claude did and the files it changed are in [documentation/prompt_log.md](documentation/prompt_log.md).
