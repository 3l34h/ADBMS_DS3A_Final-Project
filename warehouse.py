import duckdb

con = duckdb.connect("dpwh.duckdb")

# location table
con.execute("""
CREATE OR REPLACE TABLE Location AS
SELECT DISTINCT
    province,
    region
FROM read_parquet('silver.parquet');
""")

# category table
con.execute("""
CREATE OR REPLACE TABLE Category AS
SELECT DISTINCT
    category,
    componentCategories
FROM read_parquet('silver.parquet');
""")

# status table
con.execute("""
CREATE OR REPLACE TABLE Status AS
SELECT DISTINCT
    status
FROM read_parquet('silver.parquet');
""")

# contractor table
con.execute("""
CREATE OR REPLACE TABLE Contractor AS
SELECT DISTINCT
    contractor
FROM read_parquet('silver.parquet');
""")

# date table
con.execute("""
CREATE OR REPLACE TABLE DateInfo AS
SELECT DISTINCT
    startDate,
    completionDate
FROM read_parquet('silver.parquet');
""")

# project table
con.execute("""
CREATE OR REPLACE TABLE InfrastructureProject AS
SELECT
    contractId,
    description,
    province,
    region,
    category,
    componentCategories,
    status,
    contractor,
    startDate,
    completionDate,
    infraYear,
    budget,
    amountPaid,
    progress,
    reportCount
FROM read_parquet('silver.parquet');
""")

# display table
print("Data warehouse tables created successfully!")
con.sql("SHOW TABLES").show()

# total projects
con.sql("""
SELECT COUNT(*) AS total_projects
FROM InfrastructureProject;
""").show()

con.close()

