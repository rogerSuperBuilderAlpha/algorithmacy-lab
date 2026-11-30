# early_stop_census: whether the early stop changes the reported score across all states

Written and committed before any new Phi was computed at η = 0.20, ε = 0.475 of (3,1,1,1) quota 4. Status: pre-registered.

## Background

Recent studies found that in the three one-light-off states of (3,1,1,1) quota 4, `sia` stops at the first slightly negative cut and never reaches a later cheaper isolate of the off light, so the reported score is not the true minimum normalized score. This study asks whether that early-stop effect holds as a census across all 32 states of the same rule, at one new (η, ε).

## Derivation (already-measured points only; no new Φ)

At already-measured one-light-off points of (3,1,1,1) quota 4 (C15a, S15a, A15a: η = 0.15, ε = 0.470), a derivation-only re-evaluation found that `sia` stops at a slightly negative six-one two-part cut, a later isolate of the off light is cheaper, and the stop cut's cause-side ratio equals 4ε(1 − ε). Those evaluations are not scored here.

At already-measured all-on points (`weighted_state_step` G2: η = 0.15, state 11111), the reported scores just below and just above the later jump are positive (0.000626 and 0.002437). At already-measured all-off points (`other_states_near_switch` Z17 and Z206: state 00000 at η = 0.17 and 0.206), the reported scores just below and just above the usual jump are also positive (about 0.007 and 0.009). Those already-measured evaluations are not scored here.

## Cases (new η and ε; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of all 32 states of (3,1,1,1) quota 4 from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The single (η, ε) below was not previously used for a census of all 32 states. I will not search other ε before scoring.

- Census point: η = 0.20, ε = 0.475, all 32 states of (3,1,1,1) quota 4.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (70%): in every state among the 32 where `sia` stops at a slightly negative cut (Φ < 0), some later cut has a strictly smaller normalized score (the early stop changes the reported score). If no state stops with Φ < 0, H1 is refuted.
- H2 (80%): in all three one-light-off states (11110, 11101, 11011), `sia` stops at a cut with Φ < 0, and a later cut is cheaper than the reported cut.
- H3 (70%): in those three one-light-off states, the stop cut's cause-side ratio equals 4ε(1 − ε) to within 10^{-9}.
- H4 (70%): in the all-on state 11111, the reported score is not below zero.
- H5 (70%): in the all-off state 00000, the reported score is not below zero.

## Scoring rule

SUPPORTED only if the named test holds. The per-state census table is reported in full and is post-hoc except for the named tests above.

## Limits written first

One rule, one (η, ε), 32 states. The census does not claim a jump location, a closed formula for every state's stop cut, or a result at other rules or other noise rates.
