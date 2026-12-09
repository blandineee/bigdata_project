import time
import duckdb

t0 = time.time()
duckdb.sql("""
COPY (
  SELECT Num_Acc, jour, CAST(mois AS INTEGER) AS mois, an, lum, dep, com, agg, "int", atm, col,
         CAST(replace(trim(lat), ',', '.') AS DOUBLE) AS lat,
         CAST(replace(trim("long"), ',', '.') AS DOUBLE) AS "long",
         EXTRACT(hour FROM hrmn) AS hour,
         EXTRACT(minute FROM hrmn) AS minute,
         substr(CAST(hrmn AS VARCHAR), 1, 5) AS time_hhmm,
         length(dep) = 3 AS is_overseas
  FROM read_csv('caract-2025-reduced.csv')
) TO 'silver_duckdb.parquet' (FORMAT PARQUET)
""")
print("duckdb cleaning time (s):", round(time.time() - t0, 2))
print(duckdb.sql("SELECT COUNT(*) FROM 'silver_duckdb.parquet'"))