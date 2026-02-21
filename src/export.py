import duckdb
from src.config import settings

def run_export() -> None:
    settings.data_export_dir.mkdir(parents=True, exist_ok=True)

    print("[EXPORT] Conectando no DuckDB...")
    con = duckdb.connect(str(settings.duckdb_path))

    print("[EXPORT] Exportando mart_cases_last_7_days para CSV...")
    con.execute(
        """
        COPY mart_cases_last_7_days
        TO ?
        (HEADER, DELIMITER ',');
        """,
        [str(settings.data_export_dir / "mart_cases_last_7_days.csv")]
    )

    print("[EXPORT] Exportando mart_country_timeseries para Parquet...")
    con.execute(
        """
        COPY mart_country_timeseries
        TO ?
        (FORMAT PARQUET);
        """,
        [str(settings.data_export_dir / "mart_country_timeseries.parquet")]
    )

    con.close()
    print(f"[EXPORT] OK: arquivos em {settings.data_export_dir}")

if __name__ == "__main__":
    run_export()
