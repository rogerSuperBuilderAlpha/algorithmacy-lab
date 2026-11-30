# early_stop_error: how large the early-stop score error is across the 28 states

Written and committed before any new Phi was computed at η = 0.25, ε = 0.470 of (3,1,1,1) quota 4. Status: pre-registered.

## Background

The earlier census `early_stop_census` found that, at η = 0.20, ε = 0.475, 28 of the 32 states of (3,1,1,1) quota 4 stop at a slightly negative cut, and in every one of those 28 a later cut is cheaper, so the reported score is not the true minimum. This study asks how large that error is, and whether the same pattern of errors holds at a new (η, ε).

## Derivation (already-measured points only; no new Φ)

At the already-measured census point (η = 0.20, ε = 0.475), the error is defined as reported normalized score minus the true minimum normalized score, from the full walk of all 1,061 cuts. Those 32 already-measured evaluations are not scored here. The derived errors were:

- The four states that do not stop slightly negative (00000, 11111, 01111, 10000) have error 0.
- The 28 slightly-negative states have strictly positive error, ranging from 0.000598668912 (state 00111) to 0.002205045684 (states 01000 and 11000, a tie for the largest).
- The three one-light-off states (11110, 11101, 11011) share one error, 0.001115780815.
- Several other groups of states also share an error (for example six states share 0.001146109850 and six share 0.001295905362).

## Cases (new η and ε; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of all 32 states of (3,1,1,1) quota 4 from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The error is reported nphi minus true-minimum nphi. The single (η, ε) below was not previously used for this census. I will not search other ε before scoring.

- Error census: η = 0.25, ε = 0.470, all 32 states of (3,1,1,1) quota 4.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (80%): in every state among the 32 where `sia` stops at a slightly negative cut (Φ < 0), the error is strictly positive, and in the four states 00000, 11111, 01111, and 10000 the error is 0 (reported nphi equals the true minimum, to within 10^{-15}).
- H2 (75%): the three one-light-off states (11110, 11101, 11011) have the same error, to within 10^{-12}.
- H3 (70%): states 01000 and 11000 are tied for the strictly largest error among the 32 (each is at least 10^{-12} above every other state's error).
- H4 (70%): in all three one-light-off states, the unique minimum normalized score is an isolate of the off light, so the error is the gap between the stop-cut nphi and that isolate's nphi.
- H5 (60%): the largest error among the 32 is more than twice the smallest strictly positive error.

## Scoring rule

SUPPORTED only if the named test holds. The per-state error table is reported in full and is post-hoc except for the named tests above. The already-measured errors at η = 0.20, ε = 0.475 are derivation and are not scored.

## Limits written first

One rule, one new (η, ε), 32 states. No closed formula is claimed for the size of the error. The ranking in H3 is a qualitative carry-over from one already-measured point.
