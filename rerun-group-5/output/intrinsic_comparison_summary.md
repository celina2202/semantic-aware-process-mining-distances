# Intrinsic summary comparison

- Compared logs: Sepsis, BPIC12, BPIC12_O, BPIC12_W, BPIC13_closed_problems, BPIC13_incidents, BPIC13_open_problems, BPIC20_DomesticDeclarations, BPIC20_InternationalDeclarations, BPIC20_PermitLog, BPIC20_PrepaidTravelCost, BPIC20_RequestForPayment, CCC19, Env Permit, Helpdesk
- Compared rows: 719
- Missing in ours: 0
- Missing in author: 0

Metric mapping: `I_nn` = nearest neighbour = `precision@1`, `I_prec` = `precision@w-1`.

## Mean absolute delta

| Metric | Mean abs. delta |
|---|---:|
| I_comp | 0.006209 |
| I_nn | 0.014844 |
| I_prec | 0.013009 |
| I_tri | 0.007010 |

## Mean across logs

| Method | n | I_comp author | I_comp ours | I_nn author | I_nn ours | I_tri author | I_tri ours |
|---|---:|---:|---:|---:|---:|---:|---:|
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_3 | 15 | 0.8245 | 0.8245 | 0.7233 | 0.7220 | 0.8410 | 0.8431 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_5 | 15 | 0.7573 | 0.7574 | 0.6324 | 0.6402 | 0.7551 | 0.7564 |
| Activity-Activitiy Co Occurrence Bag Of Words PMI w_9 | 15 | 0.7329 | 0.7336 | 0.6133 | 0.6202 | 0.7060 | 0.7107 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_3 | 15 | 0.8131 | 0.8132 | 0.7152 | 0.7137 | 0.8382 | 0.8406 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_5 | 15 | 0.7039 | 0.7045 | 0.6090 | 0.6155 | 0.7351 | 0.7359 |
| Activity-Activitiy Co Occurrence Bag Of Words PPMI w_9 | 15 | 0.6595 | 0.6596 | 0.5797 | 0.5847 | 0.6795 | 0.6825 |
| Activity-Activitiy Co Occurrence Bag Of Words w_3 | 15 | 0.7687 | 0.7685 | 0.6900 | 0.6861 | 0.8339 | 0.8360 |
| Activity-Activitiy Co Occurrence Bag Of Words w_5 | 15 | 0.6580 | 0.6600 | 0.5952 | 0.5999 | 0.7307 | 0.7321 |
| Activity-Activitiy Co Occurrence Bag Of Words w_9 | 15 | 0.5980 | 0.6003 | 0.5626 | 0.5641 | 0.6775 | 0.6803 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_3 | 15 | 0.8308 | 0.8302 | 0.7335 | 0.7350 | 0.8410 | 0.8430 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_5 | 15 | 0.7475 | 0.7485 | 0.6611 | 0.6690 | 0.7333 | 0.7374 |
| Activity-Activitiy Co Occurrence N-Gram PMI w_9 | 15 | 0.7211 | 0.7236 | 0.6232 | 0.6347 | 0.6807 | 0.6838 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_3 | 15 | 0.8138 | 0.8129 | 0.7241 | 0.7252 | 0.8378 | 0.8402 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_5 | 15 | 0.6832 | 0.6832 | 0.6250 | 0.6309 | 0.7100 | 0.7129 |
| Activity-Activitiy Co Occurrence N-Gram PPMI w_9 | 15 | 0.6385 | 0.6410 | 0.6028 | 0.6195 | 0.6568 | 0.6585 |
| Activity-Activitiy Co Occurrence N-Gram w_3 | 15 | 0.7665 | 0.7657 | 0.6989 | 0.7001 | 0.8370 | 0.8394 |
| Activity-Activitiy Co Occurrence N-Gram w_5 | 15 | 0.6418 | 0.6440 | 0.6081 | 0.6146 | 0.7093 | 0.7128 |
| Activity-Activitiy Co Occurrence N-Gram w_9 | 15 | 0.5678 | 0.5718 | 0.5792 | 0.5874 | 0.6842 | 0.6852 |
| Activity-Context Bag Of Words PMI w_3 | 15 | 0.6213 | 0.6214 | 0.7273 | 0.7271 | 0.7885 | 0.7901 |
| Activity-Context Bag Of Words PMI w_5 | 15 | 0.4231 | 0.4256 | 0.6162 | 0.6217 | 0.6850 | 0.6881 |
| Activity-Context Bag Of Words PMI w_9 | 15 | 0.2827 | 0.2843 | 0.5954 | 0.5959 | 0.6397 | 0.6427 |
| Activity-Context Bag Of Words PPMI w_3 | 15 | 0.4919 | 0.4926 | 0.6651 | 0.6671 | 0.7491 | 0.7508 |
| Activity-Context Bag Of Words PPMI w_5 | 15 | 0.3414 | 0.3449 | 0.5730 | 0.5811 | 0.6282 | 0.6304 |
| Activity-Context Bag Of Words PPMI w_9 | 15 | 0.2399 | 0.2425 | 0.5682 | 0.5705 | 0.5948 | 0.5978 |
| Activity-Context Bag Of Words w_3 | 15 | 0.6454 | 0.6459 | 0.6277 | 0.6293 | 0.7358 | 0.7377 |
| Activity-Context Bag Of Words w_5 | 15 | 0.5302 | 0.5328 | 0.5658 | 0.5752 | 0.6400 | 0.6423 |
| Activity-Context Bag Of Words w_9 | 15 | 0.4731 | 0.4777 | 0.5942 | 0.5970 | 0.6297 | 0.6312 |
| Activity-Context N-Grams PMI w_3 | 15 | 0.5725 | 0.5729 | 0.7204 | 0.7262 | 0.7832 | 0.7855 |
| Activity-Context N-Grams PMI w_5 | 15 | 0.3696 | 0.3727 | 0.6234 | 0.6299 | 0.6739 | 0.6767 |
| Activity-Context N-Grams PMI w_9 | 15 | 0.2343 | 0.2366 | 0.6204 | 0.6228 | 0.6418 | 0.6432 |
| Activity-Context N-Grams PPMI w_3 | 15 | 0.4832 | 0.4847 | 0.6659 | 0.6718 | 0.7553 | 0.7573 |
| Activity-Context N-Grams PPMI w_5 | 15 | 0.3179 | 0.3216 | 0.5866 | 0.5945 | 0.6319 | 0.6350 |
| Activity-Context N-Grams PPMI w_9 | 15 | 0.2166 | 0.2191 | 0.5947 | 0.5997 | 0.6155 | 0.6174 |
| Activity-Context N-Grams w_3 | 15 | 0.6499 | 0.6504 | 0.6421 | 0.6476 | 0.7574 | 0.7593 |
| Activity-Context N-Grams w_5 | 15 | 0.5352 | 0.5381 | 0.6370 | 0.6446 | 0.6810 | 0.6836 |
| Activity-Context N-Grams w_9 | 15 | 0.4772 | 0.4818 | 0.6532 | 0.6604 | 0.6654 | 0.6674 |
| Bose 2009 Substitution Scores w_3 | 15 | 0.7027 | 0.7016 | 0.5766 | 0.5730 | 0.7741 | 0.7762 |
| Bose 2009 Substitution Scores w_5 | 15 | 0.6769 | 0.6768 | 0.5449 | 0.5451 | 0.7213 | 0.7248 |
| Bose 2009 Substitution Scores w_9 | 15 | 0.6921 | 0.6952 | 0.5621 | 0.5675 | 0.7126 | 0.7157 |
| Chiorrini 2022 Embedding Process Structure | 15 | 0.9041 | 0.8987 | 0.5638 | 0.5752 | 0.7809 | 0.7760 |
| De Koninck 2018 act2vec CBOW w_3 | 15 | 0.6902 | 0.6919 | 0.5179 | 0.5197 | 0.7076 | 0.7108 |
| De Koninck 2018 act2vec CBOW w_5 | 15 | 0.6849 | 0.6856 | 0.5098 | 0.5128 | 0.6991 | 0.7019 |
| De Koninck 2018 act2vec CBOW w_9 | 15 | 0.6745 | 0.6760 | 0.5055 | 0.5062 | 0.6902 | 0.6932 |
| De Koninck 2018 act2vec skip-gram w_3 | 15 | 0.6460 | 0.6469 | 0.4868 | 0.4901 | 0.7255 | 0.7276 |
| De Koninck 2018 act2vec skip-gram w_5 | 15 | 0.6348 | 0.6356 | 0.4818 | 0.4830 | 0.7148 | 0.7157 |
| De Koninck 2018 act2vec skip-gram w_9 | 15 | 0.6223 | 0.6222 | 0.4678 | 0.4762 | 0.7013 | 0.7038 |
| Gamallo Fernandez 2023 Context Based w_3 | 14 | 0.3213 | 0.3213 | 0.0733 | 0.0733 | 0.4301 | 0.4301 |
| Unit Distance | 15 | 0.0333 | 0.0333 | 0.0743 | 0.0743 | 0.0000 | 0.0000 |
