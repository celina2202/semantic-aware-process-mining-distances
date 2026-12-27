# Group 5 replication: Let’s Simply Count (ICPM 2025)

This folder holds the group replication artefacts. The original evaluation scripts stay unchanged. Author results are copied here so a rerun cannot hide them.

Paper: Kirchmann, Fahrenkrog-Petersen, Lu, Weidlich, *Let’s Simply Count: Quantifying Distributional Similarity between Activities in Event Data*, ICPM 2025.

This checkout also contains a later uncertain-data journal track. The commands below replicate the **certain-data ICPM 2025** experiments.

## Layout

```text
rerun-group-5/
  input/                 course brief and paper PDF
  author_results/        preserved author outputs
  output/                rerun summary and comparison tables
  compare_intrinsic_summary.py
  README.md
```

Author copies already stored:

- `author_results/intrinsic_summary/intrinsic_results_per_log_and_method.csv`
- `author_results/intrinsic_df_avg/`
- `author_results/results_everman/`

## 1. Environment

The repo requires **Python 3.11**. TensorFlow 2.13 does not install cleanly on 3.13.

```bash
# install Python 3.11 first if needed, e.g. brew install python@3.11
cd "/Users/celinabeck/Cloned Repositories/semantic-aware-process-mining-distances"
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Skip the autoencoder (`Gamallo Fernandez 2023`) unless CUDA is available.

## 2. Preserve author results

Already done for the shipped summary, per-log averages, and Evermann outputs. Repeat only if those copies are missing:

```bash
mkdir -p rerun-group-5/author_results
cp -R results/activity_distances/intrinsic_summary rerun-group-5/author_results/
cp -R results/activity_distances/intrinsic_df_avg rerun-group-5/author_results/
cp -R evaluation/evaluation_of_activity_distances/next_activity_prediction/results_everman \
   rerun-group-5/author_results/
```

The existing scripts write back into the original result folders. Keep the copies in `author_results/` even after a rerun.

## 3. Smoke test on Sepsis (intrinsic)

Sepsis is already in `event_logs/`. In
`evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py`:

- keep `log_list = ['Sepsis']`
- set `load_ground_truth_logs = False` so the run recomputes
- leave `r_min=10`, `w=5`, `sampling_size=5`, windows `[3, 5, 9]`

If `load_ground_truth_logs = True`, the script reuses cached pickles under
`evaluation/evaluation_of_activity_distances/intrinsic_evaluation/results/` and does not recompute.

Move the Sepsis cache aside, then run:

```bash
mv evaluation/evaluation_of_activity_distances/intrinsic_evaluation/results/Sepsis \
   rerun-group-5/author_results/intrinsic_cache_Sepsis
python evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py
```

This overwrites Sepsis CSVs/pkls under `results/activity_distances/`. The author copies remain in `rerun-group-5/author_results/`.

## 4. Full intrinsic rerun (all 28 logs)

1. Download the original logs from
   [https://box.hu-berlin.de/f/aa5905ab235e444b8ffa/](https://box.hu-berlin.de/f/aa5905ab235e444b8ffa/)
   and put every `.xes.gz` into `event_logs/`.
2. For a faithful rerun, download the authors’ synthetic logs from
   [https://box.hu-berlin.de/d/7a97101239654eae8e6c/](https://box.hu-berlin.de/d/7a97101239654eae8e6c/)
   (~24.7 GB) into
   `evaluation/evaluation_of_activity_distances/intrinsic_evaluation/newly_created_logs/`,
   then set `load_ground_truth_logs = True`. Regenerating those logs yourself will not match exactly, because replacement is random.
3. Move the remaining cache folders out of
   `evaluation/evaluation_of_activity_distances/intrinsic_evaluation/results/`
   (otherwise cached metrics are reused).
4. Uncomment every log in `log_list`.
5. Run the same intrinsic script. Expect a long runtime, especially BPIC18, BPIC19, Hospital Billing, and RTFM.

```bash
python evaluation/evaluation_of_activity_distances/intrinsic_evaluation/evaluation_activity_distance_intrinsic.py
python additional_scripts/export_unified_intrinsic_results_csv.py
mkdir -p rerun-group-5/output
cp results/activity_distances/intrinsic_summary/intrinsic_results_per_log_and_method.csv \
   rerun-group-5/output/intrinsic_results_per_log_and_method.csv
```

Restore author files from `rerun-group-5/author_results/` afterwards if you want the original folders back.

## 5. Next-activity and runtime

```bash
mkdir -p evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets
cp evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets_paper/*.xes.gz \
   evaluation/evaluation_of_activity_distances/next_activity_prediction/raw_datasets/

mv evaluation/evaluation_of_activity_distances/next_activity_prediction/results_everman \
   rerun-group-5/author_results/results_everman_live
python evaluation/evaluation_of_activity_distances/next_activity_prediction/next_activity_prediction_everman.py
python additional_scripts/calculate_next_activity_results_everman.py
```

Runtime needs BPIC15_1 and BPIC19 in `event_logs/`. The current script defaults to uncertain mode and only Sepsis in deterministic mode. Set `--mode deterministic` and change `log_list` in
`evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py`
to `["BPIC15_1", "BPIC19"]`:

```bash
python evaluation/evaluation_of_activity_distances/runtime_analysis/runtime_analysis.py \
   --mode deterministic --repetitions 5
```

Paper headline numbers:

| Benchmark | Setting | Paper |
|---|---|---|
| Intrinsic | Act-Act, seq., PMI, w=3, nearest neighbour | 0.75 |
| Intrinsic | Act-Act, seq., PMI, w=3, triplet | 0.83 |
| Intrinsic | Substitution scores, w=3, nearest neighbour | 0.61 |
| Intrinsic | act2vec CBOW, w=3, nearest neighbour | 0.58 |
| Next activity | Act-Context, seq., PMI, w=9, accuracy | 0.64 |
| Next activity | Evermann, random init, accuracy | 0.50 |
| Runtime | Act-Act, no PMI, w=3, BPIC19 | 1.51 s |

## 6. Compare intrinsic summary results

After the rerun CSV is in `rerun-group-5/output/`:

```bash
python rerun-group-5/compare_intrinsic_summary.py
```

The script reads:

- author: `rerun-group-5/author_results/intrinsic_summary/intrinsic_results_per_log_and_method.csv`
- ours: `rerun-group-5/output/intrinsic_results_per_log_and_method.csv`

and writes:

- `rerun-group-5/output/intrinsic_comparison_per_log_and_method.csv`
- `rerun-group-5/output/intrinsic_comparison_mean_by_method.csv`
- `rerun-group-5/output/intrinsic_comparison_summary.md`

If the rerun CSV is missing, the script exits with the export/copy commands above.

### I_nn / I_prec mapping

Paper Table I:

- `I_nn` = nearest neighbour = `precision@1`
- `I_prec` = `precision@w-1`

The shipped exporter currently writes the swapped labels
`precision@w-1 -> I_nn` and `precision@1 -> I_prec`.
The comparison script remaps both CSVs on load so author, paper, and rerun use the paper definition.

## System information

Fill this in after the rerun, as required by the course brief:

- Machine:
- OS:
- CPU / RAM:
- Python:
- Date of rerun:
