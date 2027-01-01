# Group 5 replication: Let’s Simply Count

This folder documents how we reran the ICPM 2025 evaluation from Kirchmann et al., *Let’s Simply Count*. We used the existing repository scripts. Extra files live only in `rerun-group-5/`.

## Status (latest)

| Evaluation | Scope | State | Comparison artifact |
|---|---|---|---|
| Intrinsic | 15 logs, paper protocol | Done | `output/intrinsic_comparison_summary.md` |
| Next-activity (Evermann) | 17 logs, CPU (no Gamallo) | Done | `output/next_activity_comparison_summary.md` |
| Runtime (deterministic) | `BPIC15_1` + `BPIC19`, 5 reps, CPU (no Gamallo) | Done | `output/runtime_comparison_summary.md` |

All three reruns use the existing repository scripts. Group-specific helpers live under `rerun-group-5/scripts/`; baselines and comparison outputs under `rerun-group-5/output/`.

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
With `load_ground_truth_logs = False`, the intrinsic script creates those logs itself.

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
python rerun-group-5/scripts/compare_intrinsic_summary.py
```

The shipped exporter swaps `I_nn` and `I_prec` relative to the paper. The comparison script remaps both CSVs so `I_nn` is nearest neighbour (`precision@1`). It compares only the 15 recomputed logs.

Outputs:

- `rerun-group-5/output/intrinsic_comparison_summary.md`
- `rerun-group-5/output/intrinsic_comparison_mean_by_method.csv`
- `rerun-group-5/output/intrinsic_comparison_per_log_and_method.csv`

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

After a resume, `next_activity_prediction_everman.py` may leave `all_logs_results.csv` covering only the last batch. Rebuild both aggregate CSVs from the `.txt` tree:

```bash
python rerun-group-5/scripts/export_rerun_next_activity_csv.py
```

`additional_scripts/calculate_next_activity_results_everman.py` prints plots and per-method means; it does not update `all_logs_results.csv`.

### Compare next-activity (author vs rerun)

Author baseline: `rerun-group-5/output/author_results_everman/` (saved before the CPU rerun).

```bash
python rerun-group-5/scripts/export_author_next_activity_csv.py
python rerun-group-5/scripts/export_rerun_next_activity_csv.py
python rerun-group-5/scripts/compare_next_activity_summary.py
```

Outputs:

- `rerun-group-5/output/next_activity_comparison_summary.md`
- `rerun-group-5/output/next_activity_comparison_mean_by_method.csv`
- `rerun-group-5/output/next_activity_comparison_per_log_and_method.csv`

## 9. Runtime analysis

Completed on CPU (Gamallo disabled). Logs: `BPIC15_1` and `BPIC19`, five repetitions per method.

`BPIC15_1.xes.gz` and `BPIC19.xes.gz` stay in `event_logs/` for this experiment.

Configuration in `evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py`:

- deterministic `log_list = ["BPIC15_1", "BPIC19"]`
- Gamallo autoencoder commented out (no CUDA GPU)

```bash
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py --mode deterministic --repetitions 5
```

Main output: `results/runtime_results_5_repetitions_gamallo_19.csv` (copy kept at `rerun-group-5/output/runtime_results_5_repetitions_gamallo_19.csv`).

Unlike sections 3 and 8, we had nothing to copy beforehand (no author runtime csv available). `compare_runtime_summary.py` can only do a full author-vs-rerun delta table if you obtain a separate file from the authors or transcribe the paper’s runtime table into the same CSV schema.

### Compare runtime

```bash
cp results/runtime_results_5_repetitions_gamallo_19.csv \
  rerun-group-5/output/runtime_results_5_repetitions_gamallo_19.csv
python rerun-group-5/scripts/compare_runtime_summary.py
```

Without `output/author_runtime_results_5_repetitions_gamallo_19.csv`, the script writes only `runtime_comparison_summary.md` (rerun timings; no author delta CSVs).

Outputs when an author file is present:

- `rerun-group-5/output/runtime_comparison_summary.md`
- `rerun-group-5/output/runtime_comparison_mean_by_method.csv`
- `rerun-group-5/output/runtime_comparison_per_log_and_method.csv`

To enable full comparison, add a baseline from outside this repo (authors’ export or paper table transcribed to columns `activity_function_name`, `log`, `average_duration`):

```bash
cp /path/to/author/runtime_results_5_repetitions_gamallo_19.csv \
  rerun-group-5/output/author_runtime_results_5_repetitions_gamallo_19.csv
python rerun-group-5/scripts/compare_runtime_summary.py
```