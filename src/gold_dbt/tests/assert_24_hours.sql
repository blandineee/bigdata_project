select count(*) as n from {{ ref('gold_accidents_by_hour') }} having count(*) <> 24
