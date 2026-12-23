# DPWH Infrastructure ETL & Dashboard (`ADBMS_DS3A_Final-Project`)

A Bronze-to-Silver ETL pipeline and interactive Streamlit dashboard for DPWH infrastructure project data, built with Python, DuckDB SQL, and Parquet (no Pandas).

## TeamCute
- Kirsten Roise Moog
- Khassandra Louise Jayme
- Eleah Jaizel Cabili

## Project Structure
- `extract.py` — Extracts raw DPWH transparency data and saves it as `bronze.parquet`.
- `transform.py` — Cleans the raw data using DuckDB SQL (`SELECT DISTINCT`, `SPLIT_PART`, `TRIM`, `COALESCE`) and writes `silver.parquet` (248,220 rows).
- `streamlit.py` — Interactive dashboard querying `silver.parquet` directly with DuckDB SQL and dictionary-based Streamlit charts.
- `bronze.parquet` — Raw extracted dataset.
- `silver.parquet` — Cleaned dataset powering the dashboard.

## ETL Process Documentation

### 1. Extract (Bronze Layer)
- Source data is loaded from the DPWH transparency dataset (`dpwh_transparency_data.csv`).
- Saved as `bronze.parquet` for fast querying with DuckDB.

### 2. Transform (Silver Layer)
In `transform.py`, the following cleaning steps are applied in DuckDB SQL:
- **Deduplication:** `SELECT DISTINCT` removes duplicate contract records.
- **Location Splitting:** `SPLIT_PART()` and `TRIM()` separate the `location` string into clean `province` and `region` columns.
- **Null Handling:** `COALESCE()` replaces missing text values with readable defaults:
  - `componentCategories`, `contractor`, `programName`, `sourceOfFunds` → `'Not Specified'`
  - `livestreamUrl` → `'No Livestream'`
- Output is exported to `silver.parquet` (248,220 rows).

### 3. Visualization (Streamlit Dashboard)
`streamlit.py` reads `silver.parquet` directly using DuckDB SQL (without Pandas) and displays three charts:
- **Total Contracts by Region** (top 15 regions)
- **Top 8 Contracts by Category** (horizontal bar chart for readability)
- **Contracts by Infrastructure Year** (line chart)


## How to Run (PowerShell)

1. Open the terminal in the `ADBMS_DS3A_Final-Project` folder.
2. Run the transformation script (if rebuilding `silver.parquet`):
   ```powershell
   python transform.py