#!/usr/bin/env python3
"""Compare author vs rerun next-activity (Evermann) summary results.

Expected inputs:
    rerun-group-5/output/author_next_activity_all_logs_results.csv
        (create with export_author_next_activity_csv.py)
    evaluation/.../results_everman/all_logs_results.csv
        (optional copy: rerun-group-5/output/next_activity_all_logs_results.csv)

Only the 17-log rerun subset is compared.
"""

from __future__ import annotations

import csv
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GROUP_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = GROUP_DIR / "output"
AUTHOR_CSV = OUTPUT_DIR / "author_next_activity_all_logs_results.csv"
OURS_CSV = (
    REPO_ROOT
    / "evaluation/evaluation_of_activity_distances/next_activity_prediction/results_everman/all_logs_results.csv"
)
OURS_CSV_COPY = OUTPUT_DIR / "next_activity_all_logs_results.csv"

METRICS = ("accuracy", "f1")
REQUIRED_COLUMNS = ("log", "method", "accuracy", "f1")
RELEVANT_LOGS = (
    "BPIC12_O",
    "BPIC12_W",
    "BPIC13_closed_problems",
    "BPIC13_incidents",
    "BPIC13_open_problems",
    "BPIC15_1",
    "BPIC15_3",
    "BPIC15_5",
    "BPI_2020_DomesticDeclarations",
    "BPI_2020_InternationalDeclarations",
    "BPI_2020_PermitLog",
    "BPI_2020_PrepaidTravelCost",
    "BPI_2020_RequestForPayment",
    "SEPSIS",
    "Helpdesk",
    "env_permit",
    "nasa",
)


def ensure_author_csv() -> None:
    if AUTHOR_CSV.is_file():
        return
    exporter = GROUP_DIR / "scripts" / "export_author_next_activity_csv.py"
    subprocess.run([sys.executable, str(exporter)], check=True)


def load_summary(path: Path, label: str) -> dict[tuple[str, str], dict[str, float | str]]:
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
                "log": raw["log"],
                "method": raw["method"],
                "accuracy": float(raw["accuracy"]),
                "f1": float(raw["f1"]),
            }
            key = (str(mapped["log"]), str(mapped["method"]))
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
    return {key: row for key, row in rows.items() if key[0] in relevant}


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

        out: dict[str, float | str] = {"log": key[0], "method": key[1]}
        for metric in METRICS:
            author_value = float(author_row[metric])
            ours_value = float(ours_row[metric])
            out[f"{metric}_author"] = author_value
            out[f"{metric}_ours"] = ours_value
            out[f"{metric}_delta"] = ours_value - author_value
        compared.append(out)
    return compared, missing_ours, missing_author


def mean_by_method(rows: list[dict[str, float | str]]) -> list[dict[str, float | str]]:
    grouped: dict[str, list[dict[str, float | str]]] = defaultdict(list)
    for row in rows:
        grouped[str(row["method"])].append(row)

    means: list[dict[str, float | str]] = []
    for method in sorted(grouped):
        group = grouped[method]
        out: dict[str, float | str] = {"method": method, "n_logs": len(group)}
        for metric in METRICS:
            author_mean = sum(float(row[f"{metric}_author"]) for row in group) / len(group)
            ours_mean = sum(float(row[f"{metric}_ours"]) for row in group) / len(group)
            out[f"{metric}_author"] = author_mean
            out[f"{metric}_ours"] = ours_mean
            out[f"{metric}_delta"] = ours_mean - author_mean
        means.append(out)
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


