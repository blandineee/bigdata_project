# Big Data project

## Authors
- SITBON Océanne
- GOUSSAULT Blandine

## Prerequisites
Onyxia (Adaltas) vscode-pyspark service with S3 credentials in the environment (AWS_*) 
and the DuckDB secret s3_onyxia_connection, Python 3 with boto3, pyspark, duckdb and 
dbt-duckdb (pip install boto3 duckdb dbt-duckdb).

## Dataset
- Name: injury road accidents in France, 2025, "Caract_2025.csv" (ONISR / Ministère de l'Intérieur)
- URL: https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2025
- License: Licence Ouverte
- Download date: 2026-12-09
- Size: 4,145,849 bytes, 55,093 rows (original 6.6 MB; column `adr` dropped, no row removed)

## Problem statement
At which hours and in which départements are injury road accidents the most
frequent in France in 2025? We aggregate the 55,093 accidents recorded by 
ONISR by hour and by département, with the share of night-time and urban accidents. 
The results are checked by recomputing them directly from the raw file.

## S3 paths
- Raw: `s3://<bucket>/raw/caract-2025-reduced.csv`
- Silver: `s3://<bucket>/silver/caract/` (Parquet)
- Gold: s3://<bucket>/gold/ → accidents_by_hour.parquet, accidents_by_dep.parquet,
  hour_by_weekday.parquet (dbt + DuckDB)

## Reproduction
1. `git clone https://github.com/blandineee/bigdata_project.git && cd bigdata_project`
2. `export S3_BUCKET=<your-bucket>`
3. `python src/ingest_s3.py` (raw upload)
4. `python src/clean_spark.py` (raw -> silver, ~41 s, rerunnable: silver is overwritten)
5. `python src/check_silver.py` (expects 55093 rows)
6. pip install dbt-duckdb duckdb
7. cd src/gold_dbt && dbt build && cd ../.. (silver -> gold + 13 data tests, rerunnable: gold files are overwritten)
8. python src/verify_gold.py (independent check: recomputes from the raw CSV, must print [OK] twice)

If a command fails with ExpiredToken, restart the Onyxia service to renew the credentials. 
Rebuild the raw file: download Caract_2025.csv from the URL, put it at the repo root, run python src/reduce_raw.py.
