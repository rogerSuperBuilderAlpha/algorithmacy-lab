# A second noisy relay multiplies the one-relay Φ by exactly 1 − q

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses
pushed in `405e1b0b` before computation. Controls passed: q = 0 two-relay reproduces `delay_quorum` d = 2
(OR3 1.0 at r = 0 and 0.729000 at r = 0.1, MAJ3 0.026981 at r = 0.1, 1e-6), and one relay at q = 0.1
reproduces `noisy_relay` (OR3 r = 0 0.763197).

## Setup

Mediator S over three parties, S misreads each party with probability r. Chain S → B1 → B2 → parties; B1 and
B2 each copy their input but flip it with probability q ∈ {0.1, 0.2}; the parties copy B2 exactly. Six nodes
(16 reachable states). OR3 at r = 0 and r = 0.1, MAJ3 at r = 0.1; 6 two-relay cases plus 6 one-relay cases at
the equivalent flip rate q_eq = 2q(1 − q) = 0.18 and 0.32. The full run takes ~35 min.

## Whole Φ

| form | r | q | one relay (`noisy_relay`) | two relays | ratio two / one | 1 − q |
|---|---:|---:|---:|---:|---:|---:|
| OR3 | 0 | 0.1 | 0.763197 | 0.686877 | 0.9 | 0.9 |
| OR3 | 0 | 0.2 | 0.542458 | 0.433966 | 0.8 | 0.8 |
| OR3 | 0.1 | 0.1 | 0.556371 | 0.500734 | 0.9 | 0.9 |
| OR3 | 0.1 | 0.2 | 0.395452 | 0.316361 | 0.8 | 0.8 |
| MAJ3 | 0.1 | 0.1 | 0.024283 | 0.021854 | 0.9 | 0.9 |
| MAJ3 | 0.1 | 0.2 | 0.021584 | 0.017268 | 0.8 | 0.8 |

Two relays at q against one relay at q_eq = 2q(1 − q):

| form | r | q | two relays | one relay at q_eq | two / one − 1 |
|---|---:|---:|---:|---:|---:|
| OR3 | 0 | 0.1 | 0.686877 | 0.585231 (q_eq 0.18) | +17.4% |
| OR3 | 0 | 0.2 | 0.433966 | 0.301653 (q_eq 0.32) | +43.9% |
| OR3 | 0.1 | 0.1 | 0.500734 | 0.426633 | +17.4% |
| OR3 | 0.1 | 0.2 | 0.316361 | 0.219905 | +43.9% |
| MAJ3 | 0.1 | 0.1 | 0.021854 | 0.022124 | −1.2% |
| MAJ3 | 0.1 | 0.2 | 0.017268 | 0.018347 | −5.9% |

Strongest unit: {S, P_k, B1, B2} (three-way tie over k) in every MAJ3 cell and in OR3 at r = 0, q = 0.1; in
the other three OR3 cells the tie also contains the three {S, P_i, P_j, B1, B2} subsets (six subsets). The full
group is never in the top tie set. At the q = 0.32 one-relay comparison, OR3 has 7 subsets tied, including the
full group (0.301653 and 0.219905), the only cases where it is.

## Scores

- **H1 SUPPORTED.** OR3 at r = 0: 0.686877 < 0.763197 and 0.433966 < 0.542458.
- **H2 SUPPORTED.** OR3 at r = 0, q = 0.1: 0.686877, inside 0.5 to 0.7.
- **H3 REFUTED.** Two relays do not act like one relay at q_eq. OR3 is 17.4% (q = 0.1) and 43.9% (q = 0.2) above
  the one-relay value; MAJ3 is within 5% only at q = 0.1.
- **H4 SUPPORTED.** MAJ3 at r = 0.1, q = 0.1: ratio to 0.026981 is 0.81 (0.021854), inside 0.78 to 0.84.
- **H5 REFUTED as scored, narrowly and for a bookkeeping reason.** The check divided by the rounded 0.026981;
  the ratios to that are 0.809988 and 0.639991, about 1e-5 off 0.81 and 0.64. Against the unrounded q = 0 value
  0.026980608910 (the control in `results.json`), the ratios are 0.81 and 0.64 to 1e-12 (post hoc).
- **H6 REFUTED.** I predicted the 4-node chain {S, B1, B2, P_k} alone. That holds in the two MAJ3 cells and the OR3
  r = 0, q = 0.1 cell; in OR3 r = 0, q = 0.2 and in both OR3 r = 0.1 cells six subsets tie (the chain plus
  the three {S, P_i, P_j, B1, B2} subsets). The full group is never in the tie set, as predicted.

## Post-hoc relation (seen after the run, not predicted)

In all six cells, two-relay whole Φ = (1 − q) × the one-relay whole Φ at the same q, to 1e-15 (ratios 0.9
and 0.8, table above). For MAJ3 this is (1 − q)² × 0.026981. Two cases of q, three cells each; not a tested rule.

## Limits

Two relays only (no three), two flip rates, symmetric flips, three parties, OR3 and MAJ3 (AND3 = OR3 in all
`noisy_relay` cells and not rerun).
