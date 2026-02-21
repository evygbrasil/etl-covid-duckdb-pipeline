import argparse
from src.extract import run_extract
from src.load import run_load
from src.transform import run_transform
from src.export import run_export

def main():
    parser = argparse.ArgumentParser(description="ETL Público com Python + DuckDB")
    parser.add_argument(
        "--step",
        choices=["extract", "load", "transform", "export", "all"],
        default="all",
        help="Etapa do pipeline para executar"
    )
    args = parser.parse_args()

    if args.step in ("extract", "all"):
        run_extract()
    if args.step in ("load", "all"):
        run_load()
    if args.step in ("transform", "all"):
        run_transform()
    if args.step in ("export", "all"):
        run_export()

    print("[PIPELINE] Finalizado ✅")

if __name__ == "__main__":
    main()
