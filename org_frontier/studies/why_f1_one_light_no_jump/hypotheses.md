# why_f1_one_light_no_jump: why one-light-off of F1 does not jump

Written and committed before any new Phi was computed at a new η or a new ε of F1 state 11110. Status: pre-registered.

## Background

`alloff_tt_and_other_states` found that one-light-off of F1, (2,2,1,1) quota 4, did not jump where the table formula predicted, and that the cheapest reported cut stayed slightly negative. This study asks why: whether `sia` stops early at a slightly negative cut and never reaches a later cheaper isolate of the off light, the same early-stop pattern already seen on (3,1,1,1).

## Derivation (already-measured points only; no new Φ)

At the two already-measured window ends of that study (FL20-lo: η = 0.20, ε = 0.48471; FL20-hi: η = 0.20, ε = 0.48671) a derivation-only re-evaluation found:

- The walk stops at SET_UNI/BI position 23, the 2-part `{0,1,2} | {3,4}` with cut-matrix rows [3, 4] (a joint cut of both lights), six ones, and a slightly negative score. The negative score sits on the effect side; the cause-side ratio is about 1.17333, not 4ε(1 − ε).
- A full walk of all 1,061 configured cuts finds a unique minimum normalized score at position 151, the one-way 2-part `{0,1,2,3} | {4}` with rows [4] (isolate of the off light from the other direction). Position 152, the opposite isolate, is second cheapest, and its cause-side ratio equals 2ε. Neither is reached, because the walk stops at 23.

Those already-measured evaluations are not scored here.

## Cases (new η and ε; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of F1 state 11110 from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The four (η, ε) below were not previously measured. I will not search other ε before scoring.

- F10a: state 11110, η = 0.10, ε = 0.470.
- F10b: state 11110, η = 0.10, ε = 0.490.
- F30a: state 11110, η = 0.30, ε = 0.470.
- F30b: state 11110, η = 0.30, ε = 0.490.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (75%): in all four cases, `sia` stops at position 23, the 2-part `{0,1,2} | {3,4}` with cut-matrix rows [3, 4].
- H2 (75%): in all four cases, the stop score is below zero.
- H3 (70%): in all four cases, the later isolate of the off light at position 151 is cheaper (more negative normalized score) than the reported cut.
- H4 (65%): in all four cases, among all 1,061 SET_UNI/BI cuts, the unique minimum normalized score is position 151.
- H5 (60%): in all four cases the walk does not jump: the reported cut at the lower ε and at the higher ε is the same two-part cut of rows [3, 4] (no change of MIP type across the pair).

## Scoring rule

SUPPORTED only if the named test holds in all four cases. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, four new points. No closed formula is claimed for the cause-side ratio of the stop cut. The no-jump claim is only that the reported cut type is the same at both ends of each η pair, not a full bisection for a jump elsewhere.
