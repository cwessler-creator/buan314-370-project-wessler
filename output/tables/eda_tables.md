# Exploration tables

Written by scripts/12_eda_tables.py from data/processed/airport_days.parquet. Numbers only. Averages are over airport-days.

## 1. Share of operated departures arriving 15+ minutes late (%)

File: eda_01_share_late_distribution.csv

| Statistic | Value | Count behind it |
|---|---|---|
| Rows in the table | 58,534.00 | 58534 |
| Missing | 13.00 | 58534 |
| Mean | 19.56 | 58521 |
| Median | 16.96 | 58521 |
| Standard deviation | 11.72 | 58521 |
| First quartile | 11.43 | 58521 |
| Third quartile | 24.78 | 58521 |
| Minimum | 0.00 | 58521 |
| Maximum | 100.00 | 58521 |
| Percent of airport-days at 0% | 0.13 | 75 of 58521 |
| Percent of airport-days at 100% | 0.01 | 5 of 58521 |

## 2. Average arrival delay (minutes, early arrivals negative)

File: eda_02_mean_delay_distribution.csv

| Statistic | Value | Count behind it |
|---|---|---|
| Rows in the table | 58,534.00 | 58534 |
| Missing | 13.00 | 58534 |
| Mean | 5.91 | 58521 |
| Median | 2.94 | 58521 |
| Standard deviation | 13.97 | 58521 |
| First quartile | -2.59 | 58521 |
| Third quartile | 10.67 | 58521 |
| Minimum | -25.75 | 58521 |
| Maximum | 290.91 | 58521 |
| Percent of airport-days with an average below 0 | 36.76 | 21512 of 58521 |

## 3a. Airport-days and scheduled departures by airport (most scheduled first)

File: eda_03a_by_airport.csv

| Origin Airport | Airport-days (rows) | Scheduled departures: count | Scheduled departures: mean | Scheduled departures: median | Fewer than 30 rows |
|---|---|---|---|---|---|
| ORD | 791 | 791 | 976.70 | 982.00 | no |
| ATL | 791 | 791 | 974.95 | 944.00 | no |
| DFW | 791 | 791 | 809.41 | 815.00 | no |
| DEN | 791 | 791 | 780.53 | 785.00 | no |
| CLT | 791 | 791 | 658.56 | 675.00 | no |
| LAX | 791 | 791 | 605.03 | 579.00 | no |
| SEA | 791 | 791 | 503.44 | 510.00 | no |
| PHX | 791 | 791 | 474.10 | 478.00 | no |
| IAH | 791 | 791 | 463.99 | 471.00 | no |
| LAS | 791 | 791 | 454.80 | 461.00 | no |
| LGA | 791 | 791 | 427.57 | 498.00 | no |
| DTW | 791 | 791 | 422.46 | 398.00 | no |
| SFO | 791 | 791 | 402.80 | 382.00 | no |
| EWR | 791 | 791 | 402.53 | 429.00 | no |
| MCO | 791 | 791 | 393.52 | 393.00 | no |
| MSP | 791 | 791 | 391.73 | 375.00 | no |
| BOS | 791 | 791 | 374.84 | 387.00 | no |
| DCA | 791 | 791 | 369.12 | 416.00 | no |
| PHL | 791 | 791 | 364.59 | 353.00 | no |
| JFK | 791 | 791 | 336.17 | 357.00 | no |
| SLC | 791 | 791 | 327.32 | 332.00 | no |
| MIA | 791 | 791 | 271.24 | 264.00 | no |
| BWI | 791 | 791 | 256.00 | 242.00 | no |
| FLL | 791 | 791 | 255.29 | 254.00 | no |
| SAN | 791 | 791 | 239.98 | 235.00 | no |
| IAD | 791 | 791 | 237.14 | 242.00 | no |
| BNA | 791 | 791 | 231.17 | 236.00 | no |
| MDW | 791 | 791 | 211.85 | 214.00 | no |
| AUS | 791 | 791 | 206.34 | 200.00 | no |
| TPA | 791 | 791 | 205.88 | 205.00 | no |
| PDX | 791 | 791 | 197.89 | 184.00 | no |
| DAL | 791 | 791 | 190.47 | 188.00 | no |
| STL | 791 | 791 | 184.47 | 181.00 | no |
| RDU | 791 | 791 | 166.33 | 157.00 | no |
| SJC | 791 | 791 | 159.27 | 152.00 | no |
| HNL | 791 | 791 | 152.21 | 153.00 | no |
| HOU | 791 | 791 | 150.76 | 151.00 | no |
| SMF | 791 | 791 | 147.03 | 150.00 | no |
| MSY | 791 | 791 | 139.59 | 138.00 | no |
| MCI | 791 | 791 | 135.30 | 128.00 | no |
| OAK | 791 | 791 | 130.83 | 130.00 | no |
| IND | 791 | 791 | 128.97 | 126.00 | no |
| CLE | 791 | 791 | 126.03 | 119.00 | no |
| PIT | 791 | 791 | 124.61 | 121.00 | no |
| CVG | 791 | 791 | 123.15 | 117.00 | no |
| SNA | 791 | 791 | 121.50 | 125.00 | no |
| CMH | 791 | 791 | 120.48 | 115.00 | no |
| RSW | 791 | 791 | 102.14 | 98.00 | no |
| SAT | 791 | 791 | 101.95 | 99.00 | no |
| JAX | 791 | 791 | 87.31 | 87.00 | no |
| MKE | 791 | 791 | 85.66 | 82.00 | no |
| BUR | 791 | 791 | 82.62 | 86.00 | no |
| OGG | 791 | 791 | 79.70 | 80.00 | no |
| SJU | 791 | 791 | 79.55 | 80.00 | no |
| CHS | 791 | 791 | 74.37 | 75.00 | no |
| BDL | 791 | 791 | 72.14 | 70.00 | no |
| RIC | 791 | 791 | 71.53 | 70.00 | no |
| BOI | 791 | 791 | 71.12 | 71.00 | no |
| SDF | 791 | 791 | 70.88 | 71.00 | no |
| PBI | 791 | 791 | 68.19 | 66.00 | no |
| OMA | 791 | 791 | 68.04 | 66.00 | no |
| MEM | 791 | 791 | 67.23 | 65.00 | no |
| ORF | 791 | 791 | 67.15 | 67.00 | no |
| BUF | 791 | 791 | 66.90 | 62.00 | no |
| OKC | 791 | 791 | 64.17 | 63.00 | no |
| ABQ | 791 | 791 | 63.66 | 60.00 | no |
| ONT | 791 | 791 | 62.94 | 63.00 | no |
| RNO | 791 | 791 | 60.95 | 62.00 | no |
| GEG | 791 | 791 | 57.99 | 59.00 | no |
| ANC | 791 | 791 | 56.48 | 51.00 | no |
| GRR | 791 | 791 | 54.37 | 54.00 | no |
| SAV | 791 | 791 | 53.29 | 53.00 | no |
| TYS | 791 | 791 | 51.60 | 51.00 | no |
| ELP | 791 | 791 | 50.14 | 51.00 | no |

## 3b. Airport-days by day of week

File: eda_03b_by_day_of_week.csv

| Day of Week | Airport-days (rows) | With an outcome | Percent of all 58534 rows | Fewer than 30 rows |
|---|---|---|---|---|
| 1 Monday | 8288 | 8286 | 14.16 | no |
| 2 Tuesday | 8436 | 8433 | 14.41 | no |
| 3 Wednesday | 8362 | 8361 | 14.29 | no |
| 4 Thursday | 8362 | 8360 | 14.29 | no |
| 5 Friday | 8362 | 8362 | 14.29 | no |
| 6 Saturday | 8362 | 8358 | 14.29 | no |
| 7 Sunday | 8362 | 8361 | 14.29 | no |

## 3c. Airport-days by month

File: eda_03c_by_month.csv

| Month | Airport-days (rows) | With an outcome | Percent of all 58534 rows | Fewer than 30 rows |
|---|---|---|---|---|
| 1 | 4588 | 4585 | 7.84 | no |
| 2 | 4144 | 4143 | 7.08 | no |
| 3 | 4588 | 4588 | 7.84 | no |
| 4 | 4440 | 4440 | 7.59 | no |
| 5 | 4588 | 4588 | 7.84 | no |
| 6 | 6660 | 6660 | 11.38 | no |
| 7 | 6882 | 6881 | 11.76 | no |
| 8 | 4588 | 4585 | 7.84 | no |
| 9 | 4440 | 4435 | 7.59 | no |
| 10 | 4588 | 4588 | 7.84 | no |
| 11 | 4440 | 4440 | 7.59 | no |
| 12 | 4588 | 4588 | 7.84 | no |

## 3d. Airport-days by year

File: eda_03d_by_year.csv

| Year | Airport-days (rows) | With an outcome | Percent of all 58534 rows | Fewer than 30 rows |
|---|---|---|---|---|
| 2019 | 27010 | 27005 | 46.14 | no |
| 2021 | 15836 | 15832 | 27.05 | no |
| 2022 | 15688 | 15684 | 26.80 | no |

## 3e. Scheduled departures per airport-day

File: eda_03e_scheduled_departures.csv

| Statistic | Value | Count behind it |
|---|---|---|
| Rows in the table | 58,534.00 | 58534 |
| Missing | 0.00 | 58534 |
| Mean | 235.41 | 58534 |
| Median | 151.00 | 58534 |
| Standard deviation | 219.30 | 58534 |
| First quartile | 77.00 | 58534 |
| Third quartile | 325.00 | 58534 |
| Minimum | 23.00 | 58534 |
| Maximum | 1,268.00 | 58534 |

## 4a. Correlation of the two outcomes

File: eda_04a_correlation.csv

| Variable | With | Correlation | Airport-days counted |
|---|---|---|---|
| Share of operated departures arriving 15+ minutes late (%) | Average arrival delay (minutes, early arrivals negative) | 0.89 | 58521 |

## 4b. Average arrival delay (minutes, early arrivals negative) within bands of 10 percentage points

File: eda_04b_delay_by_tenth.csv

| Share of operated departures arriving 15+ minutes late (%) band | Airport-days counted | Average arrival delay (minutes, early arrivals negative): mean | Average arrival delay (minutes, early arrivals negative): median | Fewer than 30 rows |
|---|---|---|---|---|
| 0 to under 10 | 10804 | -6.55 | -6.48 | no |
| 10 to under 20 | 24960 | 1.04 | 0.58 | no |
| 20 to under 30 | 13826 | 10.17 | 9.03 | no |
| 30 to under 40 | 5352 | 19.73 | 17.99 | no |
| 40 to under 50 | 2098 | 31.22 | 29.07 | no |
| 50 to under 60 | 871 | 42.44 | 39.47 | no |
| 60 to under 70 | 375 | 56.24 | 52.69 | no |
| 70 to under 80 | 133 | 74.95 | 69.25 | no |
| 80 to under 90 | 74 | 99.04 | 89.90 | no |
| 90 to 100 | 28 | 125.24 | 125.80 | YES |

## 5a. Outcomes by airport (highest mean share late first)

File: eda_05a_airports.csv

| Origin Airport | Rows in the table | Share of operated departures arriving 15+ minutes late (%): airport-days counted | Share of operated departures arriving 15+ minutes late (%): mean | Share of operated departures arriving 15+ minutes late (%): median | Share of operated departures arriving 15+ minutes late (%): first quartile | Share of operated departures arriving 15+ minutes late (%): third quartile | Average arrival delay (minutes, early arrivals negative): airport-days counted | Average arrival delay (minutes, early arrivals negative): mean | Average arrival delay (minutes, early arrivals negative): median | Average arrival delay (minutes, early arrivals negative): first quartile | Average arrival delay (minutes, early arrivals negative): third quartile | Rank by mean share late | Rank by mean delay | Fewer than 30 rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EWR | 791 | 791 | 28.51 | 25.93 | 16.13 | 37.84 | 791 | 14.42 | 8.72 | -0.73 | 22.82 | 1 | 1 | no |
| MDW | 791 | 791 | 26.29 | 23.65 | 14.37 | 35.01 | 791 | 8.25 | 5.67 | -1.97 | 14.53 | 2 | 15 | no |
| DAL | 791 | 790 | 26.12 | 22.13 | 13.29 | 36.13 | 790 | 8.52 | 4.82 | -1.50 | 13.98 | 3 | 12 | no |
| DEN | 791 | 791 | 25.76 | 22.12 | 15.52 | 32.56 | 791 | 11.02 | 6.99 | 1.05 | 15.72 | 4 | 4 | no |
| MCO | 791 | 790 | 24.86 | 21.98 | 14.94 | 32.00 | 790 | 11.55 | 7.07 | 1.19 | 17.68 | 5 | 3 | no |
| FLL | 791 | 791 | 24.53 | 21.35 | 15.44 | 30.98 | 791 | 10.19 | 6.21 | -0.20 | 15.82 | 6 | 8 | no |
| MIA | 791 | 791 | 24.46 | 21.60 | 15.65 | 30.06 | 791 | 10.32 | 6.73 | 1.22 | 14.34 | 7 | 7 | no |
| BWI | 791 | 791 | 24.11 | 21.72 | 13.19 | 32.43 | 791 | 7.33 | 4.34 | -2.67 | 12.63 | 8 | 19 | no |
| ORD | 791 | 791 | 24.07 | 19.19 | 13.51 | 29.04 | 791 | 10.16 | 4.17 | -1.38 | 13.74 | 9 | 9 | no |
| HOU | 791 | 791 | 23.97 | 20.44 | 12.70 | 31.50 | 791 | 7.69 | 4.59 | -1.21 | 12.48 | 10 | 18 | no |
| PBI | 791 | 789 | 23.55 | 20.90 | 13.70 | 31.37 | 789 | 11.57 | 7.08 | -0.44 | 19.18 | 11 | 2 | no |
| DFW | 791 | 791 | 23.48 | 20.36 | 14.88 | 27.10 | 791 | 10.39 | 6.57 | 1.25 | 13.14 | 12 | 6 | no |
| SJU | 791 | 791 | 23.21 | 22.09 | 15.67 | 30.05 | 791 | 10.68 | 8.07 | 0.82 | 17.57 | 13 | 5 | no |
| LAS | 791 | 791 | 22.79 | 20.67 | 14.75 | 28.55 | 791 | 7.70 | 6.17 | 0.69 | 11.86 | 14 | 17 | no |
| JFK | 791 | 791 | 22.31 | 18.08 | 11.13 | 29.80 | 791 | 5.82 | -0.14 | -8.96 | 13.33 | 15 | 39 | no |
| LGA | 791 | 790 | 22.07 | 16.21 | 9.77 | 29.58 | 790 | 5.95 | -0.95 | -8.80 | 12.94 | 16 | 36 | no |
| IAH | 791 | 791 | 21.32 | 17.58 | 12.49 | 25.47 | 791 | 8.75 | 4.39 | -0.81 | 12.37 | 17 | 11 | no |
| DCA | 791 | 791 | 21.12 | 18.14 | 12.51 | 26.71 | 791 | 7.15 | 2.85 | -2.70 | 12.28 | 18 | 20 | no |
| IAD | 791 | 791 | 20.90 | 17.02 | 12.31 | 26.45 | 791 | 8.90 | 4.43 | -1.23 | 14.63 | 19 | 10 | no |
| BOS | 791 | 790 | 20.85 | 16.64 | 11.17 | 27.29 | 790 | 5.73 | 0.24 | -6.10 | 11.60 | 20 | 41 | no |
| RSW | 791 | 791 | 20.80 | 18.18 | 12.19 | 27.53 | 791 | 8.44 | 5.00 | -1.80 | 15.05 | 21 | 13 | no |
| STL | 791 | 791 | 20.70 | 18.75 | 12.64 | 26.41 | 791 | 6.50 | 4.97 | -1.38 | 12.30 | 22 | 27 | no |
| MSY | 791 | 786 | 20.34 | 18.68 | 12.86 | 26.23 | 786 | 6.75 | 4.49 | -0.74 | 11.64 | 23 | 24 | no |
| PHX | 791 | 791 | 20.23 | 19.19 | 14.21 | 24.86 | 791 | 6.13 | 5.18 | 0.95 | 9.97 | 24 | 32 | no |
| CLT | 791 | 791 | 20.22 | 17.19 | 12.56 | 24.53 | 791 | 6.02 | 2.68 | -1.39 | 9.40 | 25 | 33 | no |
| BNA | 791 | 791 | 20.12 | 18.25 | 12.64 | 26.32 | 791 | 5.85 | 4.07 | -1.60 | 11.58 | 26 | 38 | no |
| GRR | 791 | 791 | 20.09 | 16.98 | 10.91 | 25.81 | 791 | 7.84 | 3.46 | -3.50 | 15.02 | 27 | 16 | no |
| PHL | 791 | 791 | 19.99 | 16.46 | 10.99 | 25.29 | 791 | 4.97 | 1.45 | -4.37 | 10.29 | 28 | 45 | no |
| MEM | 791 | 791 | 19.93 | 18.75 | 12.29 | 25.76 | 791 | 8.28 | 5.73 | -1.16 | 14.33 | 29 | 14 | no |
| TPA | 791 | 791 | 19.65 | 16.97 | 11.79 | 25.00 | 791 | 6.93 | 3.77 | -1.39 | 11.10 | 30 | 23 | no |
| AUS | 791 | 791 | 19.53 | 17.88 | 12.57 | 24.54 | 791 | 6.69 | 4.56 | -0.65 | 11.36 | 31 | 25 | no |
| CVG | 791 | 791 | 19.50 | 17.65 | 12.00 | 25.23 | 791 | 6.24 | 3.69 | -2.22 | 11.97 | 32 | 30 | no |
| SDF | 791 | 791 | 19.43 | 18.18 | 12.68 | 24.62 | 791 | 6.98 | 4.35 | -1.78 | 13.72 | 33 | 22 | no |
| BUF | 791 | 791 | 19.33 | 16.67 | 10.56 | 25.00 | 791 | 6.67 | 2.77 | -4.55 | 13.21 | 34 | 26 | no |
| SAV | 791 | 791 | 19.21 | 17.86 | 11.54 | 25.60 | 791 | 7.15 | 4.16 | -1.89 | 14.64 | 35 | 21 | no |
| RIC | 791 | 791 | 18.99 | 17.54 | 12.50 | 24.26 | 791 | 5.86 | 3.51 | -2.98 | 11.51 | 36 | 37 | no |
| RDU | 791 | 791 | 18.90 | 17.26 | 12.16 | 24.17 | 791 | 6.01 | 3.48 | -2.55 | 11.79 | 37 | 34 | no |
| OAK | 791 | 791 | 18.82 | 16.82 | 11.70 | 24.41 | 791 | 3.43 | 2.05 | -1.94 | 7.43 | 38 | 59 | no |
| BDL | 791 | 790 | 18.80 | 16.18 | 9.92 | 25.32 | 790 | 4.83 | 1.94 | -5.79 | 11.77 | 39 | 46 | no |
| CHS | 791 | 790 | 18.79 | 17.50 | 11.40 | 24.44 | 790 | 5.98 | 3.45 | -3.03 | 12.40 | 40 | 35 | no |
| ORF | 791 | 791 | 18.73 | 17.31 | 11.54 | 24.42 | 791 | 6.34 | 3.31 | -3.34 | 12.27 | 41 | 28 | no |
| CLE | 791 | 791 | 18.65 | 16.79 | 11.11 | 23.67 | 791 | 5.17 | 2.61 | -4.20 | 11.40 | 42 | 44 | no |
| SFO | 791 | 791 | 18.58 | 15.86 | 11.51 | 22.08 | 791 | 3.92 | 1.42 | -3.22 | 6.58 | 43 | 54 | no |
| JAX | 791 | 791 | 18.38 | 17.11 | 11.63 | 23.42 | 791 | 6.14 | 3.49 | -1.92 | 10.88 | 44 | 31 | no |
| LAX | 791 | 791 | 18.36 | 17.71 | 13.04 | 22.15 | 791 | 3.80 | 2.96 | -0.97 | 7.74 | 45 | 56 | no |
| BUR | 791 | 791 | 18.27 | 15.69 | 9.78 | 24.03 | 791 | 4.21 | 2.66 | -2.98 | 8.43 | 46 | 51 | no |
| CMH | 791 | 791 | 18.17 | 16.38 | 11.01 | 23.22 | 791 | 4.35 | 1.82 | -3.63 | 9.58 | 47 | 49 | no |
| SEA | 791 | 791 | 18.13 | 15.75 | 12.10 | 20.63 | 791 | 3.04 | 1.07 | -2.35 | 5.19 | 48 | 64 | no |
| ELP | 791 | 791 | 18.11 | 16.67 | 11.58 | 22.93 | 791 | 6.31 | 3.48 | -1.93 | 11.25 | 49 | 29 | no |
| IND | 791 | 791 | 18.10 | 16.52 | 11.08 | 22.99 | 791 | 4.66 | 2.82 | -3.04 | 10.10 | 50 | 48 | no |
| ABQ | 791 | 791 | 18.01 | 16.67 | 11.11 | 23.64 | 791 | 5.81 | 3.58 | -2.05 | 11.25 | 51 | 40 | no |
| MKE | 791 | 791 | 17.99 | 15.38 | 11.11 | 21.96 | 791 | 4.24 | 1.57 | -3.70 | 8.75 | 52 | 50 | no |
| SNA | 791 | 791 | 17.63 | 15.87 | 10.67 | 23.11 | 791 | 3.31 | 2.00 | -2.91 | 8.33 | 53 | 61 | no |
| RNO | 791 | 791 | 17.61 | 15.38 | 9.86 | 22.47 | 791 | 4.82 | 2.07 | -3.55 | 9.53 | 54 | 47 | no |
| TYS | 791 | 791 | 17.54 | 16.36 | 10.64 | 22.61 | 791 | 5.61 | 3.35 | -2.63 | 10.80 | 55 | 42 | no |
| OMA | 791 | 791 | 17.48 | 15.85 | 10.53 | 22.43 | 791 | 3.89 | 1.68 | -3.56 | 9.19 | 56 | 55 | no |
| OKC | 791 | 791 | 17.40 | 15.52 | 10.53 | 21.82 | 791 | 5.31 | 2.24 | -3.55 | 10.22 | 57 | 43 | no |
| DTW | 791 | 791 | 17.23 | 14.34 | 9.82 | 21.80 | 791 | 4.04 | 0.96 | -4.00 | 8.58 | 58 | 52 | no |
| MCI | 791 | 791 | 17.13 | 15.38 | 10.17 | 21.68 | 791 | 3.40 | 1.08 | -3.87 | 8.31 | 59 | 60 | no |
| PIT | 791 | 791 | 17.11 | 14.81 | 10.10 | 21.95 | 791 | 3.19 | 0.53 | -5.29 | 9.24 | 60 | 62 | no |
| SAN | 791 | 791 | 17.08 | 15.91 | 11.26 | 21.18 | 791 | 2.60 | 1.96 | -2.67 | 6.61 | 61 | 68 | no |
| ONT | 791 | 791 | 16.83 | 15.87 | 10.43 | 21.90 | 791 | 3.93 | 2.54 | -2.25 | 8.50 | 62 | 53 | no |
| MSP | 791 | 791 | 16.74 | 12.86 | 8.37 | 19.42 | 791 | 2.22 | -1.59 | -6.78 | 6.27 | 63 | 71 | no |
| SMF | 791 | 791 | 16.67 | 15.03 | 10.51 | 20.79 | 791 | 3.50 | 2.36 | -1.99 | 7.31 | 64 | 57 | no |
| ATL | 791 | 791 | 16.56 | 13.77 | 9.16 | 20.58 | 791 | 3.15 | 0.42 | -3.64 | 6.52 | 65 | 63 | no |
| SAT | 791 | 791 | 15.95 | 14.46 | 10.17 | 20.21 | 791 | 3.48 | 1.34 | -3.37 | 7.74 | 66 | 58 | no |
| SJC | 791 | 791 | 15.87 | 14.91 | 9.50 | 20.25 | 791 | 1.76 | 0.58 | -3.57 | 5.51 | 67 | 72 | no |
| OGG | 791 | 791 | 15.78 | 13.70 | 8.64 | 20.53 | 791 | 2.75 | 0.78 | -3.42 | 6.97 | 68 | 66 | no |
| ANC | 791 | 791 | 15.53 | 13.16 | 8.99 | 18.92 | 791 | 0.82 | -1.03 | -5.27 | 4.20 | 69 | 74 | no |
| GEG | 791 | 791 | 15.40 | 12.90 | 8.33 | 18.85 | 791 | 2.84 | 0.12 | -4.28 | 6.73 | 70 | 65 | no |
| SLC | 791 | 791 | 15.31 | 13.64 | 9.64 | 18.32 | 791 | 2.67 | 1.15 | -3.18 | 6.29 | 71 | 67 | no |
| PDX | 791 | 791 | 15.27 | 13.62 | 10.34 | 18.08 | 791 | 2.28 | 1.07 | -2.55 | 5.36 | 72 | 70 | no |
| BOI | 791 | 791 | 14.78 | 13.51 | 9.46 | 18.06 | 791 | 2.30 | 0.70 | -3.23 | 5.79 | 73 | 69 | no |
| HNL | 791 | 791 | 13.39 | 11.98 | 7.91 | 16.77 | 791 | 1.72 | 0.83 | -2.45 | 4.79 | 74 | 73 | no |

