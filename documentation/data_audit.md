# Data Audit: Raw Data Before Cleaning

Written by scripts/04_data_audit.py. Report only: nothing was fixed, dropped or saved as data.

Files: data/raw/Combined_Flights_2018.parquet to Combined_Flights_2022.parquet, combined for this report (29,193,782 rows, 62 columns). One row should be one flight on one date, identified by `FlightDate`, `Operating_Airline`, `Flight_Number_Operating_Airline`, `Origin`, `Dest`, `CRSDepTime`.

## Columns

Percentages and counts are of 29,193,782 rows. Minimum, median, mean and maximum are given for measurements (non-blank rows only). Numbers used as codes, clock times (hhmm), flags or calendar parts get their most common values instead; clock times and dates also show minimum and maximum. Definitions are from data/raw/readme.html.

| Column | Type | Missing (count) | Missing (%) | Distinct values | Minimum | Median | Mean | Maximum | Most common values (counts) | Data dictionary definition |
|---|---|---|---|---|---|---|---|---|---|---|
| FlightDate | timestamp[us] | 0 | 0.00 | 1,673 | 2018-01-01 |  |  | 2022-07-31 | 2019-12-01 (24,739); 2019-08-02 (24,416); 2019-08-05 (24,388) | Flight Date (yyyymmdd) |
| Airline | string | 0 | 0.00 | 28 |  |  |  |  | Southwest Airlines Co. (5,474,339); Delta Air Lines Inc. (3,294,917); SkyWest Airlines Inc. (3,159,683); American Airlines Inc. (3,134,117); United Air Lines Inc. (2,354,538) | UNDOCUMENTED |
| Origin | string | 0 | 0.00 | 388 |  |  |  |  | ORD (1,375,187); ATL (1,371,796); DEN (1,170,585); DFW (1,104,266); CLT (907,841) | Origin Airport |
| Dest | string | 0 | 0.00 | 388 |  |  |  |  | ORD (1,375,012); ATL (1,371,789); DEN (1,170,597); DFW (1,104,182); CLT (907,769) | Destination Airport |
| Cancelled | bool | 0 | 0.00 | 2 |  |  |  |  | False (28,416,515); True (777,267) | Cancelled Flight Indicator (1=Yes) |
| Diverted | bool | 0 | 0.00 | 2 |  |  |  |  | False (29,125,433); True (68,349) | Diverted Flight Indicator (1=Yes) |
| CRSDepTime | int64 | 0 | 0.00 | 1,425 | 1 |  |  | 2359 | 600 (600,679); 700 (478,036); 800 (297,609); 900 (205,667); 830 (204,868) | CRS Departure Time (local time: hhmm) |
| DepTime | double | 761,652 | 2.61 | 1,440 | 1 |  |  | 2400 | 555 (75,122); 556 (68,473); 557 (68,078); 655 (63,983); 558 (63,505) | Actual Departure Time (local time: hhmm) |
| DepDelayMinutes | double | 763,084 | 2.61 | 1,862 | 0 | 0 | 12.78 | 7223 |  | Difference in minutes between scheduled and actual departure time. Early departures set to 0. |
| DepDelay | double | 763,084 | 2.61 | 2,012 | -1280 | -3 | 9.31 | 7223 |  | Difference in minutes between scheduled and actual departure time. Early departures show negative numbers. |
| ArrTime | double | 786,177 | 2.69 | 1,440 | 1 |  |  | 2400 | 1635 (31,669); 1645 (31,625); 1629 (31,595); 1643 (31,582); 1633 (31,555) | Actual Arrival Time (local time: hhmm) |
| ArrDelayMinutes | double | 846,183 | 2.90 | 1,877 | 0 | 0 | 12.81 | 7232 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals set to 0. |
| AirTime | double | 852,561 | 2.92 | 699 | -1244 | 91 | 109.09 | 1557 |  | Flight Time, in Minutes |
| CRSElapsedTime | double | 22 | 0.00 | 733 | -292 | 121 | 138.76 | 1645 |  | CRS Elapsed Time of Flight, in Minutes |
| ActualElapsedTime | double | 845,637 | 2.90 | 733 | -1228 | 116 | 133.29 | 1604 |  | Elapsed Time of Flight, in Minutes |
| Distance | double | 0 | 0.00 | 1,741 | 16 | 626 | 779.73 | 5812 |  | Distance between airports (miles) |
| Year | int64 | 0 | 0.00 | 5 |  |  |  |  | 2019 (8,091,684); 2021 (6,311,871); 2018 (5,689,512); 2020 (5,022,397); 2022 (4,078,318) | Year |
| Quarter | int64 | 0 | 0.00 | 4 |  |  |  |  | 1 (7,838,605); 2 (7,321,764); 3 (7,132,825); 4 (6,900,588) | Quarter (1-4) |
| Month | int64 | 0 | 0.00 | 12 |  |  |  |  | 3 (2,794,295); 1 (2,700,014); 7 (2,690,257); 4 (2,536,706); 6 (2,425,282) | Month |
| DayofMonth | int64 | 0 | 0.00 | 31 |  |  |  |  | 21 (971,743); 18 (969,055); 17 (968,478); 19 (968,383); 20 (966,511) | Day of Month |
| DayOfWeek | int64 | 0 | 0.00 | 7 |  |  |  |  | 1 (4,356,643); 5 (4,353,468); 4 (4,332,718); 7 (4,253,915); 3 (4,124,239) | Day of Week |
| Marketing_Airline_Network | string | 0 | 0.00 | 11 |  |  |  |  | AA (6,996,515); DL (5,877,886); UA (5,872,502); WN (5,474,339); AS (1,618,341) | Unique Marketing Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Operated_or_Branded_Code_Share_Partners | string | 0 | 0.00 | 16 |  |  |  |  | WN (5,474,339); AA_CODESHARE (3,862,398); UA_CODESHARE (3,517,964); DL (3,294,917); AA (3,134,117) | Reporting Carrier Operated or Branded Code Share Partners |
| DOT_ID_Marketing_Airline | int64 | 0 | 0.00 | 11 |  |  |  |  | 19805 (6,996,515); 19790 (5,877,886); 19977 (5,872,502); 19393 (5,474,339); 19930 (1,618,341) | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| IATA_Code_Marketing_Airline | string | 0 | 0.00 | 11 |  |  |  |  | AA (6,996,515); DL (5,877,886); UA (5,872,502); WN (5,474,339); AS (1,618,341) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Flight_Number_Marketing_Airline | int64 | 0 | 0.00 | 7,387 |  |  |  |  | 64 (11,708); 403 (11,275); 678 (10,929); 61 (10,887); 478 (10,843) | Flight Number |
| Operating_Airline | string | 0 | 0.00 | 28 |  |  |  |  | WN (5,474,339); DL (3,294,917); OO (3,159,683); AA (3,134,117); UA (2,354,538) | Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| DOT_ID_Operating_Airline | int64 | 0 | 0.00 | 28 |  |  |  |  | 19393 (5,474,339); 19790 (3,294,917); 20304 (3,159,683); 19805 (3,134,117); 19977 (2,354,538) | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| IATA_Code_Operating_Airline | string | 0 | 0.00 | 28 |  |  |  |  | WN (5,474,339); DL (3,294,917); OO (3,159,683); AA (3,134,117); UA (2,354,538) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Tail_Number | string | 267,613 | 0.92 | 7,089 |  |  |  |  | N480HA (12,470); N491HA (12,376); N494HA (12,248); N492HA (11,985); N487HA (11,945) | Tail Number |
| Flight_Number_Operating_Airline | int64 | 0 | 0.00 | 7,411 |  |  |  |  | 64 (11,708); 403 (11,275); 678 (10,929); 61 (10,887); 478 (10,843) | Flight Number |
| OriginAirportID | int64 | 0 | 0.00 | 388 |  |  |  |  | 13930 (1,375,187); 10397 (1,371,796); 11292 (1,170,585); 11298 (1,104,266); 11057 (907,841) | Origin Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| OriginAirportSeqID | int64 | 0 | 0.00 | 429 |  |  |  |  | 1039707 (1,371,796); 1129202 (1,170,585); 1393007 (1,118,214); 1129806 (1,104,266); 1105703 (907,841) | Origin Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| OriginCityMarketID | int64 | 0 | 0.00 | 362 |  |  |  |  | 30977 (1,710,564); 31703 (1,609,257); 30194 (1,396,804); 30397 (1,371,796); 32575 (1,287,639) | Origin Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| OriginCityName | string | 0 | 0.00 | 381 |  |  |  |  | Chicago, IL (1,710,564); Atlanta, GA (1,371,796); Denver, CO (1,170,585); Dallas/Fort Worth, TX (1,104,266); New York, NY (960,095) | Origin Airport, City Name |
| OriginState | string | 0 | 0.00 | 53 |  |  |  |  | CA (3,085,148); TX (3,038,086); FL (2,350,288); IL (1,790,511); GA (1,479,353) | Origin Airport, State Code |
| OriginStateFips | int64 | 0 | 0.00 | 53 |  |  |  |  | 6 (3,085,148); 48 (3,038,086); 12 (2,350,288); 17 (1,790,511); 13 (1,479,353) | Origin Airport, State Fips |
| OriginStateName | string | 0 | 0.00 | 53 |  |  |  |  | California (3,085,148); Texas (3,038,086); Florida (2,350,288); Illinois (1,790,511); Georgia (1,479,353) | Origin Airport, State Name |
| OriginWac | int64 | 0 | 0.00 | 53 |  |  |  |  | 91 (3,085,148); 74 (3,038,086); 33 (2,350,288); 41 (1,790,511); 34 (1,479,353) | Origin Airport, World Area Code |
| DestAirportID | int64 | 0 | 0.00 | 388 |  |  |  |  | 13930 (1,375,012); 10397 (1,371,789); 11292 (1,170,597); 11298 (1,104,182); 11057 (907,769) | Destination Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| DestAirportSeqID | int64 | 0 | 0.00 | 429 |  |  |  |  | 1039707 (1,371,789); 1129202 (1,170,597); 1393007 (1,118,073); 1129806 (1,104,182); 1105703 (907,769) | Destination Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| DestCityMarketID | int64 | 0 | 0.00 | 362 |  |  |  |  | 30977 (1,710,373); 31703 (1,609,195); 30194 (1,396,754); 30397 (1,371,789); 32575 (1,287,766) | Destination Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| DestCityName | string | 0 | 0.00 | 381 |  |  |  |  | Chicago, IL (1,710,373); Atlanta, GA (1,371,789); Denver, CO (1,170,597); Dallas/Fort Worth, TX (1,104,182); New York, NY (959,987) | Destination Airport, City Name |
| DestState | string | 0 | 0.00 | 53 |  |  |  |  | CA (3,085,245); TX (3,037,975); FL (2,350,334); IL (1,790,307); GA (1,479,343) | Destination Airport, State Code |
| DestStateFips | int64 | 0 | 0.00 | 53 |  |  |  |  | 6 (3,085,245); 48 (3,037,975); 12 (2,350,334); 17 (1,790,307); 13 (1,479,343) | Destination Airport, State Fips |
| DestStateName | string | 0 | 0.00 | 53 |  |  |  |  | California (3,085,245); Texas (3,037,975); Florida (2,350,334); Illinois (1,790,307); Georgia (1,479,343) | Destination Airport, State Name |
| DestWac | int64 | 0 | 0.00 | 53 |  |  |  |  | 91 (3,085,245); 74 (3,037,975); 33 (2,350,334); 41 (1,790,307); 34 (1,479,343) | Destination Airport, World Area Code |
| DepDel15 | double | 763,084 | 2.61 | 2 |  |  |  |  | 0 (23,518,802); 1 (4,911,896) | Departure Delay Indicator, 15 Minutes or More (1=Yes) |
| DepartureDelayGroups | double | 763,084 | 2.61 | 15 |  |  |  |  | -1 (17,671,257); 0 (5,646,817); 1 (1,722,823); 2 (912,101); 3 (572,364) | Departure Delay intervals, every (15 minutes from <-15 to >180) |
| DepTimeBlk | string | 0 | 0.00 | 19 |  |  |  |  | 0600-0659 (2,023,164); 0800-0859 (1,998,478); 0700-0759 (1,988,433); 1700-1759 (1,904,863); 1100-1159 (1,870,349) | CRS Departure Time Block, Hourly Intervals |
| TaxiOut | double | 780,561 | 2.67 | 202 | 0 | 14 | 16.71 | 1394 |  | Taxi Out Time, in Minutes |
| WheelsOff | double | 780,551 | 2.67 | 1,440 | 1 |  |  | 2400 | 609 (47,227); 608 (46,934); 610 (46,869); 611 (46,118); 607 (44,496) | Wheels Off Time (local time: hhmm) |
| WheelsOn | double | 793,133 | 2.72 | 1,440 | 1 |  |  | 2400 | 1635 (32,192); 1632 (32,155); 1629 (32,114); 1627 (32,046); 1628 (31,998) | Wheels On Time (local time: hhmm) |
| TaxiIn | double | 793,143 | 2.72 | 260 | 0 | 6 | 7.53 | 316 |  | Taxi In Time, in Minutes |
| CRSArrTime | int64 | 0 | 0.00 | 1,440 | 1 |  |  | 2400 | 1900 (87,740); 2100 (77,914); 950 (77,766); 1700 (77,442); 1625 (76,986) | CRS Arrival Time (local time: hhmm) |
| ArrDelay | double | 846,183 | 2.90 | 2,052 | -1290 | -7 | 3.61 | 7232 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers. |
| ArrDel15 | double | 846,183 | 2.90 | 2 |  |  |  |  | 0 (23,340,826); 1 (5,006,773) | Arrival Delay Indicator, 15 Minutes or More (1=Yes) |
| ArrivalDelayGroups | double | 846,183 | 2.90 | 15 |  |  |  |  | -1 (11,334,525); -2 (7,195,943); 0 (4,810,358); 1 (1,829,907); 2 (931,418) | Arrival Delay intervals, every (15-minutes from <-15 to >180) |
| ArrTimeBlk | string | 0 | 0.00 | 19 |  |  |  |  | 1600-1659 (1,912,125); 1700-1759 (1,816,843); 1800-1859 (1,800,562); 1100-1159 (1,794,712); 1900-1959 (1,794,309) | CRS Arrival Time Block, Hourly Intervals |
| DistanceGroup | int64 | 0 | 0.00 | 11 |  |  |  |  | 2 (7,229,724); 3 (5,776,361); 4 (4,493,843); 1 (4,122,430); 5 (3,052,256) | Distance Intervals, every 250 Miles, for Flight Segment |
| DivAirportLandings | 2018 double; 2019 int64; 2020 double; 2021 double; 2022 int64 | 90 | 0.00 | 5 | 0 | 0 | 0.00 | 9 |  | Number of Diverted Airport Landings |
| __index_level_0__ | int64 | 0 | 0.00 | 717,684 | 0 |  |  | 717683 | 0 (55); 1 (55); 2 (55) | UNDOCUMENTED |

