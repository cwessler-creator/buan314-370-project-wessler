# Codebook

One row per variable in the processed data. To be completed in Part 5 (Prompt 5.4).

| Name | Label | Type | Units | Allowed values | Missing | From (raw columns) | Transformation | Notes |
|---|---|---|---|---|---|---|---|---|
| FlightDate | Flight Date | date (timestamp) | day | 2018-01-01 to 2022-07-31 (observed) | 0 | FlightDate | None; copied unchanged | Dictionary: "Flight Date (yyyymmdd)"; stored as a date in the files |
| Origin | Origin Airport | text | none | 388 airport codes (observed) | 0 | Origin | None; copied unchanged | Dictionary: "Origin Airport" |
| Dest | Destination Airport | text | none | 388 airport codes (observed) | 0 | Dest | None; copied unchanged | Dictionary: "Destination Airport" |
| Operating_Airline | Unique Carrier Code | text | none | 28 codes (observed) | 0 | Operating_Airline | None; copied unchanged | Dictionary: "Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years." |
| Flight_Number_Operating_Airline | Flight Number | whole number | none | 1 to 9888 (observed) | 0 | Flight_Number_Operating_Airline | None; copied unchanged | Dictionary: "Flight Number" |
| CRSDepTime | CRS Departure Time | whole number | local time, hhmm | 1 to 2359 (observed) | 0 | CRSDepTime | None; copied unchanged | Dictionary: "CRS Departure Time (local time: hhmm)". CRS: Computer Reservation System (BTS glossary) |
| ArrDelay | Arrival delay | decimal | minutes | -1290 to 7232 (observed) | 846,183 | ArrDelay | None; copied unchanged | Dictionary: "Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers." Known only after the flight; never a same-day predictor |
| ArrDel15 | Arrival Delay Indicator | decimal (0/1) | none | 0, 1 (observed) | 846,183 | ArrDel15 | None; copied unchanged | Dictionary: "Arrival Delay Indicator, 15 Minutes or More (1=Yes)". Known only after the flight; never a same-day predictor |
| Cancelled | Cancelled Flight Indicator | true/false | none | True, False (observed) | 0 | Cancelled | None; copied unchanged | Dictionary: "Cancelled Flight Indicator (1=Yes)"; stored as True/False in the files. Known only by the day; never a same-day predictor |
| Diverted | Diverted Flight Indicator | true/false | none | True, False (observed) | 0 | Diverted | None; copied unchanged | Dictionary: "Diverted Flight Indicator (1=Yes)"; stored as True/False in the files. Known only after the flight; never a same-day predictor |

The 10 rows above describe data/processed/flights_all_years.parquet (one row = one flight, 29,193,782 rows). Definitions are from data/raw/readme.html. Missing counts are blanks left as found.