## 5b. Highest and lowest airports

File: eda_05b_airport_gap.csv

| Average | Highest airport | Highest average | Count behind highest | Lowest airport | Lowest average | Count behind lowest | Gap | Gap in |
|---|---|---|---|---|---|---|---|---|
| Share of operated departures arriving 15+ minutes late (%): mean | EWR | 28.51 | 791 | HNL | 13.39 | 791 | 15.12 | percentage points |
| Average arrival delay (minutes, early arrivals negative): mean | EWR | 14.42 | 791 | ANC | 0.82 | 791 | 13.59 | minutes |

## 6a. Outcomes by day of week

File: eda_06a_day_of_week.csv

| Day of Week | Rows in the table | Share of operated departures arriving 15+ minutes late (%): airport-days counted | Share of operated departures arriving 15+ minutes late (%): mean | Share of operated departures arriving 15+ minutes late (%): median | Share of operated departures arriving 15+ minutes late (%): first quartile | Share of operated departures arriving 15+ minutes late (%): third quartile | Average arrival delay (minutes, early arrivals negative): airport-days counted | Average arrival delay (minutes, early arrivals negative): mean | Average arrival delay (minutes, early arrivals negative): median | Average arrival delay (minutes, early arrivals negative): first quartile | Average arrival delay (minutes, early arrivals negative): third quartile | Fewer than 30 rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 Monday | 8288 | 8286 | 20.18 | 17.46 | 12.15 | 25.48 | 8286 | 6.90 | 3.71 | -1.90 | 11.92 | no |
| 2 Tuesday | 8436 | 8433 | 17.37 | 14.58 | 9.84 | 22.07 | 8433 | 3.37 | 0.71 | -4.28 | 7.96 | no |
| 3 Wednesday | 8362 | 8361 | 17.83 | 15.31 | 10.05 | 22.50 | 8361 | 3.92 | 1.26 | -3.84 | 8.27 | no |
| 4 Thursday | 8362 | 8360 | 21.10 | 18.40 | 12.75 | 26.28 | 8360 | 7.78 | 4.32 | -1.18 | 12.39 | no |
| 5 Friday | 8362 | 8362 | 21.47 | 19.01 | 13.69 | 26.56 | 8362 | 7.67 | 4.94 | -0.36 | 12.09 | no |
| 6 Saturday | 8362 | 8358 | 18.36 | 15.62 | 10.00 | 23.61 | 8358 | 4.84 | 1.64 | -4.23 | 9.91 | no |
| 7 Sunday | 8362 | 8361 | 20.64 | 18.18 | 12.34 | 25.96 | 8361 | 6.90 | 4.12 | -1.66 | 11.89 | no |

## 6b. Highest and lowest days

File: eda_06b_day_gap.csv

| Average | Highest day | Highest average | Count behind highest | Lowest day | Lowest average | Count behind lowest | Gap | Gap in |
|---|---|---|---|---|---|---|---|---|
| Share of operated departures arriving 15+ minutes late (%): mean | 5 Friday | 21.47 | 8362 | 2 Tuesday | 17.37 | 8433 | 4.10 | percentage points |
| Average arrival delay (minutes, early arrivals negative): mean | 4 Thursday | 7.78 | 8360 | 2 Tuesday | 3.37 | 8433 | 4.42 | minutes |

## 7a. Outcomes by month (all years together)

File: eda_07a_month.csv

| Month | Rows in the table | Share of operated departures arriving 15+ minutes late (%): airport-days counted | Share of operated departures arriving 15+ minutes late (%): mean | Share of operated departures arriving 15+ minutes late (%): median | Share of operated departures arriving 15+ minutes late (%): first quartile | Share of operated departures arriving 15+ minutes late (%): third quartile | Average arrival delay (minutes, early arrivals negative): airport-days counted | Average arrival delay (minutes, early arrivals negative): mean | Average arrival delay (minutes, early arrivals negative): median | Average arrival delay (minutes, early arrivals negative): first quartile | Average arrival delay (minutes, early arrivals negative): third quartile | Fewer than 30 rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4588 | 4585 | 19.09 | 14.89 | 9.50 | 24.14 | 4585 | 4.60 | 0.38 | -5.44 | 9.38 | no |
| 2 | 4144 | 4143 | 20.95 | 17.65 | 11.21 | 26.42 | 4143 | 6.67 | 3.37 | -3.42 | 11.60 | no |
| 3 | 4588 | 4588 | 18.88 | 15.87 | 10.66 | 23.80 | 4588 | 4.83 | 1.76 | -3.19 | 9.12 | no |
| 4 | 4440 | 4440 | 19.79 | 16.67 | 11.70 | 24.54 | 4440 | 6.42 | 2.73 | -2.14 | 10.36 | no |
| 5 | 4588 | 4588 | 19.89 | 17.84 | 12.86 | 24.57 | 4588 | 6.65 | 4.08 | -0.87 | 10.90 | no |
| 6 | 6660 | 6660 | 23.49 | 21.74 | 15.96 | 28.75 | 6660 | 10.57 | 7.85 | 2.08 | 15.37 | no |
| 7 | 6882 | 6881 | 22.21 | 20.24 | 14.71 | 27.66 | 6881 | 9.41 | 6.41 | 0.79 | 14.54 | no |
| 8 | 4588 | 4585 | 21.01 | 18.84 | 13.33 | 26.43 | 4585 | 8.07 | 5.26 | -0.57 | 13.22 | no |
| 9 | 4440 | 4435 | 13.39 | 11.84 | 8.22 | 16.35 | 4435 | -0.09 | -2.03 | -5.94 | 3.01 | no |
| 10 | 4588 | 4588 | 16.94 | 14.38 | 9.82 | 20.97 | 4588 | 2.98 | 0.53 | -4.05 | 6.94 | no |
| 11 | 4440 | 4440 | 14.53 | 12.72 | 8.86 | 18.07 | 4440 | 0.24 | -1.27 | -5.36 | 3.93 | no |
| 12 | 4588 | 4588 | 21.22 | 18.30 | 12.44 | 26.92 | 4588 | 6.41 | 3.34 | -2.12 | 11.52 | no |

## 7b. Outcomes by year and month

File: eda_07b_year_month.csv

| Year and month | Rows in the table | Share of operated departures arriving 15+ minutes late (%): airport-days counted | Share of operated departures arriving 15+ minutes late (%): mean | Share of operated departures arriving 15+ minutes late (%): median | Share of operated departures arriving 15+ minutes late (%): first quartile | Share of operated departures arriving 15+ minutes late (%): third quartile | Average arrival delay (minutes, early arrivals negative): airport-days counted | Average arrival delay (minutes, early arrivals negative): mean | Average arrival delay (minutes, early arrivals negative): median | Average arrival delay (minutes, early arrivals negative): first quartile | Average arrival delay (minutes, early arrivals negative): third quartile | Fewer than 30 rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2019-01 | 2294 | 2294 | 18.37 | 14.92 | 10.38 | 22.58 | 2294 | 4.41 | 0.74 | -4.46 | 8.59 | no |
| 2019-02 | 2072 | 2072 | 22.25 | 19.72 | 13.43 | 27.42 | 2072 | 8.06 | 5.19 | -0.95 | 12.99 | no |
| 2019-03 | 2294 | 2294 | 16.67 | 14.38 | 9.79 | 20.77 | 2294 | 2.94 | 0.76 | -4.02 | 6.89 | no |
| 2019-04 | 2220 | 2220 | 17.48 | 14.29 | 10.00 | 20.83 | 2220 | 4.35 | 0.63 | -4.00 | 7.52 | no |
| 2019-05 | 2294 | 2294 | 19.06 | 16.96 | 11.82 | 23.74 | 2294 | 6.10 | 3.45 | -1.58 | 10.75 | no |
| 2019-06 | 2220 | 2220 | 23.35 | 21.69 | 15.79 | 28.38 | 2220 | 10.80 | 7.95 | 2.25 | 15.53 | no |
| 2019-07 | 2294 | 2293 | 19.72 | 17.66 | 12.43 | 24.51 | 2293 | 7.92 | 4.40 | -1.05 | 12.58 | no |
| 2019-08 | 2294 | 2294 | 19.64 | 17.32 | 12.12 | 25.00 | 2294 | 7.00 | 3.87 | -1.84 | 11.75 | no |
| 2019-09 | 2220 | 2216 | 13.17 | 11.69 | 8.16 | 15.68 | 2216 | -0.28 | -2.24 | -6.01 | 2.55 | no |
| 2019-10 | 2294 | 2294 | 15.75 | 13.21 | 9.15 | 18.99 | 2294 | 1.86 | -0.54 | -4.61 | 5.44 | no |
| 2019-11 | 2220 | 2220 | 14.07 | 11.94 | 8.22 | 17.28 | 2220 | -0.01 | -2.05 | -6.18 | 3.64 | no |
| 2019-12 | 2294 | 2294 | 20.17 | 17.72 | 12.37 | 25.18 | 2294 | 5.74 | 2.99 | -2.15 | 10.62 | no |
| 2021-06 | 2220 | 2220 | 23.57 | 21.82 | 15.62 | 29.31 | 2220 | 10.31 | 8.02 | 1.60 | 16.00 | no |
| 2021-07 | 2294 | 2294 | 24.03 | 21.86 | 16.18 | 30.08 | 2294 | 11.12 | 8.28 | 2.77 | 16.14 | no |
| 2021-08 | 2294 | 2291 | 22.38 | 20.38 | 14.81 | 28.09 | 2291 | 9.14 | 6.57 | 0.77 | 14.29 | no |
| 2021-09 | 2220 | 2219 | 13.62 | 12.02 | 8.26 | 16.90 | 2219 | 0.09 | -1.76 | -5.82 | 3.28 | no |
| 2021-10 | 2294 | 2294 | 18.12 | 15.58 | 10.67 | 22.42 | 2294 | 4.10 | 1.63 | -3.16 | 8.51 | no |
| 2021-11 | 2220 | 2220 | 14.99 | 13.36 | 9.52 | 18.52 | 2220 | 0.49 | -0.55 | -4.60 | 4.15 | no |
| 2021-12 | 2294 | 2294 | 22.28 | 19.14 | 12.50 | 29.09 | 2294 | 7.09 | 3.78 | -2.09 | 12.36 | no |
| 2022-01 | 2294 | 2291 | 19.80 | 14.83 | 8.62 | 26.70 | 2291 | 4.79 | -0.18 | -6.67 | 11.13 | no |
| 2022-02 | 2072 | 2071 | 19.64 | 15.57 | 9.43 | 25.08 | 2071 | 5.27 | 1.22 | -5.20 | 10.20 | no |
| 2022-03 | 2294 | 2294 | 21.08 | 17.53 | 11.78 | 26.75 | 2294 | 6.72 | 3.03 | -2.32 | 11.59 | no |
| 2022-04 | 2220 | 2220 | 22.10 | 19.25 | 14.00 | 27.35 | 2220 | 8.49 | 5.03 | -0.11 | 12.46 | no |
| 2022-05 | 2294 | 2294 | 20.71 | 18.62 | 13.92 | 25.45 | 2294 | 7.19 | 4.68 | -0.04 | 11.02 | no |
| 2022-06 | 2220 | 2220 | 23.56 | 21.71 | 16.46 | 28.44 | 2220 | 10.59 | 7.50 | 2.38 | 14.61 | no |
| 2022-07 | 2294 | 2294 | 22.87 | 21.02 | 15.66 | 28.16 | 2294 | 9.17 | 6.37 | 1.21 | 14.32 | no |

## 7c. Highest and lowest months

File: eda_07c_month_gap.csv

| Average | Highest month | Highest average | Count behind highest | Lowest month | Lowest average | Count behind lowest | Gap | Gap in |
|---|---|---|---|---|---|---|---|---|
| Share of operated departures arriving 15+ minutes late (%): mean | 6.00 | 23.49 | 6,660.00 | 9.00 | 13.39 | 4,435.00 | 10.10 | percentage points |
| Average arrival delay (minutes, early arrivals negative): mean | 6.00 | 10.57 | 6,660.00 | 9.00 | -0.09 | 4,435.00 | 10.66 | minutes |

## 7d. Highest and lowest year-months

File: eda_07d_year_month_gap.csv

| Average | Highest year-month | Highest average | Count behind highest | Lowest year-month | Lowest average | Count behind lowest | Gap | Gap in |
|---|---|---|---|---|---|---|---|---|
| Share of operated departures arriving 15+ minutes late (%): mean | 2021-07 | 24.03 | 2294 | 2019-09 | 13.17 | 2216 | 10.86 | percentage points |
| Average arrival delay (minutes, early arrivals negative): mean | 2021-07 | 11.12 | 2294 | 2019-09 | -0.28 | 2216 | 11.40 | minutes |

## 8a. Bad day (30% or more of operated departures late) by month

File: eda_08a_bad_day_by_month.csv

| Month | Airport-days counted | Bad day (30% or more of operated departures late): yes | Bad day (30% or more of operated departures late): no | Bad day (30% or more of operated departures late): percent yes | Fewer than 30 rows |
|---|---|---|---|---|---|
| 1 | 4585 | 764 | 3821 | 16.66 | no |
| 2 | 4143 | 767 | 3376 | 18.51 | no |
| 3 | 4588 | 659 | 3929 | 14.36 | no |
| 4 | 4440 | 715 | 3725 | 16.10 | no |
| 5 | 4588 | 654 | 3934 | 14.25 | no |
| 6 | 6660 | 1469 | 5191 | 22.06 | no |
| 7 | 6881 | 1385 | 5496 | 20.13 | no |
| 8 | 4585 | 804 | 3781 | 17.54 | no |
| 9 | 4435 | 180 | 4255 | 4.06 | no |
| 10 | 4588 | 448 | 4140 | 9.76 | no |
| 11 | 4440 | 213 | 4227 | 4.80 | no |
| 12 | 4588 | 873 | 3715 | 19.03 | no |

## 8b. Bad day (30% or more of operated departures late) by day of week

File: eda_08b_bad_day_by_day.csv

| Day of Week | Airport-days counted | Bad day (30% or more of operated departures late): yes | Bad day (30% or more of operated departures late): no | Bad day (30% or more of operated departures late): percent yes | Fewer than 30 rows |
|---|---|---|---|---|---|
| 1 Monday | 8286 | 1327 | 6959 | 16.01 | no |
| 2 Tuesday | 8433 | 959 | 7474 | 11.37 | no |
| 3 Wednesday | 8361 | 1035 | 7326 | 12.38 | no |
| 4 Thursday | 8360 | 1504 | 6856 | 17.99 | no |
| 5 Friday | 8362 | 1501 | 6861 | 17.95 | no |
| 6 Saturday | 8358 | 1172 | 7186 | 14.02 | no |
| 7 Sunday | 8361 | 1433 | 6928 | 17.14 | no |

## 9a. Share late by day of week within each month

File: eda_09a_day_by_month.csv

| Month | Day of Week | Airport-days counted | Share of operated departures arriving 15+ minutes late (%): mean | Fewer than 30 rows |
|---|---|---|---|---|
| 1 | 1 Monday | 666 | 20.23 | no |
| 1 | 2 Tuesday | 666 | 16.39 | no |
| 1 | 3 Wednesday | 666 | 16.85 | no |
| 1 | 4 Thursday | 666 | 18.85 | no |
| 1 | 5 Friday | 592 | 19.46 | no |
| 1 | 6 Saturday | 663 | 18.28 | no |
| 1 | 7 Sunday | 666 | 23.58 | no |
| 2 | 1 Monday | 592 | 19.72 | no |
| 2 | 2 Tuesday | 592 | 17.86 | no |
| 2 | 3 Wednesday | 592 | 20.58 | no |
| 2 | 4 Thursday | 591 | 24.53 | no |
| 2 | 5 Friday | 592 | 26.52 | no |
| 2 | 6 Saturday | 592 | 17.71 | no |
| 2 | 7 Sunday | 592 | 19.72 | no |
| 3 | 1 Monday | 592 | 18.26 | no |
| 3 | 2 Tuesday | 666 | 13.77 | no |
| 3 | 3 Wednesday | 666 | 15.42 | no |
| 3 | 4 Thursday | 666 | 20.26 | no |
| 3 | 5 Friday | 666 | 21.56 | no |
| 3 | 6 Saturday | 666 | 21.59 | no |
| 3 | 7 Sunday | 666 | 21.22 | no |
| 4 | 1 Monday | 666 | 22.20 | no |
| 4 | 2 Tuesday | 666 | 16.29 | no |
| 4 | 3 Wednesday | 592 | 15.95 | no |
| 4 | 4 Thursday | 592 | 20.39 | no |
| 4 | 5 Friday | 666 | 24.01 | no |
| 4 | 6 Saturday | 666 | 18.53 | no |
| 4 | 7 Sunday | 592 | 20.92 | no |
| 5 | 1 Monday | 666 | 19.40 | no |
| 5 | 2 Tuesday | 666 | 16.60 | no |
| 5 | 3 Wednesday | 666 | 16.55 | no |
| 5 | 4 Thursday | 666 | 22.76 | no |
| 5 | 5 Friday | 666 | 23.41 | no |
| 5 | 6 Saturday | 592 | 19.53 | no |
| 5 | 7 Sunday | 666 | 20.93 | no |
| 6 | 1 Monday | 888 | 24.76 | no |
| 6 | 2 Tuesday | 962 | 21.12 | no |
| 6 | 3 Wednesday | 1036 | 21.40 | no |
| 6 | 4 Thursday | 962 | 24.67 | no |
| 6 | 5 Friday | 888 | 24.07 | no |
| 6 | 6 Saturday | 962 | 23.13 | no |
| 6 | 7 Sunday | 962 | 25.61 | no |
| 7 | 1 Monday | 962 | 22.76 | no |
| 7 | 2 Tuesday | 962 | 20.36 | no |
| 7 | 3 Wednesday | 962 | 20.42 | no |
| 7 | 4 Thursday | 962 | 23.58 | no |
| 7 | 5 Friday | 1036 | 23.25 | no |
| 7 | 6 Saturday | 1035 | 22.46 | no |
| 7 | 7 Sunday | 962 | 22.52 | no |
| 8 | 1 Monday | 665 | 19.51 | no |
| 8 | 2 Tuesday | 665 | 20.38 | no |
| 8 | 3 Wednesday | 592 | 22.70 | no |
| 8 | 4 Thursday | 666 | 23.40 | no |
| 8 | 5 Friday | 666 | 22.00 | no |
| 8 | 6 Saturday | 666 | 17.94 | no |
| 8 | 7 Sunday | 665 | 21.32 | no |
| 9 | 1 Monday | 665 | 13.01 | no |
| 9 | 2 Tuesday | 590 | 11.83 | no |
| 9 | 3 Wednesday | 665 | 12.85 | no |
| 9 | 4 Thursday | 665 | 17.07 | no |
| 9 | 5 Friday | 592 | 16.84 | no |
| 9 | 6 Saturday | 592 | 9.52 | no |
| 9 | 7 Sunday | 666 | 12.42 | no |
| 10 | 1 Monday | 592 | 17.95 | no |
| 10 | 2 Tuesday | 666 | 14.76 | no |
| 10 | 3 Wednesday | 666 | 14.94 | no |
| 10 | 4 Thursday | 666 | 19.10 | no |
| 10 | 5 Friday | 666 | 19.80 | no |
| 10 | 6 Saturday | 666 | 13.35 | no |
| 10 | 7 Sunday | 666 | 18.76 | no |
| 11 | 1 Monday | 666 | 15.97 | no |
| 11 | 2 Tuesday | 666 | 13.81 | no |
| 11 | 3 Wednesday | 592 | 13.39 | no |
| 11 | 4 Thursday | 592 | 14.59 | no |
| 11 | 5 Friday | 666 | 15.63 | no |
| 11 | 6 Saturday | 666 | 13.86 | no |
| 11 | 7 Sunday | 592 | 14.33 | no |
| 12 | 1 Monday | 666 | 25.19 | no |
| 12 | 2 Tuesday | 666 | 21.69 | no |
| 12 | 3 Wednesday | 666 | 19.87 | no |
| 12 | 4 Thursday | 666 | 20.84 | no |
| 12 | 5 Friday | 666 | 19.00 | no |
| 12 | 6 Saturday | 592 | 19.21 | no |
| 12 | 7 Sunday | 666 | 22.55 | no |

## 9b. Highest and lowest day in each month

File: eda_09b_highest_day_by_month.csv

| Month | Highest day | Count behind highest | Highest mean (%) | Lowest day | Count behind lowest | Lowest mean (%) |
|---|---|---|---|---|---|---|
| 1 | 7 Sunday | 666 | 23.58 | 2 Tuesday | 666 | 16.39 |
| 2 | 5 Friday | 592 | 26.52 | 6 Saturday | 592 | 17.71 |
| 3 | 6 Saturday | 666 | 21.59 | 2 Tuesday | 666 | 13.77 |
| 4 | 5 Friday | 666 | 24.01 | 3 Wednesday | 592 | 15.95 |
| 5 | 5 Friday | 666 | 23.41 | 3 Wednesday | 666 | 16.55 |
| 6 | 7 Sunday | 962 | 25.61 | 2 Tuesday | 962 | 21.12 |
| 7 | 4 Thursday | 962 | 23.58 | 2 Tuesday | 962 | 20.36 |
| 8 | 4 Thursday | 666 | 23.40 | 6 Saturday | 666 | 17.94 |
| 9 | 4 Thursday | 665 | 17.07 | 6 Saturday | 592 | 9.52 |
| 10 | 5 Friday | 666 | 19.80 | 6 Saturday | 666 | 13.35 |
| 11 | 1 Monday | 666 | 15.97 | 3 Wednesday | 592 | 13.39 |
| 12 | 1 Monday | 666 | 25.19 | 5 Friday | 666 | 19.00 |

## 9c. Number of months in which each day is highest

File: eda_09c_highest_day_tally.csv

| Highest day | Months (of 12) |
|---|---|
| 5 Friday | 4 |
| 4 Thursday | 3 |
| 7 Sunday | 2 |
| 1 Monday | 2 |
| 6 Saturday | 1 |

## 10a. Airports in 2019 and June 2021-July 2022 (highest in June 2021-July 2022 first)

