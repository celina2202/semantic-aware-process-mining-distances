#!/usr/bin/env python3
"""Rebuild Evermann aggregate CSVs from per-log .txt results under results_everman/.

The Evermann driver writes all_logs_results.csv only at the end of a single run.
After a resume that keeps existing log folders, use this script so the CSV matches
all on-disk .txt files.
"""

from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GROUP_DIR = Path(__file__).resolve().parent.parent
RESULTS_ROOT = (
    REPO_ROOT
    / "evaluation/evaluation_of_activity_distances/next_activity_prediction/results_everman"
)
ALL_LOGS_CSV = RESULTS_ROOT / "all_logs_results.csv"
AVG_CSV = RESULTS_ROOT / "average_results_per_method.csv"
OUTPUT_COPY = GROUP_DIR / "output/next_activity_all_logs_results.csv"

ACCURACY_RE = re.compile(r"Accuracy:\s*([0-9.]+)")
F1_RE = re.compile(r"Weighted f1:\s*([0-9.]+)", re.IGNORECASE)


def load_from_txt_tree(root: Path) -> list[dict[str, str | float]]:
    if not root.is_dir():
        raise FileNotFoundError(f"Results directory not found: {root}")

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


def write_all_logs_csv(path: Path, rows: list[dict[str, str | float]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["log", "method", "accuracy", "f1"])
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def write_average_csv(path: Path, rows: list[dict[str, str | float]]) -> None:
    by_method: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for row in rows:
        by_method[str(row["method"])].append((float(row["accuracy"]), float(row["f1"])))

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["method", "accuracy", "f1"])
        writer.writeheader()
        for method in sorted(by_method):
            pairs = by_method[method]
            acc = sum(p[0] for p in pairs) / len(pairs)
            f1 = sum(p[1] for p in pairs) / len(pairs)
            writer.writerow({"method": method, "accuracy": acc, "f1": f1})


def main() -> int:
    try:
        rows = load_from_txt_tree(RESULTS_ROOT)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    write_all_logs_csv(ALL_LOGS_CSV, rows)
    write_average_csv(AVG_CSV, rows)
    write_all_logs_csv(OUTPUT_COPY, rows)

    logs = len({str(r["log"]) for r in rows})
    print(f"Wrote {len(rows)} rows ({logs} logs) to {ALL_LOGS_CSV}")
    print(f"Wrote per-method averages to {AVG_CSV}")
    print(f"Wrote copy to {OUTPUT_COPY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())