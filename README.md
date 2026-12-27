# DPWH Infrastructure ETL & Dashboard (`ADBMS_DS3A_Final-Project`)

A Bronze-to-Gold ETL pipeline and interactive Streamlit dashboard for DPWH infrastructure project data, built with Python, DuckDB SQL, and Parquet (no Pandas).

## TeamCute
- Kirsten Roise Moog
- Khassandra Louise Jayme
- Eleah Jaizel Cabili

## Project Structure
- `data/dpwh_transparency_data.csv` – Raw dataset.
- `extract.py` — Extracts raw DPWH transparency data and saves it as `bronze.parquet`.
- `transform.py` — Cleans the raw data using DuckDB SQL (`SELECT DISTINCT`, `SPLIT_PART`, `TRIM`, `COALESCE`) and writes `silver.parquet` (248,220 rows).
- `warehouse.py` – Creates the DuckDB data warehouse using the Silver Parquet.
- `streamlit.py` — Interactive dashboard querying `silver.parquet` directly with DuckDB SQL and dictionary-based Streamlit charts.
- `requirements.txt` – Required Python libraries.
- `bronze.parquet` — Raw extracted dataset.
- `silver.parquet` — Cleaned dataset used by the dashboard and data warehouse.
- `README.md`

The `dpwh.duckdb` database is generated automatically when the Streamlit application starts if it does not already exist (file too big to upload).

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

### 3. Data Warehouse (Gold Layer)

The project uses a Star Schema design to organize the cleaned DPWH infrastructure data into one central table and five supporting tables. The Gold Layer is stored in the DuckDB database (`dpwh.duckdb`).

**Tables**

**Central Table**

- `InfrastructureProject` – Stores the main information for each infrastructure project, including its contract ID, description, budget, amount paid, progress, and project dates.

**Supporting Tables**

- `Location` - Stores the province/district and region information.
- `Category` - Stores project categories and component categories.
- `Status` – Stores the different project statuses.
- `Contractor` – Stores contractor names.
- `DateInfo` – Stores unique project dates for start and completion dates.

Schema Relationships

The InfrastructureProject table serves as the center of the Star Schema. It connects to the supporting tables through matching columns:

- `province` and `region` → `Location`
- `category` and `componentCategories` → `Category`
- `status` → `Status`
- `contractor` → `Contractor`
- `startDate` and `completionDate` → `DateInfo`

These relationships were checked using DuckDB SQL joins. Use matching column values rather than formally declared foreign key constraints.

**Validation**

The table relationships were checked using DuckDB SQL.

- Total infrastructure projects: 248,220
- Unmatched locations: 0
- Unmatched categories: 0
- Unmatched statuses: 0
- Unmatched contractors: 0
- Unmatched start dates: 0
- Unmatched completion dates: 0

### 4. Visualization (Streamlit Dashboard)

The `streamlit.py` script connects to the DuckDB data warehouse and retrieves information from the InfrastructureProject table using DuckDB SQL.

The dashboard displays five visualizations:

- **Total Contracts by Region** (top 15 regions)
- **Top 8 Contracts by Category** (horizontal bar chart for readability)
- **Contracts by Infrastructure Year** (line chart)
- **Projects by Status**
- **Total Project Budget by Region** (top 15 regions)

**Live Dashboard:**
`https://adbmsds3afinal-project-renpqp4wzut5yjvuvgxu8g.streamlit.app`


### How to Run (PowerShell)

1. Open the terminal in the `ADBMS_DS3A_Final-Project` folder.
2. Install the required libraries:

`pip install -r requirements.txt`

3. Run the extraction script to create bronze.parquet:

`python extract.py`

4. Run the transformation script to clean the data and create silver.parquet:

`python transform.py`

5. Run the warehouse script to create the DuckDB database and its six tables:

`python warehouse.py`

6. Run the Streamlit dashboard:

`streamlit run streamlit.py`
