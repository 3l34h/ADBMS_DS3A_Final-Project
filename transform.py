import duckdb

data = duckdb.read_csv("data/dpwh_transparency_data.csv")
duckdb.read_parquet("bronze.parquet")

# -- read table --
raw = duckdb.sql("SELECT * From data;")
#print(raw)


# -- remove duplicates --
no_dupli = duckdb.sql("SELECT DISTINCT * FROM data;")
#print(no_dupli)

# -- check for null --
check_null = duckdb.sql("SELECT COUNT(*) - COUNT(hasSatelliteImage) FROM no_dupli;")
#print(check_null)

# -- null per variable count --
"""
contractId = 0
description = 0
category = 0
componentCategories = 6592 
status = 0
budget = 0
amountPaid = 0 
progress = 0
location = 0
contractor = 6607
startDate = 7468
completionDate = 42194
infraYear = 0
programName = 6599
sourceOfFunds = 6599
isLive = 0
livestreamURL = 248036
livestreamVideoId = 248036
livestreamDetectedAt = 248031
latitude = 33473
longitude = 33473
reportCount = 0
hasSatelliteImage = 0

Note: the missing values in the livestream variables could be that it did happen but was not saved or recorded, this is not confirmed.
"""

# -- splitting location --

# check location format
loc = duckdb.sql("SELECT location FROM data;")
#print(loc)
"""
Sample format after running loc:
{'province': 'Agusan del Norte DEO', 'region': 'Region XIII'}

"""
# -- a. split by , --

loc1 = duckdb.sql("SELECT SPLIT_PART(location, ',', 1) as province_initial1, SPLIT_PART(location,',',2) as region_initial1 FROM no_dupli;")
#print(loc1)

# -- b.split by : --
loc2 = duckdb.sql("SELECT SPLIT_PART(province_initial1, ':',2) as province_initial2, SPLIT_PART(region_initial1, ':',2) as region_initial2 FROM loc1;")
#print(loc2)

# -- c. clean province_initial2 and region_initial2 --
loc3 = duckdb.sql("SELECT TRIM(province_initial2) as province, TRIM(SPLIT_PART(region_initial2,'}',1)) as region_initial3 FROM loc2;")
#print(loc3)

# -- combined data cleaning done for this dataset --
cleaned = duckdb.sql("SELECT DISTINCT contractId, description, category, componentCategories, status, budget, amountPaid, progress, TRIM(SPLIT_PART(SPLIT_PART(location,',',1),':',2)) as province, TRIM(SPLIT_PART(SPLIT_PART(SPLIT_PART(location,',',2),':',2),'}',1)) as region,contractor, startDate, completionDate, infraYear, programName, sourceOfFunds, isLive, livestreamURL, livestreamVideoId, livestreamDetectedAt, latitude, longitude, reportCount, hasSatelliteImage FROM data;")
#print(cleaned)


duckdb.sql("""
COPY (SELECT DISTINCT contractId, description, category, componentCategories, status, budget, amountPaid, progress, TRIM(SPLIT_PART(SPLIT_PART(location,',',1),':',2)) as province, TRIM(SPLIT_PART(SPLIT_PART(SPLIT_PART(location,',',2),':',2),'}',1)) as region,contractor, startDate, completionDate, infraYear, programName, sourceOfFunds, isLive, livestreamURL, livestreamVideoId, livestreamDetectedAt, latitude, longitude, reportCount, hasSatelliteImage FROM read_csv_auto('data/dpwh_transparency_data.csv')
)
TO 'silver.parquet'
(FORMAT PARQUET);
""")