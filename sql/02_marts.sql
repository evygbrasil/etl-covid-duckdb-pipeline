DROP TABLE IF EXISTS mart_cases_last_7_days;

CREATE TABLE mart_cases_last_7_days AS
WITH base AS (
  SELECT
    location,
    iso_code,
    date,
    new_cases
  FROM stg_covid_daily
  WHERE new_cases IS NOT NULL
),
last_date AS (
  SELECT MAX(date) AS max_date FROM base
)
SELECT
  b.location,
  b.iso_code,
  SUM(b.new_cases) AS new_cases_7d,
  (SUM(b.new_cases) / 7.0) AS avg_new_cases_7d
FROM base b
CROSS JOIN last_date d
WHERE b.date > d.max_date - INTERVAL 7 DAY
GROUP BY 1,2
ORDER BY new_cases_7d DESC;


DROP TABLE IF EXISTS mart_country_timeseries;

CREATE TABLE mart_country_timeseries AS
SELECT
  location,
  iso_code,
  date,
  new_cases,
  AVG(new_cases) OVER (
    PARTITION BY iso_code
    ORDER BY date
    ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
  ) AS new_cases_ma7
FROM stg_covid_daily
WHERE new_cases IS NOT NULL;
