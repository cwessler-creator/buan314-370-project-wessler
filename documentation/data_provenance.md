# Data Provenance

To be completed in Part 4 (Prompts 4.1 and 4.2). Quote or link the publisher's page for every field; write UNVERIFIED where no support is found.

| Field | What is recorded | Supporting source (quote or address) |
|---|---|---|
| Source and publisher | | |
| Address and date | | |
| Version | | |
| License and citation | | |
| How obtained | Data files: downloaded by the analyst on 2026-11-27 (date as reported by the analyst) and placed in data/raw by hand; which download button was used is UNVERIFIED (not recorded). readme.html: downloaded 2026-11-28 with the download arrow beside readme.html on the Kaggle page, then moved to data/raw by hand. scripts/01_download_data.py confirmed all six match Kaggle version 4 and can download any that are missing, without a sign-in. | Size and checksum comparison in the table below |
| File facts | | |
| What it covers | | |
| Known limits | | |

<!-- BEGIN script 01 -->
## Files, sizes and checksums

Written by scripts/01_download_data.py. Checked: 2026-11-28 15:58:28 -0700.

- Landing page: https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022 (dataset version 4)
- Data dictionary: https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/readme.html?datasetVersionNumber=4
- No sign-in is needed. Kaggle serves the parquet files zipped; the script unzips them.

| File | Address | Size (bytes) | SHA-256 | Match with Kaggle | File's own modified time | Last run |
|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2018.parquet?datasetVersionNumber=4 | 225,777,898 | `03f9bfe09747752be2d1a170df4e7bf8c8be137dffcb3f4c7d43ac485782aa85` | size and CRC32 `4b37b11d` match | 2022-10-07 17:54 | already present, not downloaded |
| Combined_Flights_2019.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2019.parquet?datasetVersionNumber=4 | 308,671,315 | `907ac5cc345dfa13dd3d66c4701cddefa664d4950c6b0c711c0ca90f1b27f96a` | size and CRC32 `f2f88c83` match | 2022-10-07 17:54 | already present, not downloaded |
| Combined_Flights_2020.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2020.parquet?datasetVersionNumber=4 | 183,133,540 | `8a395b1f7efb3ce9abcb65005954ab4cbc6b2a3cc2e3c0e9a5561d627dd1b7d7` | size and CRC32 `6db1f7f1` match | 2022-10-07 17:54 | already present, not downloaded |
| Combined_Flights_2021.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2021.parquet?datasetVersionNumber=4 | 243,000,818 | `0657ee63515ad12ef7781ecd9a16365e557d89fc11a530724d09bf407d523bc2` | size and CRC32 `71309fc1` match | 2022-10-07 17:54 | already present, not downloaded |
| Combined_Flights_2022.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2022.parquet?datasetVersionNumber=4 | 149,648,506 | `89eac402d3d9b454c88597ed2b6fca1d8169738f698871ad7b20ad9fb5ca554f` | size and CRC32 `77803c6f` match | 2022-10-07 17:54 | already present, not downloaded |
| readme.html | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/readme.html?datasetVersionNumber=4 | 14,287 | `fad3cdaf98c18df228c8ff851ca586f93e235cc40fadb962e040181c3d0f3982` | size and MD5 `51d6a88121f9b07073c85c9ac1f2e261` match | 2026-11-28 15:51 | already present, not downloaded |

## Rows and columns

Kaggle prints no total row count. The comparison is the sum of the 50 `FlightDate` histogram counts shown on the Kaggle page for each year's CSV file (read 2026-11-28). Column counts include the leftover index `__index_level_0__`.

| File | Rows in file | Kaggle page (CSV histogram sum) | Difference | Columns |
|---|---|---|---|---|
| Combined_Flights_2018.parquet | 5,689,512 | 5,689,512 | 0 | 62 |
| Combined_Flights_2019.parquet | 8,091,684 | 8,091,684 | 0 | 62 |
| Combined_Flights_2020.parquet | 5,022,397 | 5,022,397 | 0 | 62 |
| Combined_Flights_2021.parquet | 6,311,871 | 6,311,871 | 0 | 62 |
| Combined_Flights_2022.parquet | 4,078,318 | 4,078,318 | 0 | 62 |
| Total | 29,193,782 | 29,193,782 | 0 | |
<!-- END script 01 -->
