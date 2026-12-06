# The relation (1 − smaller q) × Φ1(larger q) holds on rates it was never fitted on: 12 of 12 cases, to 5e-16

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), full group in every reachable state. Second pre-registration, hypotheses committed first (`b0b8c839f43aa78190710f9fd708bcbfa778a0c3`). Controls (all from stored merged studies) passed: one relay at q = 0.1, 0.2 matches `noisy_relay` (six values), equal rates (0.1, 0.1) match `two_relays` (0.686877), two relays at q = 0 match `delay_quorum` d = 2 (1.0, 0.729, 0.026981), all to 1e-6.
Disclosure: an earlier `unequal_relays` was run and I saw its outputs (see `PRIOR_RUN.md`, hypotheses `aca6ce15`), including the post-hoc relation tested here. This study uses rate pairs that run never used: (0.15, 0.4), (0.4, 0.15), (0.02, 0.45), (0.45, 0.02). H5 repeats a structure seen in the earlier run, so it is not blind.

**Scores: H1, H2, H4, H5 supported; H3 refuted.**

## Whole Φ, two relays (q1, q2); both orders identical

| form | r | (0.15, 0.4) | (0.02, 0.45) |
|---|---:|---:|---:|
| OR3 | 0 | 0.134148 | 0.074114 |
| OR3 | 0.1 | 0.097794 | 0.054029 |
| MAJ3 | 0.1 | 0.013760 | 0.018010 |

One relay, Φ1(q), q = 0.02 / 0.15 / 0.4 / 0.45: OR3 r = 0: 0.951437, 0.650705, 0.157821, 0.075627; OR3 r = 0.1: 0.693597, 0.474364, 0.115051, 0.055132; MAJ3 r = 0.1: 0.026441, 0.022934, 0.016188, 0.018377.

- **H1 SUPPORTED.** Whole Φ = (1 − min q) × Φ1(max q) in all 12 cases; the largest difference is 5.1e-16.
- **H2 SUPPORTED.** Swapping the rates changes nothing (to 1e-9) in all 6 pairs.
- **H3 REFUTED.** For MAJ3 r = 0.1 the product (1 − q1)(1 − q2) × 0.026980609 matches at (0.15, 0.4) (0.013760) but not at (0.02, 0.45): it gives 0.014543, the run gives 0.018010. It held at the earlier rate pairs; it fails where the one-relay value is no longer (1 − q) times the no-flip value.
- **H4 SUPPORTED.** OR3 r = 0 Φ1(0.4) = 0.157821 (in [0.10, 0.25]) and Φ1(0.45) = 0.075627 (in [0.04, 0.17]).
- **H5 SUPPORTED.** At r = 0, exactly 4 of 16 reachable states are positive (S = 0, parties 0, equal φ) in all four ordered pairs; at r = 0.1 all 16 are.

## Post-hoc (after seeing results.json; not scored)

- MAJ3 r = 0.1 one-relay Φ1 is not monotone in q: 0.016188 at q = 0.4 and 0.018377 at q = 0.45. This is why H3 fails at (0.02, 0.45): the relation uses Φ1(0.45) = 0.018377 (times 0.98 = 0.018010), not 0.55 × 0.026981.
- With the earlier run's eight cases, the relation is now tested on 20 cases of three forms and 10 unordered rate pairs, with 12 of them predicted before computing. I did not test it beyond two relays or beyond three parties, and I do not know why it holds.

## Limits

Two relays, three parties, OR3 and MAJ3, only the full group. The CI check covers one state of two cases (about 1 minute).

## Reproduce

`python org_frontier/studies/unequal_relays_v2/run.py --quick`, then `run.py --write` (about 30 minutes on a busy box).
