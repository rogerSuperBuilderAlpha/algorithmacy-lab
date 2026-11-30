# f1_early_stop_error: how large the early-stop score error is on F1

Written and committed before any new Phi was computed at η = 0.25, ε = 0.470 of F1, (2,2,1,1) quota 4. Status: pre-registered.

## Background

The census `f1_g222_census` found that, at η = 0.20, ε = 0.475, 28 of the 32 states of F1 stop at a slightly negative cut, and in every one of those 28 a later cut is cheaper, so the reported score is not the true minimum. A companion study, `early_stop_error`, measured the size of that gap on (3,1,1,1) at η = 0.25, ε = 0.470. This study asks how large the same error is on F1, at that same new (η, ε).

## Derivation (already-measured points only; no new Φ)

At the already-measured F1 census point (η = 0.20, ε = 0.475), the error is reported normalized score minus the true minimum normalized score, from the full walk of all 1,061 cuts. Those 32 already-measured evaluations are not scored here. The derived errors were:

- The four states that do not stop slightly negative (00000, 11111, 01111, 10000) have error 0.
- The 28 slightly-negative states have strictly positive error, ranging from 0.000932216875 (states 00001 and 00010) to 0.003073040338 (state 01011).
- The two one-light-off states (11110, 11101) share one error, 0.001479999010 (01101 and 01110 share that same error).
- The largest of those 28 errors is more than twice the smallest (about 3.30 times).

## Cases (new η and ε; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of all 32 states of F1, (2,2,1,1) quota 4, from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The error is reported nphi minus true-minimum nphi. The single (η, ε) below was not previously used for a census of F1. I will not search other ε before scoring.

- Error census: η = 0.25, ε = 0.470, all 32 states of F1, (2,2,1,1) quota 4.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (75%): in every state among the 32 where `sia` stops at a slightly negative cut (Φ < 0), the error is strictly positive, and in the four states 00000, 11111, 01111, and 10000 the error is 0 (reported nphi equals the true minimum, to within 10^{-15}). If no F1 state stops with Φ < 0, H1 is refuted.
- H2 (70%): the two one-light-off states (11110, 11101) have the same error, to within 10^{-12}.
- H3 (75%): in both one-light-off states, `sia` stops at a cut with Φ < 0, and a later cut is cheaper than the reported cut.
- H4 (65%): in both one-light-off states, the minimum normalized score is unique (`n_at_min` = 1).
- H5 (60%): the largest error among the 32 is more than twice the smallest strictly positive error.

## Scoring rule

SUPPORTED only if the named test holds. The per-state error table is reported in full and is post-hoc except for the named tests above. The already-measured errors at η = 0.20, ε = 0.475 are derivation and are not scored.

## Limits written first

One rule, one new (η, ε), 32 states. No closed formula is claimed for the size of the error. No ranking of which state has the largest error is pre-registered, because the already-measured F1 ranking differed from the (3,1,1,1) ranking.
