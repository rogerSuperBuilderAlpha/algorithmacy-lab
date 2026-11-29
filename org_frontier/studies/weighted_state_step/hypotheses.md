# weighted_state_step: bisect the hidden step of (3,1,1,1) q=4 in the all-on state

Written and committed before any new Phi was computed. Status: pre-registered.

## Background
In `weighted_step_test` (#1179) the rule (3,1,1,1), quota 4, at eta = 0.30 showed no step in whole Phi at the predicted eps* = 0.4905759 (window ratio 1.066). A post-hoc per-state look at the ends of the window (eps* +- 1e-4) showed the all-on state (S and all parties on, written 11111) going from 0.001237 to 0.004887 with its partition changing from a 2-part single-party cut to the full 5-part partition, while a different state (00000) set whole Phi below the window. So I have already seen that state 11111 has a step inside that window; I have not bisected it, and I have seen nothing at eta = 0.15 or 0.40. This study bisects the per-state step and tests the prediction at two new eta.

Setup as before: node S plus four parties with weights (3,1,1,1), quota 4, reading noise eta, flip noise eps, `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Phi from `new_big_phi.sia` for a single state (not the maximum over states). Derivation imported from `weighted_step_test/derivation.py` (merged in #1179) (ones class; least-pivotal parties = the three weight-1 parties).

## Cases (state 11111 unless stated; predicted eps*)
- G1: eta = 0.30, 0.4905759 (already seen to step inside the +-1e-4 window; position and jump factor not yet measured)
- G2: eta = 0.15, 0.4960177 (new)
- G3: eta = 0.40, 0.4913043 (new)
- G1b (exploratory): eta = 0.30, states 01111 and 10000, same predicted eps*. Both rose by a factor about 3.95 across the window in the post-hoc look.

Control (stop as written if it fails): MAJ4 eta = 0.25, whole Phi at eps = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

## Method
Per state, Phi at eps* -1e-4 and +1e-4. If the ratio is above 2.0, bisect to 1e-6 on the geometric-mean level and call it a bracket; the position holds if the predicted value lies in the bracket within 1e-6. Also compute whole Phi (maximum over reachable states) at the bracket ends. Cached under /workspace/votes_scratch/cache.

## Hypotheses (confidence)
- H1 (75%): at G1, G2 and G3 the 11111 state has a bracket containing the predicted eps*.
- H2 (70%): the jump factor across each bracket is 4 within 2%.
- H3 (60%): the partition just below each bracket is a 2-part cut of one weight-1 party's outputs and just above it is the 5-part full partition.
- H4 (50%, exploratory): at G1 the states 01111 and 10000 also have brackets containing 0.4905759.
- H5 (40%): whole Phi shows a factor-above-2.0 step at G2 or G3 (the all-on state is not outcompeted by the all-off state there). I have no whole-Phi information at those eta.

## Scoring rule
SUPPORTED only if every case named meets the test; a case without a bracket counts as refuted. Post-hoc findings are labelled and not scored.

## Limits written first
One rule only; four parties. The G1 position is not fully prospective, since I have seen that the step lies within +-1e-4 of the prediction.
