# Simple replication

Run the existing paper scripts. Use `PYTHONPATH=.` from the repo root.

## 1. Environment

```bash
cd "/Users/celinabeck/Cloned Repositories/semantic-aware-process-mining-distances"
source .venv/bin/activate
```

## 2. Data

- Original logs: [https://box.hu-berlin.de/f/aa5905ab235e444b8ffa/](https://box.hu-berlin.de/f/aa5905ab235e444b8ffa/) into `event_logs/`
- Synthetic logs for a close match: [https://box.hu-berlin.de/d/7a97101239654eae8e6c/](https://box.hu-berlin.de/d/7a97101239654eae8e6c/) into `evaluation/evaluation_of_activity_distances/intrinsic_evaluation/newly_created_logs/`

Save the author summary before any rerun overwrites it:

```bash
mkdir -p rerun-group-5/output
git show HEAD:results/activity_distances/intrinsic_summary/intrinsic_results_per_log_and_method.csv \
  > rerun-group-5/output/author_intrinsic_results_per_log_and_method.csv
```

## 3. Intrinsic evaluation

In `evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py`:

- uncomment every log in `log_list`
- set `load_ground_truth_logs = True` if the synthetic logs were downloaded, otherwise `False`

```bash
rm -rf evaluation/evaluation_of_activity_distances/intrinsic_evaluation/results
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py
PYTHONPATH=. python additional_scripts/export_unified_intrinsic_results_csv.py
cp results/activity_distances/intrinsic_summary/intrinsic_results_per_log_and_method.csv \
  rerun-group-5/output/intrinsic_results_per_log_and_method.csv
```

## 4. Next-activity prediction

```bash
mkdir -p evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets
cp evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets_paper/*.xes.gz \
  evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets/
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/next_activity_prediction/next_activity_prediction_everman.py
PYTHONPATH=. python additional_scripts/calculate_next_activity_results_everman.py
```

## 5. Runtime

Needs `BPIC15_1` and `BPIC19` in `event_logs/`. In `runtime_analysis.py` set `log_list = ["BPIC15_1", "BPIC19"]`.

```bash
PYTHONPATH=. python evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py --mode deterministic --repetitions 5
```

Skip the autoencoder unless CUDA is available.

## 6. Compare

```bash
python rerun-group-5/compare_intrinsic_summary.py
```

Paper headline checks: Act-Act seq. PMI w=3 nearest neighbour `0.75`, triplet `0.83`; substitution scores w=3 `0.61`; act2vec CBOW w=3 `0.58`; next-activity Act-Context seq. PMI w=9 `0.64`; Evermann random init `0.50`; runtime Act-Act no PMI w=3 on BPIC19 `1.51` s.
