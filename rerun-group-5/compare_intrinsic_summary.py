#!/usr/bin/env python3
"""Compare author vs rerun intrinsic summary results.

Reads the preserved author CSV and the rerun CSV, remaps I_nn / I_prec to the
paper definition, and writes comparison tables under rerun-group-5/output/.

Paper mapping (Let's Simply Count, Table I):
    I_comp = 1 - diameter
    I_nn   = nearest neighbour = precision@1
    I_prec = precision@w-1
    I_tri  = triplet

The shipped exporter currently writes the swapped labels
    precision@w-1 -> I_nn, precision@1 -> I_prec
so both input CSVs are corrected on load.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

GROUP_DIR = Path(__file__).resolve().parent
DEFAULT_AUTHOR_CSV = (
    GROUP_DIR
    / "author_results"
    / "intrinsic_summary"
    / "intrinsic_results_per_log_and_method.csv"
)
DEFAULT_OURS_CSV = GROUP_DIR / "output" / "intrinsic_results_per_log_and_method.csv"
DEFAULT_OUTPUT_DIR = GROUP_DIR / "output"

METRICS = ("I_comp", "I_nn", "I_prec", "I_tri")
REQUIRED_COLUMNS = ("log_name", "method", "I_comp", "I_nn", "I_prec", "I_tri")
TOP_MISMATCHES = 15


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--author-csv",
        type=Path,
        default=DEFAULT_AUTHOR_CSV,
        help="Preserved author intrinsic summary CSV.",
    )
    parser.add_argument(
        "--ours-csv",
        type=Path,
        default=DEFAULT_OURS_CSV,
        help="Rerun intrinsic summary CSV.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory for comparison tables.",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=TOP_MISMATCHES,
        help="Number of largest mismatches to list in the markdown summary.",
    )
    return parser.parse_args()


def remap_exported_metrics(row: dict[str, str]) -> dict[str, float | str]:
    """Undo the exporter swap so I_nn is nearest neighbour."""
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


def compare_rows(
    author: dict[tuple[str, str], dict[str, float | str]],
    ours: dict[tuple[str, str], dict[str, float | str]],
) -> tuple[list[dict[str, float | str]], list[tuple[str, str]], list[tuple[str, str]]]:
    keys = sorted(set(author) | set(ours))
    compared: list[dict[str, float | str]] = []
    missing_ours: list[tuple[str, str]] = []
    missing_author: list[tuple[str, str]] = []

    for key in keys:
        author_row = author.get(key)
        ours_row = ours.get(key)
        if author_row is None:
            missing_author.append(key)
            continue
        if ours_row is None:
            missing_ours.append(key)
            continue

        out: dict[str, float | str] = {
            "log_name": key[0],
            "method": key[1],
        }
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
        out: dict[str, float | str] = {
            "method": method,
            "n_logs": len(group),
        }
        for metric in METRICS:
            author_mean = sum(float(row[f"{metric}_author"]) for row in group) / len(group)
            ours_mean = sum(float(row[f"{metric}_ours"]) for row in group) / len(group)
            out[f"{metric}_author"] = author_mean
            out[f"{metric}_ours"] = ours_mean
            out[f"{metric}_delta"] = ours_mean - author_mean
        means.append(out)
    return means


def write_csv(path: Path, rows: list[dict[str, float | str]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            formatted = {}
            for name in fieldnames:
                value = row[name]
                formatted[name] = f"{value:.6f}" if isinstance(value, float) else value
            writer.writerow(formatted)


def mean_abs_delta(rows: list[dict[str, float | str]], metric: str) -> float:
    if not rows:
        return 0.0
    return sum(abs(float(row[f"{metric}_delta"])) for row in rows) / len(rows)


def largest_mismatches(
    rows: list[dict[str, float | str]], limit: int
) -> list[tuple[float, str, str, str, float, float, float]]:
    scored: list[tuple[float, str, str, str, float, float, float]] = []
    for row in rows:
        for metric in METRICS:
            delta = float(row[f"{metric}_delta"])
            scored.append(
                (
                    abs(delta),
                    str(row["log_name"]),
                    str(row["method"]),
                    metric,
                    float(row[f"{metric}_author"]),
                    float(row[f"{metric}_ours"]),
                    delta,
                )
            )
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:limit]


def write_markdown(
    path: Path,
    compared: list[dict[str, float | str]],
    means: list[dict[str, float | str]],
    missing_ours: list[tuple[str, str]],
    missing_author: list[tuple[str, str]],
    author_csv: Path,
    ours_csv: Path,
    top: int,
) -> None:
    lines = [
        "# Intrinsic summary comparison",
        "",
        "Author vs rerun for every `(log_name, method)` row.",
        "",
        f"- Author CSV: `{author_csv}`",
        f"- Ours CSV: `{ours_csv}`",
        f"- Compared rows: {len(compared)}",
        f"- Missing in ours: {len(missing_ours)}",
        f"- Missing in author: {len(missing_author)}",
        "",
        "Metric mapping used here (paper Table I):",
        "",
        "- `I_nn` = nearest neighbour = `precision@1`",
        "- `I_prec` = `precision@w-1`",
        "",
        "The shipped exporter currently swaps those two labels. Both CSVs are remapped on load.",
        "",
        "## Mean absolute delta across compared rows",
        "",
        "| Metric | Mean abs. delta |",
        "|---|---:|",
    ]
    for metric in METRICS:
        lines.append(f"| {metric} | {mean_abs_delta(compared, metric):.6f} |")

    lines.extend(
        [
            "",
            "## Mean across logs (paper Table I style)",
            "",
            "| Method | n | I_comp author | I_comp ours | I_nn author | I_nn ours | I_prec author | I_prec ours | I_tri author | I_tri ours |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in means:
        lines.append(
            "| {method} | {n_logs} | {I_comp_author:.4f} | {I_comp_ours:.4f} | "
            "{I_nn_author:.4f} | {I_nn_ours:.4f} | {I_prec_author:.4f} | {I_prec_ours:.4f} | "
            "{I_tri_author:.4f} | {I_tri_ours:.4f} |".format(**row)
        )

    lines.extend(["", f"## Largest {top} absolute mismatches", ""])
    mismatches = largest_mismatches(compared, top)
    if not mismatches:
        lines.append("No overlapping rows to compare.")
    else:
        lines.extend(
            [
                "| Abs. delta | Log | Method | Metric | Author | Ours | Delta |",
                "|---:|---|---|---|---:|---:|---:|",
            ]
        )
        for abs_delta, log_name, method, metric, author, ours, delta in mismatches:
            lines.append(
                f"| {abs_delta:.6f} | {log_name} | {method} | {metric} | "
                f"{author:.4f} | {ours:.4f} | {delta:.4f} |"
            )

    if missing_ours:
        lines.extend(["", "## Rows present in author results but missing in ours", ""])
        for log_name, method in missing_ours:
            lines.append(f"- {log_name} / {method}")
    if missing_author:
        lines.extend(["", "## Rows present in ours but missing in author results", ""])
        for log_name, method in missing_author:
            lines.append(f"- {log_name} / {method}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def per_log_fieldnames() -> list[str]:
    names = ["log_name", "method"]
    for metric in METRICS:
        names.extend([f"{metric}_author", f"{metric}_ours", f"{metric}_delta"])
    return names


def mean_fieldnames() -> list[str]:
    names = ["method", "n_logs"]
    for metric in METRICS:
        names.extend([f"{metric}_author", f"{metric}_ours", f"{metric}_delta"])
    return names


def main() -> int:
    args = parse_args()
    author_csv = args.author_csv.resolve()
    ours_csv = args.ours_csv.resolve()
    output_dir = args.output_dir.resolve()

    if not author_csv.is_file():
        print(
            "Author CSV not found:\n"
            f"  {author_csv}\n"
            "Copy the shipped summary first:\n"
            "  mkdir -p rerun-group-5/author_results\n"
            "  cp -R results/activity_distances/intrinsic_summary rerun-group-5/author_results/",
            file=sys.stderr,
        )
        return 1

    if not ours_csv.is_file():
        print(
            "Rerun CSV not found:\n"
            f"  {ours_csv}\n"
            "After the intrinsic rerun, export and copy the new summary:\n"
            "  python additional_scripts/export_unified_intrinsic_results_csv.py\n"
            "  cp results/activity_distances/intrinsic_summary/"
            "intrinsic_results_per_log_and_method.csv \\\n"
            "     rerun-group-5/output/intrinsic_results_per_log_and_method.csv",
            file=sys.stderr,
        )
        return 1

    try:
        author = load_summary(author_csv, "Author")
        ours = load_summary(ours_csv, "Ours")
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    compared, missing_ours, missing_author = compare_rows(author, ours)
    if not compared:
        print("No overlapping (log_name, method) rows to compare.", file=sys.stderr)
        return 1

    means = mean_by_method(compared)
    output_dir.mkdir(parents=True, exist_ok=True)

    per_log_path = output_dir / "intrinsic_comparison_per_log_and_method.csv"
    mean_path = output_dir / "intrinsic_comparison_mean_by_method.csv"
    markdown_path = output_dir / "intrinsic_comparison_summary.md"

    write_csv(per_log_path, compared, per_log_fieldnames())
    write_csv(mean_path, means, mean_fieldnames())
    write_markdown(
        markdown_path,
        compared,
        means,
        missing_ours,
        missing_author,
        author_csv,
        ours_csv,
        args.top,
    )

    print(f"Compared {len(compared)} rows.")
    print(f"Wrote {per_log_path}")
    print(f"Wrote {mean_path}")
    print(f"Wrote {markdown_path}")
    if missing_ours or missing_author:
        print(
            f"Coverage gaps: missing in ours={len(missing_ours)}, "
            f"missing in author={len(missing_author)}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
