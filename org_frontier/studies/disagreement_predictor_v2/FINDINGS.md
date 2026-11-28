# Findings: a better predictor of which networks disagree with the full search

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json` records 1.2.1.dev1470+gb78d0e342). 1,334 test networks, fresh seed 20261202 (hash of all networks in `predictions.json`): 950 random (400 three-node, 400 four-node, 150 five-node) and 384 structured (168 parity-hub, 168 line, 48 two-pairs). Predictor v2, rule R, the bars and the controls: commit 4fa0bb3b, before any test network ran (a first two-network `--quick` look at random i = 0 and 1, both networks where the walk did not stop, ran after it and before the full run; I then changed the CI quick cases to i = 5 and 6 after the full run, with `run_case` and the scoring unchanged). For each network PyPhi's `system_intrinsic_information` gave the state, `new_big_phi.sia` PyPhi's answer and `evaluate_partition` every cut; "disagree" = the smallest `sia_minimization_key` over all cuts is below the key of PyPhi's reported cut (PyPhi's own comparison, as in `disagreement_predictor`).

Predictor v2 is a logistic regression fitted by `fit_v2.py` on the 677 stopped random networks that were the test set of PR #1132 (training accuracy 73.3%, 10-fold cross-validated 72.7%); features: stop position / list length, links severed by the reported cut / (n - 1), log10 of minus the reported score, log10(stop + 1). It is a fit, not a derivation.

| | Result |
|---|---|
| H1 v2 accuracy, stopped random 3- and 4-node, bar 68% | 436/597 = 73.0% |
| H2 v2 accuracy beats rule R by at least 3 points | 436 vs 392 (R 65.7%): +7.4 points |
| H3 v2 recall >= 55% and precision >= 70% | caught 202 of 293 = 68.9%; precision 202/272 = 74.3% (R: 90 of 293 = 30.7%, precision 90/92) |
| H4 accuracy at 4 nodes >= 65%, at 5 nodes >= 60% | 222/310 = 71.6% (R 182 = 58.7%); 81/120 = 67.5% (R 63 = 52.5%) |
| H5 beats the majority class by >= 10 points | 436 vs 304 of 597 (50.9%): +22.1 points |
| H6 structured networks, v2 accuracy >= 60% (testable: 202 stopped scored) | 182/202 = 90.1% as scored; 28 of the 202 are floating-point noise, see Correction (154/174 = 88.5% without them) |
| C1 (control) no stop means PyPhi equals the full search | 269/269 |
| C2 (control) label-shuffled fit has accuracy <= 60% on the test | 348/597 = 58.3% (passed, but see below) |

## Counts
- Random 3 nodes: 287 of 400 stopped, 138 disagree; v2 predicted 101 and caught 83 (recall 60.1%, precision 82.2%). R: 210 of 287 right (73.2%).
- Random 4 nodes: 310 of 400 stopped, 155 disagree; v2 predicted 171 and caught 119 (recall 76.8%, precision 69.6%).
- Random 5 nodes: 120 of 150 stopped, 60 disagree; v2 predicted 75 and caught 48 (recall 80.0%, precision 64.0%).
- Over stopped random 3- and 4-node networks the share that disagree is 293/597 = 49.1% (it was 50.8% in PR #1132). v2 made 91 false negatives and 70 false positives.
- Structured: 132 of 168 parity-hub networks stopped; the 36 that did not are, at every size and noise level, the 4 states where all the people agree and the hub is on or off (3 nodes 000, 011, 100, 111; 4 nodes 0000, 0111, 1000, 1111; 5 nodes 00000, 01111, 10000, 11111; the first bit is the hub). All 168 line networks (stop at position 0 in 42, at 1 in 126) and all 48 two-pair networks (position 3 in all) stopped. Parity-hub stop positions: 0 (16), 2 (44), 5 (28), 6 (12), 7 (8), 24 (16), 26 (8).
- The scoring needs a negative reported score (the feature is log10 of minus the score). 146 stopped structured networks were reported with phi equal to 0 or about 1e-16 (reducible): all 48 pairs, 98 line networks (18, 32, 48 at 3, 4, 5 nodes). They are not scored by any hypothesis (counted in `results.json` as `stopped_not_scored`); this exclusion was in `run.py` and not in `hypotheses.md`. For two of them (5-node line, noise .3, states 01000 and 01001) the comparison called "disagree" from score differences of 1e-17 against 0 (float noise; no hypothesis uses them).

## What the controls show
C1 passed as in PR #1132. C2 passed as written (58.3% < 60%) but it is a weak control: a shuffled-label fit is a random line through the same features, and the features are strongly related to the label on this test set, so a random fit that happens to point the right way scores well. Post-hoc (not pre-registered, `posthoc.py`, 300 shuffled fits, seeds 1000 to 1299, on the same 597 test networks): mean accuracy 49.5%, sd 10.6 points, minimum 29.1%, 95th percentile 66.0%, maximum 74.5%; 2 of 300 shuffles scored at least v2's 73.0%. So v2's accuracy is above the 95th percentile of random fits but not beyond all of them, and the pre-registered C2 should have been a permutation distribution with a percentile bar.

## Structured networks (post-hoc description, partly H6)
- Line (node 0 copies itself, node i copies node i - 1): PyPhi's walk stopped in all 168. **Corrected (see Correction below):** 42 of them have a truly negative reported score (all 42 disagree with the full search; v2 42/42, and "always disagree" also 42/42); the other 126 have a reducible whole (phi exactly 0 or about +-1e-16), of which 28 were scored in the table above because their reported score happened to be about -1e-16. The original text said 70 and 98.
- Parity hub (hub = parity of the people, people copy the hub): 132 stopped with a negative reported score; 124 disagree. v2 was right in 112 of 132 (84.8%); "always disagree" would be right in 124 (93.9%). So H6 passed on a bar of 60%, and v2 does worse than a constant guess on this family.
- Two disjoint pairs: reported phi 0 in all 48 (the whole is disconnected), so nothing to score.
- H6 is therefore a pass as written and not evidence that v2 transfers: in the structured families nearly every stopped network with a negative reported phi disagrees.

## What this does not show
- v2 is a fit to 677 networks and is tested on a different draw from the same random distribution. It says nothing about networks drawn another way. The structured families were not used to fit and are almost all "disagree".
- It uses PyPhi's reported cut and stop position, so it saves nothing: you need PyPhi's answer first. It says how far to trust PyPhi's reported cut, not what the best cut is.
- The permutation numbers and the structured-family descriptions are post-hoc. The 126 line networks that stopped at position 1 are outside `position_one_proof`, which is about the threshold-hub model; I did not examine why the line stops there (the reported phi is 0 or about 1e-16 in most of them).

## The PyPhi lines the argument rests on (pinned commit, package-relative paths)
- `new_big_phi/__init__.py` 380-392 and `parallel/__init__.py` 68-80: the walk stops at the first cut that is not positive (line 389; test at line 77 of the second file).
- `new_big_phi/__init__.py` 394-408 and 290-294: the selection loop and `sia_minimization_key` = (normalized_phi, -phi); `data_structures/pyphi_float.py` 8-26: keys compare with PyPhi's tolerance.
- `new_big_phi/__init__.py` 251-253: `normalized_phi = phi * norm`; with the SET_UNI/BI scheme the normalisation is 1 / (number of links the cut severs) (verified in PR #1132 as score = phi / N on the 19,400 non-zero cut values of its training networks; not re-verified here).
- If PyPhi read every cut the reported cut is the minimum over all of them, i.e. the full search (C1).

## Disclosure
Before registration I explored only the 677 training rows (thresholds, trees, logistic and boosted models with cross-validation; see `hypotheses.md`). The test networks were drawn from `laws.py` with a new seed and not looked at before registration. No hypothesis, bar, coefficient or network was changed after the commit.

## Correction (added in the PR for `line_position_one`, after this study was merged)
In the structured-network text above, 28 of the 70 line networks counted as "scored, negative reported score, disagree" have a reported score of about 1e-16 (floating-point noise from a cut whose phi is exactly 0, see `line_position_one`), and their "disagree" comes from differences of that size. `results.json` is unchanged; it records these 28 rows with `v2` and `disagree` both true. Counting them out: scored structured networks are 174 (132 parity hub, 42 line), v2 is right in 154 (88.5%), and always guessing "disagree" is right in 166 (95.4%); the line family has 42 real disagreements, not 70, and 126 line networks (not 98) had a reported phi of 0 or about 1e-16. H6 still passes on its 60% bar either way, and the conclusion that it is not evidence of transfer is unchanged. No random-network number (H1 to H5, C1, C2) is affected: none of the 717 scored random networks has a reported score below 1e-9 in magnitude. I should have excluded reported scores at floating-point noise in `run.py`.