## Problems found

Each problem shows up to three example rows, the first found in file order. Cutoffs marked "implausible" were chosen for this audit; the data dictionary gives none.

### Summary

| Type of problem | Problem | Count |
|---|---|---|
| Duplicates | Repeated flight identifiers (rows beyond the first) | 7 |
| Duplicates | Same date, airline, flight number, origin and destination, ignoring departure time (rows beyond the first; includes the repeats above) | 11 |
| Impossible or inconsistent | `Cancelled` and `Diverted` both true | 2 |
| Impossible or inconsistent | Cancelled flight has an arrival time | 9 |
| Impossible or inconsistent | Cancelled flight has a departure time (it may have left the gate and returned) | 15,635 |
| Impossible or inconsistent | Operated flight (not cancelled, not diverted) has blank `ArrDel15` | 569 |
| Impossible or inconsistent | Operated flight has blank `ArrDel15` although `ArrTime` equals `CRSArrTime` | 548 |
| Impossible or inconsistent | Operated flight has blank `DepDelay` although `DepTime` equals `CRSDepTime` | 1,105 |
| Impossible or inconsistent | Operated flight has blank `DepTime` | 20 |
| Impossible or inconsistent | Operated flight has blank `DepDelay` | 1,105 |
| Impossible or inconsistent | Operated flight has blank `ArrTime` | 23 |
| Impossible or inconsistent | Operated flight has blank `AirTime` | 6,947 |
| Impossible or inconsistent | Not diverted and not cancelled but `DivAirportLandings` is above 0 | 3 |
| Impossible or inconsistent | `DivAirportLandings` is 9 (not explained in readme.html; BTS Technical Directive 27 says 9 signifies an air return where the flight was ultimately canceled) | 3,725 |
| Impossible or inconsistent | `ArrDelay` disagrees with `ArrTime` minus `CRSArrTime` (allowing for midnight) | 107 |
| Impossible or inconsistent | `DepDelay` disagrees with `DepTime` minus `CRSDepTime` (allowing for midnight) | 60 |
| Impossible or inconsistent | `ActualElapsedTime` is not `TaxiOut` + `AirTime` + `TaxiIn` | 18 |
| Impossible or inconsistent | `ArrDelay` minus `DepDelay` is not `ActualElapsedTime` minus `CRSElapsedTime` | 874 |
| Impossible or inconsistent | `CRSElapsedTime` is blank | 22 |
| Impossible or inconsistent | `CRSElapsedTime` is 0 or negative | 75 |
| Impossible or inconsistent | `ActualElapsedTime` is 0 or negative | 1 |
| Impossible or inconsistent | `AirTime` is 0 or negative | 1 |
| Implausible | `ArrDelay` below -120 (over 2 hours early) | 77 |
| Implausible | `DepDelay` below -120 (over 2 hours early) | 54 |
| Implausible | `ArrDelay` above 1440 (over 1 day late) | 882 |
| Implausible | `DepDelay` above 1440 (over 1 day late) | 863 |
| Implausible | `TaxiOut` or `TaxiIn` above 180 minutes | 229 |
| Implausible | Average speed below 60 or above 700 miles per hour (`Distance` / `AirTime`) | 193 |
| Implausible | `Tail_Number` is blank on an operated flight | 19 |
| Implausible | `Tail_Number` does not start with N | 468,872 |
| Spelling | Values that differ only in capitals, spaces or punctuation | 6 |
| Spelling | One `OriginAirportID` value has more than one `OriginAirportSeqID` value | 37 |
| Spelling | One `Origin` value has more than one `OriginCityName` value | 1 |
| Spelling | Carriers BTS lists as required to report that match no `Airline` name | 1 |
| Dates | Days in Kaggle's stated period with no rows | 62 |
| Dates | 2018 months holding under 75% of the flights in the same 2019 month (cutoff chosen for this audit) | 8 |
| Types | Whole numbers stored as decimals | 19 |
| Types | Clock times stored as plain numbers (hhmm) | 6 |
| Types | Identification codes stored as numbers | 14 |
| Types | Indicators stored as true/false where the dictionary says 1=Yes | 2 |
| Types | One column's type differs between years | 1 |
| Dictionary | Columns the data dictionary does not explain | 2 |
| Dictionary | Values of `__index_level_0__` used more than once | 717,456 |
| Dictionary | Columns described in the dictionary but not in the files | 59 |
| Dictionary | Columns whose definition only repeats the column name | 6 |

