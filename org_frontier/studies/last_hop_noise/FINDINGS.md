# Noise on the last hop costs "any yes" and "all yes" exactly (1 − p)³, barely touches a noisy majority, and lets part of an unbound majority bind

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses
pushed in `bd0935ee` before computation. Controls passed: p = 0 reproduces `delay_quorum` d = 1 (OR3/AND3 1.0
and 0.729000, MAJ3 0 and 0.026981, 1e-6).

## Setup

`delay_quorum` d = 1 model (five nodes, S misreads each party with probability r, exact relay B1) with each
party copying B1 but flipping it independently with probability p ∈ {0.05, 0.1, 0.2}. 3 forms × 2 r × 3 p =
18 cases plus 6 controls (p = 0). 32 reachable states with p > 0 (8 with p = 0). ~10 min.

## Whole Φ

| form | r | p = 0 | 0.05 | 0.1 | 0.2 |
|---|---:|---:|---:|---:|---:|
| OR3 = AND3 | 0 | 1.000000 | 0.857375 | 0.729000 | 0.512000 |
| OR3 = AND3 | 0.1 | 0.729000 | 0.625026 | 0.531441 | 0.373248 |
| MAJ3 | 0 | 0 | 0 | 0 | 0 |
| MAJ3 | 0.1 | 0.026981 | 0.026977 | 0.026944 | 0.026566 |

Top subsets (largest φ of any subset in its best state), for the cases with p > 0:

| form | r | p = 0.05 | 0.1 | 0.2 | strongest unit |
|---|---:|---:|---:|---:|---|
| OR3 | 0 | 1.829699 | 1.663197 | 1.342458 | {S, P_k, B1}, three-way tie |
| AND3 | 0 | 1.829699 | 1.663197 | 1.342458 | {S, P3, B1} only |
| OR3 | 0.1 | 1.355999 | 1.220115 | 0.959618 | {S, P1, B1} only |
| MAJ3 | 0 | 0.262857 | 0.249022 | 0.221353 | {S, P2, B1} and {S, P3, B1}, though whole Φ = 0 |
| MAJ3 | 0.1 | 0.236355 | 0.223915 | 0.199036 | two of the three {S, P_k, B1} |

The full group is never in the top tie set.

## Scores

- **H1 SUPPORTED.** OR3 at r = 0: 1.0 > 0.857375 > 0.729000 > 0.512000; 0.729000 at p = 0.1 is inside 0.5 to 0.9.
- **H2 SUPPORTED.** MAJ3 at r = 0: whole Φ 0 at all three p.
- **H3 SUPPORTED.** OR3 equals AND3 in every cell.
- **H4 REFUTED.** MAJ3 at r = 0.1, p = 0.2: ratio to 0.026981 is 0.9846 (0.026566), above my 0.6 to 0.9 band.
  At p = 0.05 and 0.1 the ratios are 0.99985 and 0.99863. Party noise barely touches a noisy majority.
- **H5 SUPPORTED.** OR3 at r = 0.1 is 0.729000 times the r = 0 value at all three p (to 1e-15).
- **H6 SUPPORTED.** The full group is never in the top tie set.

## Post-hoc relations (seen after the run, not predicted)

- OR3 = AND3 at r = 0: whole Φ = (1 − p)³ exactly (0.857375 = 0.95³, 0.729 = 0.9³, 0.512 = 0.8³, to 1e-15).
  The three is the number of parties that each make one copy.
- At p > 0 the three parties are no longer interchangeable: the strongest unit is a single {S, P_k, B1} for
  AND3 (k = 3) and for OR3 at r = 0.1 (k = 1), where without party noise all three tie. This is the tie-break
  between exactly tied states, not a result about the parties.
- MAJ3 at r = 0 has whole Φ 0 but its best subsets reach φ 0.262857, 0.249022, 0.221353: with last-hop noise a
  pair-plus-relay unit {S, P_k, B1} binds even though the whole group does not. With relay noise
  (`noisy_relay`) no subset bound at r = 0. Three values of p, one r; not a tested rule.

## Limits

One exact relay, three p, two r, independent symmetric flips, three parties. Noise on the relay and the last hop
together, and different p for different parties, not run.
