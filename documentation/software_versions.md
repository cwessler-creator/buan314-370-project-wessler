# Software versions

Written by scripts/record_versions.py (run by scripts/run_all.py). Packages are found by reading the import lines of every script.

| Software | Version | Loaded by |
|---|---|---|
| Python | 3.11.5 | all scripts |
| matplotlib | 3.10.8 | 12_eda_tables.py, 15_figures.py, figure_style.py |
| numpy | 2.4.3 | 04_data_audit.py, 05_cleaning_plan_counts.py, 14_compare_correlations.py, 15_figures.py, 16_model_regression.py, 17_model_classification.py, 18_model_scenarios.py, figure_style.py |
| pandas | 3.0.1 | 04_data_audit.py, 05_cleaning_plan_counts.py, 07_build_airport_days.py, 08_scope_and_calendar.py, 09_clean_data.py, 10_codebook.py, 11_validate.py, 12_eda_tables.py, 13_eda_checks.py, 14_compare_correlations.py, 15_figures.py, 16_model_regression.py, 17_model_classification.py, 18_model_scenarios.py, figure_style.py |
| pyarrow | 26.0.1 | 01_download_data.py, 02_check_append.py, 03_append_years.py, 04_data_audit.py, 05_cleaning_plan_counts.py, 06_rename_and_types.py, 07_build_airport_days.py, 09_clean_data.py, 10_codebook.py, 11_validate.py, 13_eda_checks.py, 14_compare_correlations.py |
| requests | 2.32.5 | 01_download_data.py |
| scipy | 1.17.1 | 16_model_regression.py, 17_model_classification.py |
| certifi | 2026.10.19 | needed by the packages above |
| charset-normalizer | 3.4.4 | needed by the packages above |
| contourpy | 1.3.3 | needed by the packages above |
| cycler | 0.12.1 | needed by the packages above |
| fonttools | 4.62.1 | needed by the packages above |
| idna | 3.11 | needed by the packages above |
| kiwisolver | 1.5.0 | needed by the packages above |
| packaging | 25.0 | needed by the packages above |
| pillow | 12.1.1 | needed by the packages above |
| pyparsing | 3.3.2 | needed by the packages above |
| python-dateutil | 2.9.0.post0 | needed by the packages above |
| six | 1.17.0 | needed by the packages above |
| tzdata | 2025.3 | needed by the packages above |
| urllib3 | 2.6.3 | needed by the packages above |

Operating system: Darwin 25.5.0 (arm64). Plain-text copy: software_versions.txt.

To restore: install Python 3.11.5 from python.org, then in a terminal in the project folder run
    python3 -m pip install -r requirements.txt
which installs exactly these package versions, including the packages they need in turn
(requirements.txt holds the same list). The README shows how to do this in a virtual environment.
