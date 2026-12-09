# Big Data project

## Authors
- SITBON Océanne
- GOUSSAULT Blandine

## Prerequisites
Onyxia (Adaltas) `vscode-pyspark` service with S3 credentials in the environment
(AWS_*), Python 3 with `duckdb`, `boto3`, `pyspark`. [TODO partner: Trino/dbt]

## Dataset
- Name: injury road accidents in France, 2025, "Caract_2025.csv" (ONISR / Ministère de l'Intérieur)
- URL: https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2025
- License: Licence Ouverte
- Download date: [TODO]
- Size: 4,145,849 bytes, 55,093 rows (original 6.6 MB; column `adr` dropped, no row removed)

## Problem statement
At which hours and in which départements are injury road accidents the most
frequent in France in 2025? [TODO partner: adjust if needed]

## S3 paths
- Raw: `s3://<bucket>/raw/caract-2025-reduced.csv`
- Silver: `s3://<bucket>/silver/caract/` (Parquet)
- Processed: `s3://<bucket>/processed/` [TODO partner]

## Reproduction
1. `git clone https://github.com/blandineee/bigdata_project.git && cd bigdata_project`
2. `export S3_BUCKET=<your-bucket>`
3. `python src/ingest_s3.py` (raw upload)
4. `python src/clean_spark.py` (raw -> silver, ~41 s, rerunnable: silver is overwritten)
5. `python src/check_silver.py` (expects 55093 rows)
6. [TODO partner: gold tables, DuckDB check]

Rebuild the raw file: download Caract_2025.csv from the URL, put it at the repo
root, run `python src/reduce_raw.py`.