File: eda_10a_airports_two_periods.csv

| Origin Airport | 2019: airport-days counted | 2019: Share of operated departures arriving 15+ minutes late (%), mean | June 2021-July 2022: airport-days counted | June 2021-July 2022: Share of operated departures arriving 15+ minutes late (%), mean | Rank 2019 | Rank June 2021-July 2022 | Change (percentage points) | Smaller count | Fewer than 30 rows |
|---|---|---|---|---|---|---|---|---|---|
| DAL | 365 | 19.62 | 425 | 31.70 | 23 | 1 | 12.08 | 365 | no |
| MDW | 365 | 22.14 | 426 | 29.85 | 8 | 2 | 7.71 | 365 | no |
| BWI | 365 | 18.70 | 426 | 28.74 | 31 | 3 | 10.04 | 365 | no |
| EWR | 365 | 28.77 | 426 | 28.29 | 1 | 4 | -0.49 | 365 | no |
| HOU | 365 | 19.23 | 426 | 28.03 | 26 | 5 | 8.79 | 365 | no |
| MCO | 364 | 21.20 | 426 | 27.98 | 11 | 6 | 6.78 | 364 | no |
| DEN | 365 | 23.65 | 426 | 27.57 | 5 | 7 | 3.92 | 365 | no |
| MIA | 365 | 20.89 | 426 | 27.51 | 12 | 8 | 6.62 | 365 | no |
| FLL | 365 | 22.23 | 426 | 26.50 | 6 | 9 | 4.28 | 365 | no |
| LAS | 365 | 18.46 | 426 | 26.50 | 33 | 10 | 8.05 | 365 | no |
| PBI | 363 | 20.19 | 426 | 26.41 | 18 | 11 | 6.22 | 363 | no |
| SJU | 365 | 20.54 | 426 | 25.49 | 15 | 12 | 4.95 | 365 | no |
| JFK | 365 | 20.33 | 426 | 24.01 | 16 | 13 | 3.68 | 365 | no |
| RSW | 365 | 17.32 | 426 | 23.78 | 46 | 14 | 6.46 | 365 | no |
| DFW | 365 | 23.85 | 426 | 23.16 | 4 | 15 | -0.69 | 365 | no |
| PHX | 365 | 17.39 | 426 | 22.66 | 45 | 16 | 5.28 | 365 | no |
| ORD | 365 | 26.52 | 426 | 21.96 | 2 | 17 | -4.56 | 365 | no |
| IAD | 365 | 19.71 | 426 | 21.92 | 22 | 18 | 2.22 | 365 | no |
| DCA | 365 | 20.18 | 426 | 21.92 | 19 | 19 | 1.74 | 365 | no |
| AUS | 365 | 17.06 | 426 | 21.65 | 50 | 20 | 4.59 | 365 | no |
| BNA | 365 | 18.44 | 426 | 21.56 | 34 | 21 | 3.13 | 365 | no |
| TPA | 365 | 17.44 | 426 | 21.53 | 43 | 22 | 4.09 | 365 | no |
| MSY | 364 | 19.07 | 422 | 21.44 | 27 | 23 | 2.37 | 364 | no |
| MEM | 365 | 18.29 | 426 | 21.34 | 36 | 24 | 3.06 | 365 | no |
| IAH | 365 | 21.51 | 426 | 21.15 | 10 | 25 | -0.35 | 365 | no |
| STL | 365 | 20.27 | 426 | 21.08 | 17 | 26 | 0.81 | 365 | no |
| BDL | 365 | 16.71 | 425 | 20.60 | 53 | 27 | 3.89 | 365 | no |
| CHS | 364 | 16.76 | 426 | 20.52 | 51 | 28 | 3.76 | 364 | no |
| LGA | 365 | 24.29 | 425 | 20.17 | 3 | 29 | -4.12 | 365 | no |
| OAK | 365 | 17.24 | 426 | 20.17 | 49 | 30 | 2.92 | 365 | no |
| BUR | 365 | 16.17 | 426 | 20.08 | 59 | 31 | 3.91 | 365 | no |
| SNA | 365 | 14.80 | 426 | 20.06 | 64 | 32 | 5.27 | 365 | no |
| ELP | 365 | 15.83 | 426 | 20.05 | 60 | 33 | 4.22 | 365 | no |
| PHL | 365 | 20.03 | 426 | 19.95 | 20 | 34 | -0.08 | 365 | no |
| SAV | 365 | 18.39 | 426 | 19.91 | 35 | 35 | 1.52 | 365 | no |
| SDF | 365 | 18.93 | 426 | 19.86 | 29 | 36 | 0.93 | 365 | no |
| CLT | 365 | 20.65 | 426 | 19.85 | 13 | 37 | -0.80 | 365 | no |
| JAX | 365 | 16.69 | 426 | 19.83 | 54 | 38 | 3.14 | 365 | no |
| BUF | 365 | 18.83 | 426 | 19.76 | 30 | 39 | 0.93 | 365 | no |
| GRR | 365 | 20.57 | 426 | 19.68 | 14 | 40 | -0.89 | 365 | no |
| BOS | 365 | 22.22 | 425 | 19.68 | 7 | 41 | -2.54 | 365 | no |
| CLE | 365 | 17.53 | 426 | 19.61 | 42 | 42 | 2.09 | 365 | no |
| RNO | 365 | 15.34 | 426 | 19.56 | 62 | 43 | 4.22 | 365 | no |
| ABQ | 365 | 16.30 | 426 | 19.48 | 58 | 44 | 3.18 | 365 | no |
| CVG | 365 | 19.59 | 426 | 19.43 | 24 | 45 | -0.15 | 365 | no |
| LAX | 365 | 17.27 | 426 | 19.30 | 48 | 46 | 2.03 | 365 | no |
| SMF | 365 | 14.16 | 426 | 18.82 | 69 | 47 | 4.66 | 365 | no |
| ONT | 365 | 14.57 | 426 | 18.77 | 67 | 48 | 4.20 | 365 | no |
| CMH | 365 | 17.60 | 426 | 18.67 | 40 | 49 | 1.08 | 365 | no |
| IND | 365 | 17.59 | 426 | 18.53 | 41 | 50 | 0.94 | 365 | no |
| ORF | 365 | 19.05 | 426 | 18.45 | 28 | 51 | -0.60 | 365 | no |
| RDU | 365 | 19.48 | 426 | 18.41 | 25 | 52 | -1.08 | 365 | no |
| ANC | 365 | 12.21 | 426 | 18.37 | 73 | 53 | 6.16 | 365 | no |
| OGG | 365 | 12.91 | 426 | 18.23 | 72 | 54 | 5.32 | 365 | no |
| RIC | 365 | 19.87 | 426 | 18.23 | 21 | 55 | -1.64 | 365 | no |
| MKE | 365 | 18.09 | 426 | 17.90 | 38 | 56 | -0.19 | 365 | no |
| SEA | 365 | 18.47 | 426 | 17.84 | 32 | 57 | -0.64 | 365 | no |
| MCI | 365 | 16.36 | 426 | 17.79 | 56 | 58 | 1.43 | 365 | no |
| SAN | 365 | 16.31 | 426 | 17.74 | 57 | 59 | 1.42 | 365 | no |
| PIT | 365 | 16.71 | 426 | 17.45 | 52 | 60 | 0.73 | 365 | no |
| ATL | 365 | 15.57 | 426 | 17.41 | 61 | 61 | 1.85 | 365 | no |
| OKC | 365 | 17.43 | 426 | 17.37 | 44 | 62 | -0.07 | 365 | no |
| OMA | 365 | 17.66 | 426 | 17.31 | 39 | 63 | -0.35 | 365 | no |
| DTW | 365 | 17.29 | 426 | 17.17 | 47 | 64 | -0.12 | 365 | no |
| MSP | 365 | 16.41 | 426 | 17.02 | 55 | 65 | 0.60 | 365 | no |
| SAT | 365 | 14.71 | 426 | 17.01 | 65 | 66 | 2.30 | 365 | no |
| SJC | 365 | 14.64 | 426 | 16.93 | 66 | 67 | 2.30 | 365 | no |
| TYS | 365 | 18.28 | 426 | 16.90 | 37 | 68 | -1.38 | 365 | no |
| SLC | 365 | 13.76 | 426 | 16.64 | 71 | 69 | 2.88 | 365 | no |
| PDX | 365 | 14.14 | 426 | 16.23 | 70 | 70 | 2.09 | 365 | no |
| GEG | 365 | 15.16 | 426 | 15.60 | 63 | 71 | 0.44 | 365 | no |
| SFO | 365 | 22.07 | 426 | 15.59 | 9 | 72 | -6.48 | 365 | no |
| BOI | 365 | 14.24 | 426 | 15.24 | 68 | 73 | 1.00 | 365 | no |
| HNL | 365 | 11.67 | 426 | 14.87 | 74 | 74 | 3.21 | 365 | no |

## 10b. Agreement between the periods

File: eda_10b_periods_agreement.csv

| Statistic | Value | Count behind it |
|---|---|---|
| Correlation of the two sets of airport means | 0.57 | 74 airports |
| Correlation of the two sets of ranks | 0.60 | 74 airports |
| Airports in the 10 highest of both periods | 4.00 | 10 and 10 airports |
| Airports higher in June 2021-July 2022 | 54.00 | 74 airports |

## 10c. Ten airports that change most

File: eda_10c_largest_changes.csv

| Origin Airport | 2019: airport-days counted | 2019: Share of operated departures arriving 15+ minutes late (%), mean | June 2021-July 2022: airport-days counted | June 2021-July 2022: Share of operated departures arriving 15+ minutes late (%), mean | Change (percentage points) |
|---|---|---|---|---|---|
| DAL | 365 | 19.62 | 425 | 31.70 | 12.08 |
| BWI | 365 | 18.70 | 426 | 28.74 | 10.04 |
| HOU | 365 | 19.23 | 426 | 28.03 | 8.79 |
| LAS | 365 | 18.46 | 426 | 26.50 | 8.05 |
| MDW | 365 | 22.14 | 426 | 29.85 | 7.71 |
| MCO | 364 | 21.20 | 426 | 27.98 | 6.78 |
| MIA | 365 | 20.89 | 426 | 27.51 | 6.62 |
| SFO | 365 | 22.07 | 426 | 15.59 | -6.48 |
| RSW | 365 | 17.32 | 426 | 23.78 | 6.46 |
| PBI | 363 | 20.19 | 426 | 26.41 | 6.22 |

## 11a. Missing and unusual airport-days

File: eda_11a_counts.csv

| Kind | Airport-days | Percent | Of rows |
|---|---|---|---|
| Outcome missing | 13 | 0.02 | 58534 |
| 1 to 9 flights with a result | 11 | 0.02 | 58534 |
| Share of operated departures arriving 15+ minutes late (%) extreme (over 64.84) | 383 | 0.65 | 58534 |
| Average arrival delay (minutes, early arrivals negative) extreme (under -42.40 or over 50.48) | 818 | 1.40 | 58534 |

## 11b. Every missing or unusual airport-day

File: eda_11b_list.csv

