from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "cats.csv"
OUTPUT_FILE = BASE_DIR / "parquet" / "cats.parquet"


def main() -> None:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"CSV not found: {INPUT_FILE}")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(INPUT_FILE)
    df.to_parquet(OUTPUT_FILE, index=False, engine="pyarrow")

    csv_size_mb = INPUT_FILE.stat().st_size / (1024**2)
    parquet_size_mb = OUTPUT_FILE.stat().st_size / (1024**2)

    print(f"CSV written from: {INPUT_FILE}")
    print(f"Parquet written to: {OUTPUT_FILE}")
    print(f"CSV size: {csv_size_mb:.2f} MB")
    print(f"Parquet size: {parquet_size_mb:.2f} MB")
    if csv_size_mb > 0:
        reduction = (1 - (parquet_size_mb / csv_size_mb)) * 100
        print(f"Size reduction: {reduction:.2f}%")


if __name__ == "__main__":
    main()
