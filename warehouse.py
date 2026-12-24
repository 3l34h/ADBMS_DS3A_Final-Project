import duckdb

con = duckdb.connect("dpwh.duckdb")

# location table
con.execute("""
CREATE OR REPLACE TABLE Location 
SELECT DISTINCT
    province,
    region
FROM read_parquet('silver.parquet');
""")

# category table
con.execute("""
CREATE OR REPLACE TABLE Category 
SELECT DISTINCT
    category,
    componentCategories
FROM read_parquet('silver.parquet');
""")

# status table
con.execute("""
CREATE OR REPLACE TABLE Status
SELECT DISTINCT
    status
FROM read_parquet('silver.parquet');
""")

# contractor table
con.execute("""
CREATE OR REPLACE TABLE Contractor 
SELECT DISTINCT
    contractor
FROM read_parquet('silver.parquet');
""")

# date table
con.execute("""
CREATE OR REPLACE TABLE DateInfo 
SELECT DISTINCT
    startDate,
    completionDate
FROM read_parquet('silver.parquet');
""")

# project table
con.execute("""
CREATE OR REPLACE TABLE InfrastructureProject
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

# Display created tables
print("Data warehouse tables created successfully!")
con.sql("SHOW TABLES").show()

# Check total projects
con.sql("""
SELECT COUNT(*) AS total_projects
FROM InfrastructureProject;
""").show()

# Close connection
con.close()

