# A noisy relay scales the Φ by exactly its error rate, and does not rescue a majority

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses
pushed in `ee0f9b95` before computation. Controls passed: q = 0 reproduces the `delay_quorum` d = 1
values (OR3 and AND3 1.0 and 0.729000, MAJ3 0 and 0.026981, 1e-6).

## Setup

Mediator S over three parties, S misreads each party with probability r ∈ {0, 0.1}. One relay B1 copies
S's last value but flips it with probability q ∈ {0.05, 0.1, 0.2}; the three parties copy B1 exactly.
Five nodes; 3 forms × 2 r × 3 q = 18 cases plus 6 controls (q = 0), ~8 min.

## Whole Φ

| form | r | q = 0 | 0.05 | 0.1 | 0.2 |
|---|---:|---:|---:|---:|---:|
| OR3 = AND3 | 0 | 1.000000 | 0.879699 | 0.763197 | 0.542458 |
| OR3 = AND3 | 0.1 | 0.729000 | 0.641301 | 0.556371 | 0.395452 |
| MAJ3 | 0 | 0 | 0 | 0 | 0 |
| MAJ3 | 0.1 | 0.026981 | 0.025632 | 0.024283 | 0.021584 |

The strongest unit is {S, P_k, B1} (three-way tie over k) in every OR3, AND3 and MAJ3 case with Φ > 0;
the full group is never the strongest unit. OR3 and AND3 are identical in all 24 cells.

Exact relations seen in the table (post hoc, to the printed digits and checked at 1e-12 on the stored
values):

- MAJ3 at r = 0.1: whole Φ = (1 − q) × 0.026981 at all three q (ratios 0.95, 0.90, 0.80).
- OR3 at r = 0.1: whole Φ = 0.729000 × the r = 0 value at the same q (ratio 0.729000 at all three q).
- OR3 at r = 0: top φ − whole Φ = 1 − q (0.95, 0.90, 0.80).

## Scores

- **H1 SUPPORTED.** OR3 at r = 0: 1.0 > 0.879699 > 0.763197 > 0.542458; 0.763197 at q = 0.1 is inside 0.6 to 0.9.
- **H2 SUPPORTED.** MAJ3 at r = 0: whole Φ 0 at all three q.
- **H3 SUPPORTED.** OR3 equals AND3 in every cell.
- **H4 REFUTED, narrowly.** MAJ3 at r = 0.1, q = 0.2 is 0.021584, 0.000016 below the 0.0216 bound I set.
- **H5 REFUTED.** H5 predicted OR3 at r = 0.1, q = 0.1 below 0.729 × the r = 0 value. It is 0.556371, equal to 0.729 × 0.763197 to the printed digits,
  not below it.

The exact relations are descriptive: they were seen after the run and are each shown at three values of q.

## Limits

One relay, three q, two r, symmetric flips only, three parties. Two relays and asymmetric flips not run.
