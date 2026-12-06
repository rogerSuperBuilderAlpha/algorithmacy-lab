# Findings: three-node recall of the disagreement predictor

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json` records 1.2.1.dev1470+gb78d0e342). Test: 2,500 fresh random three-node networks (seed 20261207; hash in `predictions.json`). Models, bars and controls: commits 80570230 (full 80570230a89b5422d964a1dd23613da0593a32ac) and 7f8b23f9 (full 7f8b23f942b787153acfe37a196300aa5ff6d78c), before any test network ran. 683 networks were read to the end by PyPhi; 1,817 stopped, all with a reported score below -1e-9 (so all are scored); 904 of them (49.8%) disagree with the full search. Training (exploration only): 4,000 networks, 2,820 scored, 1,303 disagree.

| Model, on the 1,817 scored test networks | Accuracy | Recall | Precision | Marked "disagree" |
|---|---|---|---|---|
| M0 = v2 unchanged | 1368 = 75.3% | 568/904 = 62.8% | 568/681 = 83.4% | 681 |
| M1 = four features refit on 3 nodes, cut-off 0.4 | 1400 = 77.1% | 745/904 = 82.4% | 745/1003 = 74.3% | 1003 |
| M2 = 20 features, cut-off 0.4 | 1403 = 77.2% | 757/904 = 83.7% | 757/1024 = 73.9% | 1024 |
| always "disagree" (reference) | 904 = 49.8% | 100% | 49.8% | 1817 |

| | Result |
|---|---|
| H1 M1 recall >= 75% and precision >= 70% | 82.4% and 74.3% |
| H2 M1 recall exceeds M0 by >= 8 points | +19.6 points |
| H3 M1 accuracy >= M0 accuracy - 2 points | +1.8 points (M1 is higher) |
| H4 M2 accuracy within 1.5 points of M1 | +0.2 points |
| H5 M0 recall <= 70% | 62.8% |
| H6 matched-rate random predictors reaching M1's recall: at most 10 of 10,000; label permutations reaching M1's accuracy: at most 10 of 10,000 | 0 and 0 (random predictors with 1,003 marks: recall mean 55.2%, max 59.6%; permuted accuracy mean 50.0%, max 54.8%) |
| C1 (control) no stop means PyPhi equals the full search | 683/683 |
| C2 (positive control) M0 passes the permutation test | 0 of 10,000 permutations at least as accurate as M0 |
| C3 (negative control) placebo labels rejected at p <= 0.05, allowed 2 to 20 of 200 | 10 of 200 |

## What this says
- The recall problem on three nodes is largely a cut-off issue. v2's 0.5 cut-off marks 681 networks; M1's 0.4 cut-off marks 1,003. M1's recall is 19.6 points higher at a cost of 9.1 points of precision, with accuracy not lower. The 10-fold cross-validated figures on the training set (recall 79.7%, precision 74.0%, accuracy 77.7%) were close to what the fresh set gave (the share that disagree was 49.8% here against 46.2% in training, which raises recall a little).
- The longer feature list does nothing (H4: +0.2 points; CV on training: 77.4% against 77.7%): the information in what PyPhi reports about the cut it stopped at (including the system's intrinsic information, the cut matrix and the state) is already used by the four features, as far as these models can tell.
- Post-hoc (`posthoc.py`, not pre-registered): M1's accuracy gain over v2 (+1.8 points) is not significant by an exact paired test (M1 right and v2 wrong on 181 networks, the reverse on 149; two-sided p = 0.088). M1 at cut-off 0.5 on the test set (recall 65.4%, precision 83.5%, accuracy 76.3%) differs from v2 only in the refit, which accounts for about 2.6 of the 19.6 recall points; the rest is the cut-off. The cut-off sweep for M1 on the test set: 0.45 recall 73.1% precision 78.4%; 0.40 82.4%, 74.3%; 0.35 88.7%, 68.8%; 0.30 93.0%, 65.5% (accuracy 76.6%, 77.1%, 74.4%, 72.2%); 0.40 was fixed in advance from the training exploration, not chosen on the test set.
- Post-hoc by stop position (`posthoc.json`): all 252 networks where PyPhi stopped at position 0 disagree, and both models get all 252. At positions 1 and 2 (843 networks, 408 disagree) accuracy is the weakest: M0 501 (59.4%), M1 526 (62.4%). At positions 3 to 6 (500, 237 disagree): M0 81.0%, M1 81.6%. At positions 7 to 21 (222 networks, 7 disagree): 94.6% and 96.4%. The remaining uncertainty is concentrated at stops at positions 1 and 2.

## Disclosure
- Exploration on the training set was disclosed in `hypotheses.md` before the test; the threshold 0.4 came from that exploration.
- A 2-network `--quick` run (test cases 1 and 2) ran before the full test; no other test network was looked at before the full run.
- All numbers are from `results/results.json` (`scores`) and `results/posthoc.json`; models from `models.json`.
