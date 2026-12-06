# w2111_zero_quota4: whether the exact-zero stop still holds at quota 4

Written and committed before any new Phi was computed at η = 0.20, ε = 0.465 of (2,1,1,1) quota 4. Status: pre-registered.

## Background

At three already-measured points of (2,1,1,1) quota 3, state 11110 stopped at position 23 with Φ exactly 0, at the joint cut of lights 3 and 4. At the census point, all eight states with lights 3 and 4 in opposite states did the same, while 11011 did not. This study asks whether that exact-zero stop still appears when the quota is raised from 3 to 4, at a new (η, ε). No full walk of (2,1,1,1) quota 4 at this or any other (η, ε) is already measured for these states. A companion study, `w2111_stop_at_zero`, tests quota 3 at this same (η, ε) and is scored separately.

## Derivation (already-measured points only; no new Φ)

The already-measured exact-zero stops are all at quota 3. They are recorded in `w2111_stop_at_zero` and are not scored here. This study therefore has no derived quota-4 error or stop table to carry over. Nodes are 0 = S, 1 = the weight-2 voter, and 2, 3, 4 = the three light voters. Total weight is 5, so quota 4 is a stricter bar than quota 3. In 11110 the on-weight is 4, which meets quota 4; in 00001 the on-weight is 1, which does not.

## Cases (new quota and new (η, ε); these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of the named states of (2,1,1,1) quota 4 from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The quota and the (η, ε) below were not previously used together for a census of these states. I will not search other ε before scoring.

- η = 0.20, ε = 0.465, (2,1,1,1) quota 4, states 11110, 11101, the other six opposite-light states (00001, 00010, 01101, 01110, 10001, 10010), and the contrast state 11011.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (60%): in both 11110 and 11101, `sia` stops at a cut with Φ = 0, to within 10^{-15}.
- H2 (55%): in both of those states, the stop is at position 23, and the stop cut has rows [3, 4] and parts [[0, 1, 2], [3, 4]].
- H3 (50%): in each of the other six opposite-light states, `sia` also stops at a cut with Φ = 0 (within 10^{-15}) at that same position and the same cut.
- H4 (60%): in 11011, `sia` does not stop at a cut with Φ = 0 (within 10^{-15}).
- H5 (60%): in both 11110 and 11101, a later cut is cheaper than the reported cut.

## Scoring rule

SUPPORTED only if the named test holds. The cause-side ratio of the stop cut, and the identity of the later cheaper cut, are reported in full and are post-hoc except for the named tests above. Already-measured quota-3 points are derivation and are not scored.

## Limits written first

One rule, one new quota, one new (η, ε), nine states. A miss on H1 or H3 is a finding about quota 4, not a reason to search other ε. No closed formula is claimed for when the joint cut of two opposite lights has score exactly zero.
