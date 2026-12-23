import streamlit as st
import duckdb

st.title("DPWH Infrastructure Dashboard")
st.markdown("Cute(Me, Kirs, Elya) dashboard for DPWH infrastructure data")

# Bar Chart of total contracts by region
st.subheader("Total Contracts by Region")
rows_region = duckdb.sql("""
    SELECT region, COUNT(contractId)
    FROM 'silver.parquet'
    GROUP BY region
    ORDER BY COUNT(contractId) DESC
    LIMIT 15;
""").fetchall()

region_data = {}
for r in rows_region:
    region_data[r[0]] = r[1]

st.bar_chart(region_data)

# Bar Chart of top 8 contract categories
st.subheader("Top 8 Contracts by Category")
rows_category = duckdb.sql("""
    SELECT category, COUNT(contractId)
    FROM 'silver.parquet'
    GROUP BY category
    ORDER BY COUNT(contractId) DESC
    LIMIT 8;
""").fetchall()

category_data = {}
for r in rows_category:
    category_data[r[0]] = r[1]

st.bar_chart(category_data, horizontal=True)

# Line Chart of contracts by year 

st.subheader("Contracts by Infrastructure Year")
rows_year = duckdb.sql("""
    SELECT infraYear, COUNT(contractId)
    FROM 'silver.parquet'
    GROUP BY infraYear
    ORDER BY infraYear;
""").fetchall()

year_data = {}
for r in rows_year:
    year_data[r[0]] = r[1]

st.line_chart(year_data)