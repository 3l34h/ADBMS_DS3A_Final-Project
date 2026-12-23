import duckdb

website = duckdb.read_csv("data/dpwh_transparency_data.csv")
duckdb.read_parquet("bronze.parquet")

# -- read table --
raw = duckdb.sql("SELECT * From website")
# print(read)


# -- remove duplicates --
remove = duckdb.sql("SELECT DISTINCT session_id,session_date,customer_id,store_id,device_type,browser_os,session_purchase_made,session_duration_minutes,session_pages_visited,session_quality_score FROM website;")
website_clean = remove
# print(remove)

# -- split browser_os to browser and os --
split = duckdb.sql("SELECT SPLIT_PART(browser_os, '|', 1) as browser, SPLIT_PART(browser_os,'|',2) as os FROM website_clean;")
#print(split)


# -- check for null --
check_null = duckdb.sql("SELECT COUNT(*) - COUNT(session_quality_score) FROM website_clean;")
# print(check_null)

# -- results if naay null or wala --
"""
session_id=0
session_date = 0
customer_id = 0
store_id = 0
device_type = 0
browser_os = 0
session_purchase_made = 0
session_duration_minutes = 0
session_pages_visited = 0
session_quality_score = 21

ayun si session_qualit_score ra ang naay missing values, saur kwaon nako si avg
sir gi manu2 nako nag check ha gina ilis ra naq ang count chuchu
"""

# -- impute the missing values in session_quality_score with the avg --
coa = duckdb.sql("SELECT session_id, COALESCE(session_quality_score, AVG(session_quality_score) over()) as complete_session_quality_score FROM website_clean;")
# print(coa)


# --overall cleaning for final chuchu --
cleaned = duckdb.sql("SELECT DISTINCT session_id,SPLIT_PART(browser_os, '|', 1) as browser, SPLIT_PART(browser_os,'|',2) as os,COALESCE(session_quality_score, AVG(session_quality_score) over()) as complete_session_quality_score FROM website;")
# print(cleaned)

duckdb.sql("""
COPY (SELECT DISTINCT session_id,SPLIT_PART(browser_os, '|', 1) as browser, SPLIT_PART(browser_os,'|',2) as os,COALESCE(session_quality_score, AVG(session_quality_score) over()) as complete_session_quality_score FROM read_csv_auto('website_sessions.csv')
)
TO 'silver.parquet'
(FORMAT PARQUET);
""")

