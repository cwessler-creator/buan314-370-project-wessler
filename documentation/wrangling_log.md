# Wrangling Log

One row per step that changes rows or columns.

| Step | What changed | Why | Rows before | Rows after | Script |
|---|---|---|---|---|---|
| 1 | Appended the five yearly files (2018-2022) into data/processed/flights_all_years.parquet, keeping 10 of 62 columns: `FlightDate`, `Origin`, `Dest`, `Operating_Airline`, `Flight_Number_Operating_Airline`, `CRSDepTime`, `ArrDelay`, `ArrDel15`, `Cancelled`, `Diverted`. 52 columns left out; all rows kept. No values, types or blanks changed (846,183 blanks in each of `ArrDelay` and `ArrDel15`, before and after). | One table is needed across years; the 10 columns build the planned variables and identify the 7 repeated 2018 flights; leaving out the rest saves space. Approved by the analyst 2026-11-29. | 29,193,782 (2018: 5,689,512; 2019: 8,091,684; 2020: 5,022,397; 2021: 6,311,871; 2022: 4,078,318) | 29,193,782 | scripts/03_append_years.py |
