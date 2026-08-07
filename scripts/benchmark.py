import time
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "cats.csv"
PARQUET_FILE = BASE_DIR / "parquet" / "cats.parquet"


def timed_read(label: str, func):
    start = time.perf_counter()
    df = func()
    duration = time.perf_counter() - start
    print(f"{label}: {duration:.4f}s ({len(df):,} rows)")
    return duration


def main() -> None:
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_FILE}")
    if not PARQUET_FILE.exists():
        raise FileNotFoundError(f"Parquet not found: {PARQUET_FILE}")

    csv_time = timed_read("Read CSV", lambda: pd.read_csv(CSV_FILE))
    parquet_time = timed_read(
        "Read Parquet", lambda: pd.read_parquet(PARQUET_FILE, engine="pyarrow")
    )

    if parquet_time > 0:
        speedup = csv_time / parquet_time
        print(f"Parquet speedup: {speedup:.2f}x")


if __name__ == "__main__":
    main()
