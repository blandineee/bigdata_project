{{ config(location=env_var('DATA_ROOT', 's3://' ~ env_var('S3_BUCKET', '')) ~ '/gold/accidents_by_dep.parquet') }}
-- Q2 : quels départements concentrent le plus d'accidents corporels ?
select
    dep,
    any_value(is_overseas)                                    as is_overseas,
    count(*)                                                  as nb_accidents,
    round(100.0 * count(*) / sum(count(*)) over (), 2)        as pct_total,
    round(100.0 * count(*) filter (where lum in (3, 4, 5)) / count(*), 1) as pct_nuit,
    round(100.0 * count(*) filter (where agg = 2) / count(*), 1)          as pct_agglo,
    rank() over (order by count(*) desc)                      as rang
from {{ source('silver', 'caract') }}
group by dep
order by nb_accidents desc