| Origin Airport | Flight date | Scheduled departures | Cancelled departures | Departures with an arrival result | Share of operated departures arriving 15+ minutes late (%) | Average arrival delay (minutes, early arrivals negative) | Outcome missing | 1 to 9 flights with a result | Share of operated departures arriving 15+ minutes late (%) extreme (over 64.84) | Average arrival delay (minutes, early arrivals negative) extreme (under -42.40 or over 50.48) |
|---|---|---|---|---|---|---|---|---|---|---|
| ABQ | 2019-02-22 | 73 | 5 | 68 | 38.24 | 59.85 |  |  |  | yes |
| ABQ | 2019-03-23 | 58 | 4 | 54 | 50.00 | 81.39 |  |  |  | yes |
| ABQ | 2019-11-28 | 47 | 0 | 47 | 80.85 | 95.51 |  |  | yes | yes |
| ABQ | 2021-07-23 | 60 | 0 | 60 | 41.67 | 77.43 |  |  |  | yes |
| ABQ | 2021-10-21 | 61 | 3 | 58 | 37.93 | 56.72 |  |  |  | yes |
| ABQ | 2022-06-24 | 56 | 0 | 56 | 26.79 | 53.00 |  |  |  | yes |
| ANC | 2019-02-04 | 45 | 3 | 42 | 61.90 | 57.00 |  |  |  | yes |
| ANC | 2021-11-11 | 50 | 0 | 49 | 93.88 | 44.49 |  |  | yes |  |
| ANC | 2021-12-20 | 50 | 3 | 47 | 72.34 | 51.72 |  |  | yes | yes |
| ANC | 2021-12-26 | 49 | 11 | 36 | 63.89 | 59.86 |  |  |  | yes |
| ANC | 2021-12-27 | 50 | 10 | 40 | 47.50 | 84.62 |  |  |  | yes |
| ANC | 2021-12-28 | 47 | 7 | 40 | 47.50 | 53.27 |  |  |  | yes |
| ATL | 2019-02-20 | 1081 | 24 | 1050 | 59.52 | 60.34 |  |  |  | yes |
| ATL | 2019-04-14 | 1096 | 38 | 1047 | 69.53 | 68.69 |  |  | yes | yes |
| ATL | 2019-04-19 | 1152 | 58 | 1090 | 69.08 | 72.48 |  |  | yes | yes |
| ATL | 2019-06-08 | 953 | 130 | 821 | 86.11 | 131.77 |  |  | yes | yes |
| ATL | 2019-07-19 | 1227 | 77 | 1143 | 60.80 | 73.60 |  |  |  | yes |
| ATL | 2021-12-30 | 893 | 60 | 828 | 68.00 | 47.86 |  |  | yes |  |
| ATL | 2022-03-18 | 914 | 59 | 849 | 64.43 | 62.45 |  |  |  | yes |
| ATL | 2022-07-21 | 940 | 15 | 922 | 67.03 | 52.76 |  |  | yes | yes |
| AUS | 2019-05-03 | 201 | 19 | 182 | 41.21 | 87.59 |  |  |  | yes |
| AUS | 2019-05-08 | 195 | 12 | 181 | 59.67 | 58.50 |  |  |  | yes |
| AUS | 2019-06-09 | 199 | 20 | 179 | 44.13 | 50.60 |  |  |  | yes |
| AUS | 2021-08-15 | 204 | 23 | 180 | 57.78 | 55.31 |  |  |  | yes |
| AUS | 2022-02-03 | 241 | 230 | 11 | 72.73 | 290.91 |  |  | yes | yes |
| AUS | 2022-04-25 | 267 | 36 | 230 | 67.83 | 84.34 |  |  | yes | yes |
| AUS | 2022-06-27 | 266 | 42 | 222 | 32.88 | 57.27 |  |  |  | yes |
| BDL | 2019-01-20 | 69 | 47 | 22 | 54.55 | 55.91 |  |  |  | yes |
| BDL | 2019-08-18 | 77 | 1 | 75 | 41.33 | 63.87 |  |  |  | yes |
| BDL | 2019-12-02 | 90 | 9 | 81 | 58.02 | 58.91 |  |  |  | yes |
| BDL | 2019-12-03 | 85 | 4 | 81 | 72.84 | 63.51 |  |  | yes | yes |
| BDL | 2019-12-17 | 81 | 7 | 73 | 90.41 | 67.21 |  |  | yes | yes |
| BDL | 2019-12-30 | 78 | 0 | 78 | 39.74 | 59.22 |  |  |  | yes |
| BDL | 2021-08-23 | 71 | 14 | 57 | 26.32 | 62.60 |  |  |  | yes |
| BDL | 2022-01-29 | 51 | 51 | 0 | nan | nan | yes |  |  |  |
| BDL | 2022-02-13 | 59 | 1 | 58 | 70.69 | 45.91 |  |  | yes |  |
| BDL | 2022-02-25 | 77 | 47 | 30 | 70.00 | 48.23 |  |  | yes |  |
| BDL | 2022-03-12 | 64 | 14 | 49 | 63.27 | 53.69 |  |  |  | yes |
| BDL | 2022-05-15 | 66 | 2 | 64 | 31.25 | 56.23 |  |  |  | yes |
| BDL | 2022-06-16 | 63 | 4 | 59 | 61.02 | 60.22 |  |  |  | yes |
| BNA | 2022-01-03 | 235 | 29 | 205 | 71.22 | 53.07 |  |  | yes | yes |
| BNA | 2022-01-06 | 219 | 142 | 76 | 52.63 | 80.74 |  |  |  | yes |
| BNA | 2022-03-12 | 204 | 36 | 168 | 67.86 | 62.77 |  |  | yes | yes |
| BOI | 2021-12-27 | 68 | 11 | 57 | 68.42 | 54.67 |  |  | yes | yes |
| BOI | 2021-12-28 | 61 | 7 | 54 | 62.96 | 54.15 |  |  |  | yes |
| BOI | 2021-12-29 | 63 | 5 | 58 | 67.24 | 63.33 |  |  | yes | yes |
| BOI | 2021-12-30 | 67 | 6 | 61 | 67.21 | 68.20 |  |  | yes | yes |
| BOS | 2019-01-20 | 295 | 230 | 65 | 96.92 | 136.52 |  |  | yes | yes |
| BOS | 2019-01-21 | 398 | 174 | 221 | 78.28 | 162.80 |  |  | yes | yes |
| BOS | 2019-01-22 | 402 | 129 | 273 | 83.88 | 126.22 |  |  | yes | yes |
| BOS | 2019-02-18 | 406 | 20 | 384 | 90.36 | 93.97 |  |  | yes | yes |
| BOS | 2019-02-28 | 435 | 8 | 427 | 70.73 | 61.19 |  |  | yes | yes |
| BOS | 2019-03-04 | 447 | 191 | 255 | 94.51 | 213.41 |  |  | yes | yes |
| BOS | 2019-07-06 | 341 | 18 | 321 | 41.43 | 53.33 |  |  |  | yes |
| BOS | 2019-07-31 | 461 | 66 | 395 | 45.06 | 66.48 |  |  |  | yes |
| BOS | 2019-08-07 | 461 | 80 | 379 | 48.81 | 55.21 |  |  |  | yes |
| BOS | 2019-12-02 | 486 | 56 | 430 | 49.53 | 60.92 |  |  |  | yes |
| BOS | 2019-12-03 | 461 | 126 | 334 | 93.41 | 159.26 |  |  | yes | yes |
| BOS | 2019-12-09 | 457 | 23 | 431 | 58.00 | 61.18 |  |  |  | yes |
| BOS | 2019-12-11 | 435 | 9 | 425 | 74.59 | 67.52 |  |  | yes | yes |
| BOS | 2019-12-17 | 436 | 65 | 367 | 94.82 | 125.10 |  |  | yes | yes |
| BOS | 2022-01-07 | 350 | 162 | 185 | 89.73 | 102.58 |  |  | yes | yes |
| BOS | 2022-01-29 | 246 | 246 | 0 | nan | nan | yes |  |  |  |
| BOS | 2022-02-04 | 354 | 237 | 116 | 68.97 | 99.51 |  |  | yes | yes |
| BOS | 2022-02-05 | 244 | 35 | 208 | 64.42 | 54.62 |  |  |  | yes |
| BOS | 2022-02-13 | 306 | 15 | 290 | 80.69 | 72.08 |  |  | yes | yes |
| BOS | 2022-02-25 | 392 | 288 | 104 | 98.08 | 168.78 |  |  | yes | yes |
| BOS | 2022-02-26 | 292 | 21 | 268 | 58.21 | 56.26 |  |  |  | yes |
| BOS | 2022-03-12 | 291 | 31 | 258 | 62.02 | 58.74 |  |  |  | yes |
| BOS | 2022-06-16 | 416 | 80 | 336 | 73.81 | 94.19 |  |  | yes | yes |
| BUF | 2019-01-20 | 60 | 25 | 34 | 67.65 | 32.76 |  |  | yes |  |
| BUF | 2019-01-25 | 78 | 8 | 70 | 55.71 | 85.51 |  |  |  | yes |
| BUF | 2019-01-30 | 74 | 72 | 2 | 100.00 | 57.00 |  | yes | yes | yes |
| BUF | 2019-01-31 | 76 | 34 | 42 | 88.10 | 127.36 |  |  | yes | yes |
| BUF | 2019-02-13 | 74 | 20 | 54 | 42.59 | 84.80 |  |  |  | yes |
| BUF | 2019-02-24 | 66 | 33 | 32 | 18.75 | 62.75 |  |  |  | yes |
| BUF | 2019-03-04 | 83 | 3 | 80 | 52.50 | 55.15 |  |  |  | yes |
| BUF | 2019-07-18 | 89 | 9 | 80 | 42.50 | 57.00 |  |  |  | yes |
| BUF | 2019-11-11 | 80 | 14 | 65 | 47.69 | 51.29 |  |  |  | yes |
| BUF | 2019-11-12 | 80 | 5 | 75 | 62.67 | 53.64 |  |  |  | yes |
| BUF | 2019-12-01 | 84 | 14 | 69 | 50.72 | 50.61 |  |  |  | yes |
| BUF | 2021-07-01 | 55 | 2 | 53 | 39.62 | 65.13 |  |  |  | yes |
| BUF | 2021-08-14 | 57 | 2 | 55 | 43.64 | 53.91 |  |  |  | yes |
| BUF | 2022-01-02 | 61 | 6 | 55 | 76.36 | 60.80 |  |  | yes | yes |
| BUF | 2022-01-17 | 55 | 42 | 13 | 84.62 | 183.15 |  |  | yes | yes |
| BUF | 2022-02-04 | 57 | 25 | 32 | 62.50 | 53.28 |  |  |  | yes |
| BUF | 2022-02-18 | 59 | 4 | 55 | 80.00 | 73.78 |  |  | yes | yes |
| BUF | 2022-02-19 | 52 | 0 | 52 | 69.23 | 57.00 |  |  | yes | yes |
| BUF | 2022-03-12 | 53 | 9 | 42 | 83.33 | 70.43 |  |  | yes | yes |
| BUF | 2022-03-13 | 55 | 4 | 51 | 60.78 | 72.08 |  |  |  | yes |
| BUF | 2022-06-16 | 63 | 10 | 53 | 49.06 | 62.13 |  |  |  | yes |
| BUR | 2019-02-14 | 87 | 22 | 65 | 64.62 | 51.69 |  |  |  | yes |
| BUR | 2021-10-22 | 89 | 22 | 67 | 70.15 | 98.07 |  |  | yes | yes |
| BUR | 2021-12-05 | 78 | 18 | 60 | 61.67 | 70.73 |  |  |  | yes |
| BWI | 2019-01-13 | 226 | 41 | 185 | 72.43 | 59.90 |  |  | yes | yes |
| BWI | 2019-02-01 | 260 | 6 | 252 | 75.00 | 73.05 |  |  | yes | yes |
| BWI | 2019-02-20 | 265 | 109 | 156 | 62.18 | 56.36 |  |  |  | yes |
| BWI | 2019-07-04 | 246 | 38 | 206 | 48.06 | 76.81 |  |  |  | yes |
| BWI | 2019-08-20 | 308 | 37 | 269 | 40.89 | 59.36 |  |  |  | yes |
| BWI | 2021-06-10 | 227 | 28 | 199 | 59.80 | 52.42 |  |  |  | yes |
| BWI | 2021-07-01 | 230 | 37 | 192 | 60.94 | 67.85 |  |  |  | yes |
| BWI | 2021-07-17 | 207 | 27 | 180 | 48.33 | 59.07 |  |  |  | yes |
| BWI | 2022-01-02 | 238 | 21 | 216 | 70.37 | 41.86 |  |  | yes |  |
| BWI | 2022-01-03 | 245 | 153 | 92 | 89.13 | 132.76 |  |  | yes | yes |
| BWI | 2022-01-04 | 204 | 68 | 136 | 76.47 | 54.54 |  |  | yes | yes |
| BWI | 2022-03-12 | 205 | 38 | 165 | 83.03 | 90.18 |  |  | yes | yes |
| BWI | 2022-04-02 | 206 | 40 | 164 | 69.51 | 76.91 |  |  | yes | yes |
| CHS | 2019-07-05 | 68 | 5 | 62 | 48.39 | 58.34 |  |  |  | yes |
| CHS | 2019-09-05 | 77 | 77 | 0 | nan | nan | yes |  |  |  |
| CHS | 2022-05-06 | 80 | 3 | 77 | 27.27 | 53.78 |  |  |  | yes |
| CHS | 2022-05-27 | 80 | 11 | 68 | 48.53 | 50.85 |  |  |  | yes |
| CHS | 2022-06-16 | 77 | 11 | 65 | 47.69 | 101.91 |  |  |  | yes |
| CLE | 2019-01-20 | 116 | 22 | 93 | 58.06 | 61.34 |  |  |  | yes |
| CLE | 2019-01-24 | 145 | 5 | 138 | 51.45 | 52.27 |  |  |  | yes |
| CLE | 2022-01-02 | 113 | 12 | 101 | 70.30 | 52.99 |  |  | yes | yes |
| CLE | 2022-01-17 | 111 | 26 | 85 | 78.82 | 107.52 |  |  | yes | yes |
| CLE | 2022-02-03 | 119 | 106 | 13 | 76.92 | 39.62 |  |  | yes |  |
| CLE | 2022-02-18 | 126 | 15 | 111 | 79.28 | 74.23 |  |  | yes | yes |
| CLE | 2022-02-25 | 126 | 16 | 110 | 80.00 | 82.61 |  |  | yes | yes |
| CLE | 2022-03-12 | 108 | 10 | 98 | 53.06 | 54.93 |  |  |  | yes |
| CLE | 2022-04-07 | 120 | 5 | 115 | 32.17 | 51.50 |  |  |  | yes |
| CLT | 2019-04-08 | 727 | 101 | 624 | 53.53 | 54.74 |  |  |  | yes |
| CLT | 2019-04-13 | 636 | 29 | 604 | 65.40 | 49.22 |  |  | yes |  |
| CLT | 2019-05-04 | 643 | 89 | 552 | 47.10 | 56.32 |  |  |  | yes |
| CLT | 2019-05-11 | 640 | 133 | 507 | 49.90 | 53.53 |  |  |  | yes |
| CLT | 2019-08-01 | 725 | 118 | 605 | 40.83 | 59.12 |  |  |  | yes |
| CLT | 2019-08-22 | 739 | 79 | 654 | 51.22 | 52.65 |  |  |  | yes |
| CLT | 2021-07-26 | 689 | 114 | 575 | 43.83 | 51.50 |  |  |  | yes |
| CLT | 2021-08-14 | 633 | 108 | 524 | 49.43 | 53.93 |  |  |  | yes |
| CLT | 2022-01-16 | 602 | 592 | 10 | 100.00 | 86.80 |  |  | yes | yes |
| CLT | 2022-05-21 | 491 | 20 | 468 | 55.34 | 58.92 |  |  |  | yes |
| CLT | 2022-06-14 | 641 | 48 | 590 | 64.92 | 54.07 |  |  | yes | yes |
| CLT | 2022-06-16 | 650 | 147 | 502 | 57.17 | 83.49 |  |  |  | yes |
| CLT | 2022-07-16 | 597 | 79 | 516 | 53.29 | 57.46 |  |  |  | yes |
| CMH | 2019-02-01 | 138 | 8 | 130 | 66.92 | 56.35 |  |  | yes | yes |
| CMH | 2019-02-20 | 133 | 27 | 105 | 73.33 | 60.33 |  |  | yes | yes |
| CMH | 2022-02-03 | 117 | 111 | 6 | 100.00 | 126.50 |  | yes | yes | yes |
| CMH | 2022-02-04 | 117 | 50 | 67 | 77.61 | 96.46 |  |  | yes | yes |
| CMH | 2022-03-12 | 107 | 15 | 92 | 61.96 | 51.17 |  |  |  | yes |
| CVG | 2019-02-20 | 139 | 15 | 123 | 57.72 | 52.93 |  |  |  | yes |
| CVG | 2021-06-19 | 113 | 5 | 108 | 65.74 | 74.75 |  |  | yes | yes |
| CVG | 2022-01-28 | 113 | 10 | 102 | 65.69 | 46.11 |  |  | yes |  |
| CVG | 2022-02-03 | 113 | 104 | 9 | 0.00 | -8.33 |  | yes |  |  |
| CVG | 2022-06-16 | 118 | 13 | 104 | 58.65 | 54.04 |  |  |  | yes |
| DAL | 2019-03-09 | 177 | 33 | 144 | 76.39 | 74.67 |  |  | yes | yes |
| DAL | 2019-04-13 | 160 | 37 | 123 | 65.85 | 65.11 |  |  | yes | yes |
| DAL | 2019-05-08 | 212 | 57 | 154 | 74.68 | 59.59 |  |  | yes | yes |
| DAL | 2019-05-18 | 160 | 43 | 116 | 56.90 | 73.51 |  |  |  | yes |
| DAL | 2019-06-09 | 210 | 40 | 168 | 45.24 | 60.80 |  |  |  | yes |
| DAL | 2019-06-16 | 210 | 23 | 184 | 60.33 | 54.53 |  |  |  | yes |
| DAL | 2019-08-30 | 213 | 49 | 164 | 45.73 | 58.35 |  |  |  | yes |
| DAL | 2019-10-30 | 212 | 7 | 205 | 65.37 | 35.47 |  |  | yes |  |
| DAL | 2019-12-28 | 212 | 6 | 206 | 65.53 | 48.43 |  |  | yes |  |
| DAL | 2021-06-07 | 188 | 21 | 167 | 80.24 | 74.87 |  |  | yes | yes |
| DAL | 2021-06-15 | 179 | 36 | 143 | 58.04 | 57.00 |  |  |  | yes |
| DAL | 2021-06-27 | 190 | 10 | 179 | 65.92 | 46.24 |  |  | yes |  |
| DAL | 2021-07-02 | 188 | 34 | 154 | 83.77 | 66.17 |  |  | yes | yes |
| DAL | 2021-07-19 | 190 | 2 | 188 | 79.26 | 79.12 |  |  | yes | yes |
| DAL | 2021-08-01 | 189 | 28 | 161 | 58.39 | 69.48 |  |  |  | yes |
| DAL | 2021-08-14 | 158 | 8 | 149 | 65.77 | 75.19 |  |  | yes | yes |
| DAL | 2021-08-17 | 180 | 53 | 127 | 46.46 | 58.44 |  |  |  | yes |
| DAL | 2021-08-18 | 177 | 29 | 147 | 75.51 | 47.20 |  |  | yes |  |
| DAL | 2021-10-01 | 188 | 8 | 180 | 65.56 | 32.82 |  |  | yes |  |
| DAL | 2021-10-09 | 152 | 37 | 115 | 66.96 | 41.48 |  |  | yes |  |
| DAL | 2021-10-10 | 205 | 68 | 136 | 67.65 | 42.09 |  |  | yes |  |
| DAL | 2021-10-11 | 201 | 19 | 181 | 68.51 | 55.54 |  |  | yes | yes |
| DAL | 2021-10-19 | 185 | 1 | 184 | 77.17 | 45.27 |  |  | yes |  |
| DAL | 2021-11-03 | 187 | 1 | 185 | 67.03 | 30.59 |  |  | yes |  |
| DAL | 2021-12-18 | 174 | 6 | 168 | 71.43 | 41.49 |  |  | yes |  |
| DAL | 2022-01-02 | 195 | 14 | 181 | 70.17 | 51.30 |  |  | yes | yes |
| DAL | 2022-01-04 | 157 | 16 | 141 | 66.67 | 41.46 |  |  | yes |  |
| DAL | 2022-02-03 | 184 | 184 | 0 | nan | nan | yes |  |  |  |
| DAL | 2022-02-23 | 178 | 40 | 137 | 81.02 | 46.60 |  |  | yes |  |
| DAL | 2022-02-24 | 186 | 109 | 77 | 64.94 | 28.06 |  |  | yes |  |
| DAL | 2022-04-02 | 154 | 23 | 129 | 61.24 | 58.77 |  |  |  | yes |
| DAL | 2022-04-13 | 184 | 4 | 179 | 79.89 | 80.34 |  |  | yes | yes |
| DAL | 2022-05-05 | 186 | 22 | 164 | 62.20 | 55.23 |  |  |  | yes |
| DAL | 2022-06-01 | 185 | 21 | 163 | 39.88 | 53.13 |  |  |  | yes |
| DAL | 2022-07-25 | 182 | 47 | 135 | 52.59 | 57.45 |  |  |  | yes |
| DCA | 2019-01-13 | 389 | 211 | 177 | 83.62 | 138.68 |  |  | yes | yes |
| DCA | 2019-02-01 | 428 | 41 | 387 | 81.40 | 85.96 |  |  | yes | yes |
| DCA | 2019-02-20 | 426 | 189 | 235 | 71.06 | 55.61 |  |  | yes | yes |
| DCA | 2019-05-02 | 425 | 30 | 395 | 47.34 | 69.15 |  |  |  | yes |
| DCA | 2019-07-04 | 327 | 79 | 247 | 40.08 | 60.37 |  |  |  | yes |
| DCA | 2019-07-11 | 417 | 101 | 315 | 41.27 | 60.39 |  |  |  | yes |
| DCA | 2019-08-20 | 418 | 97 | 320 | 43.12 | 55.74 |  |  |  | yes |
| DCA | 2019-12-09 | 424 | 49 | 374 | 62.57 | 56.23 |  |  |  | yes |
| DCA | 2021-07-01 | 261 | 32 | 228 | 57.89 | 74.42 |  |  |  | yes |
| DCA | 2021-08-13 | 271 | 31 | 239 | 45.19 | 62.76 |  |  |  | yes |
| DCA | 2022-01-03 | 406 | 385 | 21 | 76.19 | 136.86 |  |  | yes | yes |
| DCA | 2022-01-04 | 399 | 106 | 293 | 75.77 | 66.59 |  |  | yes | yes |
| DCA | 2022-01-16 | 399 | 197 | 199 | 42.71 | 56.44 |  |  |  | yes |
| DCA | 2022-03-12 | 314 | 117 | 196 | 64.29 | 63.92 |  |  |  | yes |
| DCA | 2022-03-18 | 426 | 35 | 388 | 75.52 | 74.84 |  |  | yes | yes |
| DCA | 2022-05-27 | 429 | 106 | 323 | 61.30 | 63.97 |  |  |  | yes |
| DCA | 2022-06-16 | 428 | 102 | 324 | 54.32 | 68.41 |  |  |  | yes |
| DCA | 2022-07-25 | 429 | 88 | 339 | 58.11 | 67.30 |  |  |  | yes |
| DEN | 2019-02-06 | 692 | 29 | 660 | 74.39 | 52.48 |  |  | yes | yes |
| DEN | 2019-02-22 | 743 | 61 | 676 | 57.69 | 63.88 |  |  |  | yes |
| DEN | 2019-03-03 | 724 | 21 | 700 | 65.43 | 38.73 |  |  | yes |  |
| DEN | 2019-03-14 | 789 | 350 | 439 | 76.31 | 100.83 |  |  | yes | yes |
| DEN | 2019-05-20 | 821 | 73 | 747 | 51.27 | 58.50 |  |  |  | yes |
| DEN | 2019-06-07 | 865 | 39 | 822 | 53.16 | 52.58 |  |  |  | yes |
| DEN | 2019-06-16 | 871 | 45 | 823 | 52.61 | 51.05 |  |  |  | yes |
| DEN | 2019-06-17 | 883 | 80 | 801 | 61.42 | 64.59 |  |  |  | yes |
| DEN | 2019-06-21 | 883 | 118 | 763 | 50.85 | 57.07 |  |  |  | yes |
| DEN | 2019-10-10 | 855 | 62 | 785 | 85.61 | 81.21 |  |  | yes | yes |
| DEN | 2019-10-27 | 827 | 27 | 795 | 82.39 | 48.52 |  |  | yes |  |
| DEN | 2019-10-29 | 779 | 274 | 505 | 87.13 | 81.14 |  |  | yes | yes |
| DEN | 2019-11-26 | 800 | 260 | 530 | 83.96 | 60.27 |  |  | yes | yes |
| DEN | 2019-12-28 | 800 | 94 | 703 | 88.48 | 86.74 |  |  | yes | yes |
| DEN | 2021-06-24 | 860 | 51 | 806 | 52.48 | 52.15 |  |  |  | yes |
| DEN | 2021-06-25 | 857 | 103 | 752 | 57.58 | 70.00 |  |  |  | yes |
| DEN | 2021-07-01 | 872 | 109 | 761 | 62.02 | 74.08 |  |  |  | yes |
| DEN | 2021-08-19 | 894 | 100 | 790 | 59.87 | 66.97 |  |  |  | yes |
| DEN | 2021-09-03 | 889 | 85 | 804 | 57.34 | 67.47 |  |  |  | yes |
| DEN | 2021-12-15 | 687 | 88 | 598 | 65.72 | 66.57 |  |  | yes | yes |
| DEN | 2022-01-01 | 697 | 120 | 575 | 94.96 | 112.22 |  |  | yes | yes |
| DEN | 2022-01-02 | 789 | 162 | 626 | 75.72 | 57.87 |  |  | yes | yes |
| DEN | 2022-01-06 | 729 | 148 | 578 | 68.69 | 79.08 |  |  | yes | yes |
| DEN | 2022-02-22 | 719 | 69 | 649 | 72.57 | 44.75 |  |  | yes |  |
| DEN | 2022-03-06 | 728 | 30 | 692 | 89.45 | 85.92 |  |  | yes | yes |
| DEN | 2022-03-09 | 688 | 72 | 611 | 74.30 | 44.46 |  |  | yes |  |
| DEN | 2022-07-24 | 823 | 77 | 746 | 52.01 | 55.72 |  |  |  | yes |
| DFW | 2019-03-09 | 690 | 50 | 637 | 73.78 | 69.47 |  |  | yes | yes |
| DFW | 2019-03-13 | 806 | 128 | 671 | 73.32 | 69.25 |  |  | yes | yes |
| DFW | 2019-04-13 | 698 | 332 | 365 | 71.23 | 114.45 |  |  | yes | yes |
| DFW | 2019-05-02 | 854 | 66 | 785 | 66.37 | 45.23 |  |  | yes |  |
| DFW | 2019-05-08 | 894 | 247 | 641 | 85.34 | 99.14 |  |  | yes | yes |
| DFW | 2019-05-18 | 787 | 340 | 444 | 66.67 | 105.85 |  |  | yes | yes |
| DFW | 2019-05-29 | 894 | 304 | 585 | 60.85 | 69.80 |  |  |  | yes |
| DFW | 2019-06-09 | 917 | 260 | 652 | 52.15 | 67.24 |  |  |  | yes |
| DFW | 2019-06-16 | 916 | 342 | 573 | 65.45 | 77.29 |  |  | yes | yes |
| DFW | 2019-08-30 | 934 | 266 | 667 | 44.23 | 59.25 |  |  |  | yes |
| DFW | 2019-10-11 | 900 | 50 | 850 | 71.65 | 53.18 |  |  | yes | yes |
| DFW | 2019-10-24 | 902 | 228 | 672 | 49.70 | 54.06 |  |  |  | yes |
| DFW | 2021-06-07 | 878 | 215 | 662 | 73.87 | 85.87 |  |  | yes | yes |
| DFW | 2021-07-02 | 881 | 133 | 741 | 87.18 | 103.95 |  |  | yes | yes |
| DFW | 2021-07-19 | 888 | 105 | 779 | 75.22 | 77.20 |  |  | yes | yes |
| DFW | 2021-08-01 | 877 | 270 | 607 | 45.96 | 59.16 |  |  |  | yes |
| DFW | 2021-08-02 | 880 | 206 | 668 | 59.88 | 55.84 |  |  |  | yes |
| DFW | 2021-08-14 | 853 | 214 | 636 | 63.99 | 73.50 |  |  |  | yes |
| DFW | 2021-10-28 | 872 | 204 | 666 | 67.87 | 67.84 |  |  | yes | yes |
| DFW | 2022-02-03 | 769 | 701 | 68 | 94.12 | 159.28 |  |  | yes | yes |
| DFW | 2022-02-04 | 772 | 481 | 289 | 64.71 | 67.80 |  |  |  | yes |
| DFW | 2022-02-23 | 743 | 502 | 240 | 95.83 | 177.16 |  |  | yes | yes |
| DFW | 2022-02-24 | 783 | 555 | 227 | 71.37 | 44.46 |  |  | yes |  |
| DFW | 2022-04-13 | 759 | 59 | 693 | 78.93 | 69.29 |  |  | yes | yes |
| DFW | 2022-05-05 | 764 | 54 | 710 | 75.35 | 77.90 |  |  | yes | yes |
| DFW | 2022-06-01 | 765 | 142 | 621 | 42.83 | 51.74 |  |  |  | yes |
| DTW | 2019-01-19 | 308 | 25 | 283 | 73.85 | 60.93 |  |  | yes | yes |
| DTW | 2019-01-23 | 477 | 107 | 369 | 71.27 | 103.41 |  |  | yes | yes |
| DTW | 2019-02-12 | 469 | 83 | 380 | 69.47 | 70.90 |  |  | yes | yes |
| DTW | 2019-07-19 | 552 | 72 | 478 | 48.74 | 92.71 |  |  |  | yes |
| DTW | 2019-07-20 | 416 | 13 | 403 | 49.38 | 53.56 |  |  |  | yes |
| DTW | 2019-11-11 | 539 | 90 | 446 | 97.09 | 149.84 |  |  | yes | yes |
| DTW | 2021-11-27 | 388 | 1 | 387 | 47.55 | 51.56 |  |  |  | yes |
| DTW | 2022-01-02 | 379 | 59 | 320 | 69.69 | 48.21 |  |  | yes |  |
| DTW | 2022-02-18 | 380 | 19 | 358 | 60.34 | 62.92 |  |  |  | yes |
| ELP | 2019-04-13 | 47 | 3 | 44 | 36.36 | 52.05 |  |  |  | yes |
| ELP | 2019-05-29 | 57 | 3 | 54 | 37.04 | 58.74 |  |  |  | yes |
| ELP | 2021-06-15 | 42 | 2 | 39 | 41.03 | 58.97 |  |  |  | yes |
| ELP | 2021-06-27 | 42 | 1 | 41 | 48.78 | 71.46 |  |  |  | yes |
| ELP | 2021-06-28 | 45 | 1 | 43 | 39.53 | 70.60 |  |  |  | yes |
| ELP | 2021-07-18 | 45 | 1 | 44 | 40.91 | 54.61 |  |  |  | yes |
| ELP | 2022-03-11 | 48 | 1 | 47 | 42.55 | 65.04 |  |  |  | yes |
| ELP | 2022-04-25 | 49 | 3 | 46 | 39.13 | 63.13 |  |  |  | yes |
| EWR | 2019-01-21 | 418 | 60 | 358 | 49.16 | 62.87 |  |  |  | yes |
| EWR | 2019-02-12 | 413 | 119 | 293 | 61.77 | 80.30 |  |  |  | yes |
| EWR | 2019-02-20 | 440 | 92 | 348 | 64.37 | 79.25 |  |  |  | yes |
| EWR | 2019-03-02 | 378 | 18 | 360 | 67.78 | 59.91 |  |  | yes | yes |
| EWR | 2019-03-15 | 457 | 40 | 414 | 42.51 | 56.98 |  |  |  | yes |
| EWR | 2019-05-23 | 461 | 56 | 404 | 69.06 | 60.46 |  |  | yes | yes |
| EWR | 2019-05-29 | 460 | 100 | 356 | 41.57 | 63.09 |  |  |  | yes |
| EWR | 2019-05-30 | 461 | 68 | 391 | 48.34 | 70.65 |  |  |  | yes |
| EWR | 2019-06-15 | 363 | 90 | 272 | 41.91 | 63.91 |  |  |  | yes |
| EWR | 2019-06-18 | 464 | 61 | 402 | 52.99 | 64.82 |  |  |  | yes |
| EWR | 2019-06-19 | 466 | 42 | 424 | 50.94 | 55.74 |  |  |  | yes |
| EWR | 2019-06-20 | 469 | 76 | 391 | 81.07 | 81.59 |  |  | yes | yes |
| EWR | 2019-06-25 | 465 | 20 | 445 | 82.47 | 96.09 |  |  | yes | yes |
| EWR | 2019-06-29 | 370 | 133 | 237 | 70.46 | 88.56 |  |  | yes | yes |
| EWR | 2019-07-06 | 369 | 102 | 266 | 39.10 | 86.60 |  |  |  | yes |
| EWR | 2019-07-11 | 471 | 117 | 353 | 54.11 | 75.90 |  |  |  | yes |
| EWR | 2019-07-18 | 470 | 58 | 410 | 60.49 | 71.54 |  |  |  | yes |
| EWR | 2019-07-22 | 469 | 162 | 307 | 38.11 | 54.48 |  |  |  | yes |
| EWR | 2019-07-30 | 467 | 40 | 424 | 53.07 | 66.87 |  |  |  | yes |
| EWR | 2019-07-31 | 467 | 126 | 339 | 46.61 | 69.93 |  |  |  | yes |
| EWR | 2019-08-07 | 468 | 201 | 267 | 35.96 | 80.72 |  |  |  | yes |
| EWR | 2019-08-08 | 469 | 81 | 386 | 65.80 | 85.44 |  |  | yes | yes |
| EWR | 2019-08-15 | 469 | 20 | 448 | 54.69 | 53.10 |  |  |  | yes |
| EWR | 2019-08-18 | 429 | 102 | 324 | 39.51 | 65.06 |  |  |  | yes |
| EWR | 2019-08-20 | 469 | 33 | 434 | 50.23 | 51.27 |  |  |  | yes |
| EWR | 2019-08-21 | 471 | 77 | 394 | 46.19 | 54.46 |  |  |  | yes |
| EWR | 2019-09-02 | 454 | 63 | 390 | 59.74 | 77.84 |  |  |  | yes |
| EWR | 2019-12-01 | 495 | 51 | 442 | 62.44 | 80.15 |  |  |  | yes |
| EWR | 2019-12-02 | 470 | 95 | 373 | 60.05 | 63.78 |  |  |  | yes |
| EWR | 2019-12-11 | 452 | 1 | 451 | 72.51 | 49.98 |  |  | yes |  |
| EWR | 2019-12-17 | 455 | 35 | 417 | 73.62 | 68.69 |  |  | yes | yes |
| EWR | 2019-12-18 | 457 | 49 | 408 | 54.41 | 60.60 |  |  |  | yes |
| EWR | 2021-06-09 | 242 | 9 | 233 | 39.91 | 60.04 |  |  |  | yes |
| EWR | 2021-07-01 | 308 | 10 | 297 | 57.24 | 54.49 |  |  |  | yes |
| EWR | 2021-07-02 | 309 | 15 | 291 | 49.14 | 70.37 |  |  |  | yes |
| EWR | 2021-07-06 | 298 | 35 | 262 | 30.92 | 54.87 |  |  |  | yes |
| EWR | 2021-07-08 | 311 | 51 | 255 | 60.78 | 102.67 |  |  |  | yes |
| EWR | 2021-07-18 | 309 | 57 | 251 | 53.39 | 58.73 |  |  |  | yes |
| EWR | 2021-08-10 | 301 | 28 | 273 | 58.24 | 54.77 |  |  |  | yes |
| EWR | 2021-08-11 | 300 | 34 | 263 | 47.15 | 51.41 |  |  |  | yes |
| EWR | 2021-09-02 | 308 | 180 | 128 | 67.97 | 90.27 |  |  | yes | yes |
| EWR | 2021-09-23 | 309 | 70 | 239 | 57.74 | 98.56 |  |  |  | yes |
| EWR | 2022-01-02 | 460 | 76 | 383 | 74.41 | 68.22 |  |  | yes | yes |
| EWR | 2022-01-03 | 468 | 87 | 380 | 62.63 | 53.68 |  |  |  | yes |
| EWR | 2022-01-04 | 442 | 57 | 385 | 68.83 | 51.57 |  |  | yes | yes |
| EWR | 2022-01-07 | 433 | 130 | 303 | 68.65 | 56.61 |  |  | yes | yes |
| EWR | 2022-01-29 | 250 | 249 | 1 | 100.00 | 48.00 |  | yes | yes |  |
| EWR | 2022-02-13 | 373 | 7 | 365 | 74.25 | 52.06 |  |  | yes | yes |
| EWR | 2022-02-18 | 457 | 2 | 455 | 67.69 | 46.86 |  |  | yes |  |
| EWR | 2022-03-12 | 255 | 28 | 226 | 53.54 | 63.62 |  |  |  | yes |
| EWR | 2022-04-07 | 459 | 101 | 355 | 55.21 | 78.73 |  |  |  | yes |
| EWR | 2022-05-13 | 462 | 27 | 434 | 66.82 | 68.34 |  |  | yes | yes |
| EWR | 2022-05-16 | 467 | 137 | 329 | 48.33 | 60.71 |  |  |  | yes |
| EWR | 2022-05-20 | 465 | 109 | 353 | 44.48 | 52.50 |  |  |  | yes |
| EWR | 2022-05-27 | 464 | 106 | 357 | 49.58 | 59.18 |  |  |  | yes |
| EWR | 2022-05-28 | 378 | 36 | 342 | 57.89 | 60.93 |  |  |  | yes |
| EWR | 2022-06-02 | 460 | 154 | 304 | 57.24 | 74.75 |  |  |  | yes |
| EWR | 2022-06-12 | 421 | 105 | 315 | 63.49 | 65.81 |  |  |  | yes |
| EWR | 2022-06-16 | 452 | 208 | 243 | 87.65 | 148.25 |  |  | yes | yes |
| EWR | 2022-07-18 | 406 | 119 | 287 | 60.98 | 76.91 |  |  |  | yes |
| EWR | 2022-07-25 | 407 | 83 | 321 | 54.83 | 56.42 |  |  |  | yes |
| FLL | 2019-01-24 | 284 | 4 | 278 | 56.47 | 51.97 |  |  |  | yes |
| FLL | 2019-04-19 | 296 | 73 | 222 | 66.22 | 133.01 |  |  | yes | yes |
| FLL | 2019-07-08 | 255 | 2 | 249 | 57.43 | 72.48 |  |  |  | yes |
| FLL | 2019-07-25 | 252 | 11 | 241 | 54.36 | 60.93 |  |  |  | yes |
| FLL | 2019-12-23 | 332 | 7 | 324 | 82.10 | 101.21 |  |  | yes | yes |
| FLL | 2021-06-14 | 264 | 9 | 253 | 55.34 | 62.98 |  |  |  | yes |
| FLL | 2021-07-08 | 267 | 6 | 259 | 57.53 | 55.03 |  |  |  | yes |
| FLL | 2021-07-12 | 263 | 14 | 247 | 65.59 | 67.12 |  |  | yes | yes |
| FLL | 2021-09-23 | 238 | 17 | 219 | 49.32 | 50.63 |  |  |  | yes |
| FLL | 2021-10-08 | 242 | 27 | 214 | 47.66 | 69.52 |  |  |  | yes |
| FLL | 2022-03-12 | 283 | 66 | 217 | 56.68 | 65.87 |  |  |  | yes |
| FLL | 2022-04-01 | 282 | 44 | 238 | 74.37 | 98.89 |  |  | yes | yes |
| FLL | 2022-04-02 | 283 | 86 | 197 | 67.01 | 99.93 |  |  | yes | yes |
| FLL | 2022-04-07 | 266 | 31 | 231 | 58.44 | 69.15 |  |  |  | yes |
| FLL | 2022-04-15 | 277 | 27 | 250 | 68.40 | 74.39 |  |  | yes | yes |
| FLL | 2022-05-20 | 250 | 51 | 198 | 60.61 | 106.46 |  |  |  | yes |
| FLL | 2022-05-29 | 251 | 24 | 227 | 54.63 | 73.29 |  |  |  | yes |
| FLL | 2022-06-08 | 212 | 4 | 204 | 51.96 | 57.43 |  |  |  | yes |
| FLL | 2022-06-09 | 225 | 12 | 212 | 56.13 | 50.83 |  |  |  | yes |
| FLL | 2022-07-26 | 198 | 2 | 195 | 59.49 | 51.65 |  |  |  | yes |
| GEG | 2019-02-09 | 48 | 10 | 38 | 55.26 | 56.87 |  |  |  | yes |
| GEG | 2019-02-11 | 60 | 13 | 47 | 72.34 | 50.51 |  |  | yes | yes |
| GEG | 2019-02-27 | 59 | 5 | 54 | 48.15 | 52.76 |  |  |  | yes |
| GEG | 2019-11-22 | 63 | 3 | 60 | 46.67 | 78.97 |  |  |  | yes |
| GEG | 2021-12-18 | 46 | 1 | 45 | 80.00 | 48.64 |  |  | yes |  |
| GEG | 2021-12-20 | 49 | 1 | 48 | 68.75 | 37.60 |  |  | yes |  |
| GEG | 2021-12-27 | 52 | 10 | 42 | 57.14 | 77.19 |  |  |  | yes |
| GEG | 2021-12-28 | 47 | 12 | 35 | 77.14 | 74.00 |  |  | yes | yes |
| GEG | 2021-12-29 | 49 | 3 | 46 | 60.87 | 64.83 |  |  |  | yes |
| GEG | 2021-12-30 | 50 | 10 | 40 | 90.00 | 84.50 |  |  | yes | yes |
| GEG | 2022-01-04 | 46 | 5 | 41 | 65.85 | 42.54 |  |  | yes |  |
| GEG | 2022-01-06 | 49 | 12 | 37 | 83.78 | 82.65 |  |  | yes | yes |
| GRR | 2019-01-19 | 48 | 8 | 40 | 65.00 | 40.73 |  |  | yes |  |
| GRR | 2019-01-22 | 56 | 9 | 47 | 46.81 | 59.68 |  |  |  | yes |
| GRR | 2019-01-23 | 55 | 9 | 45 | 75.56 | 53.29 |  |  | yes | yes |
| GRR | 2019-01-28 | 61 | 36 | 25 | 64.00 | 63.00 |  |  |  | yes |
| GRR | 2019-01-29 | 58 | 15 | 43 | 86.05 | 79.09 |  |  | yes | yes |
| GRR | 2019-01-30 | 55 | 30 | 25 | 64.00 | 86.16 |  |  |  | yes |
| GRR | 2019-01-31 | 62 | 22 | 40 | 67.50 | 70.42 |  |  | yes | yes |
| GRR | 2019-02-12 | 57 | 10 | 47 | 95.74 | 67.98 |  |  | yes | yes |
| GRR | 2019-03-05 | 64 | 1 | 62 | 70.97 | 54.76 |  |  | yes | yes |
| GRR | 2019-04-14 | 60 | 15 | 44 | 68.18 | 55.68 |  |  | yes | yes |
| GRR | 2019-07-18 | 62 | 9 | 53 | 49.06 | 61.40 |  |  |  | yes |
| GRR | 2019-10-30 | 56 | 3 | 53 | 47.17 | 57.38 |  |  |  | yes |
| GRR | 2019-10-31 | 51 | 4 | 46 | 50.00 | 51.46 |  |  |  | yes |
| GRR | 2019-11-11 | 66 | 15 | 50 | 84.00 | 81.38 |  |  | yes | yes |
| GRR | 2019-12-01 | 65 | 3 | 62 | 77.42 | 96.32 |  |  | yes | yes |
| GRR | 2022-01-01 | 44 | 10 | 34 | 61.76 | 71.06 |  |  |  | yes |
| GRR | 2022-01-02 | 62 | 17 | 45 | 68.89 | 55.64 |  |  | yes | yes |
| GRR | 2022-01-05 | 45 | 18 | 27 | 66.67 | 128.19 |  |  | yes | yes |
| GRR | 2022-01-06 | 48 | 9 | 39 | 66.67 | 51.33 |  |  | yes | yes |
| GRR | 2022-02-02 | 44 | 12 | 32 | 78.12 | 72.78 |  |  | yes | yes |
| GRR | 2022-02-13 | 47 | 1 | 46 | 41.30 | 68.65 |  |  |  | yes |
| GRR | 2022-02-18 | 55 | 0 | 55 | 43.64 | 67.67 |  |  |  | yes |
| GRR | 2022-03-07 | 50 | 0 | 50 | 80.00 | 59.74 |  |  | yes | yes |
| HNL | 2019-10-11 | 159 | 0 | 159 | 70.44 | 44.77 |  |  | yes |  |
| HNL | 2022-01-01 | 162 | 16 | 146 | 70.55 | 58.79 |  |  | yes | yes |
| HNL | 2022-01-02 | 164 | 8 | 155 | 64.52 | 54.08 |  |  |  | yes |
| HOU | 2019-04-07 | 172 | 72 | 100 | 60.00 | 63.24 |  |  |  | yes |
| HOU | 2019-09-19 | 173 | 84 | 88 | 67.05 | 104.48 |  |  | yes | yes |
| HOU | 2021-06-15 | 146 | 31 | 115 | 57.39 | 68.36 |  |  |  | yes |
| HOU | 2021-07-19 | 156 | 3 | 153 | 57.52 | 54.95 |  |  |  | yes |
| HOU | 2021-08-15 | 154 | 34 | 119 | 49.58 | 52.61 |  |  |  | yes |
| HOU | 2021-10-01 | 150 | 10 | 139 | 68.35 | 45.56 |  |  | yes |  |
| HOU | 2021-10-27 | 137 | 18 | 119 | 66.39 | 39.66 |  |  | yes |  |
| HOU | 2021-12-18 | 126 | 19 | 107 | 66.36 | 65.21 |  |  | yes | yes |
| HOU | 2022-01-02 | 149 | 7 | 142 | 66.90 | 38.13 |  |  | yes |  |
| HOU | 2022-01-03 | 146 | 17 | 128 | 68.75 | 42.26 |  |  | yes |  |
| HOU | 2022-03-12 | 105 | 4 | 100 | 66.00 | 50.77 |  |  | yes | yes |
| HOU | 2022-03-22 | 119 | 12 | 106 | 67.92 | 39.29 |  |  | yes |  |
| HOU | 2022-04-02 | 104 | 11 | 92 | 66.30 | 58.91 |  |  | yes | yes |
| HOU | 2022-04-13 | 136 | 2 | 134 | 55.97 | 55.50 |  |  |  | yes |
| HOU | 2022-04-25 | 141 | 26 | 115 | 66.09 | 58.78 |  |  | yes | yes |
| IAD | 2019-01-13 | 220 | 123 | 97 | 83.51 | 90.52 |  |  | yes | yes |
| IAD | 2019-02-20 | 234 | 115 | 118 | 78.81 | 71.64 |  |  | yes | yes |
| IAD | 2019-07-11 | 280 | 60 | 220 | 45.91 | 54.85 |  |  |  | yes |
| IAD | 2019-08-20 | 265 | 20 | 245 | 53.47 | 73.01 |  |  |  | yes |
| IAD | 2021-06-10 | 194 | 4 | 190 | 51.05 | 82.01 |  |  |  | yes |
| IAD | 2021-07-01 | 246 | 30 | 216 | 65.74 | 71.49 |  |  | yes | yes |
| IAD | 2021-07-09 | 246 | 6 | 238 | 50.84 | 54.84 |  |  |  | yes |
| IAD | 2021-07-17 | 242 | 44 | 197 | 52.28 | 77.86 |  |  |  | yes |
| IAD | 2021-08-10 | 249 | 9 | 239 | 61.51 | 52.64 |  |  |  | yes |
| IAD | 2021-08-13 | 250 | 26 | 223 | 62.33 | 90.67 |  |  |  | yes |
| IAD | 2021-08-25 | 250 | 22 | 226 | 45.13 | 59.58 |  |  |  | yes |
| IAD | 2021-08-28 | 243 | 9 | 234 | 40.60 | 52.45 |  |  |  | yes |
| IAD | 2021-10-25 | 272 | 15 | 257 | 50.58 | 51.34 |  |  |  | yes |
| IAD | 2022-01-03 | 224 | 110 | 114 | 92.98 | 109.29 |  |  | yes | yes |
| IAD | 2022-01-16 | 188 | 73 | 114 | 51.75 | 56.30 |  |  |  | yes |
| IAD | 2022-03-12 | 183 | 27 | 156 | 80.13 | 99.97 |  |  | yes | yes |
| IAD | 2022-05-22 | 217 | 28 | 188 | 43.62 | 62.74 |  |  |  | yes |
| IAD | 2022-06-02 | 211 | 31 | 180 | 41.67 | 62.81 |  |  |  | yes |
| IAD | 2022-06-16 | 220 | 28 | 192 | 53.65 | 65.41 |  |  |  | yes |
| IAD | 2022-06-22 | 214 | 42 | 172 | 45.35 | 68.33 |  |  |  | yes |
| IAD | 2022-07-12 | 206 | 12 | 194 | 42.27 | 64.24 |  |  |  | yes |
| IAH | 2019-04-07 | 496 | 104 | 389 | 76.61 | 132.11 |  |  | yes | yes |
| IAH | 2019-04-18 | 513 | 34 | 476 | 78.78 | 69.86 |  |  | yes | yes |
| IAH | 2019-05-02 | 516 | 17 | 494 | 65.99 | 59.86 |  |  | yes | yes |
| IAH | 2019-05-03 | 510 | 39 | 468 | 54.06 | 68.28 |  |  |  | yes |
| IAH | 2019-05-07 | 513 | 123 | 387 | 58.91 | 126.86 |  |  |  | yes |
| IAH | 2019-05-08 | 512 | 40 | 467 | 69.59 | 65.34 |  |  | yes | yes |
| IAH | 2019-06-16 | 493 | 86 | 404 | 70.05 | 98.33 |  |  | yes | yes |
| IAH | 2019-06-29 | 450 | 13 | 436 | 58.72 | 55.93 |  |  |  | yes |
| IAH | 2019-07-15 | 511 | 19 | 488 | 55.74 | 50.96 |  |  |  | yes |
| IAH | 2019-09-19 | 518 | 426 | 91 | 75.82 | 144.90 |  |  | yes | yes |
| IAH | 2019-09-20 | 518 | 155 | 363 | 71.63 | 70.56 |  |  | yes | yes |
| IAH | 2019-10-11 | 519 | 9 | 509 | 71.91 | 55.89 |  |  | yes | yes |
| IAH | 2019-12-29 | 514 | 12 | 501 | 59.48 | 57.43 |  |  |  | yes |
| IAH | 2021-06-03 | 451 | 18 | 431 | 62.18 | 80.64 |  |  |  | yes |
| IAH | 2021-06-27 | 457 | 16 | 438 | 79.68 | 72.96 |  |  | yes | yes |
| IAH | 2021-07-12 | 502 | 13 | 487 | 65.71 | 68.30 |  |  | yes | yes |
| IAH | 2021-07-15 | 497 | 15 | 482 | 53.53 | 51.62 |  |  |  | yes |
| IAH | 2021-07-19 | 503 | 30 | 470 | 67.45 | 53.80 |  |  | yes | yes |
| IAH | 2021-08-18 | 490 | 43 | 447 | 64.88 | 66.00 |  |  | yes | yes |
| IAH | 2021-10-01 | 492 | 18 | 474 | 63.29 | 56.13 |  |  |  | yes |
| IAH | 2021-10-27 | 468 | 15 | 452 | 65.93 | 57.28 |  |  | yes | yes |
| IAH | 2021-12-18 | 433 | 56 | 375 | 76.53 | 95.74 |  |  | yes | yes |
| IAH | 2022-04-25 | 414 | 105 | 308 | 67.21 | 109.82 |  |  | yes | yes |
| IND | 2019-12-16 | 155 | 4 | 151 | 69.54 | 44.71 |  |  | yes |  |
| IND | 2022-02-03 | 117 | 96 | 20 | 85.00 | 50.00 |  |  | yes |  |
| IND | 2022-02-04 | 120 | 37 | 82 | 65.85 | 42.24 |  |  | yes |  |
| IND | 2022-03-12 | 125 | 11 | 112 | 53.57 | 59.52 |  |  |  | yes |
| JAX | 2019-04-14 | 102 | 3 | 97 | 39.18 | 55.92 |  |  |  | yes |
| JAX | 2019-09-04 | 93 | 84 | 6 | 16.67 | -1.83 |  | yes |  |  |
| JAX | 2021-08-01 | 77 | 2 | 75 | 46.67 | 69.93 |  |  |  | yes |
| JAX | 2022-06-16 | 87 | 10 | 76 | 32.89 | 80.28 |  |  |  | yes |
| JAX | 2022-06-17 | 83 | 12 | 71 | 52.11 | 59.75 |  |  |  | yes |
| JFK | 2019-01-24 | 357 | 29 | 327 | 55.66 | 50.87 |  |  |  | yes |
| JFK | 2019-02-12 | 338 | 126 | 211 | 53.55 | 51.43 |  |  |  | yes |
| JFK | 2019-02-20 | 361 | 55 | 303 | 58.09 | 61.49 |  |  |  | yes |
| JFK | 2019-04-14 | 364 | 14 | 348 | 64.66 | 66.83 |  |  |  | yes |
| JFK | 2019-04-15 | 367 | 60 | 306 | 57.84 | 85.06 |  |  |  | yes |
| JFK | 2019-04-26 | 369 | 54 | 315 | 55.56 | 73.53 |  |  |  | yes |
| JFK | 2019-06-29 | 331 | 31 | 297 | 47.81 | 58.64 |  |  |  | yes |
| JFK | 2019-07-06 | 341 | 79 | 260 | 49.23 | 96.07 |  |  |  | yes |
| JFK | 2019-07-18 | 370 | 18 | 350 | 54.00 | 62.11 |  |  |  | yes |
| JFK | 2019-07-22 | 369 | 56 | 311 | 43.09 | 60.93 |  |  |  | yes |
| JFK | 2019-07-31 | 367 | 59 | 306 | 47.06 | 55.39 |  |  |  | yes |
| JFK | 2019-08-07 | 366 | 115 | 251 | 70.52 | 103.33 |  |  | yes | yes |
| JFK | 2019-08-08 | 369 | 37 | 331 | 64.95 | 77.35 |  |  | yes | yes |
| JFK | 2019-08-18 | 366 | 35 | 329 | 46.50 | 66.74 |  |  |  | yes |
| JFK | 2019-08-19 | 367 | 15 | 352 | 47.44 | 51.86 |  |  |  | yes |
| JFK | 2019-08-21 | 364 | 41 | 323 | 49.85 | 66.08 |  |  |  | yes |
| JFK | 2019-09-02 | 330 | 38 | 291 | 56.01 | 81.56 |  |  |  | yes |
| JFK | 2019-10-17 | 361 | 71 | 287 | 52.96 | 84.84 |  |  |  | yes |
| JFK | 2019-12-02 | 366 | 25 | 341 | 61.29 | 84.09 |  |  |  | yes |
| JFK | 2021-07-03 | 236 | 24 | 212 | 47.17 | 65.65 |  |  |  | yes |
| JFK | 2021-07-08 | 277 | 13 | 261 | 59.39 | 66.52 |  |  |  | yes |
| JFK | 2021-07-17 | 247 | 14 | 233 | 45.49 | 56.45 |  |  |  | yes |
| JFK | 2021-09-23 | 266 | 40 | 225 | 56.44 | 103.68 |  |  |  | yes |
| JFK | 2022-01-29 | 355 | 334 | 21 | 100.00 | 170.48 |  |  | yes | yes |
| JFK | 2022-01-30 | 374 | 207 | 167 | 55.09 | 84.66 |  |  |  | yes |
| JFK | 2022-02-13 | 378 | 19 | 357 | 86.27 | 101.08 |  |  | yes | yes |
| JFK | 2022-02-25 | 362 | 24 | 337 | 64.99 | 60.73 |  |  | yes | yes |
| JFK | 2022-03-12 | 360 | 44 | 314 | 66.88 | 73.21 |  |  | yes | yes |
| JFK | 2022-03-31 | 374 | 28 | 346 | 54.05 | 50.80 |  |  |  | yes |
| JFK | 2022-05-16 | 383 | 71 | 312 | 45.51 | 53.10 |  |  |  | yes |
| JFK | 2022-05-28 | 374 | 35 | 336 | 52.68 | 59.43 |  |  |  | yes |
| JFK | 2022-06-12 | 384 | 60 | 323 | 74.92 | 83.19 |  |  | yes | yes |
| JFK | 2022-06-16 | 387 | 113 | 273 | 90.84 | 141.04 |  |  | yes | yes |
| JFK | 2022-07-18 | 387 | 51 | 336 | 68.75 | 70.18 |  |  | yes | yes |
| JFK | 2022-07-25 | 387 | 66 | 319 | 56.74 | 65.07 |  |  |  | yes |
| LAS | 2019-02-21 | 467 | 175 | 292 | 68.49 | 71.42 |  |  | yes | yes |
| LAS | 2019-04-29 | 489 | 29 | 458 | 61.57 | 75.39 |  |  |  | yes |
| LAS | 2021-10-11 | 482 | 68 | 413 | 64.89 | 52.96 |  |  | yes | yes |
| LAS | 2022-07-14 | 538 | 56 | 482 | 52.28 | 55.62 |  |  |  | yes |
| LAS | 2022-07-25 | 535 | 48 | 486 | 58.64 | 52.71 |  |  |  | yes |
| LAX | 2021-12-30 | 569 | 44 | 524 | 59.35 | 50.48 |  |  |  | yes |
| LGA | 2019-01-18 | 525 | 19 | 506 | 79.45 | 56.76 |  |  | yes | yes |
| LGA | 2019-01-21 | 493 | 34 | 458 | 60.70 | 58.88 |  |  |  | yes |
| LGA | 2019-01-24 | 527 | 79 | 446 | 67.49 | 85.56 |  |  | yes | yes |
| LGA | 2019-01-25 | 525 | 17 | 505 | 70.10 | 49.09 |  |  | yes |  |
| LGA | 2019-02-20 | 519 | 117 | 401 | 64.09 | 64.29 |  |  |  | yes |
| LGA | 2019-02-25 | 527 | 75 | 452 | 77.65 | 70.88 |  |  | yes | yes |
| LGA | 2019-03-01 | 526 | 20 | 505 | 87.92 | 66.00 |  |  | yes | yes |
| LGA | 2019-03-15 | 532 | 20 | 511 | 45.79 | 57.05 |  |  |  | yes |
| LGA | 2019-04-01 | 529 | 4 | 525 | 78.48 | 76.97 |  |  | yes | yes |
| LGA | 2019-04-14 | 446 | 68 | 375 | 71.47 | 83.32 |  |  | yes | yes |
| LGA | 2019-04-26 | 527 | 98 | 429 | 51.98 | 50.94 |  |  |  | yes |
| LGA | 2019-05-23 | 537 | 43 | 493 | 80.32 | 72.72 |  |  | yes | yes |
| LGA | 2019-05-30 | 538 | 65 | 472 | 41.31 | 52.36 |  |  |  | yes |
| LGA | 2019-06-10 | 538 | 93 | 445 | 42.47 | 53.01 |  |  |  | yes |
| LGA | 2019-06-13 | 538 | 9 | 528 | 66.29 | 45.97 |  |  | yes |  |
| LGA | 2019-06-18 | 536 | 47 | 488 | 59.22 | 67.62 |  |  |  | yes |
| LGA | 2019-06-20 | 538 | 119 | 418 | 68.42 | 105.94 |  |  | yes | yes |
| LGA | 2019-06-21 | 538 | 15 | 521 | 69.67 | 56.93 |  |  | yes | yes |
| LGA | 2019-06-25 | 536 | 8 | 528 | 76.52 | 57.74 |  |  | yes | yes |
| LGA | 2019-07-06 | 323 | 45 | 274 | 42.34 | 82.96 |  |  |  | yes |
| LGA | 2019-07-11 | 539 | 151 | 388 | 42.01 | 62.34 |  |  |  | yes |
| LGA | 2019-07-18 | 538 | 46 | 490 | 63.06 | 61.51 |  |  |  | yes |
| LGA | 2019-08-07 | 538 | 196 | 342 | 31.87 | 58.51 |  |  |  | yes |
| LGA | 2019-08-08 | 538 | 91 | 445 | 51.24 | 63.23 |  |  |  | yes |
| LGA | 2019-08-15 | 539 | 13 | 526 | 60.08 | 51.53 |  |  |  | yes |
| LGA | 2019-08-20 | 534 | 52 | 480 | 50.62 | 50.61 |  |  |  | yes |
| LGA | 2019-09-02 | 479 | 59 | 419 | 52.03 | 56.54 |  |  |  | yes |
| LGA | 2019-12-02 | 519 | 61 | 457 | 64.11 | 68.60 |  |  |  | yes |
| LGA | 2019-12-09 | 525 | 20 | 503 | 68.39 | 50.93 |  |  | yes | yes |
| LGA | 2019-12-11 | 523 | 22 | 500 | 89.00 | 80.85 |  |  | yes | yes |
| LGA | 2021-07-08 | 258 | 32 | 226 | 51.33 | 95.38 |  |  |  | yes |
| LGA | 2021-09-23 | 307 | 78 | 229 | 48.47 | 75.26 |  |  |  | yes |
| LGA | 2022-01-29 | 272 | 272 | 0 | nan | nan | yes |  |  |  |
| LGA | 2022-02-07 | 511 | 20 | 491 | 65.38 | 45.17 |  |  | yes |  |
| LGA | 2022-02-13 | 458 | 58 | 400 | 78.50 | 63.09 |  |  | yes | yes |
| LGA | 2022-02-18 | 515 | 23 | 488 | 85.86 | 81.85 |  |  | yes | yes |
| LGA | 2022-02-25 | 515 | 107 | 407 | 66.09 | 51.22 |  |  | yes | yes |
| LGA | 2022-03-09 | 516 | 89 | 427 | 68.85 | 57.42 |  |  | yes | yes |
| LGA | 2022-03-12 | 311 | 55 | 256 | 61.33 | 64.09 |  |  |  | yes |
| LGA | 2022-03-17 | 513 | 272 | 237 | 66.24 | 102.50 |  |  | yes | yes |
| LGA | 2022-05-20 | 513 | 119 | 391 | 36.83 | 51.94 |  |  |  | yes |
| LGA | 2022-05-28 | 293 | 28 | 263 | 52.47 | 53.99 |  |  |  | yes |
| LGA | 2022-06-02 | 517 | 156 | 360 | 48.06 | 70.37 |  |  |  | yes |
| LGA | 2022-06-12 | 465 | 93 | 370 | 64.05 | 67.29 |  |  |  | yes |
| LGA | 2022-06-16 | 516 | 262 | 249 | 90.76 | 173.73 |  |  | yes | yes |
| LGA | 2022-07-01 | 516 | 65 | 450 | 52.67 | 50.88 |  |  |  | yes |
| LGA | 2022-07-18 | 516 | 166 | 350 | 77.43 | 96.79 |  |  | yes | yes |
| LGA | 2022-07-21 | 517 | 77 | 440 | 50.23 | 59.04 |  |  |  | yes |
| LGA | 2022-07-25 | 516 | 125 | 388 | 73.45 | 91.54 |  |  | yes | yes |
| MCI | 2021-08-13 | 128 | 10 | 118 | 43.22 | 70.27 |  |  |  | yes |
| MCI | 2022-01-01 | 108 | 39 | 69 | 69.57 | 39.46 |  |  | yes |  |
| MCI | 2022-01-02 | 118 | 27 | 91 | 61.54 | 56.81 |  |  |  | yes |
| MCI | 2022-02-17 | 127 | 54 | 73 | 78.08 | 83.71 |  |  | yes | yes |
| MCI | 2022-03-06 | 119 | 22 | 97 | 24.74 | 65.26 |  |  |  | yes |
| MCI | 2022-03-10 | 124 | 17 | 107 | 66.36 | 40.88 |  |  | yes |  |
| MCI | 2022-05-13 | 129 | 2 | 127 | 55.12 | 56.54 |  |  |  | yes |
| MCO | 2019-04-19 | 409 | 77 | 332 | 62.95 | 118.40 |  |  |  | yes |
| MCO | 2019-05-13 | 396 | 33 | 363 | 58.95 | 86.29 |  |  |  | yes |
| MCO | 2019-06-19 | 382 | 12 | 366 | 58.47 | 67.93 |  |  |  | yes |
| MCO | 2019-07-06 | 431 | 16 | 414 | 50.48 | 65.91 |  |  |  | yes |
| MCO | 2019-08-07 | 363 | 18 | 343 | 47.81 | 50.85 |  |  |  | yes |
| MCO | 2019-09-03 | 322 | 322 | 0 | nan | nan | yes |  |  |  |
| MCO | 2019-12-17 | 379 | 7 | 372 | 50.00 | 52.32 |  |  |  | yes |
| MCO | 2021-06-13 | 415 | 34 | 381 | 59.06 | 95.52 |  |  |  | yes |
| MCO | 2021-06-14 | 393 | 10 | 378 | 53.44 | 52.99 |  |  |  | yes |
| MCO | 2021-06-22 | 367 | 17 | 347 | 48.13 | 69.61 |  |  |  | yes |
| MCO | 2021-07-08 | 394 | 5 | 385 | 57.66 | 62.34 |  |  |  | yes |
| MCO | 2021-07-12 | 395 | 17 | 378 | 60.32 | 66.00 |  |  |  | yes |
| MCO | 2021-08-01 | 413 | 43 | 369 | 56.64 | 52.98 |  |  |  | yes |
| MCO | 2021-08-02 | 392 | 51 | 341 | 57.18 | 54.38 |  |  |  | yes |
| MCO | 2021-08-14 | 449 | 19 | 428 | 66.36 | 57.23 |  |  | yes | yes |
| MCO | 2021-10-08 | 383 | 56 | 326 | 62.27 | 92.72 |  |  |  | yes |
| MCO | 2022-03-10 | 425 | 23 | 398 | 65.08 | 76.14 |  |  | yes | yes |
| MCO | 2022-03-12 | 475 | 67 | 407 | 78.13 | 90.16 |  |  | yes | yes |
| MCO | 2022-03-31 | 422 | 41 | 380 | 41.84 | 51.37 |  |  |  | yes |
| MCO | 2022-04-01 | 434 | 58 | 376 | 75.00 | 64.08 |  |  | yes | yes |
| MCO | 2022-04-02 | 485 | 218 | 267 | 73.03 | 116.30 |  |  | yes | yes |
| MCO | 2022-04-07 | 412 | 62 | 346 | 78.03 | 106.21 |  |  | yes | yes |
| MCO | 2022-05-21 | 411 | 27 | 384 | 48.18 | 50.92 |  |  |  | yes |
| MCO | 2022-06-24 | 388 | 25 | 360 | 56.39 | 54.75 |  |  |  | yes |
| MCO | 2022-07-09 | 434 | 5 | 428 | 64.95 | 45.98 |  |  | yes |  |
| MCO | 2022-07-23 | 433 | 12 | 419 | 54.89 | 58.76 |  |  |  | yes |
| MDW | 2019-01-19 | 159 | 56 | 103 | 66.02 | 29.48 |  |  | yes |  |
| MDW | 2019-02-07 | 212 | 56 | 156 | 56.41 | 57.12 |  |  |  | yes |
| MDW | 2019-02-12 | 216 | 53 | 163 | 67.48 | 38.95 |  |  | yes |  |
| MDW | 2019-04-14 | 237 | 81 | 154 | 85.71 | 116.93 |  |  | yes | yes |
| MDW | 2019-05-27 | 233 | 38 | 195 | 52.82 | 61.62 |  |  |  | yes |
| MDW | 2019-07-18 | 251 | 31 | 219 | 61.64 | 58.24 |  |  |  | yes |
| MDW | 2019-09-27 | 244 | 95 | 149 | 41.61 | 75.81 |  |  |  | yes |
| MDW | 2019-10-31 | 245 | 70 | 174 | 67.24 | 44.78 |  |  | yes |  |
| MDW | 2019-11-11 | 234 | 50 | 183 | 71.58 | 40.83 |  |  | yes |  |
| MDW | 2021-06-15 | 215 | 35 | 180 | 61.11 | 58.64 |  |  |  | yes |
| MDW | 2021-06-26 | 183 | 66 | 117 | 70.09 | 67.54 |  |  | yes | yes |
| MDW | 2021-06-29 | 212 | 18 | 190 | 83.16 | 68.91 |  |  | yes | yes |
| MDW | 2021-08-11 | 213 | 26 | 185 | 70.81 | 61.96 |  |  | yes | yes |
| MDW | 2021-10-11 | 207 | 23 | 184 | 60.87 | 52.84 |  |  |  | yes |
| MDW | 2021-12-27 | 186 | 18 | 168 | 73.81 | 68.41 |  |  | yes | yes |
| MDW | 2022-01-02 | 188 | 45 | 143 | 92.31 | 80.76 |  |  | yes | yes |
| MDW | 2022-01-03 | 187 | 15 | 172 | 76.74 | 54.53 |  |  | yes | yes |
| MDW | 2022-01-04 | 152 | 21 | 131 | 64.89 | 30.24 |  |  | yes |  |
| MDW | 2022-02-02 | 155 | 44 | 110 | 81.82 | 49.24 |  |  | yes |  |
| MDW | 2022-03-12 | 172 | 11 | 158 | 64.56 | 57.40 |  |  |  | yes |
| MDW | 2022-04-02 | 171 | 34 | 136 | 83.09 | 95.38 |  |  | yes | yes |
| MDW | 2022-07-23 | 192 | 41 | 150 | 89.33 | 152.66 |  |  | yes | yes |
| MDW | 2022-07-24 | 262 | 29 | 232 | 73.71 | 52.58 |  |  | yes | yes |
| MEM | 2019-03-09 | 61 | 1 | 60 | 51.67 | 69.98 |  |  |  | yes |
| MEM | 2019-06-08 | 68 | 0 | 66 | 31.82 | 55.88 |  |  |  | yes |
| MEM | 2021-07-09 | 64 | 1 | 62 | 54.84 | 88.29 |  |  |  | yes |
| MEM | 2021-12-27 | 63 | 3 | 60 | 41.67 | 57.05 |  |  |  | yes |
| MEM | 2022-01-01 | 47 | 6 | 41 | 34.15 | 53.95 |  |  |  | yes |
| MEM | 2022-01-02 | 67 | 15 | 52 | 59.62 | 60.25 |  |  |  | yes |
| MEM | 2022-02-03 | 61 | 55 | 6 | 83.33 | 283.00 |  | yes | yes | yes |
| MEM | 2022-03-11 | 66 | 2 | 63 | 41.27 | 62.73 |  |  |  | yes |
| MEM | 2022-03-12 | 55 | 4 | 50 | 72.00 | 50.22 |  |  | yes |  |
| MEM | 2022-05-06 | 66 | 0 | 66 | 24.24 | 51.53 |  |  |  | yes |
| MIA | 2019-04-19 | 241 | 94 | 147 | 56.46 | 118.12 |  |  |  | yes |
| MIA | 2019-05-05 | 245 | 25 | 216 | 56.94 | 54.93 |  |  |  | yes |
| MIA | 2019-06-19 | 237 | 24 | 211 | 55.45 | 51.04 |  |  |  | yes |
| MIA | 2019-08-07 | 242 | 12 | 226 | 50.44 | 53.79 |  |  |  | yes |
| MIA | 2021-06-20 | 269 | 11 | 258 | 53.10 | 59.12 |  |  |  | yes |
| MIA | 2021-06-29 | 263 | 22 | 240 | 60.00 | 76.24 |  |  |  | yes |
| MIA | 2021-06-30 | 262 | 4 | 258 | 64.73 | 54.63 |  |  |  | yes |
| MIA | 2021-07-12 | 268 | 6 | 260 | 72.69 | 76.73 |  |  | yes | yes |
| MIA | 2021-07-23 | 270 | 3 | 267 | 59.18 | 63.24 |  |  |  | yes |
| MIA | 2021-08-03 | 265 | 30 | 233 | 71.67 | 69.34 |  |  | yes | yes |
| MIA | 2021-08-12 | 272 | 9 | 260 | 53.46 | 59.49 |  |  |  | yes |
| MIA | 2021-10-08 | 283 | 34 | 248 | 49.19 | 56.71 |  |  |  | yes |
| MIA | 2022-03-12 | 329 | 39 | 289 | 66.78 | 71.92 |  |  | yes | yes |
| MIA | 2022-04-01 | 320 | 64 | 256 | 72.66 | 81.82 |  |  | yes | yes |
| MIA | 2022-04-02 | 317 | 112 | 205 | 56.59 | 73.06 |  |  |  | yes |
| MIA | 2022-04-15 | 317 | 49 | 266 | 69.92 | 92.20 |  |  | yes | yes |
| MIA | 2022-05-29 | 324 | 45 | 278 | 45.68 | 60.19 |  |  |  | yes |
| MIA | 2022-06-08 | 279 | 37 | 240 | 52.50 | 53.00 |  |  |  | yes |
| MIA | 2022-06-09 | 288 | 42 | 246 | 54.47 | 60.84 |  |  |  | yes |
| MIA | 2022-07-26 | 274 | 26 | 248 | 72.58 | 73.91 |  |  | yes | yes |
| MKE | 2019-01-23 | 97 | 10 | 87 | 64.37 | 52.61 |  |  |  | yes |
| MKE | 2019-01-28 | 102 | 43 | 59 | 88.14 | 124.32 |  |  | yes | yes |
| MKE | 2019-02-12 | 93 | 23 | 70 | 92.86 | 114.26 |  |  | yes | yes |
| MKE | 2019-02-20 | 100 | 7 | 92 | 61.96 | 64.91 |  |  |  | yes |
| MKE | 2019-04-14 | 91 | 11 | 77 | 64.94 | 47.57 |  |  | yes |  |
| MKE | 2019-10-31 | 88 | 9 | 77 | 76.62 | 51.05 |  |  | yes | yes |
| MKE | 2021-06-26 | 84 | 3 | 81 | 41.98 | 52.64 |  |  |  | yes |
| MKE | 2022-01-01 | 78 | 15 | 63 | 57.14 | 51.81 |  |  |  | yes |
| MKE | 2022-02-22 | 76 | 14 | 62 | 74.19 | 63.92 |  |  | yes | yes |
| MSP | 2019-02-07 | 439 | 101 | 336 | 89.88 | 147.93 |  |  | yes | yes |
| MSP | 2019-02-10 | 398 | 7 | 388 | 79.38 | 62.73 |  |  | yes | yes |
| MSP | 2019-02-12 | 418 | 14 | 399 | 68.92 | 47.83 |  |  | yes |  |
| MSP | 2019-02-20 | 433 | 73 | 360 | 89.72 | 155.93 |  |  | yes | yes |
| MSP | 2019-03-01 | 441 | 11 | 428 | 63.79 | 60.00 |  |  |  | yes |
| MSP | 2019-04-11 | 472 | 265 | 207 | 91.79 | 150.08 |  |  | yes | yes |
| MSP | 2019-07-15 | 529 | 27 | 501 | 34.53 | 75.15 |  |  |  | yes |
| MSP | 2019-07-20 | 411 | 8 | 401 | 70.82 | 63.45 |  |  | yes | yes |
| MSP | 2019-11-30 | 457 | 23 | 433 | 83.37 | 47.36 |  |  | yes |  |
| MSP | 2019-12-01 | 498 | 19 | 477 | 69.18 | 52.69 |  |  | yes | yes |
| MSP | 2019-12-30 | 448 | 12 | 433 | 74.13 | 72.70 |  |  | yes | yes |
| MSP | 2021-12-10 | 354 | 130 | 224 | 41.96 | 51.11 |  |  |  | yes |
| MSP | 2021-12-27 | 357 | 40 | 317 | 70.35 | 65.35 |  |  | yes | yes |
| MSP | 2021-12-28 | 352 | 35 | 316 | 81.65 | 93.40 |  |  | yes | yes |
| MSP | 2022-01-05 | 320 | 32 | 287 | 70.03 | 50.44 |  |  | yes |  |
| MSP | 2022-02-22 | 306 | 27 | 279 | 86.38 | 105.25 |  |  | yes | yes |
| MSP | 2022-04-14 | 355 | 34 | 319 | 84.95 | 70.58 |  |  | yes | yes |
| MSY | 2019-07-13 | 134 | 134 | 0 | nan | nan | yes |  |  |  |
| MSY | 2019-10-26 | 139 | 55 | 83 | 83.13 | 203.29 |  |  | yes | yes |
| MSY | 2021-08-29 | 113 | 113 | 0 | nan | nan | yes |  |  |  |
| MSY | 2021-08-30 | 122 | 122 | 0 | nan | nan | yes |  |  |  |
| MSY | 2021-08-31 | 103 | 103 | 0 | nan | nan | yes |  |  |  |
| MSY | 2021-09-01 | 107 | 107 | 0 | nan | nan | yes |  |  |  |
| MSY | 2021-09-02 | 122 | 119 | 3 | 0.00 | -9.67 |  | yes |  |  |
| MSY | 2021-09-03 | 126 | 119 | 7 | 28.57 | 15.00 |  | yes |  |  |
| MSY | 2021-12-07 | 112 | 29 | 83 | 46.99 | 126.43 |  |  |  | yes |
| MSY | 2021-12-08 | 113 | 37 | 76 | 46.05 | 67.18 |  |  |  | yes |
| MSY | 2021-12-18 | 115 | 18 | 97 | 74.23 | 98.34 |  |  | yes | yes |
| OAK | 2019-12-22 | 154 | 1 | 153 | 67.32 | 44.59 |  |  | yes |  |
| OGG | 2019-07-11 | 81 | 7 | 73 | 28.77 | 94.04 |  |  |  | yes |
| OGG | 2022-01-02 | 91 | 5 | 86 | 63.95 | 62.21 |  |  |  | yes |
| OGG | 2022-01-03 | 91 | 7 | 84 | 65.48 | 41.96 |  |  | yes |  |
| OKC | 2019-01-03 | 72 | 12 | 60 | 75.00 | 146.15 |  |  | yes | yes |
| OKC | 2019-01-04 | 69 | 9 | 60 | 36.67 | 57.40 |  |  |  | yes |
| OKC | 2019-02-27 | 68 | 2 | 66 | 69.70 | 69.29 |  |  | yes | yes |
| OKC | 2019-05-18 | 63 | 8 | 55 | 61.82 | 59.25 |  |  |  | yes |
| OKC | 2019-06-16 | 82 | 7 | 75 | 44.00 | 54.24 |  |  |  | yes |
| OKC | 2019-06-23 | 83 | 3 | 79 | 63.29 | 61.77 |  |  |  | yes |
| OKC | 2021-08-08 | 67 | 1 | 66 | 27.27 | 53.88 |  |  |  | yes |
| OKC | 2021-12-27 | 59 | 6 | 52 | 28.85 | 51.65 |  |  |  | yes |
| OKC | 2022-01-01 | 49 | 5 | 44 | 68.18 | 41.27 |  |  | yes |  |
| OKC | 2022-02-03 | 58 | 39 | 19 | 68.42 | 33.21 |  |  | yes |  |
| OKC | 2022-02-23 | 53 | 32 | 21 | 57.14 | 151.62 |  |  |  | yes |
| OKC | 2022-02-24 | 55 | 26 | 29 | 65.52 | 52.48 |  |  | yes | yes |
| OKC | 2022-03-11 | 60 | 3 | 57 | 64.91 | 42.82 |  |  | yes |  |
| OKC | 2022-05-05 | 57 | 5 | 52 | 55.77 | 51.00 |  |  |  | yes |
| OMA | 2019-01-18 | 72 | 10 | 61 | 44.26 | 104.34 |  |  |  | yes |
| OMA | 2019-01-22 | 71 | 8 | 62 | 51.61 | 57.27 |  |  |  | yes |
| OMA | 2021-12-31 | 43 | 3 | 40 | 75.00 | 39.92 |  |  | yes |  |
| ONT | 2021-11-24 | 68 | 6 | 62 | 19.35 | 77.95 |  |  |  | yes |
| ORD | 2019-01-19 | 821 | 545 | 274 | 76.64 | 107.46 |  |  | yes | yes |
| ORD | 2019-01-22 | 997 | 372 | 623 | 56.82 | 69.24 |  |  |  | yes |
| ORD | 2019-01-23 | 1007 | 110 | 894 | 79.75 | 69.27 |  |  | yes | yes |
| ORD | 2019-01-28 | 1046 | 587 | 457 | 88.18 | 127.63 |  |  | yes | yes |
| ORD | 2019-01-30 | 1005 | 716 | 271 | 55.72 | 54.57 |  |  |  | yes |
| ORD | 2019-02-12 | 994 | 163 | 827 | 65.54 | 50.23 |  |  | yes |  |
| ORD | 2019-02-17 | 997 | 303 | 691 | 86.83 | 117.33 |  |  | yes | yes |
| ORD | 2019-02-20 | 1064 | 176 | 881 | 67.99 | 61.79 |  |  | yes | yes |
| ORD | 2019-03-14 | 1111 | 188 | 917 | 59.11 | 59.41 |  |  |  | yes |
| ORD | 2019-04-14 | 1097 | 539 | 550 | 82.55 | 139.39 |  |  | yes | yes |
| ORD | 2019-05-19 | 1123 | 41 | 1076 | 62.27 | 56.75 |  |  |  | yes |
| ORD | 2019-05-27 | 1114 | 268 | 841 | 47.80 | 62.08 |  |  |  | yes |
| ORD | 2019-06-23 | 1178 | 45 | 1124 | 59.43 | 50.84 |  |  |  | yes |
| ORD | 2019-06-24 | 1209 | 64 | 1139 | 63.48 | 52.72 |  |  |  | yes |
| ORD | 2019-06-28 | 1214 | 70 | 1141 | 60.91 | 50.73 |  |  |  | yes |
| ORD | 2019-06-30 | 1161 | 184 | 973 | 54.78 | 59.79 |  |  |  | yes |
| ORD | 2019-07-18 | 1206 | 432 | 771 | 83.79 | 132.51 |  |  | yes | yes |
| ORD | 2019-07-21 | 1177 | 63 | 1107 | 79.86 | 78.08 |  |  | yes | yes |
| ORD | 2019-07-29 | 1213 | 193 | 1015 | 66.11 | 68.95 |  |  | yes | yes |
| ORD | 2019-08-18 | 1168 | 348 | 819 | 85.10 | 125.06 |  |  | yes | yes |
| ORD | 2019-08-20 | 1156 | 223 | 930 | 54.84 | 60.85 |  |  |  | yes |
| ORD | 2019-08-26 | 1190 | 80 | 1105 | 65.52 | 52.35 |  |  | yes | yes |
| ORD | 2019-09-12 | 1199 | 113 | 1082 | 60.72 | 55.39 |  |  |  | yes |
| ORD | 2019-09-27 | 1197 | 531 | 664 | 49.10 | 81.98 |  |  |  | yes |
| ORD | 2019-10-31 | 925 | 103 | 814 | 82.68 | 83.49 |  |  | yes | yes |
| ORD | 2019-11-11 | 1170 | 653 | 512 | 97.66 | 191.59 |  |  | yes | yes |
| ORD | 2019-12-30 | 1072 | 42 | 1026 | 64.81 | 58.28 |  |  |  | yes |
| ORD | 2021-06-12 | 906 | 69 | 836 | 50.84 | 61.48 |  |  |  | yes |
| ORD | 2021-06-26 | 913 | 110 | 800 | 66.62 | 68.24 |  |  | yes | yes |
| ORD | 2021-08-09 | 1027 | 398 | 628 | 69.75 | 87.25 |  |  | yes | yes |
| ORD | 2021-08-11 | 1014 | 203 | 808 | 57.55 | 54.61 |  |  |  | yes |
| ORD | 2021-10-25 | 999 | 194 | 801 | 56.43 | 50.81 |  |  |  | yes |
| ORD | 2022-02-02 | 730 | 364 | 363 | 86.23 | 89.61 |  |  | yes | yes |
| ORD | 2022-02-17 | 852 | 273 | 579 | 47.32 | 53.13 |  |  |  | yes |
| ORD | 2022-07-23 | 784 | 124 | 659 | 77.09 | 97.30 |  |  | yes | yes |
| ORF | 2019-06-20 | 86 | 13 | 73 | 46.58 | 73.62 |  |  |  | yes |
| ORF | 2019-08-07 | 83 | 14 | 69 | 33.33 | 63.61 |  |  |  | yes |
| ORF | 2019-08-23 | 80 | 1 | 79 | 41.77 | 52.46 |  |  |  | yes |
| ORF | 2019-09-06 | 75 | 66 | 9 | 55.56 | 126.22 |  | yes |  | yes |
| ORF | 2021-08-14 | 53 | 4 | 49 | 36.73 | 72.00 |  |  |  | yes |
| ORF | 2022-01-03 | 61 | 17 | 44 | 70.45 | 70.66 |  |  | yes | yes |
| ORF | 2022-02-02 | 57 | 17 | 39 | 41.03 | 56.28 |  |  |  | yes |
| ORF | 2022-06-12 | 72 | 5 | 67 | 50.75 | 63.22 |  |  |  | yes |
| ORF | 2022-06-16 | 75 | 14 | 61 | 49.18 | 69.66 |  |  |  | yes |
| ORF | 2022-06-17 | 76 | 11 | 65 | 35.38 | 58.18 |  |  |  | yes |
| ORF | 2022-06-27 | 75 | 10 | 64 | 42.19 | 63.67 |  |  |  | yes |
| PBI | 2019-01-21 | 81 | 3 | 77 | 38.96 | 53.05 |  |  |  | yes |
| PBI | 2019-01-24 | 83 | 6 | 77 | 53.25 | 75.66 |  |  |  | yes |
| PBI | 2019-04-19 | 89 | 22 | 67 | 55.22 | 142.55 |  |  |  | yes |
| PBI | 2019-05-05 | 67 | 1 | 66 | 40.91 | 66.11 |  |  |  | yes |
| PBI | 2019-06-19 | 57 | 1 | 56 | 51.79 | 58.20 |  |  |  | yes |
| PBI | 2019-06-29 | 52 | 2 | 45 | 35.56 | 57.76 |  |  |  | yes |
| PBI | 2019-07-06 | 51 | 1 | 50 | 26.00 | 53.42 |  |  |  | yes |
| PBI | 2019-07-23 | 60 | 2 | 58 | 48.28 | 60.31 |  |  |  | yes |
| PBI | 2019-08-07 | 56 | 7 | 48 | 31.25 | 77.94 |  |  |  | yes |
| PBI | 2019-09-02 | 53 | 53 | 0 | nan | nan | yes |  |  |  |
| PBI | 2019-09-03 | 53 | 53 | 0 | nan | nan | yes |  |  |  |
| PBI | 2021-06-09 | 50 | 3 | 47 | 31.91 | 50.66 |  |  |  | yes |
| PBI | 2021-07-08 | 53 | 3 | 50 | 62.00 | 61.10 |  |  |  | yes |
| PBI | 2021-09-23 | 50 | 3 | 45 | 44.44 | 79.16 |  |  |  | yes |
| PBI | 2021-12-26 | 96 | 14 | 82 | 62.20 | 92.94 |  |  |  | yes |
| PBI | 2021-12-27 | 95 | 15 | 80 | 61.25 | 68.28 |  |  |  | yes |
| PBI | 2022-01-02 | 96 | 10 | 86 | 69.77 | 54.80 |  |  | yes | yes |
| PBI | 2022-02-13 | 83 | 2 | 80 | 50.00 | 52.59 |  |  |  | yes |
| PBI | 2022-02-18 | 90 | 3 | 87 | 65.52 | 42.28 |  |  | yes |  |
| PBI | 2022-03-11 | 89 | 5 | 84 | 65.48 | 61.27 |  |  | yes | yes |
| PBI | 2022-03-12 | 86 | 19 | 65 | 64.62 | 142.71 |  |  |  | yes |
| PBI | 2022-03-13 | 88 | 8 | 80 | 70.00 | 71.44 |  |  | yes | yes |
| PBI | 2022-03-24 | 90 | 3 | 84 | 61.90 | 64.11 |  |  |  | yes |
| PBI | 2022-04-01 | 86 | 12 | 74 | 70.27 | 118.81 |  |  | yes | yes |
| PBI | 2022-04-02 | 83 | 41 | 42 | 66.67 | 125.62 |  |  | yes | yes |
| PBI | 2022-04-03 | 83 | 17 | 66 | 43.94 | 62.59 |  |  |  | yes |
| PBI | 2022-04-07 | 81 | 14 | 63 | 61.90 | 71.41 |  |  |  | yes |
| PBI | 2022-04-15 | 81 | 5 | 76 | 77.63 | 113.25 |  |  | yes | yes |
| PBI | 2022-04-18 | 81 | 2 | 75 | 69.33 | 66.72 |  |  | yes | yes |
| PBI | 2022-06-08 | 58 | 2 | 56 | 48.21 | 59.82 |  |  |  | yes |
| PBI | 2022-06-12 | 56 | 5 | 51 | 62.75 | 58.25 |  |  |  | yes |
| PBI | 2022-06-14 | 54 | 1 | 53 | 64.15 | 52.94 |  |  |  | yes |
| PBI | 2022-06-16 | 56 | 9 | 45 | 53.33 | 64.04 |  |  |  | yes |
| PBI | 2022-06-22 | 53 | 6 | 47 | 29.79 | 80.79 |  |  |  | yes |
| PDX | 2019-02-09 | 166 | 25 | 141 | 57.45 | 59.27 |  |  |  | yes |
| PDX | 2021-12-26 | 157 | 24 | 132 | 58.33 | 55.17 |  |  |  | yes |
| PDX | 2021-12-28 | 142 | 17 | 125 | 68.00 | 61.88 |  |  | yes | yes |
| PDX | 2022-04-11 | 175 | 14 | 161 | 57.14 | 52.49 |  |  |  | yes |
| PHL | 2019-02-01 | 409 | 4 | 404 | 66.34 | 45.10 |  |  | yes |  |
| PHL | 2019-02-11 | 408 | 11 | 393 | 69.21 | 34.80 |  |  | yes |  |
| PHL | 2019-04-26 | 455 | 72 | 379 | 56.46 | 51.18 |  |  |  | yes |
| PHL | 2019-06-20 | 476 | 66 | 408 | 57.11 | 55.74 |  |  |  | yes |
| PHL | 2019-07-06 | 403 | 96 | 302 | 45.36 | 51.43 |  |  |  | yes |
| PHL | 2019-07-11 | 489 | 156 | 333 | 59.76 | 69.43 |  |  |  | yes |
| PHL | 2019-08-07 | 471 | 129 | 339 | 50.74 | 62.94 |  |  |  | yes |
| PHL | 2021-07-01 | 366 | 35 | 329 | 63.22 | 51.86 |  |  |  | yes |
| PHL | 2021-09-23 | 350 | 65 | 285 | 68.07 | 77.75 |  |  | yes | yes |
| PHL | 2022-01-29 | 229 | 161 | 68 | 66.18 | 69.24 |  |  | yes | yes |
| PHL | 2022-02-13 | 282 | 4 | 277 | 70.04 | 47.20 |  |  | yes |  |
| PHL | 2022-06-12 | 309 | 4 | 303 | 73.93 | 60.39 |  |  | yes | yes |
| PHL | 2022-06-16 | 306 | 32 | 272 | 81.62 | 75.90 |  |  | yes | yes |
| PIT | 2019-02-20 | 138 | 21 | 117 | 54.70 | 52.63 |  |  |  | yes |
| PIT | 2021-06-21 | 111 | 1 | 110 | 37.27 | 52.60 |  |  |  | yes |
| PIT | 2021-08-12 | 114 | 5 | 109 | 47.71 | 75.25 |  |  |  | yes |
| PIT | 2022-02-04 | 116 | 47 | 69 | 88.41 | 72.83 |  |  | yes | yes |
| PIT | 2022-03-12 | 96 | 15 | 81 | 83.95 | 76.73 |  |  | yes | yes |
| PIT | 2022-07-25 | 118 | 8 | 108 | 63.89 | 53.99 |  |  |  | yes |
| RDU | 2021-11-12 | 165 | 25 | 139 | 58.99 | 86.06 |  |  |  | yes |
| RDU | 2022-01-03 | 152 | 25 | 127 | 68.50 | 62.39 |  |  | yes | yes |
| RDU | 2022-01-16 | 137 | 98 | 39 | 58.97 | 53.15 |  |  |  | yes |
| RDU | 2022-06-16 | 160 | 30 | 130 | 53.85 | 88.69 |  |  |  | yes |
| RIC | 2019-07-18 | 88 | 8 | 80 | 48.75 | 53.23 |  |  |  | yes |
| RIC | 2019-11-12 | 85 | 2 | 83 | 43.37 | 54.41 |  |  |  | yes |
| RIC | 2022-01-03 | 70 | 29 | 41 | 82.93 | 131.10 |  |  | yes | yes |
| RIC | 2022-01-04 | 62 | 5 | 57 | 68.42 | 66.44 |  |  | yes | yes |
| RIC | 2022-02-02 | 57 | 3 | 54 | 22.22 | 50.85 |  |  |  | yes |
| RIC | 2022-03-12 | 56 | 2 | 54 | 57.41 | 86.50 |  |  |  | yes |
| RIC | 2022-06-12 | 68 | 7 | 59 | 57.63 | 51.58 |  |  |  | yes |
| RIC | 2022-06-16 | 72 | 13 | 58 | 51.72 | 74.41 |  |  |  | yes |
| RNO | 2019-01-06 | 63 | 2 | 61 | 44.26 | 66.51 |  |  |  | yes |
| RNO | 2019-02-17 | 62 | 0 | 62 | 67.74 | 58.23 |  |  | yes | yes |
| RNO | 2019-02-21 | 64 | 6 | 58 | 65.52 | 36.19 |  |  | yes |  |
| RNO | 2019-02-26 | 59 | 30 | 29 | 27.59 | 70.66 |  |  |  | yes |
| RNO | 2021-12-14 | 41 | 7 | 34 | 70.59 | 45.65 |  |  | yes |  |
| RNO | 2021-12-26 | 57 | 21 | 36 | 55.56 | 54.67 |  |  |  | yes |
| RNO | 2021-12-27 | 59 | 7 | 52 | 71.15 | 83.15 |  |  | yes | yes |
| RNO | 2021-12-29 | 57 | 3 | 54 | 55.56 | 53.56 |  |  |  | yes |
| RNO | 2022-01-04 | 47 | 7 | 40 | 60.00 | 100.38 |  |  |  | yes |
| RSW | 2019-04-19 | 117 | 23 | 94 | 61.70 | 165.95 |  |  |  | yes |
| RSW | 2019-05-09 | 77 | 0 | 77 | 33.77 | 54.13 |  |  |  | yes |
| RSW | 2021-10-08 | 92 | 7 | 85 | 56.47 | 102.42 |  |  |  | yes |
| RSW | 2021-12-30 | 165 | 15 | 150 | 68.00 | 59.57 |  |  | yes | yes |
| RSW | 2022-01-02 | 168 | 20 | 148 | 62.84 | 52.83 |  |  |  | yes |
| RSW | 2022-01-03 | 162 | 16 | 146 | 57.53 | 50.55 |  |  |  | yes |
| RSW | 2022-03-12 | 183 | 48 | 135 | 74.07 | 96.65 |  |  | yes | yes |
| RSW | 2022-03-13 | 161 | 20 | 141 | 51.06 | 57.26 |  |  |  | yes |
| RSW | 2022-03-19 | 186 | 5 | 180 | 68.89 | 52.70 |  |  | yes | yes |
| RSW | 2022-04-01 | 161 | 17 | 144 | 67.36 | 72.45 |  |  | yes | yes |
| RSW | 2022-04-02 | 185 | 85 | 100 | 78.00 | 159.10 |  |  | yes | yes |
| RSW | 2022-04-07 | 141 | 26 | 112 | 64.29 | 51.04 |  |  |  | yes |
| SAN | 2019-12-26 | 281 | 5 | 276 | 70.65 | 51.91 |  |  | yes | yes |
| SAT | 2019-04-07 | 125 | 5 | 120 | 52.50 | 54.98 |  |  |  | yes |
| SAT | 2022-02-03 | 89 | 63 | 26 | 84.62 | 89.46 |  |  | yes | yes |
| SAT | 2022-04-25 | 96 | 4 | 92 | 51.09 | 58.74 |  |  |  | yes |
| SAV | 2019-02-12 | 40 | 13 | 26 | 46.15 | 52.81 |  |  |  | yes |
| SAV | 2019-04-14 | 56 | 2 | 50 | 50.00 | 52.72 |  |  |  | yes |
| SAV | 2019-06-09 | 61 | 4 | 56 | 57.14 | 55.12 |  |  |  | yes |
| SAV | 2019-07-22 | 60 | 3 | 57 | 22.81 | 70.77 |  |  |  | yes |
| SAV | 2019-09-05 | 55 | 49 | 6 | 33.33 | 81.83 |  | yes |  | yes |
| SAV | 2021-10-16 | 53 | 1 | 51 | 9.80 | 50.90 |  |  |  | yes |
| SAV | 2022-01-02 | 53 | 7 | 46 | 45.65 | 56.48 |  |  |  | yes |
| SAV | 2022-03-21 | 52 | 2 | 50 | 26.00 | 57.82 |  |  |  | yes |
| SAV | 2022-06-16 | 60 | 12 | 46 | 41.30 | 60.91 |  |  |  | yes |
| SDF | 2019-04-14 | 81 | 5 | 75 | 46.67 | 59.67 |  |  |  | yes |
| SDF | 2019-07-18 | 86 | 8 | 77 | 33.77 | 58.18 |  |  |  | yes |
| SDF | 2019-10-31 | 75 | 6 | 68 | 42.65 | 51.12 |  |  |  | yes |
| SDF | 2022-01-28 | 68 | 8 | 59 | 44.07 | 56.19 |  |  |  | yes |
| SDF | 2022-02-03 | 72 | 68 | 4 | 50.00 | 39.50 |  | yes |  |  |
| SDF | 2022-02-04 | 69 | 31 | 38 | 52.63 | 50.71 |  |  |  | yes |
| SEA | 2019-02-04 | 511 | 120 | 390 | 93.08 | 118.63 |  |  | yes | yes |
| SEA | 2019-02-08 | 511 | 112 | 398 | 53.52 | 67.28 |  |  |  | yes |
| SEA | 2019-02-09 | 415 | 113 | 301 | 81.06 | 79.42 |  |  | yes | yes |
| SEA | 2019-02-11 | 514 | 200 | 310 | 76.13 | 100.19 |  |  | yes | yes |
| SEA | 2021-12-26 | 435 | 211 | 223 | 95.52 | 178.95 |  |  | yes | yes |
| SEA | 2021-12-27 | 446 | 155 | 291 | 88.66 | 98.09 |  |  | yes | yes |
| SEA | 2021-12-28 | 416 | 124 | 288 | 88.89 | 94.47 |  |  | yes | yes |
| SEA | 2021-12-30 | 447 | 157 | 289 | 83.39 | 59.41 |  |  | yes | yes |
| SEA | 2022-04-22 | 486 | 26 | 460 | 46.96 | 51.29 |  |  |  | yes |
| SFO | 2019-01-05 | 452 | 50 | 401 | 61.85 | 65.87 |  |  |  | yes |
| SFO | 2019-01-06 | 487 | 116 | 370 | 64.32 | 82.05 |  |  |  | yes |
| SFO | 2019-01-16 | 464 | 97 | 365 | 66.85 | 72.01 |  |  | yes | yes |
| SFO | 2019-02-13 | 465 | 100 | 364 | 59.07 | 59.21 |  |  |  | yes |
| SFO | 2019-03-22 | 509 | 51 | 457 | 57.11 | 53.33 |  |  |  | yes |
| SFO | 2019-11-30 | 479 | 49 | 429 | 60.14 | 52.37 |  |  |  | yes |
| SFO | 2019-12-01 | 499 | 90 | 409 | 60.39 | 78.59 |  |  |  | yes |
| SFO | 2019-12-02 | 498 | 69 | 428 | 63.08 | 75.44 |  |  |  | yes |
| SFO | 2021-10-24 | 344 | 32 | 310 | 69.03 | 66.79 |  |  | yes | yes |
| SJU | 2019-01-25 | 72 | 0 | 72 | 43.06 | 52.97 |  |  |  | yes |
| SJU | 2019-04-20 | 81 | 9 | 72 | 50.00 | 58.08 |  |  |  | yes |
| SJU | 2019-05-14 | 65 | 0 | 65 | 47.69 | 51.66 |  |  |  | yes |
| SJU | 2019-07-23 | 81 | 1 | 79 | 43.04 | 53.30 |  |  |  | yes |
| SJU | 2019-09-02 | 72 | 19 | 52 | 42.31 | 61.04 |  |  |  | yes |
| SJU | 2021-09-24 | 72 | 3 | 69 | 43.48 | 51.90 |  |  |  | yes |
| SJU | 2022-01-03 | 96 | 10 | 85 | 49.41 | 53.58 |  |  |  | yes |
| SJU | 2022-03-12 | 94 | 5 | 89 | 57.30 | 86.60 |  |  |  | yes |
| SJU | 2022-03-13 | 81 | 7 | 74 | 51.35 | 66.62 |  |  |  | yes |
| SJU | 2022-04-02 | 98 | 14 | 82 | 60.98 | 55.82 |  |  |  | yes |
| SJU | 2022-06-05 | 82 | 0 | 82 | 20.73 | 55.29 |  |  |  | yes |
| SLC | 2019-01-21 | 329 | 3 | 324 | 60.80 | 58.42 |  |  |  | yes |
| SLC | 2019-12-04 | 324 | 11 | 311 | 58.20 | 55.76 |  |  |  | yes |
| SLC | 2021-12-15 | 294 | 13 | 280 | 84.29 | 119.14 |  |  | yes | yes |
| SLC | 2021-12-26 | 327 | 49 | 278 | 76.62 | 79.67 |  |  | yes | yes |
| SLC | 2021-12-27 | 328 | 39 | 288 | 61.81 | 76.77 |  |  |  | yes |
| SLC | 2021-12-28 | 325 | 15 | 309 | 67.31 | 61.19 |  |  | yes | yes |
| SLC | 2022-03-06 | 307 | 1 | 305 | 66.56 | 46.17 |  |  | yes |  |
| SMF | 2019-12-22 | 160 | 11 | 149 | 69.13 | 75.41 |  |  | yes | yes |
| SNA | 2021-12-06 | 124 | 6 | 118 | 63.56 | 56.49 |  |  |  | yes |
| STL | 2019-02-10 | 187 | 55 | 132 | 62.12 | 62.11 |  |  |  | yes |
| STL | 2019-11-11 | 218 | 9 | 208 | 71.15 | 67.20 |  |  | yes | yes |
| STL | 2019-12-16 | 213 | 27 | 185 | 75.68 | 46.78 |  |  | yes |  |
| STL | 2021-08-12 | 164 | 8 | 155 | 43.87 | 57.83 |  |  |  | yes |
| STL | 2022-01-02 | 171 | 18 | 153 | 68.63 | 42.22 |  |  | yes |  |
| STL | 2022-02-02 | 155 | 138 | 17 | 76.47 | 55.59 |  |  | yes | yes |
| STL | 2022-05-21 | 133 | 2 | 131 | 73.28 | 56.18 |  |  | yes | yes |
| STL | 2022-07-26 | 183 | 45 | 138 | 63.77 | 77.58 |  |  |  | yes |
| TPA | 2019-04-19 | 236 | 50 | 185 | 58.38 | 92.61 |  |  |  | yes |
| TPA | 2019-05-13 | 213 | 25 | 188 | 50.53 | 56.26 |  |  |  | yes |
| TPA | 2021-06-24 | 185 | 1 | 183 | 38.25 | 58.42 |  |  |  | yes |
| TPA | 2021-07-03 | 222 | 1 | 220 | 71.82 | 56.03 |  |  | yes | yes |
| TPA | 2021-07-12 | 186 | 4 | 181 | 41.44 | 52.40 |  |  |  | yes |
| TPA | 2021-10-08 | 187 | 24 | 163 | 61.35 | 72.20 |  |  |  | yes |
| TPA | 2022-03-10 | 247 | 9 | 238 | 65.55 | 70.10 |  |  | yes | yes |
| TPA | 2022-03-12 | 262 | 30 | 232 | 69.83 | 82.39 |  |  | yes | yes |
| TPA | 2022-04-01 | 246 | 26 | 220 | 59.09 | 55.03 |  |  |  | yes |
| TPA | 2022-04-02 | 262 | 115 | 147 | 64.63 | 100.69 |  |  |  | yes |
| TPA | 2022-04-07 | 227 | 30 | 196 | 73.98 | 90.76 |  |  | yes | yes |
| TPA | 2022-04-30 | 218 | 7 | 210 | 47.14 | 61.12 |  |  |  | yes |
| TPA | 2022-06-10 | 182 | 11 | 169 | 55.03 | 53.27 |  |  |  | yes |
| TPA | 2022-06-11 | 206 | 13 | 193 | 52.33 | 53.88 |  |  |  | yes |
| TPA | 2022-07-16 | 203 | 2 | 201 | 49.25 | 53.77 |  |  |  | yes |
| TPA | 2022-07-23 | 203 | 9 | 191 | 42.93 | 50.87 |  |  |  | yes |
| TYS | 2019-01-29 | 46 | 1 | 45 | 48.89 | 56.71 |  |  |  | yes |
| TYS | 2019-04-09 | 54 | 1 | 53 | 39.62 | 50.98 |  |  |  | yes |
| TYS | 2019-10-28 | 60 | 4 | 56 | 39.29 | 53.79 |  |  |  | yes |
| TYS | 2021-10-14 | 56 | 2 | 53 | 52.83 | 62.87 |  |  |  | yes |
| TYS | 2022-01-03 | 49 | 11 | 37 | 64.86 | 45.27 |  |  | yes |  |
| TYS | 2022-01-05 | 37 | 11 | 26 | 42.31 | 52.54 |  |  |  | yes |
| TYS | 2022-01-16 | 45 | 12 | 33 | 51.52 | 78.58 |  |  |  | yes |
| TYS | 2022-01-17 | 46 | 5 | 41 | 68.29 | 65.10 |  |  | yes | yes |
| TYS | 2022-03-12 | 39 | 2 | 37 | 89.19 | 133.65 |  |  | yes | yes |

