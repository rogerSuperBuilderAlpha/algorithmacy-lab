# Record of the earlier `unequal_relays` run (not scored here)

This is the findings file of the first version, which was run and whose outputs I saw before this study's hypotheses were written. Hypotheses `aca6ce15` (branch `study/nov28-relay-chains`). It was never registered or merged and is kept only for disclosure. Nothing in this study re-scores it.


Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), full group in every reachable state. Hypotheses pushed in `aca6ce15`
before computation. Controls passed: one relay at q = 0.1 and 0.2 reproduces `noisy_relay` (OR3 r = 0 0.763197 and
0.542458; MAJ3 r = 0.1 0.024283 and 0.021584) and equal rates (0.1, 0.1) reproduce `two_relays` (OR3 r = 0
0.686877).

## Setup

Mediator S over three parties (misread probability r), chain S → B1 → B2 → parties, B1 flips with q1, B2 with q2.
Pairs (q1, q2): (0.1, 0.2) and (0.2, 0.1) in OR3 r = 0, OR3 r = 0.1 and MAJ3 r = 0.1; (0.05, 0.3) and (0.3, 0.05)
in OR3 r = 0. Eight two-relay cases, plus one-relay Φ1(q) at q = 0.05, 0.1, 0.2, 0.3 in each of the three cells.
Only the full group is computed, so nothing here says which unit is strongest.

## Whole Φ

| form | r | (q1, q2) | whole Φ | (q2, q1) swapped |
|---|---:|---|---:|---:|
| OR3 | 0 | (0.1, 0.2) | 0.488212 | 0.488212 |
| OR3 | 0 | (0.05, 0.3) | 0.322809 | 0.322809 |
| OR3 | 0.1 | (0.1, 0.2) | 0.355906 | 0.355906 |
| MAJ3 | 0.1 | (0.1, 0.2) | 0.019426 | 0.019426 |

One-relay inputs (`results.json`, `one_relay`): OR3 r = 0 Φ1 = 0.879699, 0.763197, 0.542458, 0.339799 at q =
0.05, 0.1, 0.2, 0.3; OR3 r = 0.1 0.641301, 0.556371, 0.395452, 0.247713; MAJ3 r = 0.1 0.025632, 0.024283,
0.021584, 0.018886.

## Scores

- **H1 REFUTED.** I predicted the two orders would differ by more than 5% for OR3 at r = 0. They are the same,
  0.488212 and 0.488212, to 1e-15.
- **H2 REFUTED.** Rule (a) (second relay's 1 − q2 times Φ1(q1)) predicted 0.610558 for (0.1, 0.2) and 0.488212
  for (0.2, 0.1); only the second is right. Rule (b) is right for (0.1, 0.2) and wrong for (0.2, 0.1). In the
  OR3 r = 0.1 cells I predicted 0.445097 and 0.355907; the first is wrong, the second is right.
- **H3 SUPPORTED.** MAJ3 r = 0.1: 0.019426 in both orders, equal to (1 − q1)(1 − q2) × 0.026980609 to 1e-6.
- **H4 SUPPORTED.** OR3 r = 0: 0.488212 lies between 0.433966 (0.2, 0.2) and 0.686877 (0.1, 0.1) in both orders.
- **H5 REFUTED as stated.** I predicted the same four positive states in every case. That holds at r = 0 (4 of 16
  states positive, all with S = 0 and parties 0, equal φ). At r = 0.1 all 16 reachable states have positive
  full-group φ (OR3 r = 0.1: 0.355906 in four states, 0.000595 and 0.004163 in the others; MAJ3: 0.019426 in all
  16). My prediction forgot that misreading makes every state reachable with positive φ.

## Post-hoc relation (seen after the run, not predicted)

In all 8 cases, whole Φ = (1 − min(q1, q2)) × Φ1(max(q1, q2)), where Φ1 is the one-relay whole Φ, to 4e-16
(`posthoc.py`). It is symmetric in the two relays; this is what both candidate rules were fumbling toward, each
right in one order. At equal rates it is the `two_relays` rule. Eight cases, three forms, six rate pairs; not a
tested rule.

## Limits

Two relays, symmetric flips, three parties, OR3 and MAJ3. The CI check covers one state of two cases only.
