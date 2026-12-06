# Relay noise and last-hop noise multiply; for the majority the last-hop factor is 729/730 or 64/65 whatever the relay does

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in
`af3363c6` before computation. Controls passed: q = p = 0 reproduces `delay_quorum` d = 1 (OR3 r = 0 1.0, r = 0.1
0.729000, MAJ3 r = 0.1 0.026981); relay-only reproduces `noisy_relay` (OR3 r = 0 0.763197; MAJ3 r = 0.1 0.024283 and
0.021584); party-only reproduces `last_hop_noise` (OR3 r = 0 0.729000; MAJ3 r = 0.1 0.026944 and 0.026566).

The first run of the script crashed after printing all scores, in a print line that divided by a relay-only MAJ3
value that had not been computed; I added those two control cases and reran. The scoring code and the hypotheses
were not changed; the scores below are from the rerun (the same as the first print).

## Setup

Five nodes: mediator S, parties P1–P3, relay B1. S misreads each party with probability r. B1 copies S and flips it
with probability q; each party copies B1 and flips it with probability p. 3 cells × 4 (q, p) = 12 cases, 32
reachable states each, ~6 min.

## Whole Φ (`results.json`)

| form | r | (q, p) = (0.1, 0.1) | (0.2, 0.1) | (0.1, 0.2) | (0.2, 0.2) |
|---|---:|---:|---:|---:|---:|
| OR3 = AND3 | 0 | 0.556371 | 0.395452 | 0.390757 | 0.277738 |
| OR3 = AND3 | 0.1 | 0.405594 | 0.288284 | 0.284862 | 0.202471 |
| MAJ3 | 0.1 | 0.024249 | 0.021555 | 0.023909 | 0.021252 |

(AND3 was not rerun; OR3 = AND3 in every earlier cell.) Ratio of each whole Φ to its relay-only value
(`results.json`): OR3 0.729 at p = 0.1 and 0.512 at p = 0.2, to 1e-9, in all 8 OR3 cells. MAJ3 0.998630137 at p = 0.1 and
0.984615385 at p = 0.2, the same at both q.

Strongest unit: {S, P1, B1} alone in five of the eight OR3 cells (all four at r = 0.1, and (0.1, 0.2) at r = 0); in the
other three OR3 cells (r = 0, the other three (q, p)) all three {S, P_k, B1} tie; two of the three tie in every MAJ3
case. The full group is never in the top tie set.

## Scores

- **H1 SUPPORTED.** OR3 r = 0: 0.556371, 0.395452, 0.390757, 0.277738 = (1 − p)³ × Φ1(q) to 1e-6.
- **H2 SUPPORTED.** OR3 r = 0.1: 0.405594, 0.288284, 0.284862, 0.202471, equal to (1 − p)³ × the relay-only value. (I wrote
  0.288285 for the second; the run is 0.288284169. The tolerance check is against the run's own relay-only value.)
- **H3 SUPPORTED.** MAJ3 r = 0.1: (1 − q) × the last-hop value, to 1e-6 (0.024249 against 0.024250 in the prediction,
  which used rounded inputs; unrounded, 0.0242493 against 0.0242496).
- **H4 SUPPORTED.** The full group is in no top tie set in 12 of 12 cases.
- **H5 SUPPORTED.** OR3 r = 0, (q, p) = (0.1, 0.1) is 0.556371 and OR3 r = 0.1 with relay noise only at q = 0.1 is 0.556371.

## Post-hoc relations (seen after the run, not predicted)

- The MAJ3 last-hop factor is the same at both relay noises, and it equals (1 − p)³ / ((1 − p)³ + p³): 729/730 =
  0.998630137 at p = 0.1 and 512/520 = 64/65 = 0.984615385 at p = 0.2. Two values of p, two of q, one r; not a
  tested rule.
- The largest subset φ is the same for (q, p) = (0.2, 0.1) and (0.1, 0.2) in every cell: 1.098770 and 0.863656 for
  OR3 r = 0 and 0.1, 0.179132 for MAJ3, even though the whole Φ differs. Four values; no formula.

## Limits

One relay, two values each of q and p, independent symmetric flips, three parties, r ∈ {0, 0.1}. AND3 not rerun.
