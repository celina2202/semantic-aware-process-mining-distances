#!/usr/bin/env python3
"""Build author next-activity summary CSV from saved Evermann .txt results."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

GROUP_DIR = Path(__file__).resolve().parent.parent
AUTHOR_ROOT = GROUP_DIR / "output" / "author_results_everman"
OUT_CSV = GROUP_DIR / "output" / "author_next_activity_all_logs_results.csv"

ACCURACY_RE = re.compile(r"Accuracy:\s*([0-9.]+)")
F1_RE = re.compile(r"Weighted f1:\s*([0-9.]+)", re.IGNORECASE)


def load_from_txt_tree(root: Path) -> list[dict[str, str | float]]:
    if not root.is_dir():
        raise FileNotFoundError(f"Author results directory not found: {root}")

    rows: list[dict[str, str | float]] = []
    for txt in sorted(root.glob("*/*/*.txt")):
        log = txt.parent.parent.name
        method = txt.parent.name
        text = txt.read_text(encoding="utf-8")
        acc = ACCURACY_RE.search(text)
        f1 = F1_RE.search(text)
        if not acc or not f1:
            continue
        rows.append(
            {
                "log": log,
                "method": method,
                "accuracy": float(acc.group(1)),
                "f1": float(f1.group(1)),
            }
        )
    if not rows:
        raise ValueError(f"No Evermann result .txt files parsed under: {root}")
    return rows


def write_csv(path: Path, rows: list[dict[str, str | float]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["log", "method", "accuracy", "f1"])
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def main() -> int:
    try:
        rows = load_from_txt_tree(AUTHOR_ROOT)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    write_csv(OUT_CSV, rows)
    logs = len({str(r["log"]) for r in rows})
    print(f"Wrote {len(rows)} rows ({logs} logs) to {OUT_CSV}")
    return 0


if __name__ == "__main__":
    sys.exit(main())