## 11c. Missing and unusual airport-days by year and month

File: eda_11c_by_month.csv

| Year and month | Airport-days (rows) | Outcome missing | 1 to 9 flights with a result | Share of operated departures arriving 15+ minutes late (%) extreme (over 64.84) | Average arrival delay (minutes, early arrivals negative) extreme (under -42.40 or over 50.48) | Any of the four | Fewer than 30 rows |
|---|---|---|---|---|---|---|---|
| 2019-01 | 2294 | 0 | 1 | 25 | 46 | 50 | no |
| 2019-02 | 2072 | 0 | 0 | 31 | 50 | 56 | no |
| 2019-03 | 2294 | 0 | 0 | 9 | 16 | 17 | no |
| 2019-04 | 2220 | 0 | 0 | 15 | 33 | 35 | no |
| 2019-05 | 2294 | 0 | 0 | 8 | 31 | 32 | no |
| 2019-06 | 2220 | 0 | 0 | 10 | 38 | 39 | no |
| 2019-07 | 2294 | 1 | 0 | 4 | 44 | 45 | no |
| 2019-08 | 2294 | 0 | 0 | 5 | 33 | 33 | no |
| 2019-09 | 2220 | 4 | 3 | 3 | 12 | 17 | no |
| 2019-10 | 2294 | 0 | 0 | 11 | 13 | 17 | no |
| 2019-11 | 2220 | 0 | 0 | 8 | 11 | 13 | no |
| 2019-12 | 2294 | 0 | 0 | 20 | 32 | 37 | no |
| 2021-06 | 2220 | 0 | 0 | 8 | 31 | 32 | no |
| 2021-07 | 2294 | 0 | 0 | 10 | 39 | 39 | no |
| 2021-08 | 2294 | 3 | 0 | 7 | 34 | 38 | no |
| 2021-09 | 2220 | 1 | 2 | 2 | 9 | 12 | no |
| 2021-10 | 2294 | 0 | 0 | 12 | 18 | 24 | no |
| 2021-11 | 2220 | 0 | 0 | 2 | 3 | 5 | no |
| 2021-12 | 2294 | 0 | 0 | 29 | 43 | 49 | no |
| 2022-01 | 2294 | 3 | 1 | 49 | 55 | 73 | no |
| 2022-02 | 2072 | 1 | 4 | 43 | 41 | 59 | no |
| 2022-03 | 2294 | 0 | 0 | 28 | 46 | 52 | no |
| 2022-04 | 2220 | 0 | 0 | 24 | 41 | 41 | no |
| 2022-05 | 2294 | 0 | 0 | 3 | 25 | 25 | no |
| 2022-06 | 2220 | 0 | 0 | 8 | 48 | 48 | no |
| 2022-07 | 2294 | 0 | 0 | 9 | 26 | 27 | no |

