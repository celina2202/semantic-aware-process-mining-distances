# Runtime comparison (deterministic, 5 repetitions)

**Author baseline missing.** Save it before the next rerun:

```bash
cp results/runtime_results_5_repetitions_gamallo_19.csv \
  rerun-group-5/output/author_runtime_results_5_repetitions_gamallo_19.csv
```

Rerun CSV used: `/Users/celinabeck/Cloned Repositories/semantic-aware-process-mining-distances/results/runtime_results_5_repetitions_gamallo_19.csv`

## Paper spot checks (ours only)

- BPIC19 / Act-Act N-Gram w=3 (no PMI): ours **0.795 s**, paper ~**1.51 s**.

## All rerun rows

| Activity | Log | ours (s) |
|---|---|---:|
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_3 | BPIC15_1 | 1.796749 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_3 | BPIC19 | 0.803688 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_5 | BPIC15_1 | 1.879785 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_5 | BPIC19 | 0.696494 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_9 | BPIC15_1 | 2.051641 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_9 | BPIC19 | 1.137109 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_3 | BPIC15_1 | 1.801333 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_3 | BPIC19 | 0.807631 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_5 | BPIC15_1 | 1.901074 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_5 | BPIC19 | 0.902242 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_9 | BPIC15_1 | 2.057829 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_9 | BPIC19 | 0.950482 |
| Activity-Activitiy Co Occurrence Bag Of Words w_3 | BPIC15_1 | 0.957858 |
| Activity-Activitiy Co Occurrence Bag Of Words w_3 | BPIC19 | 0.605785 |
| Activity-Activitiy Co Occurrence Bag Of Words w_5 | BPIC15_1 | 1.088562 |
| Activity-Activitiy Co Occurrence Bag Of Words w_5 | BPIC19 | 0.684554 |
| Activity-Activitiy Co Occurrence Bag Of Words w_9 | BPIC15_1 | 1.247829 |
| Activity-Activitiy Co Occurrence Bag Of Words w_9 | BPIC19 | 1.131550 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_3 | BPIC15_1 | 1.838540 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_3 | BPIC19 | 0.800546 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_5 | BPIC15_1 | 2.091038 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_5 | BPIC19 | 0.905190 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_9 | BPIC15_1 | 2.600417 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_9 | BPIC19 | 1.126806 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_3 | BPIC15_1 | 1.832081 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_3 | BPIC19 | 0.803368 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_5 | BPIC15_1 | 2.221753 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_5 | BPIC19 | 0.908107 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_9 | BPIC15_1 | 2.646886 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_9 | BPIC19 | 1.128070 |
| Activity-Activitiy Co Occurrence N-Gram w_3 | BPIC15_1 | 1.043640 |
| Activity-Activitiy Co Occurrence N-Gram w_3 | BPIC19 | 0.795281 |
| Activity-Activitiy Co Occurrence N-Gram w_5 | BPIC15_1 | 1.277419 |
| Activity-Activitiy Co Occurrence N-Gram w_5 | BPIC19 | 0.706690 |
| Activity-Activitiy Co Occurrence N-Gram w_9 | BPIC15_1 | 1.794003 |
| Activity-Activitiy Co Occurrence N-Gram w_9 | BPIC19 | 1.319752 |
| Activity-Context Bag Of Words PMI w_3 | BPIC15_1 | 3.245724 |
| Activity-Context Bag Of Words PMI w_3 | BPIC19 | 0.795575 |
| Activity-Context Bag Of Words PMI w_5 | BPIC15_1 | 7.116195 |
| Activity-Context Bag Of Words PMI w_5 | BPIC19 | 0.913379 |
| Activity-Context Bag Of Words PMI w_9 | BPIC15_1 | 10.825681 |
| Activity-Context Bag Of Words PMI w_9 | BPIC19 | 1.073768 |
| Activity-Context Bag Of Words PPMI w_3 | BPIC15_1 | 3.297443 |
| Activity-Context Bag Of Words PPMI w_3 | BPIC19 | 0.795946 |
| Activity-Context Bag Of Words PPMI w_5 | BPIC15_1 | 7.367379 |
| Activity-Context Bag Of Words PPMI w_5 | BPIC19 | 0.905757 |
| Activity-Context Bag Of Words PPMI w_9 | BPIC15_1 | 11.257120 |
| Activity-Context Bag Of Words PPMI w_9 | BPIC19 | 1.102296 |
| Activity-Context Bag Of Words w_3 | BPIC15_1 | 1.508835 |
| Activity-Context Bag Of Words w_3 | BPIC19 | 0.786558 |
| Activity-Context Bag Of Words w_5 | BPIC15_1 | 3.107587 |
| Activity-Context Bag Of Words w_5 | BPIC19 | 0.869643 |
| Activity-Context Bag Of Words w_9 | BPIC15_1 | 4.639003 |
| Activity-Context Bag Of Words w_9 | BPIC19 | 0.900070 |
| Activity-Context N-Grams PMI w_3 | BPIC15_1 | 3.682066 |
| Activity-Context N-Grams PMI w_3 | BPIC19 | 0.801516 |
| Activity-Context N-Grams PMI w_5 | BPIC15_1 | 8.800432 |
| Activity-Context N-Grams PMI w_5 | BPIC19 | 0.972695 |
| Activity-Context N-Grams PMI w_9 | BPIC15_1 | 13.368921 |
| Activity-Context N-Grams PMI w_9 | BPIC19 | 1.811586 |
| Activity-Context N-Grams PPMI w_3 | BPIC15_1 | 3.793135 |
| Activity-Context N-Grams PPMI w_3 | BPIC19 | 0.802050 |
| Activity-Context N-Grams PPMI w_5 | BPIC15_1 | 9.145855 |
| Activity-Context N-Grams PPMI w_5 | BPIC19 | 0.982997 |
| Activity-Context N-Grams PPMI w_9 | BPIC15_1 | 13.908738 |
| Activity-Context N-Grams PPMI w_9 | BPIC19 | 1.902899 |
| Activity-Context N-Grams w_3 | BPIC15_1 | 1.669133 |
| Activity-Context N-Grams w_3 | BPIC19 | 0.787656 |
| Activity-Context N-Grams w_5 | BPIC15_1 | 3.681672 |
| Activity-Context N-Grams w_5 | BPIC19 | 0.862787 |
| Activity-Context N-Grams w_9 | BPIC15_1 | 5.393547 |
| Activity-Context N-Grams w_9 | BPIC19 | 0.904454 |
| Bose 2009 Substitution Scores w_3 | BPIC15_1 | 0.296751 |
| Bose 2009 Substitution Scores w_3 | BPIC19 | 0.509368 |
| Bose 2009 Substitution Scores w_5 | BPIC15_1 | 0.618109 |
| Bose 2009 Substitution Scores w_5 | BPIC19 | 0.802239 |
| Bose 2009 Substitution Scores w_9 | BPIC15_1 | 1.152569 |
| Bose 2009 Substitution Scores w_9 | BPIC19 | 1.217734 |
| Chiorrini 2022 Embedding Process Structure | BPIC15_1 | 134.096033 |
| Chiorrini 2022 Embedding Process Structure | BPIC19 | 0.610499 |
| Chiorrini 2022 Embedding Process Structure Discovery | BPIC15_1 | 1178.417295 |
| Chiorrini 2022 Embedding Process Structure Discovery | BPIC19 | 25.029079 |
| De Koninck 2018 act2vec CBOW w_3 | BPIC15_1 | 1.958901 |
| De Koninck 2018 act2vec CBOW w_3 | BPIC19 | 18.269549 |
| De Koninck 2018 act2vec CBOW w_5 | BPIC15_1 | 1.971731 |
| De Koninck 2018 act2vec CBOW w_5 | BPIC19 | 18.500137 |
| De Koninck 2018 act2vec CBOW w_9 | BPIC15_1 | 2.005868 |
| De Koninck 2018 act2vec CBOW w_9 | BPIC19 | 19.557732 |
| De Koninck 2018 act2vec skip-gram w_3 | BPIC15_1 | 2.958954 |
| De Koninck 2018 act2vec skip-gram w_3 | BPIC19 | 19.004232 |
| De Koninck 2018 act2vec skip-gram w_5 | BPIC15_1 | 3.623116 |
| De Koninck 2018 act2vec skip-gram w_5 | BPIC19 | 19.789984 |
| De Koninck 2018 act2vec skip-gram w_9 | BPIC15_1 | 4.814216 |
| De Koninck 2018 act2vec skip-gram w_9 | BPIC19 | 22.065104 |
| Unit Distance | BPIC15_1 | 0.046046 |
| Unit Distance | BPIC19 | 0.000768 |
