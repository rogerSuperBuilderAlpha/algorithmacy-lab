# Findings: which networks disagree with the full search

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f. 1,068 test networks, fresh seed 20261129 (hash of all networks in `predictions.json`): 400 random 3-node, 400 random 4-node, 100 random 5-node, 168 ring networks. Rule R, null E and the bars: commit 71afe550, before any test network ran (the only PyPhi runs before it were on the 300 training networks of `full_search_cut`; disclosed in `hypotheses.md`). For each network PyPhi's `system_intrinsic_information` gave the state, `new_big_phi.sia` PyPhi's answer, `evaluate_partition` every cut; "disagree" = the smallest `sia_minimization_key` over all cuts is below the key of PyPhi's reported cut (PyPhi's own comparison). No network had an empty reported cut.

| | Result |
|---|---|
| H1 R predicts "full search lower" -> it is, bar >= 95% (random 3 and 4 nodes) | 92/92 |
| H2 R's accuracy over stopped random 3- and 4-node networks, bar >= 65% | 385/596 = 64.6% (REFUTED as written) |
| H3 null E overshoots the observed count by more than 20% | expected 521.7, observed 303 (+72%) |
| H4 R precision at five nodes, bar >= 90%, judged only with >= 10 predicted | 8/8 but only 8 predicted: not testable |
| H5 R precision on rings | no stopped ring network: not testable |
| H6 share of stopped random 3- and 4-node networks that disagree, window 35% to 60% | 303/596 = 50.8% |
| C1 (control) no stop -> PyPhi equals the full search | 391/391 |

## Counts
- Random 3 nodes: 301 of 400 stopped, 146 of those disagree; R predicted 65, all 65 disagreed.
- Random 4 nodes: 295 of 400 stopped, 157 disagree; R predicted 27, all 27 disagreed.
- Random 5 nodes: 81 of 100 stopped, 45 disagree; R predicted 8, all 8 disagreed.
- Not stopped (PyPhi read every cut and phi > 0): 223 random networks (99, 105, 19 at 3, 4, 5 nodes) and all 168 ring networks.
- Over all 900 random networks 348 (38.7%) have a lower full-search score; the median gap in score is 0.0195 and the largest 0.292.

## H2 refuted, and what changed from the training set
R was fitted on the training networks where it had precision 43/43, accuracy 72.9% and caught 43 of 103 disagreements (42%). On the test set precision held (92/92) but R caught only 92 of 303 (30%): every one of its 211 errors is a disagreement it called agreement. Post-hoc breakdown (not pre-registered; training in brackets, computed from the same training networks): three nodes accuracy 73.1% (73.8%), 65 of 146 disagreements caught, 45% (48%); four nodes accuracy 55.9% (71.3%), 27 of 157 caught, 17% (28%); five nodes 54.3%, 8 of 45 caught, 18%. The share of stopped four-node networks that disagree was 53.2% on the test set against 40% on the training set (32 of 80), so with a recall that low the same rule scores much lower. The rule travelled to three nodes and did not to four or five. I did not refit on the test set.

## Null E
E treats the order of scores along the list as random, and so expects disagreement whenever PyPhi stopped early. It over-predicted (521.7 against 303), as on the training set (191.1 against 103). The best cuts are not spread evenly along the list: a stop early in the list is no guarantee of a better cut later.

## Rings (first structured non-hub family; post-hoc description)
In all 168 ring networks PyPhi read every cut (no cut had phi <= 0), so it equals the full search (inside C1). Post-hoc: phi is the same for every present state at a given size and noise: 3 nodes 1.5879, 0.9403, 0.3330; 4 nodes 1.5085, 0.7992, 0.2331; 5 nodes 1.4330, 0.6793, 0.1632 for q = .05, .15, .30. I did not derive this. It means the ring family cannot test a rule about stopped networks.

## The PyPhi lines the argument rests on (pinned commit, package-relative paths)
- `new_big_phi/__init__.py` 380-392 and `parallel/__init__.py` 68-80: the walk stops at the first cut that is not positive (line 389; test at line 77 of the second file).
- `new_big_phi/__init__.py` 394-408 and 290-294: the selection loop and `sia_minimization_key` = (normalized_phi, -phi); `data_structures/pyphi_float.py` 8-26: keys compare with PyPhi's tolerance, which is why the full search here uses PyPhi's own key.
- `new_big_phi/__init__.py` 251-253: `normalized_phi = phi * norm`; with the SET_UNI/BI scheme the normalisation is 1 / (number of links the cut severs), which I verified as score = phi / N on all 19,400 non-zero cut values of the training networks (not re-verified on the test networks).
- If PyPhi read every cut the reported cut is the minimum over all of them, i.e. the full search (C1).

## Disclosure
The first `--quick` look (two networks, random 3-node i = 0 and a ring) ran after the pre-registration commit and before the full run; both networks were ones where the walk did not stop. I then changed the CI quick cases to random 3-node networks i = 6 and i = 7 (both stopped and disagree) after the full run; `run_case` and the scoring were not changed. No hypothesis, bar or network was changed after the commit.

## Limits
Random fully connected networks of 3, 4 and 5 nodes with node probabilities uniform in 0.02 to 0.98, one family of rings, one partition scheme (SET_UNI/BI). The 5-node and ring tests could not be judged by the rules I set. Rule R uses the size of the reported cut, which needs only PyPhi's own answer, not later cuts; it is a fit and failed its accuracy bar. The question "which networks disagree" has no good predictor yet.
