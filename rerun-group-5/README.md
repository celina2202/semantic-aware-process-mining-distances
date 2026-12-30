# Group 5 replication: Let’s Simply Count

This folder documents how we reran the ICPM 2025 evaluation from Kirchmann et al., *Let’s Simply Count*. We used the existing repository scripts. Extra files live only in `rerun-group-5/`.

Paper headline numbers are averages over the original log sets. Our intrinsic comparison uses 15 recomputed logs, so we compare per log and by subset mean. We do not treat a subset average as the paper headline `0.75`.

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

The 20 paper logs were copied into `raw_datasets/`. Three file names were changed so they match the committed splits and the result folders used by the analysis script:

- `BPI_Challenge_2012_A.xes.gz` → `BPIC12_A.xes.gz`
- `BPI_Challenge_2012_O.xes.gz` → `BPIC12_O.xes.gz`
- `BPI_Challenge_2012_W.xes.gz` → `BPIC12_W.xes.gz`

The duplicate `BPI_Challenge_2013_closed_problems.xes.gz` was removed because `BPIC13_closed_problems.xes.gz` is already present.

The first full 20-log run was stopped because it was too slow. Next-activity keeps every log that was already finished, plus the remaining logs from the intrinsic subset. Next-activity has no `BPIC12` or `CCC19`.

Kept because they were already finished: `Helpdesk`, `BPIC12_O`, `BPIC12_W`, `BPIC13_incidents`, `BPIC15_1`, `BPIC15_3`, `BPIC15_5`, `nasa`.

Still to compute: `SEPSIS`, `env_permit`, `BPIC13_closed_problems`, `BPIC13_open_problems`, `BPI_2020_DomesticDeclarations`, `BPI_2020_InternationalDeclarations`, `BPI_2020_PermitLog`, `BPI_2020_PrepaidTravelCost`, `BPI_2020_RequestForPayment`.

Omitted because they were not finished: `BPIC12_A`, `BPIC15_2`, `BPIC15_4`.

Finished log files were moved out of `raw_datasets/` so a restart does not recompute them. The omitted unfinished logs are in `raw_datasets_excluded_runtime/`. `BPI_2020_PrepaidTravelCost` was interrupted and has to be recomputed.

Do not delete `results_everman` before the remaining run. Then:

```bash
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/next_activity_prediction/next_activity_prediction_everman.py
PYTHONPATH=. python additional_scripts/calculate_next_activity_results_everman.py
```

Close the plot windows from the calculate script.

## 9. Runtime analysis

`BPIC15_1.xes.gz` and `BPIC19.xes.gz` stay in `event_logs/` for this experiment, even though those logs were omitted from the intrinsic rerun.

In `evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py`, the deterministic `log_list` is set to `["BPIC15_1", "BPIC19"]`, and Gamallo is commented out because there is no CUDA GPU.

```bash
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py --mode deterministic --repetitions 5
```

## Paper headline checks

Act-Act seq. PMI w=3 nearest neighbour `0.75`, triplet `0.83`; substitution scores w=3 `0.61`; act2vec CBOW w=3 `0.58`; next-activity Act-Context seq. PMI w=9 `0.64`; Evermann random init `0.50`; runtime Act-Act no PMI w=3 on BPIC19 `1.51` s.
