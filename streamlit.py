import streamlit as st
import duckdb
import os

# create database if it does not exist kay dili maupload ang dpwh.duckdb kay dako
if not os.path.exists("dpwh.duckdb"):
    import warehouse

# connect to data warehouse
con = duckdb.connect("dpwh.duckdb", read_only=True)

st.title("DPWH Infrastructure Dashboard")
st.markdown("Cute(Me, Kirs, Elya) dashboard for DPWH infrastructure data")

# Bar Chart of total contracts by region
st.subheader("Total Contracts by Region")
rows_region = con.execute("""
    SELECT region, COUNT(contractId)
    FROM InfrastructureProject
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
rows_category = con.execute("""
    SELECT category, COUNT(contractId)
    FROM InfrastructureProject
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
rows_year = con.execute("""
    SELECT infraYear, 
    COUNT(contractId)
    FROM InfrastructureProject
    GROUP BY infraYear
    ORDER BY infraYear;
""").fetchall()

year_data = {}
for r in rows_year:
    year_data[r[0]] = r[1]

st.line_chart(year_data)

# Pie Chart of projects by status
st.subheader("Projects by Status")

rows_status = con.execute("""
    SELECT status, COUNT(contractId)
    FROM InfrastructureProject
    GROUP BY status
    ORDER BY COUNT(contractId) DESC;
""").fetchall()

status_data = {}
for r in rows_status:
    status_data[r[0]] = r[1]

st.bar_chart(status_data, horizontal=True)

# Bar Chart of total project budget by region
st.subheader("Total Project Budget by Region")

rows_budget = con.execute("""
    SELECT region, SUM(budget)
    FROM InfrastructureProject
    GROUP BY region
    ORDER BY SUM(budget) DESC
    LIMIT 15;
""").fetchall()

budget_data = {}
for r in rows_budget:
    budget_data[r[0]] = r[1]

st.area_chart(budget_data)

con.close()
