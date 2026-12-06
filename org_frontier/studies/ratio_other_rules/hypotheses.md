# ratio_other_rules: whether 4ε(1 − ε) holds for another state and another rule

Written and committed before any new Phi was computed at a new η or a new ε of state 11101, or at any (η, ε) of (2,1,1,1). Status: pre-registered.

## Background

`cause_ratio_pos24` (#1279) found that on state 11110 of (3,1,1,1), quota 4, the cause-side uncut/cut ratio of SET_UNI/BI position 24 equals 4ε(1 − ε) to machine precision, independent of η. This study asks whether that formula also holds for a different starting state of the same rule, and for the same-numbered cut of a nearby four-voter rule.

## Derivation (already-measured points only; no new Φ)

At the two already-measured points of `sister_11110_states` for state 11101 (A10: η = 0.10, ε = 0.474; A30: η = 0.30, ε = 0.476) a derivation-only re-evaluation found that the walk again stops at position 24, the one-way 2-part `{0,1,2} → {3,4}`, and that the cause-side ratio of that cut equals 4ε(1 − ε) to machine precision (0.997296 at ε = 0.474; 0.997696 at ε = 0.476). The later isolate-off cut at position 301 is cheaper. Those already-measured evaluations are not scored here.

The same-numbered cut on (2,1,1,1), quota 3, state 11110 has not been evaluated. The prediction is that its cause-side ratio also equals 4ε(1 − ε), whether or not the walk stops there.

## Cases (new points; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia`, with a counting generator, an explicit evaluation of position 24, and, for the 11101 cases, a full walk of all configured cuts. The four (η, ε) of 11101, and both (η, ε) of (2,1,1,1), were not previously measured. I will not search other ε before scoring. The predicted ratio is `derivation.cause_ratio(eps)` = 4ε(1 − ε).

- S15a: (3,1,1,1) quota 4, state 11101, η = 0.15, ε = 0.470, predicted ratio 0.9964.
- S15b: (3,1,1,1) quota 4, state 11101, η = 0.15, ε = 0.490, predicted ratio 0.9996.
- S25a: (3,1,1,1) quota 4, state 11101, η = 0.25, ε = 0.460, predicted ratio 0.9936.
- S25b: (3,1,1,1) quota 4, state 11101, η = 0.25, ε = 0.485, predicted ratio 0.9991.
- R15: (2,1,1,1) quota 3, state 11110, η = 0.15, ε = 0.470, predicted ratio 0.9964.
- R30: (2,1,1,1) quota 3, state 11110, η = 0.30, ε = 0.476, predicted ratio 0.997696.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A measured cause-side ratio "matches" the formula when the absolute difference is ≤ 10^{-9}.

- H1 (75%): in all four 11101 cases, `sia` stops at position 24 and the cause-side ratio of that cut matches 4ε(1 − ε).
- H2 (75%): in all four 11101 cases, the stop score is below zero.
- H3 (65%): in all four 11101 cases, among all 1,061 SET_UNI/BI cuts, the unique minimum normalized score is position 301 (the one-way isolate of the off light).
- H4 (55%): at R15, the cause-side ratio of SET_UNI/BI position 24 matches 4ε(1 − ε).
- H5 (55%): at R30, the cause-side ratio of SET_UNI/BI position 24 matches 4ε(1 − ε).

## Scoring rule

SUPPORTED only if the named test holds. Post-hoc findings are labelled and not scored.

## Limits written first

Two rules, two states, six new points. H4 and H5 are lower confidence because position 24 of (2,1,1,1) has not been evaluated even as derivation. The formula has not yet been derived from the TPM term by term.
