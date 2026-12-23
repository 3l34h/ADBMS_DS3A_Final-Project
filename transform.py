import duckdb

# read table
bronze = duckdb.read_parquet("bronze.parquet")
raw = duckdb.sql("SELECT * FROM bronze;")
# print(raw)


# remove duplicates 
no_dupli = duckdb.sql("SELECT DISTINCT * FROM bronze;")
# print(no_dupli)


# check for null 
check_null = duckdb.sql("SELECT COUNT(*) - COUNT(hasSatelliteImage) FROM no_dupli;")
# print(check_null)


# splitting location 
# check location format
loc = duckdb.sql("SELECT location FROM bronze;")
# print(loc)

# a. split by , 
loc1 = duckdb.sql("""
SELECT
    SPLIT_PART(location, ',', 1) AS province_initial1,
    SPLIT_PART(location, ',', 2) AS region_initial1
FROM no_dupli;
""")
# print(loc1)

# b. split by : 
loc2 = duckdb.sql("""
SELECT
    SPLIT_PART(province_initial1, ':', 2) AS province_initial2,
    SPLIT_PART(region_initial1, ':', 2) AS region_initial2
FROM loc1;
""")
# print(loc2)

# c. remove extra spaces with TRIM 
loc3 = duckdb.sql("""
SELECT
    TRIM(province_initial2) AS province,
    TRIM(SPLIT_PART(region_initial2, '}', 1)) AS region
FROM loc2;
""")
# print(loc3)


# fill missing text values with COALESCE 
filled_nulls = duckdb.sql("""
SELECT
    contractId,
    COALESCE(componentCategories, 'Not Specified') AS componentCategories,
    COALESCE(contractor, 'Not Specified') AS contractor,
    COALESCE(programName, 'Not Specified') AS programName,
    COALESCE(sourceOfFunds, 'Not Specified') AS sourceOfFunds,
    COALESCE(livestreamUrl, 'No Livestream') AS livestreamUrl
FROM no_dupli;
""")
# print(filled_nulls)


# combined nani siya na  data cleaning 
cleaned_query = """
SELECT DISTINCT
    contractId,
    description,
    category,
    COALESCE(componentCategories, 'Not Specified') AS componentCategories,
    status,
    budget,
    amountPaid,
    progress,
    TRIM(SPLIT_PART(SPLIT_PART(location, ',', 1), ':', 2)) AS province,
    TRIM(SPLIT_PART(SPLIT_PART(SPLIT_PART(location, ',', 2), ':', 2), '}', 1)) AS region,
    COALESCE(contractor, 'Not Specified') AS contractor,
    startDate,
    completionDate,
    infraYear,
    COALESCE(programName, 'Not Specified') AS programName,
    COALESCE(sourceOfFunds, 'Not Specified') AS sourceOfFunds,
    isLive,
    COALESCE(livestreamUrl, 'No Livestream') AS livestreamUrl,
    livestreamVideoId,
    livestreamDetectedAt,
    latitude,
    longitude,
    reportCount,
    hasSatelliteImage
FROM read_parquet('bronze.parquet')
"""

cleaned = duckdb.sql(cleaned_query)
# print(cleaned)


# save cleaned data to silver.parquet 
duckdb.sql(f"""
COPY ({cleaned_query})
TO 'silver.parquet'
(FORMAT PARQUET);
""")