## 11d. Missing and unusual airport-days by origin airport

File: eda_11d_by_airport.csv

| Origin Airport | Airport-days (rows) | Outcome missing | 1 to 9 flights with a result | Share of operated departures arriving 15+ minutes late (%) extreme (over 64.84) | Average arrival delay (minutes, early arrivals negative) extreme (under -42.40 or over 50.48) | Any of the four | Fewer than 30 rows |
|---|---|---|---|---|---|---|---|
| EWR | 791 | 0 | 1 | 17 | 58 | 61 | no |
| LGA | 791 | 1 | 0 | 23 | 45 | 49 | no |
| JFK | 791 | 0 | 0 | 9 | 35 | 35 | no |
| ORD | 791 | 0 | 0 | 18 | 34 | 35 | no |
| DAL | 791 | 1 | 0 | 23 | 21 | 35 | no |
| PBI | 791 | 2 | 0 | 8 | 31 | 34 | no |
| DEN | 791 | 0 | 0 | 15 | 23 | 27 | no |
| DFW | 791 | 0 | 0 | 17 | 24 | 26 | no |
| MCO | 791 | 1 | 0 | 7 | 24 | 26 | no |
| MDW | 791 | 0 | 0 | 16 | 17 | 23 | no |
| BOS | 791 | 1 | 0 | 14 | 22 | 23 | no |
| GRR | 791 | 0 | 0 | 14 | 22 | 23 | no |
| IAH | 791 | 0 | 0 | 15 | 23 | 23 | no |
| IAD | 791 | 0 | 0 | 5 | 21 | 21 | no |
| BUF | 791 | 0 | 1 | 8 | 20 | 21 | no |
| MIA | 791 | 0 | 0 | 6 | 20 | 20 | no |
| FLL | 791 | 0 | 0 | 6 | 20 | 20 | no |
| DCA | 791 | 0 | 0 | 6 | 18 | 18 | no |
| MSP | 791 | 0 | 0 | 14 | 14 | 17 | no |
| TPA | 791 | 0 | 0 | 4 | 16 | 16 | no |
| HOU | 791 | 0 | 0 | 10 | 10 | 15 | no |
| OKC | 791 | 0 | 0 | 6 | 11 | 14 | no |
| PHL | 791 | 0 | 0 | 7 | 10 | 13 | no |
| CLT | 791 | 0 | 0 | 3 | 12 | 13 | no |
| BDL | 791 | 1 | 0 | 4 | 10 | 13 | no |
| BWI | 791 | 0 | 0 | 7 | 12 | 13 | no |
| GEG | 791 | 0 | 0 | 7 | 9 | 12 | no |
| RSW | 791 | 0 | 0 | 5 | 12 | 12 | no |
| ORF | 791 | 0 | 1 | 1 | 11 | 11 | no |
| SJU | 791 | 0 | 0 | 0 | 11 | 11 | no |
| MSY | 791 | 5 | 2 | 2 | 4 | 11 | no |
| MEM | 791 | 0 | 1 | 2 | 9 | 10 | no |
| SFO | 791 | 0 | 0 | 2 | 9 | 9 | no |
| MKE | 791 | 0 | 0 | 5 | 8 | 9 | no |
| SEA | 791 | 0 | 0 | 7 | 9 | 9 | no |
| RNO | 791 | 0 | 0 | 4 | 7 | 9 | no |
| SAV | 791 | 0 | 1 | 0 | 9 | 9 | no |
| TYS | 791 | 0 | 0 | 3 | 8 | 9 | no |
| DTW | 791 | 0 | 0 | 5 | 8 | 9 | no |
| CLE | 791 | 0 | 0 | 5 | 8 | 9 | no |
| ATL | 791 | 0 | 0 | 5 | 7 | 8 | no |
| STL | 791 | 0 | 0 | 5 | 6 | 8 | no |
| RIC | 791 | 0 | 0 | 2 | 8 | 8 | no |
| ELP | 791 | 0 | 0 | 0 | 8 | 8 | no |
| SLC | 791 | 0 | 0 | 4 | 6 | 7 | no |
| AUS | 791 | 0 | 0 | 2 | 7 | 7 | no |
| MCI | 791 | 0 | 0 | 3 | 5 | 7 | no |
| ANC | 791 | 0 | 0 | 2 | 5 | 6 | no |
| SDF | 791 | 0 | 1 | 0 | 5 | 6 | no |
| PIT | 791 | 0 | 0 | 2 | 6 | 6 | no |
| ABQ | 791 | 0 | 0 | 1 | 6 | 6 | no |
| CVG | 791 | 0 | 1 | 2 | 3 | 5 | no |
| CHS | 791 | 1 | 0 | 0 | 4 | 5 | no |
| CMH | 791 | 0 | 1 | 4 | 5 | 5 | no |
| LAS | 791 | 0 | 0 | 2 | 5 | 5 | no |
| JAX | 791 | 0 | 1 | 0 | 4 | 5 | no |
| IND | 791 | 0 | 0 | 3 | 1 | 4 | no |
| BOI | 791 | 0 | 0 | 3 | 4 | 4 | no |
| PDX | 791 | 0 | 0 | 1 | 4 | 4 | no |
| RDU | 791 | 0 | 0 | 1 | 4 | 4 | no |
| SAT | 791 | 0 | 0 | 1 | 3 | 3 | no |
| OGG | 791 | 0 | 0 | 1 | 2 | 3 | no |
| HNL | 791 | 0 | 0 | 2 | 2 | 3 | no |
| BNA | 791 | 0 | 0 | 2 | 3 | 3 | no |
| OMA | 791 | 0 | 0 | 1 | 2 | 3 | no |
| BUR | 791 | 0 | 0 | 1 | 3 | 3 | no |
| SAN | 791 | 0 | 0 | 1 | 1 | 1 | no |
| OAK | 791 | 0 | 0 | 1 | 0 | 1 | no |
| ONT | 791 | 0 | 0 | 0 | 1 | 1 | no |
| SMF | 791 | 0 | 0 | 1 | 1 | 1 | no |
| SNA | 791 | 0 | 0 | 0 | 1 | 1 | no |
| LAX | 791 | 0 | 0 | 0 | 1 | 1 | no |
| SJC | 791 | 0 | 0 | 0 | 0 | 0 | no |
| PHX | 791 | 0 | 0 | 0 | 0 | 0 | no |

