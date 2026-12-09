import duckdb

duckdb.sql("""
COPY (
  SELECT Num_Acc, jour, mois, an, hrmn, lum, dep, com, agg, "int", atm, col, lat, "long"
  FROM read_csv('caract-2025.csv')
) TO 'caract-2025-reduced.csv' (HEADER, DELIMITER ';')
""")
