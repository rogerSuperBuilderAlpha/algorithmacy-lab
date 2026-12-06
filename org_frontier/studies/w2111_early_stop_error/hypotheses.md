# w2111_early_stop_error: how large the early-stop score error is on (2,1,1,1)

Written and committed before any new Phi was computed at η = 0.25, ε = 0.470 of (2,1,1,1) quota 3. Status: pre-registered.

## Background

An earlier census of all 32 states of (3,1,1,1) quota 4, and a census of F1, found that in 28 of 32 states PyPhi's walk stops at the first slightly negative cut and a later cut is cheaper, so the reported score is not the true minimum. The size of that gap was then measured on (3,1,1,1) at η = 0.25, ε = 0.470. This study asks whether the same early-stop error appears on the nearby four-voter rule (2,1,1,1) with quota 3, at that same (η, ε). No full 32-state census of this rule at this (η, ε) was previously run. Already-measured points of (2,1,1,1) 11110 in `ratio_other_rules` used other (η, ε) and are not scored here.

## Derivation (already-measured points only; no new Φ)

No already-measured full-walk error table exists for all 32 states of (2,1,1,1) quota 3. This study therefore has no derived error sizes to carry over. Nodes are 0 = S, 1 = the weight-2 voter, and 2, 3, 4 = the three light voters, so the one-light-off states are 11110, 11101, and 11011.

## Cases (new census point; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of all 32 states of (2,1,1,1) quota 3 from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The error is reported nphi minus true-minimum nphi. The single (η, ε) below was not previously used for a census of this rule. I will not search other ε before scoring.

- Error census: η = 0.25, ε = 0.470, all 32 states of (2,1,1,1) quota 3.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (70%): in every state among the 32 where `sia` stops at a slightly negative cut (Φ < 0), the error is strictly positive. If no state stops with Φ < 0, H1 is refuted.
- H2 (65%): in 00000, 11111, 01111, and 10000, the error is 0 (reported nphi equals the true minimum, to within 10^{-15}).
- H3 (70%): in all three one-light-off states (11110, 11101, 11011), `sia` stops at a cut with Φ < 0, and a later cut is cheaper than the reported cut.
- H4 (60%): the three one-light-off states have the same error, to within 10^{-12}.
- H5 (55%): the largest error among the 32 is more than twice the smallest strictly positive error. If no state has a strictly positive error, H5 is refuted.

## Scoring rule

SUPPORTED only if the named test holds. The per-state error table is reported in full and is post-hoc except for the named tests above.

## Limits written first

One rule, one (η, ε), 32 states. No closed formula is claimed for the size of the error. No ranking of which state has the largest error is pre-registered, because this rule has no already-measured 32-state error table.
