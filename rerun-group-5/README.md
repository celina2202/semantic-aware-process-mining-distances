# Simple replication

Run the existing paper scripts. Use `PYTHONPATH=.` from the repo root.

## 1. Environment

```bash
cd "/Users/celinabeck/Cloned Repositories/semantic-aware-process-mining-distances"
source .venv/bin/activate
```

## 2. Data

**Required:** the original event logs. Download [Event Logs.zip](https://box.hu-berlin.de/f/aa5905ab235e444b8ffa/) and put the `.xes.gz` files into `event_logs/`. File names must match the scripts exactly, including spaces (`Env Permit.xes.gz`, `Hospital Billing.xes.gz`). `nasa.xes.gz` is used for next-activity prediction only.

**Optional:** the authors' synthetic ground-truth logs. Download [newly_created_logs](https://box.hu-berlin.de/d/7a97101239654eae8e6c/) only if you want a closer numerical match to the paper. That zip is about 2.8 GB and about 24.7 GB unzipped. Unpack it into `evaluation/evaluation_of_activity_distances/intrinsic_evaluation/newly_created_logs/`.

Skip that optional download for a normal rerun. With `load_ground_truth_logs = False`, the intrinsic script creates the synthetic logs itself while it runs and writes them under `newly_created_logs/`. Because activity replacement is random, scores can differ from the paper. An exact match is not required for the course.

Save the author summary before any rerun overwrites it. Skip this if `rerun-group-5/output/author_intrinsic_results_per_log_and_method.csv` already exists:

```bash
mkdir -p rerun-group-5/output
git show HEAD:results/activity_distances/intrinsic_summary/intrinsic_results_per_log_and_method.csv \
  > rerun-group-5/output/author_intrinsic_results_per_log_and_method.csv
```

## 3. Intrinsic evaluation

These logs are already finished: `Sepsis`, `BPIC12`, `BPIC12_O`, `BPIC12_W`, `BPIC13_closed_problems`, `BPIC13_incidents`, `BPIC13_open_problems`. The next run starts at `BPIC20_DomesticDeclarations`.

In `evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py`:

- keep `load_ground_truth_logs = False` unless you unpacked the optional synthetic zip; then set it to `True`
- finished logs are commented out so they are not recomputed
- these logs are commented out for runtime: `BPIC12_A`, `BPIC12_Complete`, `BPIC12_W_Complete`, `BPIC17`, `BPIC18`, `BPIC19`, `Hospital Billing`, `RTFM`
- additional runtime exclusion: `BPIC15_1`, `BPIC15_2`, `BPIC15_3`, `BPIC15_4`, `BPIC15_5`. One `BPIC15_1` combination took about 2 h 40 min, mostly from Chiorrini process-model discovery. The other BPIC15 logs have similar size and activity counts.

The paper omitted the first runtime group only for the autoencoder, because those runs took more than 48 hours. The paper's main intrinsic averages still use all 28 logs. This rerun uses a subset so the remaining work stays feasible. Compare per log, and do not treat a subset average as the paper headline `0.75`.

Do not delete the result cache before the next run. The `python` line starts the run. After each log, close the four plot windows, otherwise the script waits.

```bash
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py
PYTHONPATH=. python additional_scripts/export_unified_intrinsic_results_csv.py
cp results/activity_distances/intrinsic_summary/intrinsic_results_per_log_and_method.csv \
  rerun-group-5/output/intrinsic_results_per_log_and_method.csv
```

The export reads every `df_avg` pickle. Logs that were not rerun still contain the author values from the original files. The comparison script keeps only the recomputed logs: `Sepsis`, `BPIC12`, `BPIC12_O`, `BPIC12_W`, `BPIC13_closed_problems`, `BPIC13_incidents`, `BPIC13_open_problems`, the five `BPIC20_*` logs, `CCC19`, `Env Permit`, and `Helpdesk`.

Wait until the remaining logs finish before exporting.

## 4. Next-activity prediction

The logs are already in `raw_datasets_paper/`. Copy them, then run the Evermann scripts:

```bash
mkdir -p evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets
cp evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets_paper/*.xes.gz \
  evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets/
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/next_activity_prediction/next_activity_prediction_everman.py
PYTHONPATH=. python additional_scripts/calculate_next_activity_results_everman.py
```

## 5. Runtime

Needs `BPIC15_1.xes.gz` and `BPIC19.xes.gz` in `event_logs/`. In `evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py`, change the deterministic `log_list` from `["Sepsis"]` to `["BPIC15_1", "BPIC19"]`.

```bash
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py --mode deterministic --repetitions 5
```

Skip the autoencoder unless CUDA is available.

## 6. Compare

```bash
python rerun-group-5/compare_intrinsic_summary.py
```

The comparison remaps `I_nn` and `I_prec`, because the shipped exporter swaps those two columns relative to the paper. It compares only the 15 recomputed logs, not the full 28-log author table.

Paper headline checks: Act-Act seq. PMI w=3 nearest neighbour `0.75`, triplet `0.83`; substitution scores w=3 `0.61`; act2vec CBOW w=3 `0.58`; next-activity Act-Context seq. PMI w=9 `0.64`; Evermann random init `0.50`; runtime Act-Act no PMI w=3 on BPIC19 `1.51` s.
