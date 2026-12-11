# cause_ratio_pos24: a formula for the slightly negative cut, and whether a later cut is the true minimum

Written and committed before any new Phi was computed at a new η or a new ε of state 11110. Status: pre-registered.

## Background

`why_11110_negative_mip` (#1271) found that on state 11110 of (3,1,1,1), quota 4, `sia` stops at SET_UNI/BI position 24 with a slightly negative score whose cause-side uncut/cut ratio is slightly below 1, and that a later isolate-off cut at position 152 is cheaper than the reported cut. This study writes a closed formula for that cause-side ratio, and asks whether position 152 is the true minimum normalized score among all 1,061 configured cuts, not only cheaper than position 24.

## Derivation (already-measured points only; no new Φ)

At the four already-measured points of #1271 (η = 0.10 and 0.30, ε = 0.474 and 0.476) the cause-side ratio of position 24 was 0.997296 and 0.997696, the same at both η, equal to 4ε(1 − ε) to the recorded precision. The same identity holds at the four already-measured L17/L18 window ends of `other_states_near_switch` (ε = 0.47395, 0.47595, 0.4735, 0.4755). So the predicted ratio is r = 4ε(1 − ε), independent of η. For ε < 1/2 this is strictly below 1, which is why the cause side, and the system score, is slightly negative.

A full walk of all 1,061 SET_UNI/BI cuts, already done as derivation at the four L17/L18 window ends (not scored), found a unique minimum normalized score at position 152, the one-way 2-part `{0,1,2,3} → {4}` that isolates the off light. The next cheapest cuts were other splits of the same off light, and position 24 was eighth. Those already-measured walks are not scored here.

## Cases (new η and ε; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of state 11110 from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The four (η, ε) below were not previously measured. I will not search other ε before scoring. The predicted ratio is `derivation.cause_ratio(eps)` = 4ε(1 − ε).

- C15a: state 11110, η = 0.15, ε = 0.470, predicted ratio 0.9964.
- C15b: state 11110, η = 0.15, ε = 0.490, predicted ratio 0.9996.
- C25a: state 11110, η = 0.25, ε = 0.460, predicted ratio 0.9936.
- C25b: state 11110, η = 0.25, ε = 0.485, predicted ratio 0.9991.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A measured cause-side ratio "matches" the formula when the absolute difference is ≤ 10^{-9}.

- H1 (75%): C15a, `sia` stops at position 24, the cause-side ratio of that cut matches 4ε(1 − ε), and the score is below zero.
- H2 (75%): C15b, the same: stop 24, ratio matches, score below zero.
- H3 (70%): C25a, the same: stop 24, ratio matches, score below zero.
- H4 (75%): C25b, the same: stop 24, ratio matches, score below zero.
- H5 (65%): in all four cases, among all 1,061 SET_UNI/BI cuts, the unique minimum normalized score is position 152 (the one-way isolate of the off light).

## Scoring rule

SUPPORTED only if the named test holds. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, four new points. The formula was read off already-measured ratios and has not yet been derived from the TPM term by term. The true-minimum claim is tested only at these four new points.
