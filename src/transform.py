from pathlib import Path
import duckdb
from src.config import settings

def run_sql_file(con: duckdb.DuckDBPyConnection, sql_path: Path) -> None:
    sql = sql_path.read_text(encoding="utf-8")
    con.execute(sql)

def run_transform() -> None:
    print("[TRANSFORM] Abrindo DuckDB...")
    con = duckdb.connect(str(settings.duckdb_path))

    print("[TRANSFORM] Executando staging (01_staging.sql)...")
    run_sql_file(con, settings.project_root / "sql" / "01_staging.sql")

    print("[TRANSFORM] Executando marts (02_marts.sql)...")
    run_sql_file(con, settings.project_root / "sql" / "02_marts.sql")

    stg_count = con.execute("SELECT COUNT(*) FROM stg_covid_daily;").fetchone()[0]
    mart_count = con.execute("SELECT COUNT(*) FROM mart_cases_last_7_days;").fetchone()[0]

    print(f"[TRANSFORM] OK: stg_covid_daily={stg_count:,} linhas")
    print(f"[TRANSFORM] OK: mart_cases_last_7_days={mart_count:,} linhas")

    con.close()

if __name__ == "__main__":
    run_transform()
