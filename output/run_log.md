# Run log

Run finished 2026-12-17 14:50; total 3.4 minutes (205 seconds).

| Step | Script | Seconds |
|---|---|---|
| 1 | 01_download_data.py | 12.1 |
| 2 | 02_check_append.py | 14.0 |
| 3 | 03_append_years.py | 7.3 |
| 4 | 04_data_audit.py | 79.7 |
| 5 | 05_cleaning_plan_counts.py | 20.0 |
| 6 | 06_rename_and_types.py | 8.3 |
| 7 | 07_build_airport_days.py | 3.3 |
| 8 | 08_scope_and_calendar.py | 0.8 |
| 9 | 09_clean_data.py | 15.1 |
| 10 | 10_codebook.py | 9.4 |
| 11 | 11_validate.py | 0.4 |
| 12 | 12_eda_tables.py | 4.9 |
| 13 | 13_eda_checks.py | 5.5 |
| 14 | 14_compare_correlations.py | 4.3 |
| 15 | figure_style.py | 0.8 |
| 16 | 15_figures.py | 2.4 |
| 17 | 16_model_regression.py | 14.6 |
| 18 | 17_model_classification.py | 1.5 |
| 19 | 18_model_scenarios.py | 0.4 |

## Files written or rewritten (112)

- data/processed/airport_days.csv
- data/processed/airport_days.parquet
- data/processed/airport_days_all.parquet
- data/processed/flights_all_years.parquet
- data/processed/flights_clean.parquet
- docs/figure_colors.json
- documentation/codebook.md
- documentation/data_audit.md
- documentation/data_provenance.md
- documentation/wrangling_log.md
- output/figures/eda_12c_correlation_heatmap.pdf
- output/figures/eda_12c_correlation_heatmap.png
- output/figures/fig_04_two_outcomes.pdf
- output/figures/fig_04_two_outcomes.png
- output/figures/fig_05_airports.pdf
- output/figures/fig_05_airports.png
- output/figures/fig_06_day_of_week.pdf
- output/figures/fig_06_day_of_week.png
- output/figures/fig_07_months.pdf
- output/figures/fig_07_months.png
- output/figures/fig_10_two_periods.pdf
- output/figures/fig_10_two_periods.png
- output/figures/fig_12_correlations.pdf
- output/figures/fig_12_correlations.png
- output/figures/fig_m1_errors.pdf
- output/figures/fig_m1_errors.png
- output/figures/fig_m1_predicted_actual.pdf
- output/figures/fig_m1_predicted_actual.png
- output/figures/fig_m2_probability.pdf
- output/figures/fig_m2_probability.png
- output/figures/style_sample.pdf
- output/figures/style_sample.png
- output/tables/01_first_five_rows.csv
- output/tables/02_append_check.csv
- output/tables/02_append_column_types.csv
- output/tables/03_append_check.csv
- output/tables/05_cleaning_plan_counts.csv
- output/tables/09_cleaning_accounting.csv
- output/tables/check_05_1_destinations.csv
- output/tables/check_05_1b_ewr_destinations.csv
- output/tables/check_05_2_airlines.csv
- output/tables/check_05_2b_ewr_airlines.csv
- output/tables/check_05_3_extreme_days.csv
- output/tables/check_06_1_holiday_weeks.csv
- output/tables/check_06_2_traffic.csv
- output/tables/check_06_3_by_date.csv
- output/tables/check_07_1_within_period.csv
- output/tables/check_07_2_worst_dates.csv
- output/tables/check_07_2b_july_2021_dates.csv
- output/tables/check_07_3_cancellations_month.csv
- output/tables/check_07_3b_cancellations_year_month.csv
- output/tables/check_10_1_matching_months.csv
- output/tables/check_10_1b_matching_months_airports.csv
- output/tables/check_10_2_same_airlines.csv
- output/tables/check_10_2b_three_airports.csv
- output/tables/check_10_3_chance.csv
- output/tables/check_tables.md
- output/tables/compare_01_recorded_values.csv
- output/tables/compare_02_raw_to_clean.csv
- output/tables/compare_03_proposal_values.csv
- output/tables/compare_04_supplied_flights.csv
- output/tables/compare_05_supplied_airport_days.csv
- output/tables/eda_01_share_late_distribution.csv
- output/tables/eda_02_mean_delay_distribution.csv
- output/tables/eda_03a_by_airport.csv
- output/tables/eda_03b_by_day_of_week.csv
- output/tables/eda_03c_by_month.csv
- output/tables/eda_03d_by_year.csv
- output/tables/eda_03e_scheduled_departures.csv
- output/tables/eda_04a_correlation.csv
- output/tables/eda_04b_delay_by_tenth.csv
- output/tables/eda_05a_airports.csv
- output/tables/eda_05b_airport_gap.csv
- output/tables/eda_06a_day_of_week.csv
- output/tables/eda_06b_day_gap.csv
- output/tables/eda_07a_month.csv
- output/tables/eda_07b_year_month.csv
- output/tables/eda_07c_month_gap.csv
- output/tables/eda_07d_year_month_gap.csv
- output/tables/eda_08a_bad_day_by_month.csv
- output/tables/eda_08b_bad_day_by_day.csv
- output/tables/eda_09a_day_by_month.csv
- output/tables/eda_09b_highest_day_by_month.csv
- output/tables/eda_09c_highest_day_tally.csv
- output/tables/eda_10a_airports_two_periods.csv
- output/tables/eda_10b_periods_agreement.csv
- output/tables/eda_10c_largest_changes.csv
- output/tables/eda_11a_counts.csv
- output/tables/eda_11b_list.csv
- output/tables/eda_11c_by_month.csv
- output/tables/eda_11d_by_airport.csv
- output/tables/eda_11e_with_and_without.csv
- output/tables/eda_12a_correlations.csv
- output/tables/eda_12b_counts.csv
- output/tables/eda_12c_all_numeric_correlations.csv
- output/tables/eda_12d_all_numeric_counts.csv
- output/tables/eda_12e_pairs_02.csv
- output/tables/eda_tables.md
- output/tables/fig_04.csv
- output/tables/fig_05.csv
- output/tables/fig_06.csv
- output/tables/fig_07.csv
- output/tables/fig_10.csv
- output/tables/fig_12.csv
- output/tables/model_classification_confusion.csv
- output/tables/model_classification_estimates.csv
- output/tables/model_classification_fit.csv
- output/tables/model_regression_estimates.csv
- output/tables/model_regression_examples.csv
- output/tables/model_regression_fit.csv
- output/tables/model_scenarios.csv
- output/tables/palette_check.csv
