# sister_11110_states: the first non-positive cut when a different light voter is off

Written and committed before any Phi was computed for states 11101 or 11011 of (3,1,1,1), quota 4. Status: pre-registered.

## Background

`why_11110_negative_mip` (#1271) found that on state 11110 (the last light voter off), `sia` stops at SET_UNI/BI position 24, the one-way 2-part `{0,1,2} → {3,4}`, with a slightly negative score, and a later isolate-off cut at position 152 is cheaper but is never reached. This study tests the two sister states in which a different light voter is off: 11101 (light 3 off) and 11011 (light 2 off). Nodes are 0 = S, 1 = the weight-3 voter, and 2, 3, 4 = the three weight-1 voters.

## Derivation (partition order only; no sia on the new states)

The configured list is SET_UNI/BI, 1,061 cuts. Lights 3 and 4 are exchangeable in the mechanism, and position 24 cuts symmetrically toward both of them, so for 11101 the first non-positive cut should again be position 24. The isolate-off analog for that state is the one-way 2-part `{0,1,2,4} → {3}`, at position 301, after 24, so `sia` would not reach it if it stops at 24.

For 11011 the off light is node 2, which sits in the *source* of position 24, so that cut is a different kind: `{S, heavy, off light} → {two on lights}`. The isolate-off cut of node 2, `{0,1,3,4} → {2}`, sits at position 45, after 24. The symmetric analogs of position 24 sit even later (positions 173 and 280). The prediction is that position 24 is no longer the first non-positive cut, and that the walk stops at position 45, the isolate of the off light.

## Cases (new states; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia`, with a counting generator so the stop position is the number of cuts pulled minus one. The (η, ε) pairs below were measured for 11110, not for these states. I will not search other ε before scoring.

- A10: state 11101, η = 0.10, ε = 0.474.
- A30: state 11101, η = 0.30, ε = 0.476.
- B10: state 11011, η = 0.10, ε = 0.474.
- B30: state 11011, η = 0.30, ε = 0.476.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (70%): A10, `sia` stops at position 24, the reported cut is the one-way 2-part `{0,1,2} → {3,4}` (rows 0, 1 and 2, six ones), and the score is below zero.
- H2 (65%): A30, the same MIP type, stop position 24, and a score below zero.
- H3 (50%): B10, `sia` does not stop at position 24; it stops at position 45, the reported cut is the one-way 2-part `{0,1,3,4} → {2}` (isolating the off light), and the score is below zero.
- H4 (50%): B30, the same: stop position 45, isolate-off of node 2, score below zero.
- H5 (70%): in A10 and A30, the one-way 2-part `{0,1,2,4} → {3}` (position 301), evaluated at the same point, has a strictly lower normalized score than the cut `sia` reports.

## Scoring rule

SUPPORTED only if the named test holds. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, two new states, four points. Partition positions come from the configured list only. I have not claimed a closed formula for the cause-side ratio of these sister cuts.