### Duplicates. Repeated flight identifiers (rows beyond the first)

Count: 7

14 rows are involved, in years [2018]. Rows identical in all columns except `__index_level_0__`: 0. Columns that differ within a repeated identifier (number of identifiers): `DepTime` (6), `Tail_Number` (6), `Cancelled` (4), `DepDelayMinutes` (3), `DepDelay` (3), `DepartureDelayGroups` (3), `TaxiOut` (2), `WheelsOff` (2), `ArrTime` (1), `ArrDelayMinutes` (1), `AirTime` (1), `ActualElapsedTime` (1), `WheelsOn` (1), `TaxiIn` (1), `ArrDelay` (1), `ArrDel15` (1), `ArrivalDelayGroups` (1), `Diverted` (1), `DepDel15` (1), `DivAirportLandings` (1). Both rows of three identifiers are shown.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Marketing_Airline_Network` | `Flight_Number_Marketing_Airline` | `Tail_Number` | `DepTime` | `ArrDelay` | `Cancelled` | row in file |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2018-01-05 | DL | 45 | JFK | ATL | 1540 | DL | 45 | N337NW | (blank) | (blank) | True | 290695 |
| 2018-01-05 | DL | 45 | JFK | ATL | 1540 | DL | 45 | N337NW | 1615 | 140 | False | 290696 |
| 2018-03-31 | F9 | 1772 | GRR | MCO | 1325 | F9 | 1772 | N313FR | 40 | 659 | False | 2709974 |
| 2018-03-31 | F9 | 1772 | GRR | MCO | 1325 | F9 | 1772 | N721FR | 1322 | (blank) | True | 2710074 |
| 2018-04-03 | F9 | 547 | DCA | DEN | 1800 | F9 | 547 | N201FR | 2318 | 319 | False | 3297324 |
| 2018-04-03 | F9 | 547 | DCA | DEN | 1800 | F9 | 547 | N311FR | 1753 | (blank) | True | 3297433 |

### Duplicates. Same date, airline, flight number, origin and destination, ignoring departure time (rows beyond the first; includes the repeats above)

Count: 11

By year: 2018 10, 2019 1, 2020 0, 2021 0, 2022 0. Example rows exclude the exact repeated identifiers.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` |
|---|---|---|---|---|---|
| 2018-01-07 | OO | 4656 | RDM | MFR | 1110 |
| 2018-01-07 | OO | 4656 | RDM | MFR | 1305 |
| 2018-01-10 | G7 | 6191 | MSP | STL | 1940 |
| 2018-01-10 | G7 | 6191 | MSP | STL | 2200 |
| 2018-06-10 | YX | 3405 | ATL | IAH | 1210 |
| 2018-06-10 | YX | 3405 | ATL | IAH | 1232 |

