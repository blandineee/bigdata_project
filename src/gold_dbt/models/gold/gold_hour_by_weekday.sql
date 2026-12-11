{{ config(location=env_var('DATA_ROOT', 's3://' ~ env_var('S3_BUCKET', '')) ~ '/gold/hour_by_weekday.parquet') }}
-- Croisement heure x jour de la semaine (1 = lundi ... 7 = dimanche)
select
    isodow(make_date(an, mois, jour)) as jour_semaine,
    hour,
    count(*)                          as nb_accidents
from {{ source('silver', 'caract') }}
group by all
order by jour_semaine, hour
