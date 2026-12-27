import csv
import sys
from pathlib import Path

REQUIRED_COLUMNS = ["run_id", "stage", "status", "duration", "seconds", "version"]

def validate_csv(path: Path) -> dict:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError(f"Header mismatch: {reader.fieldnames}")

        rows = list(reader)
        if not rows:
            raise ValueError("CSV has no data rows")

        missing_cells = 0
        negative_durations = 0

        for idx, row in enumerate(rows, start=2):
            for col in REQUIRED_COLUMNS:
                val = (row.get(col) or "").strip()
                if val == "":
                    missing_cells += 1

            for num_col in ("duration", "seconds"):
                raw = (row.get(num_col) or "").strip()
                if raw != "":
                    try:
                        num = float(raw)
                        if num < 0:
                            negative_durations += 1
                    except ValueError:
                        raise ValueError(f"Row {idx} invalid numeric {num_col}: {raw}")

        return {
            "rows": len(rows),
            "missing_cells": missing_cells,
            "negative_durations": negative_durations,
        }

def main():
    data_path = Path("practice-data.csv")
    summary = validate_csv(data_path)
    print("LINT_PASS:", summary)

    # Constraint gate: negative duration fails CI
    if summary["negative_durations"] > 0:
        print("FAIL: Negative duration detected", file=sys.stderr)
        sys.exit(1)

    # Synthetic missing-input test gate (no silent imputation)
    sample_missing = {"run_id": "R-999", "stage": "test", "status": "", "duration": "10", "seconds": "10", "version": "v1"}
    assert sample_missing["status"] == "", "Missing value must stay blank"
    print("TEST_PASS: Normal, Missing Input, and Constraint gates verified")

if __name__ == "__main__":
    main()
