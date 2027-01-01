# Group 5 replication: Let’s Simply Count

This folder documents how we reran the ICPM 2025 evaluation from Kirchmann et al., *Let’s Simply Count*. We used the existing repository scripts. Extra files live only in `rerun-group-5/`.

Paper headline numbers are averages over the original log sets. Our intrinsic comparison uses 15 recomputed logs, so we compare per log and by subset mean. We do not treat a subset average as the paper headline `0.75`.

## Status (latest)

| Evaluation | Scope | State | Comparison artifact |
|---|---|---|---|
| Intrinsic | 15 logs, paper protocol | Done | `output/intrinsic_comparison_summary.md` |
| Next-activity (Evermann) | 17 logs, CPU (no Gamallo) | Done | `output/next_activity_comparison_summary.md` |
| Runtime (deterministic) | `BPIC15_1` + `BPIC19`, 5 reps, CPU (no Gamallo) | Done | `output/runtime_comparison_summary.md` (ours vs paper spot check; no author runtime CSV in repo) |

All three reruns use the existing repository scripts. Group-specific helpers and baselines live under `rerun-group-5/`.

## 1. Create the environment

The repository needs Python 3.11.

```bash
cd "/path/to/semantic-aware-process-mining-distances"
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Every later Python command is run from the repository root with the environment activated.

## 2. Download the event logs

We downloaded the original logs from
[https://box.hu-berlin.de/f/aa5905ab235e444b8ffa/](https://box.hu-berlin.de/f/aa5905ab235e444b8ffa/)
and unpacked the `.xes.gz` files into `event_logs/`. File names must match the scripts, including spaces, for example `Env Permit.xes.gz` and `Hospital Billing.xes.gz`.

We skipped the optional synthetic ground-truth zip
[newly_created_logs](https://box.hu-berlin.de/d/7a97101239654eae8e6c/).
With `load_ground_truth_logs = False`, the intrinsic script creates those logs itself. Activity replacement is random, so scores can differ from the paper.

## 3. Save the author intrinsic summary

Before any rerun overwrote the shipped results, we copied the author summary:

```bash
mkdir -p rerun-group-5/output
cp results/activity_distances/intrinsic_summary/intrinsic_results_per_log_and_method.csv \
  rerun-group-5/output/author_intrinsic_results_per_log_and_method.csv
```

That file is the baseline for the later comparison.

## 4. Configure the intrinsic script

In `evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py` we kept the paper protocol:

- `r_min = 10`
- `w = 5`
- `sampling_size = 5`
- `window_size_list = [3, 5, 9]`
- `load_ground_truth_logs = False`

A full 28-log intrinsic rerun was too slow for the project window. We therefore commented out these logs in `log_list` and recomputed the remaining 15:

Recomputed: `Sepsis`, `BPIC12`, `BPIC12_O`, `BPIC12_W`, `BPIC13_closed_problems`, `BPIC13_incidents`, `BPIC13_open_problems`, `BPIC20_DomesticDeclarations`, `BPIC20_InternationalDeclarations`, `BPIC20_PermitLog`, `BPIC20_PrepaidTravelCost`, `BPIC20_RequestForPayment`, `CCC19`, `Env Permit`, `Helpdesk`.

Omitted for runtime: `BPIC12_A`, `BPIC12_Complete`, `BPIC12_W_Complete`, `BPIC15_1`, `BPIC15_2`, `BPIC15_3`, `BPIC15_4`, `BPIC15_5`, `BPIC17`, `BPIC18`, `BPIC19`, `Hospital Billing`, `RTFM`.

The paper dropped the first group only for the autoencoder, because those runs took more than 48 hours. We also omitted the BPIC15 logs after one `BPIC15_1` combination took about 2 h 40 min, mostly from Chiorrini process-model discovery.

## 5. Run the intrinsic evaluation

We deleted the local result cache once, then started the script:

```bash
rm -rf evaluation/evaluation_of_activity_distances/intrinsic_evaluation/results
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py
```

`PYTHONPATH=.` is required. Without it the script cannot import `definitions`.

After each log the script opens four plots and waits until those windows are closed. We closed them so the run could continue.

When a run was interrupted, we kept the finished logs, commented them out in `log_list`, and started the same Python command again. We did not delete the cache after that first start, so finished logs were not recomputed.

## 6. Rebuild the aggregate pickles and export the summary

Logs with fewer than 10 activities write `dfavg_r7`, `dfavg_r4`, or `dfavg_r3`. The exporter reads `dfavg_r10_w5_samplesize_5.pkl`, so we rebuilt the canonical pickles from the raw CSVs first:

```bash
PYTHONPATH=. python additional_scripts/rebuild_intrinsic_df_avg.py
PYTHONPATH=. python additional_scripts/export_unified_intrinsic_results_csv.py
cp results/activity_distances/intrinsic_summary/intrinsic_results_per_log_and_method.csv \
  rerun-group-5/output/intrinsic_results_per_log_and_method.csv
