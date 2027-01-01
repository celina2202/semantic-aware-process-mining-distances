#!/usr/bin/env python3
"""Compare author vs rerun runtime CSVs (deterministic, 5 repetitions).

Expected inputs:
    rerun-group-5/output/author_runtime_results_5_repetitions_gamallo_19.csv
    results/runtime_results_5_repetitions_gamallo_19.csv

The upstream repo does not ship a runtime CSV. Save the author baseline before
your first CPU rerun, for example:

    cp results/runtime_results_5_repetitions_gamallo_19.csv \\
      rerun-group-5/output/author_runtime_results_5_repetitions_gamallo_19.csv

If only the rerun CSV exists, this script still writes a partial summary with
paper spot checks and instructions for a full author comparison.
"""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GROUP_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = GROUP_DIR / "output"
AUTHOR_CSV = OUTPUT_DIR / "author_runtime_results_5_repetitions_gamallo_19.csv"
OURS_CSV = REPO_ROOT / "results/runtime_results_5_repetitions_gamallo_19.csv"
OURS_CSV_COPY = OUTPUT_DIR / "runtime_results_5_repetitions_gamallo_19.csv"

METRIC = "average_duration"
REQUIRED_COLUMNS = ("activity_function_name", "log", METRIC)
RELEVANT_LOGS = ("BPIC15_1", "BPIC19")

# Paper Table reference (approximate) for presentation checks.
PAPER_SPOT_CHECKS = (
    {
        "name_substring": "Activity-Activitiy Co Occurrence N-Gram w_3",
        "log": "BPIC19",
        "paper_seconds": 1.51,
    },
)


def load_runtime(path: Path, label: str) -> dict[tuple[str, str], dict[str, float | str]]:
    if not path.is_file():
        raise FileNotFoundError(f"{label} CSV not found: {path}")

    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"{label} CSV has no header: {path}")
        missing = [col for col in REQUIRED_COLUMNS if col not in reader.fieldnames]
        if missing:
            raise ValueError(f"{label} CSV is missing columns {missing}: {path}")

        rows: dict[tuple[str, str], dict[str, float | str]] = {}
        for raw in reader:
            mapped = {
                "activity_function_name": raw["activity_function_name"],
                "log": raw["log"],
                METRIC: float(raw[METRIC]),
            }
            key = (str(mapped["activity_function_name"]), str(mapped["log"]))
            if key in rows:
                raise ValueError(f"{label} CSV has duplicate row {key}: {path}")
            rows[key] = mapped
    if not rows:
        raise ValueError(f"{label} CSV is empty: {path}")
    return rows


def filter_relevant_logs(
    rows: dict[tuple[str, str], dict[str, float | str]],
) -> dict[tuple[str, str], dict[str, float | str]]:
    relevant = set(RELEVANT_LOGS)
    return {key: row for key, row in rows.items() if key[1] in relevant}


def compare_rows(
    author: dict[tuple[str, str], dict[str, float | str]],
    ours: dict[tuple[str, str], dict[str, float | str]],
) -> tuple[list[dict[str, float | str]], list[tuple[str, str]], list[tuple[str, str]]]:
    compared: list[dict[str, float | str]] = []
    missing_ours: list[tuple[str, str]] = []
    missing_author: list[tuple[str, str]] = []

    for key in sorted(set(author) | set(ours)):
        author_row = author.get(key)
        ours_row = ours.get(key)
        if author_row is None:
            missing_author.append(key)
            continue
        if ours_row is None:
            missing_ours.append(key)
            continue

        author_value = float(author_row[METRIC])
        ours_value = float(ours_row[METRIC])
        compared.append(
            {
                "activity_function_name": key[0],
                "log": key[1],
                f"{METRIC}_author": author_value,
                f"{METRIC}_ours": ours_value,
                f"{METRIC}_delta": ours_value - author_value,
                f"{METRIC}_ratio": ours_value / author_value if author_value else float("nan"),
            }
        )
    return compared, missing_ours, missing_author


def mean_by_method(rows: list[dict[str, float | str]]) -> list[dict[str, float | str]]:
    grouped: dict[str, list[dict[str, float | str]]] = defaultdict(list)
    for row in rows:
        grouped[str(row["activity_function_name"])].append(row)

    means: list[dict[str, float | str]] = []
    for name in sorted(grouped):
        group = grouped[name]
        author_mean = sum(float(row[f"{METRIC}_author"]) for row in group) / len(group)
        ours_mean = sum(float(row[f"{METRIC}_ours"]) for row in group) / len(group)
        means.append(
            {
                "activity_function_name": name,
                "n_logs": len(group),
                f"{METRIC}_author": author_mean,
                f"{METRIC}_ours": ours_mean,
                f"{METRIC}_delta": ours_mean - author_mean,
            }
        )
    return means


