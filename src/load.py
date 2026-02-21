import duckdb
from src.config import settings

def run_load() -> None:
    settings.db_dir.mkdir(parents=True, exist_ok=True)

    print("[LOAD] Conectando no DuckDB...")
    con = duckdb.connect(str(settings.duckdb_path))

    print("[LOAD] Criando tabela RAW (sobrescreve para ser idempotente)...")
    con.execute("DROP TABLE IF EXISTS raw_owid_covid;")

    con.execute(
        """
        CREATE TABLE raw_owid_covid AS
        SELECT *
        FROM read_csv_auto(?, header=true);
        """,
        [str(settings.raw_csv_path)]
    )

    count = con.execute("SELECT COUNT(*) FROM raw_owid_covid;").fetchone()[0]
    print(f"[LOAD] OK: {count:,} linhas na raw_owid_covid")
    con.close()

if __name__ == "__main__":
    run_load()