### Impossible or inconsistent. `Cancelled` and `Diverted` both true

Count: 2

By year: 2018 2, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` |
|---|---|---|---|---|---|---|---|
| 2018-03-21 | F9 | 874 | PBI | TTN | 1742 | True | True |
| 2018-05-20 | YV | 6345 | JAX | IAH | 1555 | True | True |

### Impossible or inconsistent. Cancelled flight has an arrival time

Count: 9

By year: 2018 9, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `ArrTime` |
|---|---|---|---|---|---|---|---|
| 2018-01-11 | KS | 3298 | ANC | DUT | 945 | True | 1217 |
| 2018-01-11 | QX | 9374 | SEA | PSC | 948 | True | 1128 |
| 2018-01-11 | QX | 9375 | PSC | SEA | 1133 | True | 1256 |

### Impossible or inconsistent. Cancelled flight has a departure time (it may have left the gate and returned)

Count: 15,635

By year: 2018 3,013, 2019 5,735, 2020 1,435, 2021 2,693, 2022 2,759.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `DepTime` |
|---|---|---|---|---|---|---|---|
| 2018-01-12 | 9E | 3443 | BOS | JFK | 1100 | True | 1301 |
| 2018-01-26 | B6 | 1042 | SAV | JFK | 1745 | True | 1740 |
| 2018-01-27 | B6 | 839 | JFK | BQN | 2358 | True | 2357 |

### Impossible or inconsistent. Operated flight (not cancelled, not diverted) has blank `ArrDel15`

Count: 569

By year: 2018 567, 2019 0, 2020 1, 2021 1, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` | `CRSArrTime` | `ArrTime` | `ArrDel15` |
|---|---|---|---|---|---|---|---|---|---|---|
| 2018-01-31 | 9E | 3298 | ABY | ATL | 1202 | False | False | 1304 | 1304 | (blank) |
| 2018-01-29 | 9E | 3298 | ATL | ABY | 1037 | False | False | 1137 | 1137 | (blank) |
| 2018-01-11 | 9E | 3299 | ATL | EVV | 939 | False | False | 1008 | 1008 | (blank) |

### Impossible or inconsistent. Operated flight has blank `ArrDel15` although `ArrTime` equals `CRSArrTime`

Count: 548

