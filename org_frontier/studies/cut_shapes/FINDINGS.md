# Findings: minimum-cut shapes

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ded70af6) before the k = 5, 6 ring cuts or any complete-wiring
cut was looked at (the k = 3, 4 ring cuts had been looked at first; disclosed in hypotheses.md). All numbers from
`run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), all-ones state, AND/AND. Ties between
equally small partitions are not enumerated: PyPhi returns one partition that reaches the minimum.

> **Correction (added with `cut_catalogue`).** The words "minimum" and "cheapest" cut in this study are wrong for the complete
> wiring. PyPhi minimises the normalized φ (φ divided by the number of node pairs cut) and breaks ties by the largest raw φ. In the
> complete AND/AND all-ones system at k = 3, 4, 5 every partition has normalized φ 1.0, so the reported cut (all nodes alone)
> is the tied cut with the largest raw φ, not the lowest-priced one; the lowest raw φ is 3.0, 4.0, 5.0. The reported partitions
> and φ values below are still exactly what PyPhi returns. `cut_ties` then checked the rest: the complete OR/OR triangle ties completely too, the ring has 6, 8 and 5 tied partitions at k = 3, 4, 5
> (the reported ring cut is the largest-φ one, the lowest raw φ is 2.0), and the complete AND/OR triangle has a unique minimum.

## Hypotheses

- H1 (ring k = 5: three parts): **SUPPORTED**.
- H2 (ring k = 6: three parts): **SUPPORTED**.
- H3 (ring k = 5, 6: two single platforms plus one part with everything else): **SUPPORTED**, `P1 | P2 | A P3 P4 P5` and
  `P1 | P2 | A P3 P4 P5 P6`.
- H4 (complete k = 3..6: always two parts, one a single node): **REFUTED**, the partition has k + 1 parts, every node alone.
- H5 (complete: the single node is a platform): **SUPPORTED**, but only trivially, since every node is alone.

## Minimum partitions

| wiring | k | φ | parts |
|---|---|---:|---|
| ring | 3 | 5.0 | P1 \| P2 \| A P3 |
| ring | 4 | 5.0 | P1 \| P2 \| A P3 P4 |
| ring | 5 | 6.0 | P1 \| P2 \| A P3 P4 P5 |
| ring | 6 | 6.0 | P1 \| P2 \| A P3 P4 P5 P6 |
| complete | 3 | 12.0 | A \| P1 \| P2 \| P3 |
| complete | 4 | 20.0 | A \| P1 \| P2 \| P3 \| P4 |
| complete | 5 | 30.0 | A \| P1 \| P2 \| P3 \| P4 \| P5 |
| complete | 6 | 42.0 | A \| P1 \| P2 \| P3 \| P4 \| P5 \| P6 |

## Post hoc (not pre-registered)

- The ring's value moves (5, 5, 6, 6) while its cut shape stays the same, so the dip is not a change in which nodes are
  cut apart. Something else (the φ of that cut) changes between k = 4 and k = 5.
- In the complete wiring the cut that sets k(k + 1) isolates every node, which is the most breakable partition possible.
  A derivation of k(k + 1) from that partition has not been attempted.

## Not tested

Other rule pairs, other states, k = 7, the ring with wider reads, and whether other partitions tie with these.
