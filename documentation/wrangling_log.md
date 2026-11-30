# Wrangling Log

One row per step that changes rows or columns.

| Step | What changed | Why | Rows before | Rows after | Script |
|---|---|---|---|---|---|
| 1 | Appended the five yearly files (2018-2022) into data/processed/flights_all_years.parquet, keeping 10 of 62 columns: `FlightDate`, `Origin`, `Dest`, `Operating_Airline`, `Flight_Number_Operating_Airline`, `CRSDepTime`, `ArrDelay`, `ArrDel15`, `Cancelled`, `Diverted`. 52 columns left out; all rows kept. No values, types or blanks changed (846,183 blanks in each of `ArrDelay` and `ArrDel15`, before and after). | One table is needed across years; the 10 columns build the planned variables and identify the 7 repeated 2018 flights; leaving out the rest saves space. Approved by the analyst 2026-11-29. | 29,193,782 (2018: 5,689,512; 2019: 8,091,684; 2020: 5,022,397; 2021: 6,311,871; 2022: 4,078,318) | 29,193,782 | scripts/03_append_years.py |
| 2 | Renamed the 10 columns and set types (plan steps 1-2): date, category, text, whole number with blanks. All values and 846,183 blanks in each of the two arrival columns unchanged. | Clearer names; prevents averaging codes. | 29,193,782 | 29,193,782 | scripts/06_rename_and_types.py |
| 3 | Plan steps 3-11 decided as keep or no action: repeated flights, blanks, extreme and inconsistent delays left as found. | Approved decisions in documentation/cleaning_plan.md. | 29,193,782 | 29,193,782 | none (no change) |
| 4 | Grouped flights into one row per airport and day (plan step 12) with scheduled (plan step 21), cancelled, diverted and completed counts. All 29,193,782 flights counted. | The unit of analysis is the airport-day. | 29,193,782 flights | 580,726 airport-days | scripts/07_build_airport_days.py |
| 5 | Created `share_late`, `mean_delay`, `cancel_share` and `bad_day` (plan steps 13-15). Outcomes left missing on 3,539 airport-days with no arrival result (13 of the final rows). `bad_day` = 1 if `share_late` >= 0.30. | Outcomes for the problem statements. Reason for 0.30, in the analyst's words: "I chose 30% because I think the manager should be alerted when a meaningful share of an airport's departures are significantly delayed, without warning them too frequently; at this threshold, only 15.3% of airport-days are flagged, making it a reasonable balance between catching major disruptions and avoiding unnecessary reserve crew deployments." | 580,726 | 580,726 | scripts/07_build_airport_days.py |
| 6 | Created history measures that end 2 calendar days before (plan step 16): `share_late_7d_lag2` (all 7 days required), `share_late_lag2`, `mean_delay_lag2`, `cancel_share_lag2`. Built on the full timeline. | Nothing from the same day or the day before is used. | 580,726 | 580,726 | scripts/07_build_airport_days.py |
| 7 | Kept 2019-01-01 to 2019-12-31 and 2021-06-01 to 2022-07-31 (plan step 17). 12,902,584 flights left out. | Other months are incomplete or disrupted; matches the problem statement. | 580,726 | 284,910 | scripts/08_scope_and_calendar.py |
| 8 | Kept airports averaging 50 or more scheduled departures per day over the period (plan step 18): 74 of 386. 2,511,952 flights left out. | Matches the problem statement. | 284,910 | 58,534 | scripts/08_scope_and_calendar.py |
| 9 | Created `year`, `month`, `day_of_week`, `year_month` (plan steps 19-20). | Needed to compare days and months. | 58,534 | 58,534 | scripts/08_scope_and_calendar.py |

<!-- BEGIN script 09 -->

## Single cleaning script: one row per plan step

scripts/09_clean_data.py applies the approved plan from the raw files in one run and gives the same table as rows 1-9 above (scripts 03, 06, 07 and 08). These rows describe the same cleaning, not a second one. Counts checked against the plan are in output/tables/09_cleaning_accounting.csv.

| Step | What changed | Why | Rows before | Rows after | Script |
|---|---|---|---|---|---|
| Plan 1 | Rename all 10 columns | Clearer in tables and figures | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 2 | Set types, blanks kept | Prevents averaging a code; dates safe to compare | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 3 | Repeated flight identifiers: keep | Not in scope; nothing shows which copy is right | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 4 | Same flight at two scheduled times: keep | May be separate flights; not in scope | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 5 | Cancelled and diverted blanks: keep row, leave missing | Statement covers operated departures; counts need the rows | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 6 | Operated flights with blank result: keep row, leave missing | Leaving it blank assumes nothing | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 7 | Both cancelled and diverted: keep | Not in scope | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 8 | Over 2 hours early: keep | Not in scope | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 9 | Over 1 day late: keep | share_late is right either way | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 10 | Delay disagrees with clock times: keep | Nothing shows which column is wrong | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 11 | Problems in left-out columns: no action | No planned variable uses them | 29,193,782 | 29,193,782 (flights) | scripts/09_clean_data.py |
| Plan 12 | Group into one row per airport per day | The unit of analysis is the airport-day | 29,193,782 | 580,726 (flights before, airport-days after) | scripts/09_clean_data.py |
| Plan 13 | Create share_late; keep days with no result, outcomes missing | Keeps the calendar complete | 580,726 | 580,726 (airport-days) | scripts/09_clean_data.py |
| Plan 14 | Create mean_delay, early arrivals negative | Matches the dictionary's ArrDelay | 580,726 | 580,726 (airport-days) | scripts/09_clean_data.py |
| Plan 15 | Create bad_day, cutoff 0.30 | Reason in the analyst's words: "I chose 30% because I think the manager should be alerted when a meaningful share of an airport's departures are significantly delayed, without warning them too frequently; at this threshold, only 15.3% of airport-days are flagged, making it a reasonable balance between catching major disruptions and avoiding unnecessary reserve crew deployments." | 580,726 | 580,726 (airport-days) | scripts/09_clean_data.py |
| Plan 16 | Create history measures ending 2 calendar days before; all 7 days required | Nothing from the same day or the day before is used | 580,726 | 580,726 (airport-days) | scripts/09_clean_data.py |
| Plan 17 | Keep 2019 and June 2021-July 2022 | Other months are incomplete or disrupted | 580,726 | 284,910 (airport-days) | scripts/09_clean_data.py |
| Plan 18 | Keep airports with 50 or more scheduled departures a day | Matches the problem statement | 284,910 | 58,534 (airport-days) | scripts/09_clean_data.py |
| Plan 19 | Create year, month, day_of_week (Monday = 1) | Needed to compare days and months | 58,534 | 58,534 (airport-days) | scripts/09_clean_data.py |
| Plan 20 | Add year_month | Keeps a month from mixing years | 58,534 | 58,534 (airport-days) | scripts/09_clean_data.py |
| Plan 21 | flights_scheduled counts every scheduled flight | Closest to the schedule known the day before | 58,534 | 58,534 (airport-days) | scripts/09_clean_data.py |

<!-- END script 09 -->