def write_csv(path: Path, rows: list[dict[str, float | str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            formatted = {}
            for name in fieldnames:
                value = row[name]
                formatted[name] = f"{value:.6f}" if isinstance(value, float) else value
            writer.writerow(formatted)


def find_ours_duration(
    ours: dict[tuple[str, str], dict[str, float | str]],
    activity_substring: str,
    log: str,
) -> float | None:
    for (name, log_name), row in ours.items():
        if log_name == log and name == activity_substring:
            return float(row[METRIC])
    return None


def write_markdown_full(
    path: Path,
    compared: list[dict[str, float | str]],
    means: list[dict[str, float | str]],
    missing_ours: list[tuple[str, str]],
    missing_author: list[tuple[str, str]],
) -> None:
    mad = sum(abs(float(row[f"{METRIC}_delta"])) for row in compared) / len(compared)
    lines = [
        "# Runtime comparison (deterministic, 5 repetitions)",
        "",
        f"- Compared logs: {', '.join(RELEVANT_LOGS)}",
        f"- Compared rows: {len(compared)}",
        f"- Missing in ours: {len(missing_ours)}",
        f"- Missing in author: {len(missing_author)}",
        f"- Mean absolute delta (seconds): {mad:.6f}",
        "",
        "## Mean across logs",
        "",
        "| Activity distance | n | author (s) | ours (s) | delta (s) |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in means:
        lines.append(
            "| {activity_function_name} | {n_logs} | {average_duration_author:.4f} | "
            "{average_duration_ours:.4f} | {average_duration_delta:.4f} |".format(**row)
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_markdown_ours_only(path: Path, ours: dict[tuple[str, str], dict[str, float | str]]) -> None:
    lines = [
        "# Runtime comparison (deterministic, 5 repetitions)",
        "",
        "**Author baseline missing.** Save it before the next rerun:",
        "",
        "```bash",
        "cp results/runtime_results_5_repetitions_gamallo_19.csv \\",
        "  rerun-group-5/output/author_runtime_results_5_repetitions_gamallo_19.csv",
        "```",
        "",
        f"Rerun CSV used: `{OURS_CSV}`",
        "",
        "## Paper spot checks (ours only)",
        "",
    ]
    for check in PAPER_SPOT_CHECKS:
        ours_val = find_ours_duration(ours, check["name_substring"], check["log"])
        paper = check["paper_seconds"]
        if ours_val is not None:
            lines.append(
                f"- {check['log']} / Act-Act N-Gram w=3 (no PMI): "
                f"ours **{ours_val:.3f} s**, paper ~**{paper:.2f} s**."
            )
        else:
            lines.append(
                f"- {check['log']} / Act-Act N-Gram w=3: not found in CSV yet "
                f"(paper ~{paper:.2f} s)."
            )

    lines.extend(["", "## All rerun rows", "", "| Activity | Log | ours (s) |", "|---|---|---:|"])
    for key in sorted(ours):
        lines.append(
            f"| {key[0]} | {key[1]} | {float(ours[key][METRIC]):.6f} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ours_path = OURS_CSV_COPY if OURS_CSV_COPY.is_file() else OURS_CSV
    if not ours_path.is_file():
        print(f"Rerun runtime CSV not found: {ours_path}", file=sys.stderr)
        print(
            "Run first:\n"
            "  PYTHONPATH=. python evaluation/evaluation_of_activity_distances/"
            "runtime_analysis/runtime_analysis.py --mode deterministic --repetitions 5\n"
            "Optional copy:\n"
            "  cp results/runtime_results_5_repetitions_gamallo_19.csv \\\n"
            "    rerun-group-5/output/runtime_results_5_repetitions_gamallo_19.csv",
            file=sys.stderr,
        )
        return 1

    ours = filter_relevant_logs(load_runtime(ours_path, "Ours"))
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if not AUTHOR_CSV.is_file():
        write_markdown_ours_only(OUTPUT_DIR / "runtime_comparison_summary.md", ours)
        print("Author runtime baseline missing; wrote partial runtime_comparison_summary.md")
        print(f"Add author CSV at {AUTHOR_CSV} and re-run for a full comparison.")
        return 0

    try:
        author = filter_relevant_logs(load_runtime(AUTHOR_CSV, "Author"))
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    compared, missing_ours, missing_author = compare_rows(author, ours)
    if not compared:
        print("No overlapping (activity, log) rows to compare.", file=sys.stderr)
        return 1

    means = mean_by_method(compared)
    per_row_fields = [
        "activity_function_name",
        "log",
        f"{METRIC}_author",
        f"{METRIC}_ours",
        f"{METRIC}_delta",
        f"{METRIC}_ratio",
    ]
    mean_fields = [
        "activity_function_name",
        "n_logs",
        f"{METRIC}_author",
        f"{METRIC}_ours",
        f"{METRIC}_delta",
    ]

    write_csv(OUTPUT_DIR / "runtime_comparison_per_log_and_method.csv", compared, per_row_fields)
    write_csv(OUTPUT_DIR / "runtime_comparison_mean_by_method.csv", means, mean_fields)
    write_markdown_full(
        OUTPUT_DIR / "runtime_comparison_summary.md",
        compared,
        means,
        missing_ours,
        missing_author,
    )

    print(f"Compared {len(compared)} rows across logs {RELEVANT_LOGS}.")
    print(f"Wrote {OUTPUT_DIR / 'runtime_comparison_per_log_and_method.csv'}")
    print(f"Wrote {OUTPUT_DIR / 'runtime_comparison_mean_by_method.csv'}")
    print(f"Wrote {OUTPUT_DIR / 'runtime_comparison_summary.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())