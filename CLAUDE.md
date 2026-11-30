# Project rules

This is a course project in exploratory data analysis. I am the analyst and decision-maker. You write and run the code. I am not a programmer, so explain what you did in plain English.

## Tools
- Language: Python for all data work, analysis, models and figures. Do not switch languages.
- Visualizations are prototyped with any plotting library in that language. The finished versions are saved by the numbered scripts, and those files are the ones used in the LaTeX report and in the slides. Quick trials go in the scratch folder.
- The HTML report shows the same visualizations, rebuilt in its own CSS and JavaScript. Do not paste image files into it.
- The static report is LaTeX, compiled in Overleaf.
- The interactive report is one hand-written HTML file with its CSS and JavaScript inside it. No page generators, no notebooks exported to HTML, no libraries loaded from the web.
- Use paths relative to the project folder. Set a seed wherever anything is random.

## Data
- Never change, rename or delete anything in data/raw.
- Every change to the data happens in a numbered script in scripts/, never by hand and never in a one-off command.
- Never drop rows, drop columns, fill in missing values or recode categories unless I have approved that specific step.

## Documentation (do this without being asked)
- After any step that changes rows or columns, add a row to documentation/wrangling_log.md: step number, what changed, why, rows before, rows after, script name.
- Whenever a variable is created, renamed or recoded, update documentation/codebook.md.
- After each prompt, add an entry to documentation/prompt_log.md: date, my prompt as I wrote it, a one-line summary of what you did, the files you changed.
- Take variable definitions from the source's data dictionary. If something is undocumented, write UNDOCUMENTED. Do not guess.

## Models
- Models are ordinary linear regressions only, fitted on all rows of the processed data. That includes the classification problem, which uses a linear probability model. Do not use any other kind of model. Do not split the data or choose variables automatically.

## Results
- Report numbers and where you saved them. Give the count behind every average and percentage.
- Do not interpret findings or write conclusions for me unless I ask.

## Git and safety
- Ask before installing software, deleting any file, or creating anything on GitHub.
- No passwords, keys or personal information in any file.
- When a step is finished and checked, commit with a message that says what changed and why, then push. Never rewrite history.
- Do not commit any file over 50 MB. data/raw/ is kept out of Git by .gitignore; .githooks/pre-commit blocks large files once `git config core.hooksPath .githooks` has been run.

---

# Project context (settled in Parts 1-2, written 2026-11-27)

Read this before starting any task. Details and evidence are in documentation/proposal.md.

## Where the project stands
- Done: Parts 1-2 (problem statements, data inspection, correlation screen, viability scorecard: go), Part 3.1 (folder skeleton), Part 3.2 (Git + public GitHub repository https://github.com/cwessler-creator/buan314-370-project-wessler; commits use the no-reply email; 50 MB pre-commit check on).
- Done since: Part 4 (provenance); Part 5 audit, cleaning plan (all 21 decisions) and cleaning scripts 01-09 (09_clean_data.py runs the whole approved plan from the raw files and gives the same table as 03, 06, 07 and 08). The analysis table is data/processed/airport_days.parquet (58,534 airport-days).
- Next: rest of Part 5 (codebook check), then analysis.
- The Part 1-2 work was done in a claude.ai chat, not in this folder. Its results are recorded in documentation/proposal.md and documentation/prompt_log.md.

## Data
- Source: Kaggle "Flight Status Prediction" by Rob Mulla, https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022 (License: CC0: Public Domain). The original publisher is the U.S. Bureau of Transportation Statistics (TranStats, Marketing Carrier On-Time Performance table, beginning January 2018).
- Files used: Combined_Flights_2018.parquet through Combined_Flights_2022.parquet (the .parquet versions only; the .csv versions hold the same rows). They belong in data/raw/. No sign-in is needed: scripts/01_download_data.py downloads any missing file and checks all of them against Kaggle version 4; results are in documentation/data_provenance.md.
- Facts measured from the files: 29,193,782 rows in total (2018: 5,689,512; 2019: 8,091,684; 2020: 5,022,397; 2021: 6,311,871; 2022: 4,078,318, which ends 2022-07-31). 62 columns per file: 61 data columns plus a leftover pandas index `__index_level_0__`. `DivAirportLandings` is Int64 in 2019 and 2022, Float64 in the other years. `Airline` (full names) and `__index_level_0__` are not in the data dictionary. 7 duplicated flight identifiers (date + Operating_Airline + Flight_Number_Operating_Airline + Origin + Dest + CRSDepTime), all in 2018; 0 exact duplicate rows. Arrival outcomes (`ArrDelay`, `ArrDel15`) are null for cancelled and diverted flights (2.90% of rows).
- Memory: loading every column of all five files at once runs out of memory on 8 GB. Read only the columns needed, file by file, or use polars lazy scans.

## Unit of analysis (rescoped from flight to airport-day)
- One row = one large U.S. airport (origin) on one day.
- Large airport = averages 50 or more scheduled departures per day over the modeling period. With that rule: 74 airports, 58,521 airport-days.
- Modeling period: 2019-01-01 to 2019-12-31 and 2021-06-01 to 2022-07-31.
  - 2018 excluded: incomplete (January-August 2018 hold only 46-72% of the flights in the same months of 2019), plus 567 operated flights missing the target and the 7 duplicate identifiers.
  - January 2020 - May 2021 excluded: COVID disruption (delay rates 4.6-14.8% from March 2020 to May 2021, versus 14-25% in normal months; back to 23.9% in June 2021).
  - These exclusions were decided at the proposal stage. They still have to go through the Part 5 cleaning plan and be approved and logged as steps.

## Decision-maker and targets
- Decision-maker: an airline's operations control manager, who decides each afternoon where to stage reserve crews for the next day.
- Regression target: `share_late` = share of an airport's operated departures arriving 15+ minutes late that day (mean of `ArrDel15`).
- Classification target: `bad_day` = 1 if `share_late` >= 0.30, else 0 (15.3% of airport-days). Linear probability model.
- Drivers known the day before (history ends two days before the date): the airport's 7-day average share late ending 2 days before (r = 0.39 with share_late, 0.30 with bad_day), share late 2 days before (0.31), average delay 2 days before (0.25), cancellation share 2 days before, flights scheduled that day, day of week, month. Compute history features on the full timeline BEFORE dropping the excluded months, so June 2021 has its lookback.
- Prescriptive version (proposal only): reserve crews per airport per day; crew pool, per-airport cap and late departures avoided per crew are stated assumptions (not in the data).
