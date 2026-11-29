# Codebook

One row per variable in the processed data. To be completed in Part 5 (Prompt 5.4).

| Name | Label | Type | Units | Allowed values | Missing | From (raw columns) | Transformation | Notes |
|---|---|---|---|---|---|---|---|---|
| flight_date | Flight Date | date | day | 2018-01-01 to 2022-07-31 (observed) | 0 | FlightDate | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Flight Date (yyyymmdd)"; stored as a date in the files |
| origin | Origin Airport | category | none | 388 airport codes (observed) | 0 | Origin | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Origin Airport" |
| dest | Destination Airport | category | none | 388 airport codes (observed) | 0 | Dest | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Destination Airport" |
| airline_code | Unique Carrier Code | category | none | 28 codes (observed) | 0 | Operating_Airline | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years." |
| flight_number | Flight Number | text | none | 1 to 9888 (observed) | 0 | Flight_Number_Operating_Airline | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Flight Number" |
| sched_dep_hhmm | CRS Departure Time | whole number | local time, hhmm | 1 to 2359 (observed) | 0 | CRSDepTime | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "CRS Departure Time (local time: hhmm)". CRS: Computer Reservation System (BTS glossary) |
| arr_delay_min | Arrival delay | decimal | minutes | -1290 to 7232 (observed) | 846,183 | ArrDelay | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers." Known only after the flight; never a same-day predictor |
| arr_late15 | Arrival Delay Indicator | whole number (0/1) | none | 0, 1 (observed) | 846,183 | ArrDel15 | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Arrival Delay Indicator, 15 Minutes or More (1=Yes)". Known only after the flight; never a same-day predictor |
| cancelled | Cancelled Flight Indicator | true/false | none | True, False (observed) | 0 | Cancelled | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Cancelled Flight Indicator (1=Yes)"; stored as True/False in the files. Known only by the day; never a same-day predictor |
| diverted | Diverted Flight Indicator | true/false | none | True, False (observed) | 0 | Diverted | Renamed and typed by scripts/06_rename_and_types.py; values unchanged | Dictionary: "Diverted Flight Indicator (1=Yes)"; stored as True/False in the files. Known only after the flight; never a same-day predictor |

The 10 rows above describe data/processed/flights_clean.parquet (one row = one flight, 29,193,782 rows). Before renaming, data/processed/flights_all_years.parquet has the same rows under the source names in the "From" column. Definitions are from data/raw/readme.html. Missing counts are blanks left as found.

## Airport-day table

data/processed/airport_days.parquet (and .csv): one row = one large airport on one day, 58,534 rows. Built by scripts/07_build_airport_days.py and scripts/08_scope_and_calendar.py. Definitions of these created variables are the project's own. Allowed values are as observed.

| Name | Label | Type | Units | Allowed values | Missing | From (raw columns) | Transformation | Notes |
|---|---|---|---|---|---|---|---|---|
| origin | Airport (origin) | text | none | 74 codes | 0 | Origin | None | Identifies the row with `flight_date` |
| flight_date | Day | date | day | 2019-01-01 to 2019-12-31; 2021-06-01 to 2022-07-31 | 0 | FlightDate | None |  |
| flights_scheduled | Flights scheduled that day | whole number | flights | 23 to 1268 | 0 | Origin, FlightDate | Count of rows, cancelled and diverted included | Predictor. Counted from reports filed afterward; a stand-in for the schedule known the day before |
| flights_cancelled | Cancelled flights | whole number | flights | 0 to 716 | 0 | Cancelled | Count of true | Same-day outcome; not a predictor |
| flights_diverted | Diverted flights | whole number | flights | 0 to 18 | 0 | Diverted | Count of true | Same-day outcome; not a predictor |
| flights_with_result | Flights with an arrival result | whole number | flights | 0 to 1228 | 0 | ArrDel15 | Count of non-blank | Denominator of `share_late`. Same-day outcome; not a predictor |
| share_late | Share of operated departures arriving 15+ minutes late | decimal | proportion (0 to 1; times 100 for %) | 0 to 1 | 13 | ArrDel15 | Mean of non-blank values | Regression target. Cancelled and diverted flights have no result |
| mean_delay | Average arrival delay | decimal | minutes | -25.75 to 290.91 | 13 | ArrDelay | Mean of non-blank values, early arrivals negative | Outcome; not a predictor |
| cancel_share | Share of scheduled flights cancelled | decimal | proportion (0 to 1) | 0 to 1 | 0 | Cancelled | flights_cancelled / flights_scheduled | Same-day outcome; not a predictor |
| bad_day | Bad day | whole number (0/1) | none | 0, 1 | 13 | ArrDel15 | 1 if share_late >= 0.30, else 0; missing if share_late is missing | Classification target |
| share_late_7d_lag2 | 7-day average share late, ending 2 days before | decimal | proportion (0 to 1) | 0.039 to 0.711 | 67 | ArrDel15 | Mean of the 7 daily shares from 8 to 2 calendar days before; missing unless all 7 are present | Predictor. 65 of the 67 blanks have a target |
| share_late_lag2 | Share late 2 days before | decimal | proportion (0 to 1) | 0 to 1 | 13 | ArrDel15 | share_late 2 calendar days before | Predictor |
| mean_delay_lag2 | Average delay 2 days before | decimal | minutes | -25.75 to 290.91 | 13 | ArrDelay | mean_delay 2 calendar days before | Predictor |
| cancel_share_lag2 | Cancellation share 2 days before | decimal | proportion (0 to 1) | 0 to 1 | 0 | Cancelled | cancel_share 2 calendar days before | Predictor |
| year | Year | whole number | year | 2019, 2021, 2022 | 0 | FlightDate | From flight_date |  |
| month | Month | whole number | none | 1 to 12 | 0 | FlightDate | From flight_date | June and July occur in three years, the others in two |
| day_of_week | Day of week | whole number | none | 1 to 7 | 0 | FlightDate | From flight_date, Monday = 1 | Same coding as the source |
| year_month | Year and month | text | none | 26 values, 2019-01 to 2022-07 | 0 | FlightDate | From flight_date |  |
