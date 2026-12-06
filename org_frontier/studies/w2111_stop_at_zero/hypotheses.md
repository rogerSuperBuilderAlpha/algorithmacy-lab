# w2111_stop_at_zero: why (2,1,1,1) stops at exactly zero in 11110 and 11101

Written and committed before any new Phi was computed at η = 0.20, ε = 0.465 of (2,1,1,1) quota 3. Status: pre-registered.

## Background

The error census `w2111_early_stop_error` found that, at η = 0.25, ε = 0.470, states 11110 and 11101 of (2,1,1,1) quota 3 stop at a cut whose score is exactly zero, not slightly negative, though a later cut is cheaper. This study asks why that stop is exactly zero, and whether the same stop appears at a new misreading rate and a new noise rate.

## Derivation (already-measured points only; no new Φ)

Nodes are 0 = S, 1 = the weight-2 voter, and 2, 3, 4 = the three light voters. At three already-measured points of state 11110 on this rule, `sia` stopped at position 23 with Φ exactly 0. That stop cut was the same two-part cut in all three: rows [3, 4], parts [[0, 1, 2], [3, 4]] — a joint cut of lights 3 and 4.

- R15 (`ratio_other_rules`): η = 0.15, ε = 0.470, stop at 23, Φ = 0, cause-side ratio 1.105.
- R30 (`ratio_other_rules`): η = 0.30, ε = 0.476, stop at 23, Φ = 0, cause-side ratio 1.12.
- Census (`w2111_early_stop_error`): η = 0.25, ε = 0.470, stop at 23, Φ = 0, cause-side ratio 1.125.

The cause-side ratio is therefore not a constant, and no formula for it is claimed here. At the census point, the same exact-zero stop at that same cut also appeared in all eight states in which lights 3 and 4 are in opposite states: 00001, 00010, 01101, 01110, 10001, 10010, 11101, and 11110. In each of those eight, a later cut was cheaper. The contrast state 11011, in which lights 3 and 4 are both on, stopped at position 26 with Φ = −0.000307188410, a different cut (rows [0, 3, 4]), not at Φ = 0. Those already-measured evaluations are not scored here.

## Cases (new η and ε; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of the named states of (2,1,1,1) quota 3 from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The single (η, ε) below was not previously used for this rule. I will not search other ε before scoring.

- η = 0.20, ε = 0.465, states 11110, 11101, the other six opposite-light states listed above, and the contrast state 11011.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (80%): in both 11110 and 11101, `sia` stops at a cut with Φ = 0, to within 10^{-15}.
- H2 (80%): in both of those states, the stop is at position 23, and the stop cut has rows [3, 4] and parts [[0, 1, 2], [3, 4]].
- H3 (75%): in each of the other six opposite-light states (00001, 00010, 01101, 01110, 10001, 10010), `sia` also stops at a cut with Φ = 0 (within 10^{-15}) at that same position and the same cut.
- H4 (75%): in 11011, `sia` does not stop at a cut with Φ = 0 (within 10^{-15}).
- H5 (80%): in both 11110 and 11101, a later cut is cheaper than the reported cut.

## Scoring rule

SUPPORTED only if the named test holds. The cause-side ratio of the stop cut, and the identity of the later cheaper cut, are reported in full and are post-hoc except for the named tests above. The already-measured points are derivation and are not scored.

## Limits written first

One rule, one quota, one new (η, ε), nine states. No closed formula is claimed for the cause-side ratio of the stop cut, or for why the score is exactly zero.