## 11e. Averages with and without the unusual airport-days

File: eda_11e_with_and_without.csv

| Airport-days used | Airport-days counted | Share of operated departures arriving 15+ minutes late (%): mean | Share of operated departures arriving 15+ minutes late (%): median | Average arrival delay (minutes, early arrivals negative): mean | Average arrival delay (minutes, early arrivals negative): median | Fewer than 30 rows |
|---|---|---|---|---|---|---|
| All airport-days with an outcome | 58521 | 19.56 | 16.96 | 5.91 | 2.94 | no |
| Without days of 1 to 9 results | 58510 | 19.55 | 16.96 | 5.90 | 2.94 | no |
| Without extreme share late | 58138 | 19.19 | 16.90 | 5.44 | 2.87 | no |
| Without extreme average delay | 57703 | 18.98 | 16.81 | 4.97 | 2.79 | no |
| Without any of the three | 57619 | 18.91 | 16.79 | 4.91 | 2.78 | no |

## 12a. Correlation matrix

File: eda_12a_correlations.csv

| Variable | Share of operated departures arriving 15+ minutes late | Average arrival delay (minutes, early arrivals negative) | Bad day (30% or more of operated departures late) | Scheduled departures | 7-day average share late, ending 2 days before | Share late, 2 days before | Average arrival delay, 2 days before (minutes) | Share of departures cancelled, 2 days before | Day of Week | Month |
|---|---|---|---|---|---|---|---|---|---|---|
| Share of operated departures arriving 15+ minutes late | 1.00 | 0.89 | 0.77 | 0.11 | 0.39 | 0.31 | 0.25 | 0.12 | 0.04 | -0.08 |
| Average arrival delay (minutes, early arrivals negative) | 0.89 | 1.00 | 0.67 | 0.07 | 0.31 | 0.24 | 0.22 | 0.09 | 0.03 | -0.07 |
| Bad day (30% or more of operated departures late) | 0.77 | 0.67 | 1.00 | 0.07 | 0.30 | 0.24 | 0.19 | 0.10 | 0.03 | -0.06 |
| Scheduled departures | 0.11 | 0.07 | 0.07 | 1.00 | 0.14 | 0.09 | 0.05 | -0.01 | -0.02 | 0.01 |
| 7-day average share late, ending 2 days before | 0.39 | 0.31 | 0.30 | 0.14 | 1.00 | 0.61 | 0.51 | 0.27 | 0.00 | -0.17 |
| Share late, 2 days before | 0.31 | 0.24 | 0.24 | 0.09 | 0.61 | 1.00 | 0.89 | 0.43 | 0.05 | -0.09 |
| Average arrival delay, 2 days before (minutes) | 0.25 | 0.22 | 0.19 | 0.05 | 0.51 | 0.89 | 1.00 | 0.50 | 0.04 | -0.07 |
| Share of departures cancelled, 2 days before | 0.12 | 0.09 | 0.10 | -0.01 | 0.27 | 0.43 | 0.50 | 1.00 | -0.01 | -0.15 |
| Day of Week | 0.04 | 0.03 | 0.03 | -0.02 | 0.00 | 0.05 | 0.04 | -0.01 | 1.00 | -0.00 |
| Month | -0.08 | -0.07 | -0.06 | 0.01 | -0.17 | -0.09 | -0.07 | -0.15 | -0.00 | 1.00 |

