import streamlit as st
import duckdb 

st.title("Website Session Dashboard")
st.markdown("Hi sir akoa ning dashboard waow")



st.subheader(" Total Sessions by Their OS")


# -- Bar Char of total sessions by their os --
rows = duckdb.sql("""
    SELECT os, count(session_id) FROM 'silver.parquet'
    GROUP BY os;
""").fetchall()

chart_data = {}

for r in rows:
    chart_data[r[0]] = r[1]

st.bar_chart(chart_data)