```

## 7. Compare author and rerun results

```bash
python rerun-group-5/compare_intrinsic_summary.py
```

The shipped exporter swaps `I_nn` and `I_prec` relative to the paper. The comparison script remaps both CSVs so `I_nn` is nearest neighbour (`precision@1`). It compares only the 15 recomputed logs.

Outputs:

- `rerun-group-5/output/intrinsic_comparison_summary.md`
- `rerun-group-5/output/intrinsic_comparison_mean_by_method.csv`
- `rerun-group-5/output/intrinsic_comparison_per_log_and_method.csv`

On those 15 logs the comparison covered 719 rows, with no missing author or rerun rows. Mean absolute deltas were `I_comp` 0.006, `I_nn` 0.015, `I_prec` 0.013, and `I_tri` 0.007. For Act-Act N-Gram PMI w=3, the subset nearest-neighbour mean was 0.7335 for the authors and 0.7350 in our rerun.

## 8. Next-activity prediction

This machine has no CUDA GPU. TensorFlow in the Evermann script is therefore forced to CPU, and the Gamallo autoencoder is commented out in `next_activity_prediction_everman.py`.

The author Evermann results are saved in `rerun-group-5/output/author_results_everman/`.

We copied the 20 paper logs into `raw_datasets/` and fixed three names so they match the committed splits:

- `BPI_Challenge_2012_A.xes.gz` → `BPIC12_A.xes.gz`
- `BPI_Challenge_2012_O.xes.gz` → `BPIC12_O.xes.gz`
- `BPI_Challenge_2012_W.xes.gz` → `BPIC12_W.xes.gz`

Then we started the full 20-log run:

```bash
rm -rf evaluation/evaluation_of_activity_distances/next_activity_prediction/results_everman
mkdir -p evaluation/evaluation_of_activity_distances/next_activity_prediction/results_everman
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/next_activity_prediction/next_activity_prediction_everman.py
```

That run was too slow on CPU. After about 31 hours it had only finished 8 of 20 logs and was still on `BPI_2020_PrepaidTravelCost`, so we stopped it.

We reduced the scope like the intrinsic rerun:

- keep logs that were already finished
- compute only the remaining overlap with the intrinsic subset
- omit unfinished extra logs

Next-activity has no `BPIC12` or `CCC19`. Eight logs were already complete and kept in `results_everman/`:

`Helpdesk`, `BPIC12_O`, `BPIC12_W`, `BPIC13_incidents`, `BPIC15_1`, `BPIC15_3`, `BPIC15_5`, `nasa`

We moved their `.xes.gz` files to `raw_datasets_finished/` and moved `BPIC12_A`, `BPIC15_2`, and `BPIC15_4` to `raw_datasets_excluded_runtime/` so they would not be picked up again. We updated `all_logs` in `additional_scripts/calculate_next_activity_results_everman.py` to match this 17-log set.

We restarted without deleting `results_everman`:

```bash
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/next_activity_prediction/next_activity_prediction_everman.py
PYTHONPATH=. python additional_scripts/calculate_next_activity_results_everman.py
```

That finished the remaining nine logs:

`SEPSIS`, `env_permit`, `BPIC13_closed_problems`, `BPIC13_open_problems`, `BPI_2020_DomesticDeclarations`, `BPI_2020_InternationalDeclarations`, `BPI_2020_PermitLog`, `BPI_2020_PrepaidTravelCost`, `BPI_2020_RequestForPayment`

Outputs:

- per-log/per-method: `evaluation/evaluation_of_activity_distances/next_activity_prediction/results_everman/<log>/<method>/<log>.txt`
- `results_everman/all_logs_results.csv`
- `results_everman/average_results_per_method.csv`

On our 17-log subset, the aggregate script printed mean accuracy `0.67` for `Activity-Context N-Grams PMI w_9` and `0.53` for `one_hot`. The paper headline numbers `0.64` and `0.50` are averages over the original 20-log benchmark.

### Compare next-activity (author vs rerun)

Author baseline: `rerun-group-5/output/author_results_everman/` (saved before the CPU rerun).

```bash
python rerun-group-5/export_author_next_activity_csv.py
cp evaluation/evaluation_of_activity_distances/next_activity_prediction/results_everman/all_logs_results.csv \
  rerun-group-5/output/next_activity_all_logs_results.csv
