DROP TABLE IF EXISTS stg_covid_daily;

CREATE TABLE stg_covid_daily AS
SELECT
  location,
  iso_code,
  CAST(date AS DATE) AS date,
  CAST(total_cases AS DOUBLE) AS total_cases,
  CAST(new_cases AS DOUBLE) AS new_cases,
  CAST(total_deaths AS DOUBLE) AS total_deaths,
  CAST(new_deaths AS DOUBLE) AS new_deaths,
  CAST(population AS DOUBLE) AS population
FROM raw_owid_covid
WHERE iso_code IS NOT NULL
  AND location IS NOT NULL
  AND date IS NOT NULL;