By year: 2018 548, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `CRSArrTime` | `ArrTime` | `ArrDelay` | `ArrDel15` |
|---|---|---|---|---|---|---|---|---|---|
| 2018-01-31 | 9E | 3298 | ABY | ATL | 1202 | 1304 | 1304 | (blank) | (blank) |
| 2018-01-29 | 9E | 3298 | ATL | ABY | 1037 | 1137 | 1137 | (blank) | (blank) |
| 2018-01-11 | 9E | 3299 | ATL | EVV | 939 | 1008 | 1008 | (blank) | (blank) |

### Impossible or inconsistent. Operated flight has blank `DepDelay` although `DepTime` equals `CRSDepTime`

Count: 1,105

By year: 2018 1,105, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `DepTime` | `DepDelay` |
|---|---|---|---|---|---|---|---|
| 2018-01-28 | 9E | 3298 | ABY | ATL | 1202 | 1202 | (blank) |
| 2018-01-02 | 9E | 3298 | ATL | MOB | 820 | 820 | (blank) |
| 2018-01-07 | 9E | 3300 | BTV | DTW | 1240 | 1240 | (blank) |

### Impossible or inconsistent. Operated flight has blank `DepTime`

Count: 20

By year: 2018 20, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` | `DepTime` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-15 | EM | 610 | HNL | MKK | 600 | False | False | (blank) |
| 2018-01-04 | EM | 619 | MKK | HNL | 1920 | False | False | (blank) |
| 2018-01-11 | EM | 628 | HNL | LNY | 1305 | False | False | (blank) |

### Impossible or inconsistent. Operated flight has blank `DepDelay`

Count: 1,105

By year: 2018 1,105, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` | `DepTime` | `DepDelay` |
|---|---|---|---|---|---|---|---|---|---|
| 2018-01-28 | 9E | 3298 | ABY | ATL | 1202 | False | False | 1202 | (blank) |
| 2018-01-02 | 9E | 3298 | ATL | MOB | 820 | False | False | 820 | (blank) |
| 2018-01-07 | 9E | 3300 | BTV | DTW | 1240 | False | False | 1240 | (blank) |

### Impossible or inconsistent. Operated flight has blank `ArrTime`

Count: 23

By year: 2018 21, 2019 0, 2020 1, 2021 1, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` | `ArrTime` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-15 | EM | 610 | HNL | MKK | 600 | False | False | (blank) |
| 2018-01-04 | EM | 619 | MKK | HNL | 1920 | False | False | (blank) |
| 2018-01-11 | EM | 628 | HNL | LNY | 1305 | False | False | (blank) |

### Impossible or inconsistent. Operated flight has blank `AirTime`

Count: 6,947

By year: 2018 6,945, 2019 0, 2020 1, 2021 1, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` | `AirTime` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-01 | EM | 610 | HNL | MKK | 600 | False | False | (blank) |
| 2018-01-02 | EM | 610 | HNL | MKK | 600 | False | False | (blank) |
| 2018-01-03 | EM | 610 | HNL | MKK | 600 | False | False | (blank) |

### Impossible or inconsistent. Not diverted and not cancelled but `DivAirportLandings` is above 0

Count: 3

By year: 2018 0, 2019 1, 2020 0, 2021 0, 2022 2.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` | `DivAirportLandings` |
|---|---|---|---|---|---|---|---|---|
| 2019-12-17 | ZW | 3844 | ORD | AZO | 1940 | False | False | 9 |
| 2022-02-02 | DL | 2728 | ATL | ICT | 915 | False | False | 9 |
| 2022-01-10 | ZW | 3750 | ORD | AVP | 1333 | False | False | 9 |

### Impossible or inconsistent. `DivAirportLandings` is 9 (not explained in readme.html; BTS Technical Directive 27 says 9 signifies an air return where the flight was ultimately canceled)

Count: 3,725

By year: 2018 695, 2019 1,208, 2020 629, 2021 665, 2022 528.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` | `DivAirportLandings` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-27 | B6 | 839 | JFK | BQN | 2358 | True | False | 9 |
| 2018-01-27 | B6 | 1091 | FLL | BQN | 2338 | True | False | 9 |
| 2018-01-28 | G4 | 349 | LAS | BOI | 1639 | True | False | 9 |

### Impossible or inconsistent. `ArrDelay` disagrees with `ArrTime` minus `CRSArrTime` (allowing for midnight)

Count: 107

By year: 2018 24, 2019 10, 2020 9, 2021 8, 2022 56.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `CRSArrTime` | `ArrTime` | `ArrDelay` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-09 | G7 | 6172 | TVC | DTW | 1746 | 1909 | 2139 | 160 |
| 2018-04-03 | OO | 7337 | DTW | CLT | 700 | 857 | 1029 | 32 |
| 2018-04-03 | OO | 7338 | CLT | DTW | 932 | 1130 | 1243 | 13 |

### Impossible or inconsistent. `DepDelay` disagrees with `DepTime` minus `CRSDepTime` (allowing for midnight)

Count: 60

By year: 2018 2, 2019 8, 2020 8, 2021 12, 2022 30.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `DepTime` | `DepDelay` |
|---|---|---|---|---|---|---|---|
| 2018-01-07 | OO | 4656 | RDM | MFR | 1110 | 1013 | 1443 |
| 2018-03-16 | QX | 2798 | SNA | ABQ | 1444 | 1446 | 89 |
| 2019-12-08 | OO | 3757 | SLC | SUN | 1110 | 1105 | 1269 |

### Impossible or inconsistent. `ActualElapsedTime` is not `TaxiOut` + `AirTime` + `TaxiIn`

Count: 18

By year: 2018 0, 2019 0, 2020 0, 2021 13, 2022 5.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `TaxiOut` | `AirTime` | `TaxiIn` | `ActualElapsedTime` |
|---|---|---|---|---|---|---|---|---|---|
| 2021-08-25 | MQ | 3516 | ROC | ORD | 1700 | 19 | 88 | 183 | 288 |
| 2021-08-01 | AA | 541 | LGA | DFW | 1815 | 15 | 195 | 201 | 392 |
| 2021-08-01 | AA | 1608 | PHL | DFW | 2050 | 21 | 175 | 187 | 381 |

### Impossible or inconsistent. `ArrDelay` minus `DepDelay` is not `ActualElapsedTime` minus `CRSElapsedTime`

Count: 874