python rerun-group-5/compare_next_activity_summary.py
```

Outputs:

- `rerun-group-5/output/next_activity_comparison_summary.md`
- `rerun-group-5/output/next_activity_comparison_mean_by_method.csv`
- `rerun-group-5/output/next_activity_comparison_per_log_and_method.csv`

On the 17-log subset we compared 423 overlapping (log, method) rows. Mean absolute deltas were accuracy `0.025` and weighted F1 `0.026`. Rows only in the author export (often Gamallo) are listed in the summary as author-only.

## 9. Runtime analysis

Completed on CPU (Gamallo disabled). Logs: `BPIC15_1` and `BPIC19`, five repetitions per method, 48 distance functions per log (96 rows in the CSV).

Configuration in `evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py`:

- deterministic `log_list = ["BPIC15_1", "BPIC19"]`
- Gamallo autoencoder commented out (no CUDA GPU)

```bash
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py --mode deterministic --repetitions 5
```

Main output: `results/runtime_results_5_repetitions_gamallo_19.csv` (copy kept at `rerun-group-5/output/runtime_results_5_repetitions_gamallo_19.csv`).

Notable timings on our machine (average seconds over five runs):

| Method | BPIC15_1 | BPIC19 |
|---|---:|---:|
| `Activity-Activitiy Co Occurrence N-Gram w_3` (paper Act-Act, no PMI) | 1.04 | **0.80** |
| Chiorrini process structure | 134.10 | 0.61 |
| Chiorrini process structure **discovery** | 1178.42 (~20 min) | 25.03 |

Paper spot check: Act-Act no PMI w=3 on `BPIC19` is about **1.51 s** in the paper; we measured **0.80 s**. Trends match (fast count-based methods, slow discovery on large logs), but absolute seconds depend on hardware.

We did not save a separate author runtime CSV before the rerun (the upstream repo does not ship one). Comparison is therefore rerun timings plus paper spot checks, not author deltas.

### Compare runtime

```bash
cp results/runtime_results_5_repetitions_gamallo_19.csv \
  rerun-group-5/output/runtime_results_5_repetitions_gamallo_19.csv
python rerun-group-5/compare_runtime_summary.py
```

Outputs:

- `rerun-group-5/output/runtime_comparison_summary.md` (written; lists all 96 rows and paper spot check)
- `rerun-group-5/output/runtime_comparison_mean_by_method.csv` (only if `output/author_runtime_results_5_repetitions_gamallo_19.csv` exists)
- `rerun-group-5/output/runtime_comparison_per_log_and_method.csv` (same)

Optional full author vs rerun comparison if you obtain the original authors’ runtime file:

```bash
cp /path/to/author/runtime_results_5_repetitions_gamallo_19.csv \
  rerun-group-5/output/author_runtime_results_5_repetitions_gamallo_19.csv
python rerun-group-5/compare_runtime_summary.py
```

## 10. Presentation

For the course presentation, summarize:

1. **Intrinsic** — 15 logs; author vs rerun in `output/intrinsic_comparison_summary.md` (small mean deltas; Act-Act N-Gram PMI w=3 `I_nn` ~0.73 on both sides).
2. **Next-activity** — 17 logs, CPU, no Gamallo; `output/next_activity_comparison_summary.md` (423 overlapping rows; |Δ| accuracy ~0.025).
3. **Runtime** — `BPIC15_1` + `BPIC19`; `output/runtime_comparison_summary.md`; discuss Chiorrini discovery cost on `BPIC15_1` and paper vs our Act-Act w=3 time on `BPIC19`.
4. **Scope** — which logs were omitted per experiment and why (time, CPU, unfinished Evermann runs).
5. **Replication stance** — exact paper headline averages are not required; show per-log / subset comparisons and qualitative agreement.

## Paper headline checks

| Claim (paper) | Our note |
|---|---|
| Act-Act seq. PMI w=3 `I_nn` / `I_tri` ~ `0.75` / `0.83` | Subset means in intrinsic comparison (~0.73 `I_nn` for PMI w=3); 15 logs only |
| Substitution scores w=3 ~ `0.61` | See intrinsic mean-by-method CSV |
| act2vec CBOW w=3 ~ `0.58` | See intrinsic mean-by-method CSV |
| Next-activity Act-Context seq. PMI w=9 ~ `0.64` | 17-log rerun mean ~0.67; author backup ~0.75 on same subset |
| Evermann random (`one_hot`) ~ `0.50` | 17-log rerun mean ~0.53 |
| Runtime Act-Act no PMI w=3 on `BPIC19` ~ `1.51` s | We measured **0.80** s on this CPU host |