## 12b. Airport-days behind each correlation

File: eda_12b_counts.csv

| Variable | Share of operated departures arriving 15+ minutes late | Average arrival delay (minutes, early arrivals negative) | Bad day (30% or more of operated departures late) | Scheduled departures | 7-day average share late, ending 2 days before | Share late, 2 days before | Average arrival delay, 2 days before (minutes) | Share of departures cancelled, 2 days before | Day of Week | Month |
|---|---|---|---|---|---|---|---|---|---|---|
| Share of operated departures arriving 15+ minutes late | 58521 | 58521 | 58521 | 58521 | 58456 | 58510 | 58510 | 58521 | 58521 | 58521 |
| Average arrival delay (minutes, early arrivals negative) | 58521 | 58521 | 58521 | 58521 | 58456 | 58510 | 58510 | 58521 | 58521 | 58521 |
| Bad day (30% or more of operated departures late) | 58521 | 58521 | 58521 | 58521 | 58456 | 58510 | 58510 | 58521 | 58521 | 58521 |
| Scheduled departures | 58521 | 58521 | 58521 | 58534 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 |
| 7-day average share late, ending 2 days before | 58456 | 58456 | 58456 | 58467 | 58467 | 58467 | 58467 | 58467 | 58467 | 58467 |
| Share late, 2 days before | 58510 | 58510 | 58510 | 58521 | 58467 | 58521 | 58521 | 58521 | 58521 | 58521 |
| Average arrival delay, 2 days before (minutes) | 58510 | 58510 | 58510 | 58521 | 58467 | 58521 | 58521 | 58521 | 58521 | 58521 |
| Share of departures cancelled, 2 days before | 58521 | 58521 | 58521 | 58534 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 |
| Day of Week | 58521 | 58521 | 58521 | 58534 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 |
| Month | 58521 | 58521 | 58521 | 58534 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 |

## 12c. Correlation matrix of all 15 numeric variables

File: eda_12c_all_numeric_correlations.csv

| Variable | Scheduled departures | Cancelled departures | Diverted departures | Departures with an arrival result | Share of operated departures arriving 15+ minutes late | Average arrival delay (minutes, early arrivals negative) | Share of scheduled departures cancelled | Bad day (30% or more of operated departures late) | 7-day average share late, ending 2 days before | Share late, 2 days before | Average arrival delay, 2 days before (minutes) | Share of departures cancelled, 2 days before | Year | Month | Day of Week |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Scheduled departures | 1.00 | 0.26 | 0.51 | 1.00 | 0.11 | 0.07 | -0.01 | 0.07 | 0.14 | 0.09 | 0.05 | -0.01 | -0.07 | 0.01 | -0.02 |
| Cancelled departures | 0.26 | 1.00 | 0.19 | 0.19 | 0.38 | 0.43 | 0.69 | 0.27 | 0.16 | 0.11 | 0.09 | 0.13 | 0.03 | -0.10 | 0.01 |
| Diverted departures | 0.51 | 0.19 | 1.00 | 0.50 | 0.20 | 0.17 | 0.04 | 0.14 | 0.13 | 0.08 | 0.06 | 0.00 | -0.05 | -0.02 | -0.00 |
| Departures with an arrival result | 1.00 | 0.19 | 0.50 | 1.00 | 0.08 | 0.03 | -0.06 | 0.05 | 0.13 | 0.08 | 0.04 | -0.02 | -0.08 | 0.02 | -0.02 |
| Share of operated departures arriving 15+ minutes late | 0.11 | 0.38 | 0.20 | 0.08 | 1.00 | 0.89 | 0.43 | 0.77 | 0.39 | 0.31 | 0.25 | 0.12 | 0.11 | -0.08 | 0.04 |
| Average arrival delay (minutes, early arrivals negative) | 0.07 | 0.43 | 0.17 | 0.03 | 0.89 | 1.00 | 0.50 | 0.67 | 0.31 | 0.24 | 0.22 | 0.09 | 0.07 | -0.07 | 0.03 |
| Share of scheduled departures cancelled | -0.01 | 0.69 | 0.04 | -0.06 | 0.43 | 0.50 | 1.00 | 0.33 | 0.16 | 0.12 | 0.10 | 0.23 | 0.09 | -0.15 | 0.02 |
| Bad day (30% or more of operated departures late) | 0.07 | 0.27 | 0.14 | 0.05 | 0.77 | 0.67 | 0.33 | 1.00 | 0.30 | 0.24 | 0.19 | 0.10 | 0.08 | -0.06 | 0.03 |
| 7-day average share late, ending 2 days before | 0.14 | 0.16 | 0.13 | 0.13 | 0.39 | 0.31 | 0.16 | 0.30 | 1.00 | 0.61 | 0.51 | 0.27 | 0.17 | -0.17 | 0.00 |
| Share late, 2 days before | 0.09 | 0.11 | 0.08 | 0.08 | 0.31 | 0.24 | 0.12 | 0.24 | 0.61 | 1.00 | 0.89 | 0.43 | 0.11 | -0.09 | 0.05 |
| Average arrival delay, 2 days before (minutes) | 0.05 | 0.09 | 0.06 | 0.04 | 0.25 | 0.22 | 0.10 | 0.19 | 0.51 | 0.89 | 1.00 | 0.50 | 0.08 | -0.07 | 0.04 |
| Share of departures cancelled, 2 days before | -0.01 | 0.13 | 0.00 | -0.02 | 0.12 | 0.09 | 0.23 | 0.10 | 0.27 | 0.43 | 0.50 | 1.00 | 0.09 | -0.15 | -0.01 |
| Year | -0.07 | 0.03 | -0.05 | -0.08 | 0.11 | 0.07 | 0.09 | 0.08 | 0.17 | 0.11 | 0.08 | 0.09 | 1.00 | -0.16 | 0.00 |
| Month | 0.01 | -0.10 | -0.02 | 0.02 | -0.08 | -0.07 | -0.15 | -0.06 | -0.17 | -0.09 | -0.07 | -0.15 | -0.16 | 1.00 | -0.00 |
| Day of Week | -0.02 | 0.01 | -0.00 | -0.02 | 0.04 | 0.03 | 0.02 | 0.03 | 0.00 | 0.05 | 0.04 | -0.01 | 0.00 | -0.00 | 1.00 |

## 12d. Airport-days behind each correlation in 12c

File: eda_12d_all_numeric_counts.csv

| Variable | Scheduled departures | Cancelled departures | Diverted departures | Departures with an arrival result | Share of operated departures arriving 15+ minutes late | Average arrival delay (minutes, early arrivals negative) | Share of scheduled departures cancelled | Bad day (30% or more of operated departures late) | 7-day average share late, ending 2 days before | Share late, 2 days before | Average arrival delay, 2 days before (minutes) | Share of departures cancelled, 2 days before | Year | Month | Day of Week |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Scheduled departures | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |
| Cancelled departures | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |
| Diverted departures | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |
| Departures with an arrival result | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |
| Share of operated departures arriving 15+ minutes late | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58456 | 58510 | 58510 | 58521 | 58521 | 58521 | 58521 |
| Average arrival delay (minutes, early arrivals negative) | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58456 | 58510 | 58510 | 58521 | 58521 | 58521 | 58521 |
| Share of scheduled departures cancelled | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |
| Bad day (30% or more of operated departures late) | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 | 58456 | 58510 | 58510 | 58521 | 58521 | 58521 | 58521 |
| 7-day average share late, ending 2 days before | 58467 | 58467 | 58467 | 58467 | 58456 | 58456 | 58467 | 58456 | 58467 | 58467 | 58467 | 58467 | 58467 | 58467 | 58467 |
| Share late, 2 days before | 58521 | 58521 | 58521 | 58521 | 58510 | 58510 | 58521 | 58510 | 58467 | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 |
| Average arrival delay, 2 days before (minutes) | 58521 | 58521 | 58521 | 58521 | 58510 | 58510 | 58521 | 58510 | 58467 | 58521 | 58521 | 58521 | 58521 | 58521 | 58521 |
| Share of departures cancelled, 2 days before | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |
| Year | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |
| Month | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |
| Day of Week | 58534 | 58534 | 58534 | 58534 | 58521 | 58521 | 58534 | 58521 | 58467 | 58521 | 58521 | 58534 | 58534 | 58534 | 58534 |

## 12e. Pairs with a correlation of 0.2 or more in absolute value, strongest first (29 of 105 pairs)

File: eda_12e_pairs_02.csv

| Variable | With | Correlation | Airport-days counted |
|---|---|---|---|
| Scheduled departures | Departures with an arrival result | 1.00 | 58534 |
| Share late, 2 days before | Average arrival delay, 2 days before (minutes) | 0.89 | 58521 |
| Share of operated departures arriving 15+ minutes late | Average arrival delay (minutes, early arrivals negative) | 0.89 | 58521 |
| Share of operated departures arriving 15+ minutes late | Bad day (30% or more of operated departures late) | 0.77 | 58521 |
| Cancelled departures | Share of scheduled departures cancelled | 0.69 | 58534 |
| Average arrival delay (minutes, early arrivals negative) | Bad day (30% or more of operated departures late) | 0.67 | 58521 |
| 7-day average share late, ending 2 days before | Share late, 2 days before | 0.61 | 58467 |
| 7-day average share late, ending 2 days before | Average arrival delay, 2 days before (minutes) | 0.51 | 58467 |
| Scheduled departures | Diverted departures | 0.51 | 58534 |
| Average arrival delay, 2 days before (minutes) | Share of departures cancelled, 2 days before | 0.50 | 58521 |
| Average arrival delay (minutes, early arrivals negative) | Share of scheduled departures cancelled | 0.50 | 58521 |
| Diverted departures | Departures with an arrival result | 0.50 | 58534 |
| Cancelled departures | Average arrival delay (minutes, early arrivals negative) | 0.43 | 58521 |
| Share late, 2 days before | Share of departures cancelled, 2 days before | 0.43 | 58521 |
| Share of operated departures arriving 15+ minutes late | Share of scheduled departures cancelled | 0.43 | 58521 |
| Share of operated departures arriving 15+ minutes late | 7-day average share late, ending 2 days before | 0.39 | 58456 |
| Cancelled departures | Share of operated departures arriving 15+ minutes late | 0.38 | 58521 |
| Share of scheduled departures cancelled | Bad day (30% or more of operated departures late) | 0.33 | 58521 |
| Share of operated departures arriving 15+ minutes late | Share late, 2 days before | 0.31 | 58510 |
| Average arrival delay (minutes, early arrivals negative) | 7-day average share late, ending 2 days before | 0.31 | 58456 |
| Bad day (30% or more of operated departures late) | 7-day average share late, ending 2 days before | 0.30 | 58456 |
| Cancelled departures | Bad day (30% or more of operated departures late) | 0.27 | 58521 |
| 7-day average share late, ending 2 days before | Share of departures cancelled, 2 days before | 0.27 | 58467 |
| Scheduled departures | Cancelled departures | 0.26 | 58534 |
| Share of operated departures arriving 15+ minutes late | Average arrival delay, 2 days before (minutes) | 0.25 | 58510 |
| Average arrival delay (minutes, early arrivals negative) | Share late, 2 days before | 0.24 | 58510 |
| Bad day (30% or more of operated departures late) | Share late, 2 days before | 0.24 | 58510 |
| Share of scheduled departures cancelled | Share of departures cancelled, 2 days before | 0.23 | 58534 |
| Average arrival delay (minutes, early arrivals negative) | Average arrival delay, 2 days before (minutes) | 0.22 | 58510 |
