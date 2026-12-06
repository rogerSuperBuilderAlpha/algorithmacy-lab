# w2111_zero_quota2: whether the exact-zero stop still holds at quota 2

Written and committed before any new Phi was computed at η = 0.20, ε = 0.465 of (2,1,1,1) quota 2. Status: pre-registered.

## Background

At four already-measured points of (2,1,1,1) quota 3, including the same (η, ε) as this study, state 11110 stopped at position 23 with Φ exactly 0, at the joint cut of lights 3 and 4. At that same (η, ε), and earlier at the census point, all eight states with lights 3 and 4 in opposite states did the same, while 11011 did not. A companion study, `w2111_zero_quota4`, then raised the quota from 3 to 4 at this same (η, ε). There the exact-zero stop failed: 11110 and 11101 stopped at position 24 with a slightly negative score, on the other side of the same two-part split (rows [0, 1, 2]), not at the joint cut of lights 3 and 4. This study asks whether the exact-zero stop still appears when the quota is lowered from 3 to 2, at the same (η, ε). No full walk of (2,1,1,1) quota 2 at this or any other (η, ε) is already measured for these states. Already-measured quota-3 and quota-4 points, including the score of position 23 at quota 4, are not re-scored here.

## Derivation (already-measured points only; no new Φ)

The already-measured exact-zero stops are all at quota 3, and the already-measured miss is at quota 4. They are recorded in `w2111_stop_at_zero` and `w2111_zero_quota4` and are not scored here. This study therefore has no derived quota-2 error or stop table to carry over. Nodes are 0 = S, 1 = the weight-2 voter, and 2, 3, 4 = the three light voters. Total weight is 5, so quota 2 is a looser bar than quota 3. In 11110 the on-weight is 4, which meets quota 2; in 00001 the on-weight is 1, which does not. Because the exact-zero stop held at quota 3 and failed at quota 4, it is already known to depend on the quota. That is why the confidences below are lower than they were for the quota-3 test at this same (η, ε).

## Cases (new quota; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of the named states of (2,1,1,1) quota 2 from `new_big_phi.sia`, with a counting generator, and a full walk of all configured cuts to locate the minimum normalized score. The quota and the (η, ε) below were not previously used together for a census of these states. I will not search other ε before scoring.

- η = 0.20, ε = 0.465, (2,1,1,1) quota 2, states 11110, 11101, the other six opposite-light states (00001, 00010, 01101, 01110, 10001, 10010), and the contrast state 11011.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (50%): in both 11110 and 11101, `sia` stops at a cut with Φ = 0, to within 10^{-15}.
- H2 (45%): in both of those states, the stop is at position 23, and the stop cut has rows [3, 4] and parts [[0, 1, 2], [3, 4]].
- H3 (45%): in each of the other six opposite-light states, `sia` also stops at a cut with Φ = 0 (within 10^{-15}) at that same position and the same cut.
- H4 (65%): in 11011, `sia` does not stop at a cut with Φ = 0 (within 10^{-15}).
- H5 (65%): in both 11110 and 11101, a later cut is cheaper than the reported cut.

## Scoring rule

SUPPORTED only if the named test holds. The cause-side ratio of the stop cut, and the identity of the later cheaper cut, are reported in full and are post-hoc except for the named tests above. Already-measured quota-3 and quota-4 points are derivation and are not scored.

## Limits written first

One rule, one new quota, one (η, ε), nine states. A miss on H1 or H3 is a finding about quota 2, not a reason to search other ε. No closed formula is claimed for when the joint cut of two opposite lights has score exactly zero.
