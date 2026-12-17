# Reproducibility check (2026-12-17)

A fresh copy of the repository was downloaded from GitHub (main branch, Code > Download ZIP) into a temporary folder outside the project. Following only the README, the packages were installed from requirements.txt (into a new, empty virtual environment so the computer's own Python was not changed) and `python3 scripts/run_all.py` was run. Nothing was copied from the working folder; the raw data were downloaded from Kaggle by step 01. The run finished all 19 steps in 4.1 minutes (56 seconds of it downloading). Each output was then compared with the project's copy: by bytes first; parquet files by their data, PNGs by pixels, PDFs by drawing each page and comparing pixels, text by line.

Result: 119 files compared. 107 identical byte for byte; 10 PDF figures identical when drawn but not byte for byte; 2 log files differ only in times. No table, data file or PNG figure differs. No step failed.

## Problems found (none fixed; for the analyst to decide)

1. requirements.txt pins only the six packages the scripts import, not the packages those depend on. The fresh copy received newer versions of them (fonttools 4.69.1 instead of 4.62.1, pillow 13.0.0 instead of 12.1.1, python-dateutil 4.0.0 instead of 2.9.0.post0, and others). The newer fonttools stores the Arial font inside the 10 PDF figures differently, so those files are not byte-identical, although every page draws the same pixels. A different future version could change more.
2. The README does not mention a virtual environment; step 3 as written installs the packages into the reader's main Python, which can change versions other projects rely on. (This check used one; it did not change the result.)
3. Expected, not errors: data_provenance.md records the time of the check and whether each raw file was downloaded or already present, and run_log.md records run times, so both always differ between runs.

## Every file

| File | Fresh copy matches? |
|---|---|
| `data/processed/.gitkeep` | Yes, identical bytes |
| `data/processed/airport_days.csv` | Yes, identical bytes |
| `data/processed/airport_days.parquet` | Yes, identical bytes |
| `data/processed/airport_days_all.parquet` | Yes, identical bytes |
| `data/processed/flights_all_years.parquet` | Yes, identical bytes |
| `data/processed/flights_clean.parquet` | Yes, identical bytes |
| `output/figures/.gitkeep` | Yes, identical bytes |
| `output/figures/eda_12c_correlation_heatmap.pdf` | Yes, identical bytes |
| `output/figures/eda_12c_correlation_heatmap.png` | Yes, identical bytes |
| `output/figures/fig_04_two_outcomes.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_04_two_outcomes.png` | Yes, identical bytes |
| `output/figures/fig_05_airports.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_05_airports.png` | Yes, identical bytes |
| `output/figures/fig_06_day_of_week.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_06_day_of_week.png` | Yes, identical bytes |
| `output/figures/fig_07_months.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_07_months.png` | Yes, identical bytes |
| `output/figures/fig_10_two_periods.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_10_two_periods.png` | Yes, identical bytes |
| `output/figures/fig_12_correlations.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_12_correlations.png` | Yes, identical bytes |
| `output/figures/fig_m1_errors.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_m1_errors.png` | Yes, identical bytes |
| `output/figures/fig_m1_predicted_actual.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_m1_predicted_actual.png` | Yes, identical bytes |
| `output/figures/fig_m2_probability.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/fig_m2_probability.png` | Yes, identical bytes |
| `output/figures/style_sample.pdf` | Yes in content: same drawn pixels; bytes differ (font embedding, see problem 1) |
| `output/figures/style_sample.png` | Yes, identical bytes |
| `output/tables/.gitkeep` | Yes, identical bytes |
| `output/tables/01_first_five_rows.csv` | Yes, identical bytes |
| `output/tables/02_append_check.csv` | Yes, identical bytes |
| `output/tables/02_append_column_types.csv` | Yes, identical bytes |
| `output/tables/03_append_check.csv` | Yes, identical bytes |
| `output/tables/05_cleaning_plan_counts.csv` | Yes, identical bytes |
| `output/tables/09_cleaning_accounting.csv` | Yes, identical bytes |
| `output/tables/check_05_1_destinations.csv` | Yes, identical bytes |
| `output/tables/check_05_1b_ewr_destinations.csv` | Yes, identical bytes |
| `output/tables/check_05_2_airlines.csv` | Yes, identical bytes |
| `output/tables/check_05_2b_ewr_airlines.csv` | Yes, identical bytes |
| `output/tables/check_05_3_extreme_days.csv` | Yes, identical bytes |
| `output/tables/check_06_1_holiday_weeks.csv` | Yes, identical bytes |
| `output/tables/check_06_2_traffic.csv` | Yes, identical bytes |
| `output/tables/check_06_3_by_date.csv` | Yes, identical bytes |
| `output/tables/check_07_1_within_period.csv` | Yes, identical bytes |
| `output/tables/check_07_2_worst_dates.csv` | Yes, identical bytes |
| `output/tables/check_07_2b_july_2021_dates.csv` | Yes, identical bytes |
| `output/tables/check_07_3_cancellations_month.csv` | Yes, identical bytes |
| `output/tables/check_07_3b_cancellations_year_month.csv` | Yes, identical bytes |
| `output/tables/check_10_1_matching_months.csv` | Yes, identical bytes |
| `output/tables/check_10_1b_matching_months_airports.csv` | Yes, identical bytes |
| `output/tables/check_10_2_same_airlines.csv` | Yes, identical bytes |
| `output/tables/check_10_2b_three_airports.csv` | Yes, identical bytes |
| `output/tables/check_10_3_chance.csv` | Yes, identical bytes |
| `output/tables/check_tables.md` | Yes, identical bytes |
| `output/tables/compare_01_recorded_values.csv` | Yes, identical bytes |
| `output/tables/compare_02_raw_to_clean.csv` | Yes, identical bytes |
| `output/tables/compare_03_proposal_values.csv` | Yes, identical bytes |
| `output/tables/compare_04_supplied_flights.csv` | Yes, identical bytes |
| `output/tables/compare_05_supplied_airport_days.csv` | Yes, identical bytes |
| `output/tables/eda_01_share_late_distribution.csv` | Yes, identical bytes |
| `output/tables/eda_02_mean_delay_distribution.csv` | Yes, identical bytes |
| `output/tables/eda_03a_by_airport.csv` | Yes, identical bytes |
| `output/tables/eda_03b_by_day_of_week.csv` | Yes, identical bytes |
| `output/tables/eda_03c_by_month.csv` | Yes, identical bytes |
| `output/tables/eda_03d_by_year.csv` | Yes, identical bytes |
| `output/tables/eda_03e_scheduled_departures.csv` | Yes, identical bytes |
| `output/tables/eda_04a_correlation.csv` | Yes, identical bytes |
| `output/tables/eda_04b_delay_by_tenth.csv` | Yes, identical bytes |
| `output/tables/eda_05a_airports.csv` | Yes, identical bytes |
| `output/tables/eda_05b_airport_gap.csv` | Yes, identical bytes |
| `output/tables/eda_06a_day_of_week.csv` | Yes, identical bytes |
| `output/tables/eda_06b_day_gap.csv` | Yes, identical bytes |
| `output/tables/eda_07a_month.csv` | Yes, identical bytes |
| `output/tables/eda_07b_year_month.csv` | Yes, identical bytes |
| `output/tables/eda_07c_month_gap.csv` | Yes, identical bytes |
| `output/tables/eda_07d_year_month_gap.csv` | Yes, identical bytes |
| `output/tables/eda_08a_bad_day_by_month.csv` | Yes, identical bytes |
| `output/tables/eda_08b_bad_day_by_day.csv` | Yes, identical bytes |
| `output/tables/eda_09a_day_by_month.csv` | Yes, identical bytes |
| `output/tables/eda_09b_highest_day_by_month.csv` | Yes, identical bytes |
| `output/tables/eda_09c_highest_day_tally.csv` | Yes, identical bytes |
| `output/tables/eda_10a_airports_two_periods.csv` | Yes, identical bytes |
| `output/tables/eda_10b_periods_agreement.csv` | Yes, identical bytes |
| `output/tables/eda_10c_largest_changes.csv` | Yes, identical bytes |
| `output/tables/eda_11a_counts.csv` | Yes, identical bytes |
| `output/tables/eda_11b_list.csv` | Yes, identical bytes |
| `output/tables/eda_11c_by_month.csv` | Yes, identical bytes |
| `output/tables/eda_11d_by_airport.csv` | Yes, identical bytes |
| `output/tables/eda_11e_with_and_without.csv` | Yes, identical bytes |
| `output/tables/eda_12a_correlations.csv` | Yes, identical bytes |
| `output/tables/eda_12b_counts.csv` | Yes, identical bytes |
| `output/tables/eda_12c_all_numeric_correlations.csv` | Yes, identical bytes |
| `output/tables/eda_12d_all_numeric_counts.csv` | Yes, identical bytes |
| `output/tables/eda_12e_pairs_02.csv` | Yes, identical bytes |
| `output/tables/eda_tables.md` | Yes, identical bytes |
| `output/tables/fig_04.csv` | Yes, identical bytes |
| `output/tables/fig_05.csv` | Yes, identical bytes |
| `output/tables/fig_06.csv` | Yes, identical bytes |
| `output/tables/fig_07.csv` | Yes, identical bytes |
| `output/tables/fig_10.csv` | Yes, identical bytes |
| `output/tables/fig_12.csv` | Yes, identical bytes |
| `output/tables/model_classification_confusion.csv` | Yes, identical bytes |
| `output/tables/model_classification_estimates.csv` | Yes, identical bytes |
| `output/tables/model_classification_fit.csv` | Yes, identical bytes |
| `output/tables/model_regression_estimates.csv` | Yes, identical bytes |
| `output/tables/model_regression_examples.csv` | Yes, identical bytes |
| `output/tables/model_regression_fit.csv` | Yes, identical bytes |
| `output/tables/model_scenarios.csv` | Yes, identical bytes |
| `output/tables/palette_check.csv` | Yes, identical bytes |
| `documentation/codebook.md` | Yes, identical bytes |
| `documentation/data_audit.md` | Yes, identical bytes |
| `documentation/wrangling_log.md` | Yes, identical bytes |
| `documentation/data_provenance.md` | Yes in content: only the check time and the "downloaded / already present" note differ (expected) |
| `documentation/software_versions.md` | Yes, identical bytes |
| `documentation/software_versions.txt` | Yes, identical bytes |
| `docs/figure_colors.json` | Yes, identical bytes |
| `requirements.txt` | Yes, identical bytes |
| `output/run_log.md` | Yes in content: only run times differ (expected) |
