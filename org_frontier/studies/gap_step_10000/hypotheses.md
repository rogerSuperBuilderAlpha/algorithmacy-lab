# gap_step_10000: bisect the jump of state 10000 at η = 0.15 that sits between the ones-class and zeros-class windows

Written and committed before any new Phi was computed. Status: pre-registered.

## Background
In `other_state_steps` (#1197) the rule (3,1,1,1), quota 4, state 10000 (source on, every voter off) at η = 0.15 had no up-step in the ones-class window around 0.4960177 and no up-step in the zeros-class window around 0.4790247. The pre-registered window ends already showed a change of MIP type between those two windows: at ε = 0.4791247 (high end of the zeros-class window) the MIP is a 2-part cut of one weight-1 party and Φ = 0.000807184; at ε = 0.4959177 (low end of the ones-class window) the MIP is the 5-part full partition and Φ = 0.002854395. The ratio across those two already-measured points is 3.53, which is not a tight bracket. I have not bisected the interval, so I do not know the step position or the tight jump factor.

This study bisects that interval. I have no table-derived position to test: both existing formulas missed. The measurement is the point of the study; any formula fitted afterwards is post-hoc and not scored.

Setup as before: node S plus four parties with weights (3,1,1,1), quota 4, reading noise η = 0.15, flip noise ε, `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia` for state 10000. The two interval ends used as the starting window are the already-measured points from #1197 listed above.

## Case
- G15: state 10000, η = 0.15, starting window (0.4791247, 0.4959177]. No predicted ε*.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

## Method
Phi at the two starting-window ends (recomputed and cached under /workspace/votes_scratch/cache). If the ratio is above 2.0, bisect to 1e-6 on the geometric-mean level and call it a bracket. Record the jump factor and the MIP type on both sides. I will not search outside this window before scoring.

## Hypotheses (confidence)
- H1 (80%): G15 has an up-step (ratio above 2.0) in the starting window, and the jump factor across the tight bracket is 4 within 2%. The existence of some increase is not fully prospective (I have already seen the 3.53 ratio across the wide window); the tight jump factor of 4 is the part being tested.
- H2 (75%): the partition just below the bracket is a 2-part cut of one weight-1 party's outputs (rows 2, 3 or 4) and just above it is the 5-part full partition.

## Scoring rule
SUPPORTED only if the named test holds; no bracket counts as refuted for both. Post-hoc findings, including any formula fitted to the measured position, are labelled and not scored.

## Limits written first
One rule, one state, one η. No prospective position. H1's existence claim is partly informed by the #1197 window ends.
