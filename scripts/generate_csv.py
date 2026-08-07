import csv
import os
import random
import string
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "data" / "cats.csv"
TARGET_SIZE_GB = float(os.environ.get("TARGET_SIZE_GB", "1"))
TARGET_SIZE = int(TARGET_SIZE_GB * 1024 * 1024 * 1024)

colors = [
    "Black",
    "White",
    "Gray",
    "Orange Tabby",
    "Calico",
    "Tuxedo",
    "Brown",
]

toys = [
    "Feather Wand",
    "Catnip Mouse",
    "Crinkle Ball",
    "Laser Pointer",
    "Yarn Ball",
    "Scratching Post",
    "Toy Fish",
]


def random_name() -> str:
    return "".join(random.choices(string.ascii_uppercase, k=1)) + "".join(
        random.choices(string.ascii_lowercase, k=random.randint(4, 10))
    )


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Age", "Color", "FavoriteToy"])

        rows = 0

        while OUTPUT_FILE.stat().st_size < TARGET_SIZE:
            writer.writerow(
                [
                    random_name(),
                    random.randint(1, 20),
                    random.choice(colors),
                    random.choice(toys),
                ]
            )

            rows += 1

            if rows % 100000 == 0:
                f.flush()
                os.fsync(f.fileno())
                size_mb = OUTPUT_FILE.stat().st_size / (1024**2)
                print(f"{rows:,} rows written - {size_mb:.2f} MB")

    print("\nDone!")
    print(f"Rows: {rows:,}")
    print(f"File Size: {OUTPUT_FILE.stat().st_size / (1024**3):.2f} GB")


if __name__ == "__main__":
    main()
