# Findings: predictor v2 against tight permutation controls

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json` records 1.2.1.dev1470+gb78d0e342). 1,150 fresh random networks (seed 20261204; hash in `predictions.json`), none looked at before the run. v2's coefficients are frozen (from `disagreement_predictor_v2`). Hypotheses, bars and controls: commit 80f459c1 (full hash 80f459c168a579c0e6438e60c4630910bc16a5e4), before any test network ran. 338 networks were read to the end by PyPhi (no stop); 812 stopped, all with a reported score below -1e-9 (none was floating-point noise, as expected for random networks); 704 of those are 3- or 4-node networks (the H1 population), 108 are 5-node.

| | Result |
|---|---|
| H1 v2 accuracy, stopped random 3- and 4-node, bar 68% | 496/704 = 70.5% (rule R: 468/704 = 66.5%; 47.9% of them disagree) |
| H2 at most 10 of 10,000 label permutations at least as accurate | 0 of 10,000 (null mean 50.2%, sd 1.9 points, 99th percentile 54.5%, max 56.5%) |
| H3 v2 above at least 975 of 1,000 shuffled-training-label refits | 998 of 1,000 (refits: mean 49.1%, sd 10.1 points, range 27.4% to 71.0%, 95th percentile 65.3%, 97.5th 67.3%, 99th 68.6%; 2 refits are above v2) |
| H4 accuracy at 5 nodes >= 60% (testable: 108 scored) | 76/108 = 70.4% |
| H5 permuting a feature costs >= 2.0 points for >= 2 of 4 features | 2 of 4: N_reported/(n-1) -8.4 points, log10(-score) -4.6, stop/n_cuts -0.3, log10(stop+1) -0.8 (the last two are negative drops: accuracy did not fall) |
| H6 recall >= 55% and precision >= 70% | caught 223 of 337 = 66.2%; precision 223/317 = 70.3% (bar met by 0.3 points) |
| C1 (control) no stop means PyPhi equals the full search | 338/338 |
| C2 (positive control) rule R passes the label-permutation test | 0 of 10,000 permutations at least as accurate as R (66.5%) |
| C3 (negative control) placebo labels rejected at p <= 0.05, allowed 2 to 20 of 200 | 13 of 200 (expected about 10) |
| C4 (refit null sanity) refit mean within 45% to 55% | 49.1% |

## What this says
- The label-permutation null is tight: sd 1.9 points around 50.2%, so v2's 70.5% is about 10.8 standard deviations above it (observed maximum of the 10,000 permutations: 56.5%). The refit null from #1145 is wide (sd 10.1 points, 27.4% to 71.0%) because a refit's coefficients point in a random direction; v2 is above 99.8% of it, but the refit null can only reject at the edge, and I would not use it alone.
- The test works in both directions: rule R passes it (C2) and placebo labels reject at 6.5% (13/200) against the nominal 5% (C3).
- Per size (post-hoc, `posthoc.py`): 3 nodes 267/352 = 75.9% (95% Wilson interval 71.1% to 80.0%), 4 nodes 229/352 = 65.1% (59.9% to 69.9%), 5 nodes 76/108 = 70.4% (61.2% to 78.2%). The four-node figure is lower than in #1145 (71.6%); the intervals overlap but 4 nodes is the weak spot here. Pooled with #1145's 3- and 4-node test set: 932/1,301 = 71.6% (69.1% to 74.0%).
- Which features matter (H5): only N_reported/(n-1) and log10(-score) carry v2 on this set. The two stop-position features do nothing when permuted. Post-hoc, one refit of the same logistic regression on those two features alone (same training rows, same code) scores 70.6% on this test set against v2's 70.5%: no loss from dropping the stop-position features. That refit was looked at on this test set and is not a pre-registered predictor. **Correction (added in the `stop_position_matters` PR):** "do nothing" is wrong. Permuting both stop columns together on these same 704 rows costs 5.2 points (the score column alone costs 4.8); each stop column alone costs about nothing here because the model uses the two together. H5 as pre-registered (a single-column test) held as written; its reading did not. The two-feature refit reaching 70.6% is real but does not show the stop features are useless: the refit was fitted on different training rows, and cross-validation inside every earlier data set shows 0.7 to 9 points of gain from the stop features.
- Recall for 3-node networks stays the weak side of v2 (see #1145: 60.1% recall at 3 nodes); not re-examined here (backlog).

## Disclosure
- I used #1145's posthoc refit spread to set the H3 bar; the bars were fixed before this set ran.
- All numbers are from `results/results.json` (`scores`), the post-hoc ones from `results/posthoc.json`. Rows are in `results.json` (`rows`); the permutation analysis can be redone from them with `--from-results`.
- No run defect or peek at test networks beyond the 2-network `--quick` subset (random n=3 i=5 and n=4 i=5) run before the full run.
