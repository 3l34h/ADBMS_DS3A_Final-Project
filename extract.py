import duckdb

duckdb.sql("""
COPY (
SELECT *
FROM read_csv_auto('data/dpwh_transparency_data.csv')
)
TO 'bronze.parquet'
(FORMAT PARQUET);
""")
