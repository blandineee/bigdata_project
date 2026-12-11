{{ config(location=env_var('DATA_ROOT', 's3://' ~ env_var('S3_BUCKET', '')) ~ '/gold/accidents_by_hour.parquet') }}
-- Q1 : à quelle heure ont lieu les accidents corporels ? (métropole + outre-mer)
select
    hour,
    count(*)                                                  as nb_accidents,
    count(*) filter (where not is_overseas)                   as nb_metropole,
    round(100.0 * count(*) / sum(count(*)) over (), 2)        as pct_total,
    rank() over (order by count(*) desc)                      as rang
from {{ source('silver', 'caract') }}
group by hour
order by hour
