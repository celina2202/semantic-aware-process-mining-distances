#!/usr/bin/env python3
"""Compare author vs rerun intrinsic summary CSVs.

Expected inputs:
    rerun-group-5/output/author_intrinsic_results_per_log_and_method.csv
    rerun-group-5/output/intrinsic_results_per_log_and_method.csv

The shipped exporter swaps I_nn and I_prec relative to the paper.
This script remaps both files so I_nn is nearest neighbour (precision@1).
Only the logs recomputed in this rerun are compared.
"""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

GROUP_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = GROUP_DIR / "output"
AUTHOR_CSV = OUTPUT_DIR / "author_intrinsic_results_per_log_and_method.csv"
OURS_CSV = OUTPUT_DIR / "intrinsic_results_per_log_and_method.csv"

METRICS = ("I_comp", "I_nn", "I_prec", "I_tri")
REQUIRED_COLUMNS = ("log_name", "method", "I_comp", "I_nn", "I_prec", "I_tri")
RELEVANT_LOGS = (
    "Sepsis",
    "BPIC12",
    "BPIC12_O",
    "BPIC12_W",
    "BPIC13_closed_problems",
    "BPIC13_incidents",
    "BPIC13_open_problems",
    "BPIC20_DomesticDeclarations",
    "BPIC20_InternationalDeclarations",
    "BPIC20_PermitLog",
    "BPIC20_PrepaidTravelCost",
    "BPIC20_RequestForPayment",
    "CCC19",
    "Env Permit",
    "Helpdesk",
)


def remap_exported_metrics(row: dict[str, str]) -> dict[str, float | str]:
    return {
        "log_name": row["log_name"],
        "method": row["method"],
        "I_comp": float(row["I_comp"]),
        "I_nn": float(row["I_prec"]),
        "I_prec": float(row["I_nn"]),
        "I_tri": float(row["I_tri"]),
    }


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
            mapped = remap_exported_metrics(raw)
            key = (str(mapped["log_name"]), str(mapped["method"]))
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

        out: dict[str, float | str] = {"log_name": key[0], "method": key[1]}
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
        "# Intrinsic summary comparison",
        "",
        f"- Compared logs: {', '.join(RELEVANT_LOGS)}",
        f"- Compared rows: {len(compared)}",
        f"- Missing in ours: {len(missing_ours)}",
        f"- Missing in author: {len(missing_author)}",
        "",
        "Metric mapping: `I_nn` = nearest neighbour = `precision@1`, `I_prec` = `precision@w-1`.",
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
            "## Mean across logs",
            "",
            "| Method | n | I_comp author | I_comp ours | I_nn author | I_nn ours | I_tri author | I_tri ours |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in means:
        lines.append(
            "| {method} | {n_logs} | {I_comp_author:.4f} | {I_comp_ours:.4f} | "
            "{I_nn_author:.4f} | {I_nn_ours:.4f} | {I_tri_author:.4f} | {I_tri_ours:.4f} |".format(**row)
        )

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    try:
        author = load_summary(AUTHOR_CSV, "Author")
        ours = load_summary(OURS_CSV, "Ours")
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        print(
            "Prepare the two CSVs first:\n"
            "  mkdir -p rerun-group-5/output\n"
            "  git show HEAD:results/activity_distances/intrinsic_summary/"
            "intrinsic_results_per_log_and_method.csv \\\n"
            "    > rerun-group-5/output/author_intrinsic_results_per_log_and_method.csv\n"
            "  cp results/activity_distances/intrinsic_summary/"
            "intrinsic_results_per_log_and_method.csv \\\n"
            "    rerun-group-5/output/intrinsic_results_per_log_and_method.csv",
            file=sys.stderr,
        )
        return 1

    author = filter_relevant_logs(author)
    ours = filter_relevant_logs(ours)
    compared, missing_ours, missing_author = compare_rows(author, ours)
    if not compared:
        print("No overlapping (log_name, method) rows to compare.", file=sys.stderr)
        return 1

    means = mean_by_method(compared)
    per_log_fields = ["log_name", "method"]
    mean_fields = ["method", "n_logs"]
    for metric in METRICS:
        per_log_fields.extend([f"{metric}_author", f"{metric}_ours", f"{metric}_delta"])
        mean_fields.extend([f"{metric}_author", f"{metric}_ours", f"{metric}_delta"])

    write_csv(OUTPUT_DIR / "intrinsic_comparison_per_log_and_method.csv", compared, per_log_fields)
    write_csv(OUTPUT_DIR / "intrinsic_comparison_mean_by_method.csv", means, mean_fields)
    write_markdown(
        OUTPUT_DIR / "intrinsic_comparison_summary.md",
        compared,
        means,
        missing_ours,
        missing_author,
    )

    print(f"Compared {len(compared)} rows across {len(RELEVANT_LOGS)} rerun logs.")
    print(f"Wrote {OUTPUT_DIR / 'intrinsic_comparison_per_log_and_method.csv'}")
    print(f"Wrote {OUTPUT_DIR / 'intrinsic_comparison_mean_by_method.csv'}")
    print(f"Wrote {OUTPUT_DIR / 'intrinsic_comparison_summary.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