By year: 2018 336, 2019 245, 2020 105, 2021 110, 2022 78.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `DepDelay` | `ArrDelay` | `ActualElapsedTime` | `CRSElapsedTime` |
|---|---|---|---|---|---|---|---|---|---|
| 2018-01-16 | YX | 6114 | SDF | LGA | 700 | 76 | 83 | 142 | 45 |
| 2018-01-22 | YX | 6124 | LGA | CMH | 1829 | 52 | -1 | 115 | 132 |
| 2018-01-16 | CP | 5747 | SEA | PSC | 2240 | -1280 | -1290 | -1228 | 62 |

### Impossible or inconsistent. `CRSElapsedTime` is blank

Count: 22

By year: 2018 6, 2019 10, 2020 5, 2021 1, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `CRSElapsedTime` |
|---|---|---|---|---|---|---|
| 2018-02-15 | YX | 3598 | EWR | DTW | 825 | (blank) |
| 2018-02-20 | YX | 3480 | EWR | RDU | 620 | (blank) |
| 2018-02-21 | YX | 3719 | EYW | EWR | 1635 | (blank) |

### Impossible or inconsistent. `CRSElapsedTime` is 0 or negative

Count: 75

By year: 2018 66, 2019 4, 2020 2, 2021 2, 2022 1.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `CRSElapsedTime` |
|---|---|---|---|---|---|---|
| 2018-01-10 | G7 | 6191 | MSP | STL | 2200 | -31 |
| 2018-01-31 | CP | 5681 | SJC | LAS | 1010 | -44 |
| 2018-01-31 | CP | 5682 | SEA | EUG | 1115 | -30 |

### Impossible or inconsistent. `ActualElapsedTime` is 0 or negative

Count: 1

By year: 2018 1, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `ActualElapsedTime` |
|---|---|---|---|---|---|---|
| 2018-01-16 | CP | 5747 | SEA | PSC | 2240 | -1228 |

### Impossible or inconsistent. `AirTime` is 0 or negative

Count: 1

By year: 2018 1, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `AirTime` |
|---|---|---|---|---|---|---|
| 2018-01-16 | CP | 5747 | SEA | PSC | 2240 | -1244 |

### Implausible. `ArrDelay` below -120 (over 2 hours early)

Count: 77

By year: 2018 73, 2019 0, 2020 4, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `CRSArrTime` | `ArrTime` | `ArrDelay` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-10 | G7 | 6191 | MSP | STL | 2200 | 2129 | 1334 | -475 |
| 2018-01-16 | CP | 5747 | SEA | PSC | 2240 | 2342 | 212 | -1290 |
| 2018-01-31 | CP | 5683 | SEA | SNA | 1450 | 1752 | 1410 | -222 |

### Implausible. `DepDelay` below -120 (over 2 hours early)

Count: 54

By year: 2018 51, 2019 0, 2020 3, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `DepTime` | `DepDelay` |
|---|---|---|---|---|---|---|---|
| 2018-01-10 | G7 | 6191 | MSP | STL | 2200 | 1149 | -611 |
| 2018-01-16 | CP | 5747 | SEA | PSC | 2240 | 120 | -1280 |
| 2018-01-31 | CP | 5683 | SEA | SNA | 1450 | 1134 | -196 |

### Implausible. `ArrDelay` above 1440 (over 1 day late)

Count: 882

By year: 2018 56, 2019 198, 2020 151, 2021 270, 2022 207.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `DepDelay` | `ArrDelay` |
|---|---|---|---|---|---|---|---|
| 2018-01-03 | HA | 50 | HNL | JFK | 1630 | 1682 | 1717 |
| 2018-01-06 | B6 | 838 | BQN | JFK | 604 | 1489 | 1473 |
| 2018-10-09 | EV | 4308 | CLE | LGA | 1310 | 1422 | 1443 |

### Implausible. `DepDelay` above 1440 (over 1 day late)

Count: 863

By year: 2018 56, 2019 183, 2020 150, 2021 272, 2022 202.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `DepDelay` | `ArrDelay` |
|---|---|---|---|---|---|---|---|
| 2018-01-03 | HA | 50 | HNL | JFK | 1630 | 1682 | 1717 |
| 2018-01-04 | HA | 51 | JFK | HNL | 1000 | 1700 | (blank) |
| 2018-01-06 | B6 | 838 | BQN | JFK | 604 | 1489 | 1473 |

### Implausible. `TaxiOut` or `TaxiIn` above 180 minutes

Count: 229

By year: 2018 28, 2019 67, 2020 41, 2021 60, 2022 33.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `TaxiOut` | `TaxiIn` |
|---|---|---|---|---|---|---|---|
| 2018-01-03 | CP | 5786 | LAX | PDX | 1300 | 1394 | 3 |
| 2018-01-04 | B6 | 326 | TPA | JFK | 700 | 10 | 183 |
| 2018-01-04 | B6 | 746 | PSE | JFK | 600 | 13 | 258 |

### Implausible. Average speed below 60 or above 700 miles per hour (`Distance` / `AirTime`)

Count: 193

By year: 2018 52, 2019 60, 2020 26, 2021 29, 2022 26.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Distance` | `AirTime` |
|---|---|---|---|---|---|---|---|
| 2018-01-20 | 9E | 3443 | MSP | CVG | 1955 | 596 | 48 |
| 2018-01-05 | QX | 2274 | PDX | SEA | 1619 | 129 | 9 |
| 2018-01-18 | CP | 5704 | SJC | LAX | 828 | 308 | 5 |

### Implausible. `Tail_Number` is blank on an operated flight

Count: 19

By year: 2018 19, 2019 0, 2020 0, 2021 0, 2022 0.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Tail_Number` |
|---|---|---|---|---|---|---|
| 2018-01-15 | EM | 610 | HNL | MKK | 600 | (blank) |
| 2018-01-04 | EM | 619 | MKK | HNL | 1920 | (blank) |
| 2018-01-11 | EM | 628 | HNL | LNY | 1305 | (blank) |

### Implausible. `Tail_Number` does not start with N

Count: 468,872

