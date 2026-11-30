# other_quotas_early_stop: whether the early-stop pattern and the ratio formula hold at other quotas

Written and committed before any new Phi was computed at quota 3 or quota 5 of (3,1,1,1). Status: pre-registered.

## Background

At the usual quota 4, one-light-off of (3,1,1,1) stops at a slightly negative six-one two-part cut whose cause-side ratio is 4ε(1 − ε), and a later isolate of the off light is cheaper than the reported cut. A family of six cuts (positions 24, 171, 280, 203, 412, and 511 on state 11110) shares that ratio at quota 4. This study asks whether that picture still holds at the neighboring quotas 3 and 5. Changing the quota changes the TPM, so these are new experiments, not a re-scoring of quota 4.

## Derivation (already-measured points only; no new Φ)

The family positions above were located from the SET_UNI/BI partition list, which depends only on the number of nodes, not on the quota. The already-measured quota-4 evaluations (C15a and later sister points) are not scored here. No prior Φ of (3,1,1,1) at quota 3 or quota 5 was used.

## Cases (new quotas; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of state 11110 of (3,1,1,1) from `new_big_phi.sia`, with a counting generator, `evaluate_partition` on the six family cuts and on the two isolates of the off light (positions 151 and 152), and a full walk of all configured cuts to locate the minimum normalized score. A ratio "matches" when |measured − 4ε(1 − ε)| ≤ 10^{-9}. I will not search other ε before scoring.

- Q3a: quota 3, η = 0.15, ε = 0.470.
- Q3b: quota 3, η = 0.15, ε = 0.490.
- Q3c: quota 3, η = 0.30, ε = 0.470.
- Q3d: quota 3, η = 0.30, ε = 0.490.
- Q5a: quota 5, η = 0.15, ε = 0.470.
- Q5b: quota 5, η = 0.15, ε = 0.490.
- Q5c: quota 5, η = 0.30, ε = 0.470.
- Q5d: quota 5, η = 0.30, ε = 0.490.

These (η, ε) were used at quota 4; they were not used at quota 3 or 5.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (55%): in all eight cases, all six family cuts at positions 24, 171, 280, 203, 412, and 511 have cause-side ratio 4ε(1 − ε). Lower confidence because the quota changes the vote threshold and therefore the TPM.
- H2 (60%): in all eight cases, `sia` stops at a cut with Φ < 0.
- H3 (60%): in all eight cases, a later isolate of the off light (position 151 or 152) has a strictly smaller normalized score than the reported cut.
- H4 (50%): in all eight cases, the unique minimum normalized score among the 1,061 cuts is position 151 or position 152.
- H5 (55%): in all eight cases, the stop cut is one of the three six-one two-parts of the family (positions 24, 171, or 280).

## Scoring rule

SUPPORTED only if the named test holds in all eight cases. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, two new quotas, eight points. The usual quota 4 is not re-scored. Confidence is modest because a change of quota changes the TPM, and at (2,1,1,1) quota 3 the walk was already seen to stop at position 23 (not in this family) with a score of zero.
