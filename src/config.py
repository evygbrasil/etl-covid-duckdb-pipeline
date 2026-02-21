from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Settings:
    source_url: str = (
        "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv"
    )

    project_root: Path = Path(__file__).resolve().parents[1]
    data_raw_dir: Path = project_root / "data" / "raw"
    data_export_dir: Path = project_root / "data" / "exports"
    db_dir: Path = project_root / "db"

    raw_csv_path: Path = data_raw_dir / "owid_covid_data.csv"
    duckdb_path: Path = db_dir / "warehouse.duckdb"

settings = Settings()
