"""Vérification indépendante du gold.

Recalcule les résultats directement depuis le fichier RAW (CSV sur S3), avec DuckDB,
sans passer par le silver Spark ni par dbt, puis compare avec les tables gold.
Usage : S3_BUCKET=<bucket> python src/verify_gold.py   (ou DATA_ROOT=/chemin/local)
"""
import os
import sys
import time

import duckdb

ROOT = os.environ.get("DATA_ROOT") or f"s3://{os.environ['S3_BUCKET']}"
RAW = f"{ROOT}/raw/caract-2025-reduced.csv"
GOLD = f"{ROOT}/gold"

t0 = time.time()
con = duckdb.connect()  # sur Onyxia, le secret s3_onyxia_connection est chargé automatiquement
con.execute(f"""
    create view raw as
    select * from read_csv('{RAW}', delim=';', header=true, all_varchar=true)
""")

checks = {
    "accidents par heure": (
        "select cast(split_part(hrmn, ':', 1) as int) as k, count(*) as n from raw group by 1",
        f"select hour as k, nb_accidents as n from '{GOLD}/accidents_by_hour.parquet'",
    ),
    "accidents par departement": (
        "select dep as k, count(*) as n from raw group by 1",
        f"select dep as k, nb_accidents as n from '{GOLD}/accidents_by_dep.parquet'",
    ),
}

ok = True
print("raw rows:", con.execute("select count(*) from raw").fetchone()[0])
for name, (q_raw, q_gold) in checks.items():
    diff = con.execute(f"""
        select coalesce(r.k, g.k) as k, r.n as raw_n, g.n as gold_n
        from ({q_raw}) r full join ({q_gold}) g on r.k = g.k
        where r.n is distinct from g.n
    """).fetchall()
    status = "OK" if not diff else f"KO ({len(diff)} écarts) {diff[:5]}"
    ok &= not diff
    print(f"[{status}] {name}")

print("top 3 heures (raw):")
print(con.sql("""select cast(split_part(hrmn, ':', 1) as int) as heure, count(*) as nb
                 from raw group by 1 order by nb desc limit 3"""))
print("top 5 départements (raw):")
print(con.sql("select dep, count(*) as nb from raw group by 1 order by nb desc limit 5"))
print(f"durée : {time.time() - t0:.1f} s")
sys.exit(0 if ok else 1)
