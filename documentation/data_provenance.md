# Data Provenance

Pages read 2026-11-28. Text in double quotation marks is copied from the page named beside it. UNVERIFIED means no supporting sentence was found on the pages read. "Measured" means counted from the files, not stated by a publisher.

The data have two publishers: BTS (the U.S. Bureau of Transportation Statistics) published the original table, and Rob Mulla re-uploaded a processed copy to Kaggle. The project uses the Kaggle copy. The analyst rechecked the Kaggle page (K1) on 2026-11-30: license, DOI, citations, sources, coverage and background read the same as recorded here.

## Pages cited

| Code | Page |
|---|---|
| K1 | Kaggle landing page (Data Card and Metadata sections): https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022 |
| K2 | Kaggle machine-readable metadata for the same dataset: https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022/croissant/download |
| K3 | Kaggle discussion "Processed data", replies by the uploader: https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022/discussion/364758 |
| K4 | Kaggle discussion "Question regarding column descriptions", reply by the uploader: https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022/discussion/359221 |
| K5 | Uploader's preparation notebook, linked in K3: https://github.com/RobMulla/twitch-stream-projects/blob/main/050-flights/DataPrep.ipynb |
| K6 | Data dictionary in this project: data/raw/readme.html |
| C1 | CC0 1.0 deed, linked from K2: https://creativecommons.org/publicdomain/zero/1.0/ |
| B1 | BTS TranStats database profile: https://www.transtats.bts.gov/DatabaseInfo.asp?QO_VQ=EFD |
| B2 | BTS TranStats table list: https://www.transtats.bts.gov/Tables.asp?QO_VQ=EFD |
| B3 | BTS TranStats table profile: https://www.transtats.bts.gov/TableInfo.asp?gnoyr_VQ=FGK&QO_fu146_anzr=b0-gvzr&V0s1_b0yB=D |
| B4 | BTS TranStats field list: https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=FGK |
| B5 | BTS Technical Directive 27 (2018): https://www.bts.gov/topics/airlines-and-airports/%E2%80%A2-number-27-technical-directive-time-reporting-effective-jan-1-2018 |
| B6 | BTS Technical Directive 31 (2019): https://www.bts.gov/topics/airlines-and-airports/number-31-technical-directive-time-reporting-effective-jan-1-2019 |
| B7 | BTS Technical Directive 33 (2020): https://www.bts.gov/topics/airlines-and-airports/number-33-time-reporting-carriers-effective-jan-1-2020 |
| B8 | BTS Technical Directive 34 (2021): https://www.bts.gov/topics/airlines-and-airports/number-34-time-reporting-carriers-effective-jan-1-2021 |
| B9 | BTS Technical Directive 36 (2022): https://www.bts.gov/topics/airlines-and-airports/number-36-reporting-air-carriers-calendar-year-2022 |
| B10 | BTS, Understanding the Reporting of Causes of Flight Delays and Cancellations: https://www.bts.gov/topics/airlines-and-airports/understanding-reporting-causes-flight-delays-and-cancellations |

## Required fields

