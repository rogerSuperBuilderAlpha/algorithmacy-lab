# why_11110_negative_mip: why the 11110 cut stayed a two-part cut of rows 0, 1 and 2, with a slightly negative score

Written and committed before any new Phi was computed at a new η or a new ε of state 11110, and before any Phi for other starting states. Status: pre-registered.

## Background

`other_states_near_switch` (#1261) tested state 11110 of (3,1,1,1), quota 4, at η = 0.17 and 0.18, in windows around a predicted party-pattern jump. There was no jump in either window. The cheapest cut that `sia` reported, at both ends of both windows, was a 2-part cut whose cut rows are 0, 1 and 2, and the scores were slightly below zero (about −0.00026 to −0.00022). Those four already-measured points are reused here only as derivation, not as new tests.

A known property of this PyPhi pin (b78d0e342), documented in `early_stop_rule`, is that `new_big_phi.sia` walks the configured system partitions in order and stops at the first cut whose score is zero or negative (`shortcircuit_func=utils.is_falsy`, and `SystemIrreducibilityAnalysis.__bool__` is true only when phi is positive). The reported cut is then the cheapest among only the cuts that were actually walked.

## Derivation (no new Φ)

The configured partition scheme is SET_UNI/BI. For five nodes the list has 1,061 cuts. The cut that `sia` reported at the four already-measured 11110 window ends is position 24 (0-based): the one-way 2-part `{0,1,2} → {3,4}` (parts `[[0, 1, 2], [3, 4]]`, six ones in the cut matrix, rows 0, 1 and 2). Positions 0–23 were therefore all positive at those points, and position 24 was the first non-positive cut.

At those same already-measured points, evaluating later cuts in the same list (not scored) shows a cheaper (more negative) cut at position 152: the one-way 2-part `{0,1,2,3} → {4}`, which isolates the off light voter. `sia` never reaches it if it stops at position 24. The predicted single-light 2-part cut and the 5-part full split, also evaluated at those points, have positive scores and a higher normalized score than position 24, which is why the predicted jump did not appear.

The slightly negative score of position 24 comes from the cause side: the uncut/cut probability ratio is slightly below 1 (about 0.997), so the backward-looking informativeness is slightly negative, and the system score is the smaller of the two sides.

This study tests whether, at new η of the same state, `sia` again stops at position 24, with a slightly negative score and a cause ratio below 1, and whether the later isolate-off cut is again cheaper than the cut `sia` reports.

## Cases (new η; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of state 11110 from `new_big_phi.sia`, with a counting generator so the stop position is the number of cuts pulled minus one. I will not search other ε before scoring. The four ε below were not previously measured at these η.

- A10a: state 11110, η = 0.10, ε = 0.474.
- A10b: state 11110, η = 0.10, ε = 0.476.
- A30a: state 11110, η = 0.30, ε = 0.474.
- A30b: state 11110, η = 0.30, ε = 0.476.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (65%): A10a, `sia` stops at position 24, the reported cut is the one-way 2-part `{0,1,2} → {3,4}` (rows 0, 1 and 2, six ones), and the score is below zero.
- H2 (65%): A10b, the same MIP type, stop position 24, and a score below zero.
- H3 (60%): A30a, the same MIP type, stop position 24, and a score below zero.
- H4 (60%): A30b, the same MIP type, stop position 24, and a score below zero.
- H5 (70%): in all four cases the cause-side uncut/cut ratio of the reported cut is below 1, and the one-way 2-part `{0,1,2,3} → {4}` (position 152), evaluated at the same point, has a strictly lower normalized score than the cut `sia` reports.

## Scoring rule

SUPPORTED only if the named test holds. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, two new η, four points. The stop-position account uses the already-documented early-stop rule and the already-measured 11110 window ends. I have not tested other starting states, and I have not claimed a closed formula for the cause ratio of position 24.