By year: 2018 95,753, 2019 104,914, 2020 84,325, 2021 112,766, 2022 71,114.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Tail_Number` |
|---|---|---|---|---|---|---|
| 2018-01-19 | G4 | 739 | ELM | SFB | 1025 | 429NV |
| 2018-01-19 | G4 | 2682 | SFB | GRR | 1400 | 429NV |
| 2018-01-19 | G4 | 2683 | GRR | SFB | 1731 | 429NV |

### Spelling. Values that differ only in capitals, spaces or punctuation

Count: 6

| column | spellings |
|---|---|
| Tail_Number | N714FR; n714FR |
| Tail_Number | N632QX; N632qx |
| Tail_Number | N642QX; N642qx |

### Spelling. One `OriginAirportID` value has more than one `OriginAirportSeqID` value

Count: 37

The count is the number of `OriginAirportID` values, not rows. The three with the most rows are shown.

| `OriginAirportID` | `OriginAirportSeqID` values |
|---|---|
| 13930 | 1393007 (1,118,214 rows); 1393006 (256,973 rows) |
| 11259 | 1125904 (223,412 rows); 1125903 (69,126 rows) |
| 14730 | 1473004 (60,442 rows); 1473003 (36,988 rows) |

### Spelling. One `Origin` value has more than one `OriginCityName` value

Count: 1

The count is the number of `Origin` values, not rows. The three with the most rows are shown.

| `Origin` | `OriginCityName` values |
|---|---|
| USA | Concord, NC (3,811 rows); CONCORD, NC (1,483 rows) |

### Spelling. Carriers BTS lists as required to report that match no `Airline` name

Count: 1

Not found: PSA. `Airline` was added by the uploader. Shown: the three `Airline` names with the most rows that match no carrier on those lists (9 such names; code-share partners are not on the lists). Whether these names are correct is UNVERIFIED.

| `Airline` | `Operating_Airline` | rows |
|---|---|---|
| Comair Inc. | OH | 957220 |
| Capital Cargo International | PT | 392011 |
| Air Wisconsin Airlines Corp | ZW | 380202 |

### Dates. Days in Kaggle's stated period with no rows

Count: 62

The files run 2018-01-01 to 2022-07-31. No rows exist to show, so three of the absent dates are listed.

| date | rows |
|---|---|
| 2017-12-31 | 0 |
| 2022-08-01 | 0 |
| 2022-09-30 | 0 |

### Dates. 2018 months holding under 75% of the flights in the same 2019 month (cutoff chosen for this audit)

Count: 8

All twelve months are shown.

| month | rows | rows in same 2019 month | share |
|---|---|---|---|
| 2018-01 | 457688 | 638649 | 71.7% |
| 2018-02 | 268105 | 582966 | 46.0% |
| 2018-03 | 346132 | 689221 | 50.2% |
| 2018-04 | 482983 | 668259 | 72.3% |
| 2018-05 | 350044 | 694311 | 50.4% |
| 2018-06 | 317713 | 694469 | 45.7% |
| 2018-07 | 367221 | 717684 | 51.2% |
| 2018-08 | 503612 | 717456 | 70.2% |
| 2018-09 | 637614 | 660712 | 96.5% |
| 2018-10 | 670090 | 692944 | 96.7% |
| 2018-11 | 638985 | 655072 | 97.5% |
| 2018-12 | 649325 | 679941 | 95.5% |

### Types. Whole numbers stored as decimals

Count: 19

Columns: `DepTime`, `DepDelayMinutes`, `DepDelay`, `ArrTime`, `ArrDelayMinutes`, `AirTime`, `CRSElapsedTime`, `ActualElapsedTime`, `Distance`, `DepDel15`, `DepartureDelayGroups`, `TaxiOut`, `WheelsOff`, `WheelsOn`, `TaxiIn`, `ArrDelay`, `ArrDel15`, `ArrivalDelayGroups`, `DivAirportLandings`. Count is columns. `DivAirportLandings` is a whole-number type in 2019 and 2022 only.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `DepTime` | `ArrDelay` | `ArrDel15` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-23 | 9E | 3298 | ABY | ATL | 1202 | 1157 | -8 | 0 |
| 2018-01-24 | 9E | 3298 | ABY | ATL | 1202 | 1157 | -6 | 0 |
| 2018-01-25 | 9E | 3298 | ABY | ATL | 1202 | 1153 | -2 | 0 |

### Types. Clock times stored as plain numbers (hhmm)

Count: 6

Columns: `CRSDepTime`, `DepTime`, `ArrTime`, `WheelsOff`, `WheelsOn`, `CRSArrTime`. Count is columns. Subtracting two of these does not give minutes.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `CRSArrTime` | `DepTime` | `ArrTime` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-23 | 9E | 3298 | ABY | ATL | 1202 | 1304 | 1157 | 1256 |
| 2018-01-24 | 9E | 3298 | ABY | ATL | 1202 | 1304 | 1157 | 1258 |
| 2018-01-25 | 9E | 3298 | ABY | ATL | 1202 | 1304 | 1153 | 1302 |

### Types. Identification codes stored as numbers

Count: 14

Columns: `DOT_ID_Marketing_Airline`, `Flight_Number_Marketing_Airline`, `DOT_ID_Operating_Airline`, `Flight_Number_Operating_Airline`, `OriginAirportID`, `OriginAirportSeqID`, `OriginCityMarketID`, `OriginStateFips`, `OriginWac`, `DestAirportID`, `DestAirportSeqID`, `DestCityMarketID`, `DestStateFips`, `DestWac`. Count is columns.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `OriginAirportID` | `OriginStateFips` | `OriginWac` |
|---|---|---|---|---|---|---|---|---|
| 2018-01-23 | 9E | 3298 | ABY | ATL | 1202 | 10146 | 13 | 34 |
| 2018-01-24 | 9E | 3298 | ABY | ATL | 1202 | 10146 | 13 | 34 |
| 2018-01-25 | 9E | 3298 | ABY | ATL | 1202 | 10146 | 13 | 34 |

### Types. Indicators stored as true/false where the dictionary says 1=Yes

Count: 2

Columns: `Cancelled`, `Diverted`. Count is columns.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Cancelled` | `Diverted` |
|---|---|---|---|---|---|---|---|
| 2018-01-23 | 9E | 3298 | ABY | ATL | 1202 | False | False |
| 2018-01-24 | 9E | 3298 | ABY | ATL | 1202 | False | False |
| 2018-01-25 | 9E | 3298 | ABY | ATL | 1202 | False | False |

