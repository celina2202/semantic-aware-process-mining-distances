# Next-activity (Evermann) comparison

- Compared logs (17): BPIC12_O, BPIC12_W, BPIC13_closed_problems, BPIC13_incidents, BPIC13_open_problems, BPIC15_1, BPIC15_3, BPIC15_5, BPI_2020_DomesticDeclarations, BPI_2020_InternationalDeclarations, BPI_2020_PermitLog, BPI_2020_PrepaidTravelCost, BPI_2020_RequestForPayment, SEPSIS, Helpdesk, env_permit, nasa
- Compared rows: 423
- Missing in ours: 391
- Missing in author: 0

Metrics: `accuracy` (Evermann accuracy), `f1` (weighted F1 from result .txt).
Author baseline: `rerun-group-5/output/author_results_everman/` (saved before rerun).

## Mean absolute delta

| Metric | Mean abs. delta |
|---|---:|
| accuracy | 0.025124 |
| f1 | 0.026063 |

## Mean across logs (accuracy / f1)

| Method | n | acc. author | acc. ours | f1 author | f1 ours |
|---|---:|---:|---:|---:|---:|
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_3 | 9 | 0.6946 | 0.6995 | 0.6303 | 0.6422 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_5 | 9 | 0.6986 | 0.6916 | 0.6424 | 0.6332 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_9 | 9 | 0.7135 | 0.7257 | 0.6626 | 0.6669 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_3 | 9 | 0.6976 | 0.6964 | 0.6437 | 0.6423 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_5 | 9 | 0.6812 | 0.6890 | 0.6135 | 0.6287 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_9 | 9 | 0.7108 | 0.7090 | 0.6633 | 0.6573 |
| Activity-Activitiy Co Occurrence Bag Of Words w_3 | 9 | 0.6484 | 0.6372 | 0.5670 | 0.5587 |
| Activity-Activitiy Co Occurrence Bag Of Words w_5 | 9 | 0.6445 | 0.6364 | 0.5625 | 0.5814 |
| Activity-Activitiy Co Occurrence Bag Of Words w_9 | 9 | 0.6995 | 0.6930 | 0.6357 | 0.6289 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_3 | 9 | 0.7040 | 0.6866 | 0.6473 | 0.6264 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_5 | 9 | 0.7222 | 0.7184 | 0.6689 | 0.6676 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_9 | 9 | 0.7170 | 0.7149 | 0.6679 | 0.6591 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_3 | 9 | 0.7019 | 0.7099 | 0.6497 | 0.6579 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_5 | 9 | 0.7146 | 0.7190 | 0.6671 | 0.6741 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_9 | 9 | 0.7199 | 0.7325 | 0.6727 | 0.6840 |
| Activity-Activitiy Co Occurrence N-Gram w_3 | 9 | 0.7080 | 0.6804 | 0.6392 | 0.6079 |
| Activity-Activitiy Co Occurrence N-Gram w_5 | 9 | 0.6986 | 0.6962 | 0.6430 | 0.6502 |
| Activity-Activitiy Co Occurrence N-Gram w_9 | 9 | 0.7323 | 0.7294 | 0.6708 | 0.6684 |
| Activity-Context Bag Of Words PMI w_3 | 9 | 0.7520 | 0.7470 | 0.7000 | 0.6990 |
| Activity-Context Bag Of Words PMI w_5 | 9 | 0.7278 | 0.7508 | 0.6993 | 0.7039 |
| Activity-Context Bag Of Words PMI w_9 | 9 | 0.7524 | 0.7489 | 0.7042 | 0.7058 |
| Activity-Context Bag Of Words PPMI w_3 | 9 | 0.7491 | 0.7435 | 0.6935 | 0.6956 |
| Activity-Context Bag Of Words PPMI w_5 | 9 | 0.7504 | 0.7539 | 0.7037 | 0.7086 |
| Activity-Context Bag Of Words PPMI w_9 | 9 | 0.7478 | 0.7553 | 0.7074 | 0.7120 |
| Activity-Context Bag Of Words w_3 | 9 | 0.7216 | 0.7389 | 0.6638 | 0.6795 |
| Activity-Context Bag Of Words w_5 | 9 | 0.7307 | 0.7174 | 0.6865 | 0.6709 |
| Activity-Context Bag Of Words w_9 | 9 | 0.7392 | 0.7380 | 0.6822 | 0.6836 |
| Activity-Context N-Grams PMI w_3 | 9 | 0.7525 | 0.7484 | 0.6998 | 0.6992 |
| Activity-Context N-Grams PMI w_5 | 9 | 0.7483 | 0.7527 | 0.7005 | 0.7048 |
| Activity-Context N-Grams PMI w_9 | 9 | 0.7532 | 0.7488 | 0.7046 | 0.7026 |
| Activity-Context N-Grams PPMI w_3 | 9 | 0.7419 | 0.7511 | 0.6851 | 0.6994 |
| Activity-Context N-Grams PPMI w_5 | 9 | 0.7538 | 0.7290 | 0.7046 | 0.6818 |
| Activity-Context N-Grams PPMI w_9 | 9 | 0.7519 | 0.7528 | 0.7032 | 0.7036 |
| Activity-Context N-Grams w_3 | 9 | 0.7289 | 0.7236 | 0.6835 | 0.6630 |
| Activity-Context N-Grams w_5 | 9 | 0.7416 | 0.7170 | 0.6836 | 0.6665 |
| Activity-Context N-Grams w_9 | 9 | 0.7324 | 0.7421 | 0.6884 | 0.6877 |
| Bose 2009 Substitution Scores w_3 | 9 | 0.6992 | 0.6771 | 0.6283 | 0.6015 |
| Bose 2009 Substitution Scores w_5 | 9 | 0.6937 | 0.7154 | 0.6272 | 0.6556 |
| Bose 2009 Substitution Scores w_9 | 9 | 0.6259 | 0.6273 | 0.5507 | 0.5574 |
| Chiorrini 2022 Embedding Process Structure | 9 | 0.4281 | 0.4392 | 0.3217 | 0.3466 |
| De Koninck 2018 act2vec CBOW w_3 | 9 | 0.7280 | 0.7345 | 0.6797 | 0.6843 |
| De Koninck 2018 act2vec CBOW w_5 | 9 | 0.7349 | 0.7175 | 0.6856 | 0.6720 |
| De Koninck 2018 act2vec CBOW w_9 | 9 | 0.7134 | 0.7250 | 0.6620 | 0.6848 |
| De Koninck 2018 act2vec skip-gram w_3 | 9 | 0.7148 | 0.6982 | 0.6628 | 0.6413 |
| De Koninck 2018 act2vec skip-gram w_5 | 9 | 0.6920 | 0.6966 | 0.6398 | 0.6456 |
| De Koninck 2018 act2vec skip-gram w_9 | 9 | 0.6631 | 0.6705 | 0.5984 | 0.6041 |
| one_hot | 9 | 0.6272 | 0.6526 | 0.5451 | 0.5794 |

## Paper headline methods (mean over our 17 logs)

- **Activity-Context N-Grams PMI w_9**: accuracy author 0.7532, ours 0.7488 (paper: ~0.64 on the full 20-log benchmark).
- **one_hot**: accuracy author 0.6272, ours 0.6526 (paper: ~0.50 on the full 20-log benchmark (random baseline)).

## Author-only rows

391 author (log, method) pairs have no rerun row (typically Gamallo or other methods skipped on CPU).
