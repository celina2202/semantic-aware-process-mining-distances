# Next-activity (Evermann) comparison

- Compared logs (17): BPIC12_O, BPIC12_W, BPIC13_closed_problems, BPIC13_incidents, BPIC13_open_problems, BPIC15_1, BPIC15_3, BPIC15_5, BPI_2020_DomesticDeclarations, BPI_2020_InternationalDeclarations, BPI_2020_PermitLog, BPI_2020_PrepaidTravelCost, BPI_2020_RequestForPayment, SEPSIS, Helpdesk, env_permit, nasa
- Compared rows: 797
- Missing in ours: 17
- Missing in author: 2

Metrics: `accuracy` (Evermann accuracy), `f1` (weighted F1 from result .txt).
Author baseline: `rerun-group-5/output/author_results_everman/` (saved before rerun).

## Mean absolute delta

| Metric | Mean abs. delta |
|---|---:|
| accuracy | 0.025945 |
| f1 | 0.030509 |

## Mean across logs (accuracy / f1)

| Method | n | acc. author | acc. ours | f1 author | f1 ours |
|---|---:|---:|---:|---:|---:|
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_3 | 17 | 0.5907 | 0.5958 | 0.5280 | 0.5349 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_5 | 17 | 0.5923 | 0.5884 | 0.5370 | 0.5264 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_9 | 17 | 0.6031 | 0.6065 | 0.5477 | 0.5447 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_3 | 17 | 0.5946 | 0.5982 | 0.5341 | 0.5371 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_5 | 17 | 0.5872 | 0.5844 | 0.5212 | 0.5216 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_9 | 17 | 0.5989 | 0.5988 | 0.5452 | 0.5368 |
| Activity-Activitiy Co Occurrence Bag Of Words w_3 | 17 | 0.5429 | 0.5392 | 0.4637 | 0.4579 |
| Activity-Activitiy Co Occurrence Bag Of Words w_5 | 17 | 0.5403 | 0.5368 | 0.4620 | 0.4679 |
| Activity-Activitiy Co Occurrence Bag Of Words w_9 | 17 | 0.5757 | 0.5717 | 0.5085 | 0.5051 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_3 | 17 | 0.5950 | 0.5888 | 0.5360 | 0.5276 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_5 | 17 | 0.6070 | 0.6107 | 0.5482 | 0.5533 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_9 | 17 | 0.6135 | 0.6064 | 0.5632 | 0.5453 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_3 | 17 | 0.5899 | 0.5961 | 0.5322 | 0.5352 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_5 | 17 | 0.6004 | 0.6060 | 0.5471 | 0.5517 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_9 | 17 | 0.6059 | 0.6082 | 0.5546 | 0.5519 |
| Activity-Activitiy Co Occurrence N-Gram w_3 | 17 | 0.5936 | 0.5714 | 0.5289 | 0.5006 |
| Activity-Activitiy Co Occurrence N-Gram w_5 | 17 | 0.5879 | 0.5804 | 0.5279 | 0.5258 |
| Activity-Activitiy Co Occurrence N-Gram w_9 | 17 | 0.6057 | 0.6059 | 0.5423 | 0.5395 |
| Activity-Context Bag Of Words PMI w_3 | 17 | 0.6592 | 0.6605 | 0.6110 | 0.6145 |
| Activity-Context Bag Of Words PMI w_5 | 17 | 0.6520 | 0.6673 | 0.6179 | 0.6229 |
| Activity-Context Bag Of Words PMI w_9 | 17 | 0.6706 | 0.6684 | 0.6268 | 0.6268 |
| Activity-Context Bag Of Words PPMI w_3 | 17 | 0.6539 | 0.6543 | 0.6051 | 0.6079 |
| Activity-Context Bag Of Words PPMI w_5 | 17 | 0.6672 | 0.6690 | 0.6245 | 0.6265 |
| Activity-Context Bag Of Words PPMI w_9 | 17 | 0.6686 | 0.6730 | 0.6272 | 0.6304 |
| Activity-Context Bag Of Words w_3 | 17 | 0.6241 | 0.6278 | 0.5636 | 0.5761 |
| Activity-Context Bag Of Words w_5 | 17 | 0.6238 | 0.6391 | 0.5775 | 0.5928 |
| Activity-Context Bag Of Words w_9 | 17 | 0.6449 | 0.6510 | 0.5887 | 0.6060 |
| Activity-Context N-Grams PMI w_3 | 17 | 0.6628 | 0.6575 | 0.6138 | 0.6093 |
| Activity-Context N-Grams PMI w_5 | 17 | 0.6689 | 0.6718 | 0.6241 | 0.6283 |
| Activity-Context N-Grams PMI w_9 | 17 | 0.6700 | 0.6686 | 0.6257 | 0.6248 |
| Activity-Context N-Grams PPMI w_3 | 17 | 0.6616 | 0.6617 | 0.6109 | 0.6123 |
| Activity-Context N-Grams PPMI w_5 | 17 | 0.6727 | 0.6567 | 0.6259 | 0.6120 |
| Activity-Context N-Grams PPMI w_9 | 17 | 0.6685 | 0.6712 | 0.6256 | 0.6267 |
| Activity-Context N-Grams w_3 | 17 | 0.6232 | 0.6351 | 0.5760 | 0.5814 |
| Activity-Context N-Grams w_5 | 17 | 0.6393 | 0.6335 | 0.5859 | 0.5850 |
| Activity-Context N-Grams w_9 | 17 | 0.6437 | 0.6585 | 0.5994 | 0.6114 |
| Bose 2009 Substitution Scores w_3 | 17 | 0.5601 | 0.5352 | 0.5004 | 0.4775 |
| Bose 2009 Substitution Scores w_5 | 17 | 0.5538 | 0.5508 | 0.4974 | 0.5004 |
| Bose 2009 Substitution Scores w_9 | 17 | 0.5096 | 0.5062 | 0.4497 | 0.4525 |
| Chiorrini 2022 Embedding Process Structure | 17 | 0.3708 | 0.3645 | 0.2796 | 0.2779 |
| De Koninck 2018 act2vec CBOW w_3 | 17 | 0.6022 | 0.6126 | 0.5483 | 0.5567 |
| De Koninck 2018 act2vec CBOW w_5 | 17 | 0.6076 | 0.5955 | 0.5527 | 0.5419 |
| De Koninck 2018 act2vec CBOW w_9 | 17 | 0.5895 | 0.5885 | 0.5358 | 0.5384 |
| De Koninck 2018 act2vec skip-gram w_3 | 17 | 0.5832 | 0.5584 | 0.5280 | 0.5019 |
| De Koninck 2018 act2vec skip-gram w_5 | 17 | 0.5691 | 0.5641 | 0.5152 | 0.5094 |
| De Koninck 2018 act2vec skip-gram w_9 | 17 | 0.5472 | 0.5373 | 0.4859 | 0.4718 |
| one_hot | 15 | 0.5240 | 0.5514 | 0.6404 | 0.4930 |

## Paper headline methods (mean over our 17 logs)

- **Activity-Context N-Grams PMI w_9**: accuracy author 0.6700, ours 0.6686 (paper: ~0.64 on the full 20-log benchmark).
- **one_hot**: accuracy author 0.5240, ours 0.5514 (paper: ~0.50 on the full 20-log benchmark (random baseline)).

## Author-only rows

17 author (log, method) pairs have no rerun row (typically Gamallo or other methods skipped on CPU).