def write_markdown(
    path: Path,
    compared: list[dict[str, float | str]],
    means: list[dict[str, float | str]],
    missing_ours: list[tuple[str, str]],
    missing_author: list[tuple[str, str]],
) -> None:
    lines = [
        "# Next-activity (Evermann) comparison",
        "",
        f"- Compared logs ({len(RELEVANT_LOGS)}): {', '.join(RELEVANT_LOGS)}",
        f"- Compared rows: {len(compared)}",
        f"- Missing in ours: {len(missing_ours)}",
        f"- Missing in author: {len(missing_author)}",
        "",
        "Metrics: `accuracy` (Evermann accuracy), `f1` (weighted F1 from result .txt).",
        "Author baseline: `rerun-group-5/output/author_results_everman/` (saved before rerun).",
        "",
        "## Mean absolute delta",
        "",
        "| Metric | Mean abs. delta |",
        "|---|---:|",
    ]
    for metric in METRICS:
        mad = sum(abs(float(row[f"{metric}_delta"])) for row in compared) / len(compared)
        lines.append(f"| {metric} | {mad:.6f} |")

    lines.extend(
        [
            "",
            "## Mean across logs (accuracy / f1)",
            "",
            "| Method | n | acc. author | acc. ours | f1 author | f1 ours |",
            "|---|---:|---:|---:|---:|---:|",
        ]
    )
    for row in means:
        lines.append(
            "| {method} | {n_logs} | {accuracy_author:.4f} | {accuracy_ours:.4f} | "
            "{f1_author:.4f} | {f1_ours:.4f} |".format(**row)
        )

    headline_methods = (
        ("Activity-Context N-Grams PMI w_9", "~0.64 on the full 20-log benchmark"),
        ("one_hot", "~0.50 on the full 20-log benchmark (random baseline)"),
    )
    lines.extend(["", "## Paper headline methods (mean over our 17 logs)", ""])
    for method, paper_note in headline_methods:
        match = next((row for row in means if row["method"] == method), None)
        if match:
            lines.append(
                f"- **{method}**: accuracy author {float(match['accuracy_author']):.4f}, "
                f"ours {float(match['accuracy_ours']):.4f} (paper: {paper_note})."
            )

    if missing_ours:
        lines.extend(
            [
                "",
                "## Author-only rows",
                "",
                f"{len(missing_ours)} author (log, method) pairs have no rerun row "
                "(typically Gamallo or other methods skipped on CPU).",
            ]
        )

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    try:
        ensure_author_csv()
        author = load_summary(AUTHOR_CSV, "Author")
        ours_path = OURS_CSV_COPY if OURS_CSV_COPY.is_file() else OURS_CSV
        ours = load_summary(ours_path, "Ours")
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(str(exc), file=sys.stderr)
        print(
            "Prepare inputs:\n"
            "  python rerun-group-5/export_author_next_activity_csv.py\n"
            "  cp evaluation/evaluation_of_activity_distances/next_activity_prediction/"
            "results_everman/all_logs_results.csv \\\n"
            "    rerun-group-5/output/next_activity_all_logs_results.csv  # optional\n",
            file=sys.stderr,
        )
        return 1

    author = filter_relevant_logs(author)
    ours = filter_relevant_logs(ours)
    compared, missing_ours, missing_author = compare_rows(author, ours)
    if not compared:
        print("No overlapping (log, method) rows to compare.", file=sys.stderr)
        return 1

    means = mean_by_method(compared)
    per_log_fields = ["log", "method"]
    mean_fields = ["method", "n_logs"]
    for metric in METRICS:
        per_log_fields.extend([f"{metric}_author", f"{metric}_ours", f"{metric}_delta"])
        mean_fields.extend([f"{metric}_author", f"{metric}_ours", f"{metric}_delta"])

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(OUTPUT_DIR / "next_activity_comparison_per_log_and_method.csv", compared, per_log_fields)
    write_csv(OUTPUT_DIR / "next_activity_comparison_mean_by_method.csv", means, mean_fields)
    write_markdown(
        OUTPUT_DIR / "next_activity_comparison_summary.md",
        compared,
        means,
        missing_ours,
        missing_author,
    )

    print(f"Compared {len(compared)} rows across {len(RELEVANT_LOGS)} rerun logs.")
    print(f"Wrote {OUTPUT_DIR / 'next_activity_comparison_per_log_and_method.csv'}")
    print(f"Wrote {OUTPUT_DIR / 'next_activity_comparison_mean_by_method.csv'}")
    print(f"Wrote {OUTPUT_DIR / 'next_activity_comparison_summary.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())