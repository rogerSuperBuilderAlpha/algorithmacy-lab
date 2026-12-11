# f1_g222_census: whether the early stop changes the reported score on F1 and on (2,2,2,1,1)

Written and committed before any new Phi was computed at η = 0.20, ε = 0.475 of F1 or of (2,2,2,1,1). Status: pre-registered.

## Background

An earlier census of all 32 states of (3,1,1,1) quota 4 at η = 0.20, ε = 0.475 found that 28 states stop at a slightly negative cut and that in every one of those 28 a later cut is cheaper, so the early stop changes the reported score. The four exceptions were all-on, all-off, S off with all voters on, and S on with all voters off. This study asks whether that picture holds on two nearby rules: F1, (2,2,1,1) quota 4, and the five-voter rule (2,2,2,1,1) quota 4.

## Derivation (already-measured points only; no new Φ)

On F1 state 11110, already-measured points (including F10a at η = 0.10, ε = 0.470 and F20a at η = 0.20, ε = 0.460) found that `sia` stops at position 23 with a slightly negative score and that a later isolate of the off light is cheaper. Those evaluations are not scored here. No census of all 32 F1 states at η = 0.20, ε = 0.475 was previously run. Already-measured all-off and one-light-off windows of (2,2,2,1,1) (`alloff_tt_and_other_states` T and GL) used other ε and are not scored here.

## Cases (new census point; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The single (η, ε) below was not previously used for a census of these rules. I will not search other ε before scoring.

- F1 census: all 32 states of F1, (2,2,1,1) quota 4, at η = 0.20, ε = 0.475. F1 has 1,061 configured cuts.
- (2,2,2,1,1) class representatives, quota 4, at the same (η, ε), eight states: 000000 (all-off), 111111 (all-on), 011111 (S off, all voters on), 100000 (S on, all voters off), 111110 and 111101 (the two one-light-off states), 111011 (one weight-2 voter off), and 101111 (a different weight-2 voter off). This rule has six nodes and 7,896 configured cuts. A full 64-state census is left to the backlog.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (70%): in every F1 state among the 32 where `sia` stops at a slightly negative cut (Φ < 0), some later cut has a strictly smaller normalized score. If no F1 state stops with Φ < 0, H1 is refuted.
- H2 (75%): in both F1 one-light-off states (11110 and 11101), `sia` stops at a cut with Φ < 0, and a later cut is cheaper than the reported cut.
- H3 (70%): in F1 all-on (11111) and F1 all-off (00000), the reported score is not below zero.
- H4 (65%): in both (2,2,2,1,1) one-light-off states (111110 and 111101), `sia` stops at a cut with Φ < 0, and a later cut is cheaper than the reported cut.
- H5 (65%): in (2,2,2,1,1) all-on (111111) and all-off (000000), the reported score is not below zero.

## Scoring rule

SUPPORTED only if the named test holds. The per-state census table is reported in full and is post-hoc except for the named tests above.

## Limits written first

Two rules, one (η, ε). The (2,2,2,1,1) census is only the eight named class representatives, not all 64 states. No closed formula is claimed for every stop cut.