| Field | What is recorded | Supporting source (quote or address) |
|---|---|---|
| Source and publisher: name | "Flight Status Prediction" on Kaggle, uploaded by Rob Mulla | K2: name "Flight Status Prediction", creator "Rob Mulla" |
| Source and publisher: original table | Marketing Carrier On-Time Performance (Beginning January 2018), in the TranStats "On-Time" database | K1 and K6: "extracted from the Marketing Carrier On-Time Performance (Beginning January 2018) data table of the "On-Time" database from the TranStats data library." K1, Provenance, Sources gives the BTS download page for that table. |
| Source and publisher: collector | Office of Airline Information, Bureau of Transportation Statistics | B1: "The data is collected by the Office of Airline Information, Bureau of Transportation Statistics (BTS)." |
| Address and date | Page and file addresses are in the generated section below. Data files downloaded 2026-11-27 at 11:52 AM; readme.html 2026-11-28 15:51. | Date and time: data files as reported by the analyst on 2026-11-30; readme.html from the file's modified time. Not publisher statements. |
| Version: Kaggle | Version 4, modified 2022-10-07, first published 2022-10-07; expected update frequency annually, last updated "4 years ago" | K2: version "4", dateModified "2022-10-07T16:28:11.227", datePublished "2022-10-07T02:20:33.4005038" |
| Version: BTS release used | UNVERIFIED: no page read says which BTS release, or which download date, the uploader used | B3 shows only the current state of the BTS table: "Latest Available Data September, 2026" |
| License: Kaggle copy | CC0: Public Domain | K2: license "CC0: Public Domain". C1: "You can copy, modify, distribute and perform the work, even for commercial purposes, all without asking permission." |
| License: original BTS table | UNVERIFIED: no terms of use for this table on B1-B4 | None found |
| Citation requested | UNVERIFIED: neither publisher's pages request or give a citation form. K1's Metadata shows "-" under DOI and a dash under Citations. | K1, DOI Citation and Provenance sections; none found on B1-B4 |
| How obtained | Data files: downloaded by the analyst on 2026-11-27, one file at a time, from the files listed under Data Explorer at https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022, and placed in data/raw by hand (as reported by the analyst). Both CSV and parquet versions of each file were offered; the analyst chose parquet. readme.html: downloaded 2026-11-28 with the download arrow beside readme.html on the Kaggle page, then moved to data/raw by hand. scripts/01_download_data.py confirmed all six match Kaggle version 4 and can download any that are missing, without a sign-in. | Size and checksum comparison in the generated section below |
| File facts | Names, sizes, SHA-256 checksums, rows and columns are in the generated section below | Generated section below; K1 "Version 4 (25.78 GB)" is the whole dataset, of which six files are used |
| What it covers: one row | One scheduled nonstop flight on one date | B2: "Use Download for individual flight data." B5 and B6, definition (5): "'Flight operation' means a specific operation of a given flight on a given day" |
| What it covers: population | Nonstop domestic passenger flights reported by qualifying U.S. carriers and their code-share partners | B1: "US certified air carriers that account for at least half of one percent of domestic scheduled passenger revenues." B2: "on-time arrival and departure data for non-stop domestic flights". B5 and B6, section II.4, include code-share partner flights "marketed under only one U.S. carrier's (the reporting carrier's) code". B10: "In 2018, BTS began collecting on-time data on marketing carrier networks, which include mainline carriers and branded code share partners." |
| What it covers: place | U.S. domestic | B5 and B6, definition (2): "within or between the 50 states of the United States, the District of Columbia, the Commonwealth of Puerto Rico and the U.S. Virgin Islands, and the territories and possessions of the United States. Transborder operations are not included." CONFLICT: K1, Coverage says "Worldwide". |
| What it covers: period | 2018-01-01 to 2022-07-31 (measured) | CONFLICT: K1, Coverage says 12/31/2017 to 09/30/2022; the files end 2022-07-31 |
| What it covers: how collected | Carriers file a monthly report to BTS | B5: "Each reporting air carrier will file Form 234 for each calendar month." B5 and B6: "The scheduled flight performance data are filed electronically." |
| What it covers: how the Kaggle copy was made | Monthly BTS files were combined by year, a set of columns kept, and `Airline` added from a separate code list | K5: the notebook uses `pd.concat`, then `df[KEEP_COLS]`, and maps `Operating_Airline` through `airlines.csv` from the `beanumber/airlines` GitHub repository. K1: "These files also have filtered out columns that are mostly null in the original dataset." |
| Known limits: carriers missing | Carriers below the revenue threshold are not required to report | B5, B6: the share of domestic scheduled-service passenger revenues must "exceed half of one percent" (section II.1). Smaller carriers "may voluntarily become a reporting carrier" (section II.5). |
| Known limits: airports | Data must be submitted for large, medium, small and non-hub airports | B5 and B6, section II.3: "those large, medium, small, or non-hub airports as defined in 49 U.S.C. 47102" (B6 says "and" in place of "or") |
| Known limits: carrier list changes by year | Number of carriers required to report: 18 (2018), 17 (2019), 16 plus 1 voluntary (2020), 17 (2021), 17 (2022) | B5: "there are 18 air carriers". B6: "there are 17 air carriers". B7: "sixteen air carriers" and "one carrier that reports voluntarily (ExpressJet Airlines)". B8 and B9: "seventeen air carriers" |
| Known limits: change in definitions | The threshold fell from 1 to 0.5 percent and more airports became reportable for flights on or after 2018-01-01, the first day in these files. No change inside 2018-2022 was found on the pages read; that no change occurred is UNVERIFIED. | B1: "In 2018 the percent changed from one percent to half of one percent." B6: "All other reporting directions remain unchanged from those provided in Technical Reporting Directive #27." B7 and B8 refer to Directive 31 as effective January 1, 2019; B9 also refers to Directive 31. |
| Known limits: diverted and cancelled flights | `ArrDelay` is null for diverted flights. Measured: null for cancelled and diverted flights (2.90% of 29,193,782 rows, from project notes). | K6 and B4: "The ArrDelay column remains NULL for all diverted flights." |
| Known limits: cause-of-delay columns | `CarrierDelay`, `WeatherDelay`, `NASDelay`, `SecurityDelay` and `LateAircraftDelay` are described in K6 but are not in the files used | K5, KEEP_COLS does not list them; K4: the uploader says columns with many missing values were filtered out |
| Known limits: `Duplicate` flag | Described in K6 but not in the files used, so flagged flights cannot be identified | K6 and B4: "Duplicate flag marked Y if the flight is swapped based on Form-3A data". K5: commented out of KEEP_COLS |
| Known limits: removal of duplicates | CONFLICT, so UNVERIFIED: K3 says duplicates were dropped, but K5 has no duplicate-removal step | K3, uploader's reply; K5, whole notebook |
| Known limits: 2018 volume | UNVERIFIED: no page read explains why January-August 2018 hold 46-72% of the flights in the same 2019 months (from project notes) | None found |
| Known limits: carrier codes | Codes and names can be reused by different airlines | B2: "Over time both the code and the name of a carrier may change and the same code or name may be assumed by a different airline." |
| Known limits: airport codes | Codes can change or be reused; BTS advises the airport ID for analysis across years. The project groups by `Origin` (a code). | K6 and B4: "Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused." |
| Known limits: undocumented columns | `Airline` and `__index_level_0__` are not defined in K6 (UNDOCUMENTED). K5 shows how `Airline` was made. | K6, whole record layout; K5 |

## Suggested citations

APA style (7th edition), chosen by the analyst. The publishers' preferred form is still UNVERIFIED (see "Citation requested"). Facts come from the fields above; the BTS table shows no publication date on the pages read, so it uses "n.d."

- Kaggle copy: Mulla, R. (2022). *Flight Status Prediction* (Version 4) [Data set]. Kaggle. https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022
  - In text: (Mulla, 2022)
- Original table: Bureau of Transportation Statistics. (n.d.). *Marketing Carrier On-Time Performance (Beginning January 2018)* [Data set]. U.S. Department of Transportation. Retrieved November 28, 2026, from https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=FGK
  - In text: (Bureau of Transportation Statistics, n.d.)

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
