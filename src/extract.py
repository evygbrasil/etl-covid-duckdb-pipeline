from pathlib import Path
import requests
from src.config import settings

def download_file(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)

    with requests.get(url, stream=True, timeout=120) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    f.write(chunk)

def run_extract() -> None:
    print("[EXTRACT] Iniciando download...")
    print(f"[EXTRACT] URL: {settings.source_url}")
    print(f"[EXTRACT] Destino: {settings.raw_csv_path}")

    download_file(settings.source_url, settings.raw_csv_path)

    size_mb = settings.raw_csv_path.stat().st_size / (1024 * 1024)
    print(f"[EXTRACT] OK: baixado ({size_mb:.2f} MB) -> {settings.raw_csv_path}")

if __name__ == "__main__":
    run_extract()
