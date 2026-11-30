# why_11011_cut26: why the 11011 walk stops at cut 26

Written and committed before any new Phi was computed at a new η or a new ε of state 11011. Status: pre-registered.

## Background

`sister_11110_states` found that on state 11011 of (3,1,1,1), quota 4 — first light off, the other two on — the predicted stop at the isolate-off cut (position 45) failed. The walk stopped at position 26, a different six-one two-part cut `{0,3,4} → {1,2}`, with a slightly negative score. The isolate-off cut was still cheaper and was never reached.

## Derivation (already-measured points only; no new Φ)

At the two already-measured points of that study (B10: η = 0.10, ε = 0.474; B30: η = 0.30, ε = 0.476) a derivation-only re-evaluation found:

- The walk stops at position 26. Positions 24 and 25, which come first, are both strictly positive, so the walk continues past them. (On 11110 and 11101, position 24 itself is already slightly negative, which is why those walks stop earlier.)
- The cause-side uncut/cut ratio of position 26 equals 4ε(1 − ε) to machine precision, the same formula as position 24 on 11110 and 11101, and is independent of η (0.997296 at ε = 0.474; 0.997696 at ε = 0.476).
- A full walk of all 1,061 configured cuts finds a unique minimum normalized score at position 45, the one-way isolate of the off light (node 2), whose cause-side ratio equals 2ε. That cut is never reached because the walk stops at 26.

Those already-measured evaluations are not scored here.

## Cases (new η and ε; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of state 11011 from `new_big_phi.sia`, with a counting generator, scores of positions 24, 25, and 45, and a full walk of all configured cuts to locate the minimum normalized score. The four (η, ε) below were not previously measured for state 11011. I will not search other ε before scoring. The predicted ratio is `derivation.cause_ratio(eps)` = 4ε(1 − ε).

- A15a: state 11011, η = 0.15, ε = 0.470, predicted ratio 0.9964.
- A15b: state 11011, η = 0.15, ε = 0.490, predicted ratio 0.9996.
- A25a: state 11011, η = 0.25, ε = 0.460, predicted ratio 0.9936.
- A25b: state 11011, η = 0.25, ε = 0.485, predicted ratio 0.9991.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A measured cause-side ratio "matches" the formula when the absolute difference is ≤ 10^{-9}.

- H1 (75%): in all four cases, `sia` stops at position 26, the one-way 2-part `{0,3,4} → {1,2}`.
- H2 (75%): in all four cases, the cause-side ratio of that cut matches 4ε(1 − ε), and the stop score is below zero.
- H3 (70%): in all four cases, positions 24 and 25 are both strictly positive, which is why the walk reaches 26.
- H4 (70%): in all four cases, the later isolate-off cut at position 45 is cheaper (more negative normalized score) than the reported cut.
- H5 (65%): in all four cases, among all 1,061 SET_UNI/BI cuts, the unique minimum normalized score is position 45 (the one-way isolate of the off light).

## Scoring rule

SUPPORTED only if the named test holds in all four cases. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, four new points. The formula was read off already-measured ratios and has not yet been derived from the TPM term by term.
