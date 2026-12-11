-- Aucune ligne perdue entre silver et gold : chaque table gold doit totaliser 55 093.
with s as (select count(*) n from {{ source('silver', 'caract') }}),
g as (
    select 'by_hour' t, sum(nb_accidents) n from {{ ref('gold_accidents_by_hour') }}
    union all select 'by_dep', sum(nb_accidents) from {{ ref('gold_accidents_by_dep') }}
    union all select 'by_weekday', sum(nb_accidents) from {{ ref('gold_hour_by_weekday') }}
)
select g.t, g.n as gold_total, s.n as silver_total
from g, s
where g.n <> s.n