### Types. One column's type differs between years

Count: 1

| year | type of `DivAirportLandings` |
|---|---|
| 2018 | double |
| 2019 | int64 |
| 2020 | double |
| 2021 | double |
| 2022 | int64 |

### Dictionary. Columns the data dictionary does not explain

Count: 2

UNDOCUMENTED: `Airline`, `__index_level_0__`.

| `FlightDate` | `Operating_Airline` | `Flight_Number_Operating_Airline` | `Origin` | `Dest` | `CRSDepTime` | `Airline` | `__index_level_0__` |
|---|---|---|---|---|---|---|---|
| 2018-01-23 | 9E | 3298 | ABY | ATL | 1202 | Endeavor Air Inc. | 0 |
| 2018-01-24 | 9E | 3298 | ABY | ATL | 1202 | Endeavor Air Inc. | 1 |
| 2018-01-25 | 9E | 3298 | ABY | ATL | 1202 | Endeavor Air Inc. | 2 |

### Dictionary. Values of `__index_level_0__` used more than once

Count: 717,456

It restarts within the files, so it cannot identify a row.

| value | rows with it |
|---|---|
| 0 | 55 |
| 1 | 55 |
| 2 | 55 |

### Dictionary. Columns described in the dictionary but not in the files

Count: 59

All: `Originally_Scheduled_Code_Share_Airline`, `DOT_ID_Originally_Scheduled_Code_Share_Airline`, `IATA_Code_Originally_Scheduled_Code_Share_Airline`, `Flight_Num_Originally_Scheduled_Code_Share_Airline`, `CancellationCode`, `Flights`, `CarrierDelay`, `WeatherDelay`, `NASDelay`, `SecurityDelay`, `LateAircraftDelay`, `FirstDepTime`, `TotalAddGTime`, `LongestAddGTime`, `DivReachedDest`, `DivActualElapsedTime`, `DivArrDelay`, `DivDistance`, `Div1Airport`, `Div1AirportID`, `Div1AirportSeqID`, `Div1WheelsOn`, `Div1TotalGTime`, `Div1LongestGTime`, `Div1WheelsOff`, `Div1TailNum`, `Div2Airport`, `Div2AirportID`, `Div2AirportSeqID`, `Div2WheelsOn`, `Div2TotalGTime`, `Div2LongestGTime`, `Div2WheelsOff`, `Div2TailNum`, `Div3Airport`, `Div3AirportID`, `Div3AirportSeqID`, `Div3WheelsOn`, `Div3TotalGTime`, `Div3LongestGTime`, `Div3WheelsOff`, `Div3TailNum`, `Div4Airport`, `Div4AirportID`, `Div4AirportSeqID`, `Div4WheelsOn`, `Div4TotalGTime`, `Div4LongestGTime`, `Div4WheelsOff`, `Div4TailNum`, `Div5Airport`, `Div5AirportID`, `Div5AirportSeqID`, `Div5WheelsOn`, `Div5TotalGTime`, `Div5LongestGTime`, `Div5WheelsOff`, `Div5TailNum`, `Duplicate`.

| column | definition |
|---|---|
| Originally_Scheduled_Code_Share_Airline | Unique Scheduled Operating Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users,for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| DOT_ID_Originally_Scheduled_Code_Share_Airline | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| IATA_Code_Originally_Scheduled_Code_Share_Airline | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |

### Dictionary. Columns whose definition only repeats the column name

Count: 6

All: `Year`, `Quarter`, `Month`, `DayofMonth`, `DayOfWeek`, `Tail_Number`.

| column | definition |
|---|---|
| Year | Year |
| Quarter | Quarter (1-4) |
| Month | Month |

## Checks that found nothing

- Values with leading, trailing or double spaces
- Placeholder text such as NA, unknown or an empty string (checked against a short list)
- One `Origin` value with more than one `OriginAirportID` value
- One `OriginAirportID` value with more than one `Origin` value
- One `OriginCityName` value with more than one `OriginState` value
- One `OriginState` value with more than one `OriginStateName` value
- One `OriginState` value with more than one `OriginStateFips` value
- One `OriginCityName` value with more than one `OriginCityMarketID` value
- One `Operating_Airline` value with more than one `Airline` value
- One `Airline` value with more than one `Operating_Airline` value
- One `Operating_Airline` value with more than one `IATA_Code_Operating_Airline` value
- One `Operating_Airline` value with more than one `DOT_ID_Operating_Airline` value
- One `Marketing_Airline_Network` value with more than one `IATA_Code_Marketing_Airline` value
- One `Marketing_Airline_Network` value with more than one `DOT_ID_Marketing_Airline` value
- Dates outside Kaggle's stated period (2017-12-31 to 2022-09-30)
- Calendar days with no flights between 2018-01-01 and 2022-07-31
- `CRSDepTime` is not a valid hhmm clock time
- `DepTime` is not a valid hhmm clock time
- `ArrTime` is not a valid hhmm clock time
- `WheelsOff` is not a valid hhmm clock time
- `WheelsOn` is not a valid hhmm clock time
- `CRSArrTime` is not a valid hhmm clock time
- `Origin` equals `Dest`
- Cancelled or diverted flight has `ArrDelay`
- `Diverted` true but `DivAirportLandings` is 0
- `Year`, `Quarter`, `Month`, `DayofMonth` or `DayOfWeek` (Monday = 1) disagrees with `FlightDate`
- `FlightDate` has a time of day other than midnight
- `ArrDel15` disagrees with `ArrDelay` >= 15
- `DepDel15` disagrees with `DepDelay` >= 15
- `ArrDelayMinutes` disagrees with `ArrDelay` (early set to 0)
- `DepDelayMinutes` disagrees with `DepDelay` (early set to 0)
- `ArrivalDelayGroups` disagrees with `ArrDelay`
- `DepartureDelayGroups` disagrees with `DepDelay`
- `DepTimeBlk` disagrees with `CRSDepTime`
- `ArrTimeBlk` disagrees with `CRSArrTime`
- `DistanceGroup` disagrees with `Distance` (250-mile steps, top group 11)
- `TaxiOut` or `TaxiIn` is negative
- `Distance` is 0 or negative
