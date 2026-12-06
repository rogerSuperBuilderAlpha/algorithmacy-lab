# Findings: why the stop position tells you about disagreement

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json` records 1.2.1.dev1470+gb78d0e342). Fresh sets: 3,000 random 3-node networks (seed 20261208) and 800 random 4-node (seed 20261209), hashes in `predictions.json`. Hypotheses, bars, controls and frozen models: commits d4545d7b (full d4545d7bc764c75451e2dc767b95ff5e4a5bb13e) and 6c0e03f2 (full 6c0e03f21ccb357ea94eaee30c578e85ee5d72bc), before any fresh network ran. PyPhi stopped on 2,187 three-node and 606 four-node networks, all scored (reported score below -1e-9); 1,073 and 312 of those disagree with the full search. Exact PyPhi source for the stop: the walk stops at the first cut with phi <= 0 (`pyphi/new_big_phi/__init__.py` lines 380-392, as cited in the earlier early-stop studies).

| | Result |
|---|---|
| H0 stop = first position with score <= 0, reported score = that cut's score; no position maps to two reported cuts | 2,793 stopped networks, 0 mismatches, 0 conflicts |
| H1 K = 1 never disagrees | 3 nodes 0 of 658; 4 nodes 0 of 145 |
| H2 stop features help: gain >= 2.0 points (3 nodes) and >= 3.0 (4 nodes), log-loss >= 0.02 | 3 nodes A 72.2% -> B 76.2% (+3.9), log-loss 0.519 -> 0.440; 4 nodes A 69.1% -> B 72.4% (+3.3), 0.581 -> 0.522 |
| H3 corr(x1, x4) >= 0.9; single-column drops < 1.5 points; joint drop >= 2.0 and >= 1.5 above the larger single | **Refuted as written:** corr 0.744; singles 2.24 and 1.76 points; joint 8.07 (bar met), joint minus larger single 5.83 (bar met) |
| H4 K = 1 share rises across stop bins, <= 30% at 1-2, >= 50% at 5-8 | 22.0%, 27.6%, 60.6% (bins 1-2, 3-4, 5-8) |
| H5 oracle "agree iff K = 1" within 1.0 point of B (or higher) at 3 nodes; >= 2.0 above A at 4 nodes | 3 nodes 79.1% vs B 76.2% (+3.0); 4 nodes 75.4% vs A 69.1% (+6.3) |
| H6 observed mean stop < 70% of the uniform-order prediction for K = 1 to 4 | ratios 0.446, 0.463, 0.497, 0.607 |
| H7 stop identity adds nothing beyond its number (C within 1.5 points of B, 3 nodes) | C 75.9% vs B 76.2% (-0.3) |
| C1 (control) no stop means PyPhi equals the full search | 1,007/1,007 |
| C2 (control) permuting the score column costs >= 3.0 points | 5.39 points |
| C3 (control, by construction) permuting stop columns within equal stops changes nothing | difference 0.0 |

## The derivation (confirmed parts)
1. Every cut before the stop scores above 0, so the reported cut is the stopped cut (H0), and a cut's position in the list is fixed, so stop position and reported cut identify each other.
2. With K = 1 the stopped cut is the only cut with phi <= 0, so nothing beats it: 0 of 803 disagreements (H1). Disagreement needs K >= 2.
3. The walk passes through positive cuts before the stop, so a late stop means K is small. In the 3-node set the K = 1 share is 0% at stop 0 (304 networks, all disagree), 22.0% at stops 1-2, 27.6% at 3-4, 60.6% at 5-8, 88.9% at 9 or more (9 networks, none disagree) (H4). Disagreement rates by bin: 100%, 47.2%, 54.9%, 21.8%, 0%. The same story at 4 nodes (post-hoc table): K = 1 share 0%, 13.0%, 33.6%, 48.5% for stops 0, 1-5, 6-20, 21-60; disagreement 100%, 59.4%, 38.8%, 30.0%.
4. The guess that the list order is unrelated to the scores (the stopped cut a uniformly random one of the K nonpositive cuts) is false (H6): nonpositive cuts sit early in the list (mean stop 4.7 for K = 1 against 10.5 predicted).
5. K = 1 carries most of what the stop position tells: the oracle rule "agree iff K = 1" is as accurate as the model with the stop features (3 nodes: higher, 79.1% against 76.2%). PyPhi cannot see K, but the stop position and the reported cut let a predictor guess it.
6. The identity of the stopped cut adds nothing beyond its position number (H7: one-hot 75.9% vs numeric 76.2%).

## What the refuted H3 and the correction mean
- I derived the earlier "stop does not matter" as a redundancy artefact (two near-copies of the same number; permuting one leaves the other). The numbers do not support that detail: the correlation between the two stop columns is 0.74 on these sets (0.68 on #1154's), and each column alone costs 2.2 and 1.8 points here. What does hold is the headline: permuting the two together costs 8.1 points here, far more than either alone.
- Post-hoc (`posthoc.py`): on #1154's own 704 test rows the same permutations give single-column changes of -0.3 and -0.9 points (as reported there) and a joint drop of 5.2 points, as large as the score column's 4.8. So #1154's reading "the stop-position features do nothing" was wrong, although its pre-registered H5 (a single-column test) held as written. The two-feature refit that scored the same on that set is a different matter: it can reach the same accuracy on one test set without showing the stop features are useless (cross-validation inside every earlier data set shows 0.7 to 9 points of gain). #1154's FINDINGS, README, BACKLOG and post are corrected in this PR.

## Disclosure
- Exploration before pre-registration (older data only): cross-validated gains from the stop features, the K = 1 shares and oracle rule on the 2,820 three-node training networks, and the failed uniform-order guess. No fresh network was looked at before the run, other than the 2-network `--quick` check (3-node test case 1, 4-node test case 1).
- The 4-node gain (3.3 points) cleared its 3.0-point bar narrowly.
- All numbers are from `results/results.json` (`scores`) and `results/posthoc.json`.
