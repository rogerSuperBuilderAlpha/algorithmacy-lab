# A coordinator with a learning memory does not bind the whole group; the learner mostly stays out

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in
`b6f828a9` before the full run (after a one-off smoke test of two single-state values, disclosed in
`hypotheses.md`). Control passed: with equal quotas the learner feeds nothing and whole Φ is 0 (q = 1, 2, 3).

## Setup

Mediator S reads three parties (each misread with probability r), applies quota q_c while the learner L is 0 and q_t
while L is 1; parties copy S. Latch: L' = L OR (S AND all three parties). Last-step: L' = S AND all three parties.
Four (q_c, q_t) pairs × r ∈ {0, 0.1} × 2 variants = 16 cases, 5–8 reachable states each, ~7 min.

## Whole Φ

| (q_c, q_t) | r | latch | last-step |
|---|---:|---:|---:|
| (2,1) | 0 | 0 | 0 |
| (3,1) | 0 | 0 | 0 |
| (3,2) | 0 | 0 | 0 |
| (1,3) | 0 | 0 | 0 |
| (2,1) | 0.1 | 0.022626 | 0.018100 |
| (3,1) | 0.1 | 0.000826 | 0.121090 |
| (3,2) | 0.1 | 0.000826 | 0.110083 |
| (1,3) | 0.1 | 0.008816 | 0.008435 |

Strongest unit (largest φ of any subset, `results.json`): latch, r = 0.1: {S, P1, P2, P3} (without L) at 1.854569 in all
four pairs; latch, r = 0: {S, P1, P2, P3} at 3.000000 for (2,1), (3,1) and (1,3), and L alone (1.000000) for (3,2).
Last-step, r = 0: nothing binds for (2,1) (0); {S, P_k} at 0.110083 for (3,1), 0.438722 for (3,2) and 0.276692 for
(1,3). Last-step, r = 0.1: six subsets at 0.107922 for (2,1); {S, L} at 0.209244 for (3,1); {S, P_k} at 0.361447 for (3,2) and
0.484356 for (1,3). The full group is never in the top tie set.

## Scores

- **H1 REFUTED.** I predicted whole Φ 0 for (2,1) and (3,2) and positive for (3,1) and (1,3) at r = 0 with a latch. It is 0 in all four.
- **H2 REFUTED.** (2,1) latch r = 0.1 is 0.022626, below my 0.05 to 0.2 band (adaptive_quota's no-learner value is 0.107922).
- **H3 REFUTED.** I predicted memory type matters in at least 5 of 8 cells. It matters in 4: all four r = 0.1 cells differ
  by more than 1e-6; at r = 0 both variants are 0.
- **H4 SUPPORTED.** The learner is in the top unit in 2 of 16 cases: (3,2) latch r = 0 (L alone) and (3,1) last-step r = 0.1 ({S, L}).
- **H5 SUPPORTED, trivially.** (3,1) latch r = 0 is 0, which is at most 2.5. The prediction holds as written, but the real result is a collapse to 0, not the modest drop I had in mind.

## Post-hoc reading (seen after the run, not predicted)

- In the latch, once L = 1 it never changes, so in those states L is a fixed background and {S, P1, P2, P3} behaves like
  the plain quota-q_t rule: the best state is L = 1 (3.0 with quota 1 at r = 0; 1.854569 at r = 0.1 in every pair). The
  whole group binds weakly because L only moves one way. This is an explanation after the fact; I did not test it with a
  variant where L can reset.
- The one-step memory binds more tightly than the permanent memory for (3,1) and (3,2) at r = 0.1 (0.121090 and 0.110083
  against 0.000826), and both are above the plain majority's 0.026981. Four pairs, one r; not a tested rule.

## Limits

One learning rule (unanimous yes), two memory types, four quota pairs, r ∈ {0, 0.1}, five nodes. The CI check covers one state of two cases.
