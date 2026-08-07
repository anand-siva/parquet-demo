# parquet-demo

`parquet-demo` is a small data engineering demo that:

1. Generates a large synthetic CSV dataset of cats.
2. Converts that CSV file to Parquet.
3. Benchmarks read performance for CSV vs Parquet.

It is intended as a simple way to show Parquet's storage and read-performance advantages over plain CSV.

## Project Layout

```text
parquet-demo/
├── data/
├── scripts/
│   ├── setup.sh
│   ├── generate_csv.py
│   ├── convert_to_parquet.py
│   └── benchmark.py
├── parquet/
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.10+
- `pip`

## Setup

Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Or do the same setup in one command with the bundled script:

```bash
bash scripts/setup.sh
```

## Scripts

### `scripts/generate_csv.py`

Creates a synthetic cat dataset at `data/cats.csv`.

Each row contains:

- `Name`
- `Age`
- `Color`
- `FavoriteToy`

By default, the script writes until the CSV reaches roughly 1 GiB.

Run it with:

```bash
python3 scripts/generate_csv.py
```

Use a smaller file size for testing:

```bash
TARGET_SIZE_GB=0.05 python3 scripts/generate_csv.py
```

### `scripts/convert_to_parquet.py`

Reads `data/cats.csv` and writes a Parquet version to `parquet/cats.parquet`.

Run it with:

```bash
python3 scripts/convert_to_parquet.py
```

The script also prints:

- CSV file size
- Parquet file size
- Percentage size reduction

### `scripts/benchmark.py`

Measures how long it takes to read:

- `data/cats.csv`
- `parquet/cats.parquet`

Run it with:

```bash
python3 scripts/benchmark.py
```

The script prints read times and a simple Parquet speedup ratio.

## Typical Workflow

Run the full demo in this order:

```bash
python3 scripts/generate_csv.py
python3 scripts/convert_to_parquet.py
python3 scripts/benchmark.py
```

## Output Files

- `data/cats.csv`: generated source dataset
- `parquet/cats.parquet`: converted Parquet dataset

These generated files are ignored by Git.

## Notes

- `generate_csv.py` writes progress output every 100,000 rows.
- `convert_to_parquet.py` requires both `pandas` and `pyarrow`.
- `benchmark.py` expects both the CSV and Parquet files to already exist.
