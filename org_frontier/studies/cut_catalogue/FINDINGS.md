# Findings: every cut of the complete platform triangle

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ec261a80) before any per-cut φ was computed. All numbers from
`run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: the all-singletons
partition at k = 3 has φ = 12.0.

**Disclosure.** I ran the script twice. The first run (raw φ only) already showed every prediction refuted and the cause (below).
The second run added the normalized-φ columns and the post-hoc block; the pre-registered scoring code and hypotheses did not
change. The first-run output is not committed; its raw-φ numbers are the same as the committed ones.

## Why every prediction failed (a design error in the hypotheses)

I wrote the hypotheses assuming PyPhi's reported φ is the lowest raw φ over partitions. It is not. `sia_minimization_key` is
`(normalized_phi, -phi)`: it minimises φ divided by the number of node pairs cut, and breaks ties by the **largest** raw φ. In
this system (complete AND/AND, all-ones) every one of the 150 / 1061 / 7896 partitions has normalized φ exactly 1.0, so all tie,
and the reported φ is the raw φ of the tied partition with the largest value.

## Hypotheses (scored as pre-registered)

- H1 (k = 3 minimum raw φ is 12.0, reached by exactly one partition): **REFUTED**. The minimum is 3.0, reached by 8 partitions.
- H2 (the all-singletons partition has φ = k(k + 1) at k = 3, 4, 5): **REFUTED as coded**. There are 51, 181 and 603 partitions
  with all nodes alone (they differ in which directions are cut), with raw φ from 8.0 to 12.0, 14.0 to 20.0 and 21.0 to 30.0.
  Only the largest equals k(k + 1). On the reading "the partition PyPhi reports", see post hoc.
- H3 (the minimum at k = 4 and 5 is unique): **REFUTED**. 10 and 12 partitions tie at 4.0 and 5.0.
- H4 (second-lowest distinct φ at k = 3 in (12, 20]): **REFUTED**, it is 4.0.
- H5 (the "A alone" cut at k = 3 has φ above 12): **REFUTED**, at least one A-alone partition has φ = 3.0.

| k | partitions | lowest raw φ (ties) | lowest distinct raw φ values | normalized φ of all | reported φ |
|---|---:|---|---|---:|---:|
| 3 | 150 | 3.0 (8) | 3, 4, 6, 7, 8, 9 | 1.0 | 12.0 |
| 4 | 1061 | 4.0 (10) | 4, 6, 8, 10, 11, 12 | 1.0 | 20.0 |
| 5 | 7896 | 5.0 (12) | 5, 8, 9, 10, 13, 14 | 1.0 | 30.0 |

## Post hoc (not pre-registered)

- Reported φ = k(k + 1) is the largest raw φ among tied partitions, which equals the number of ordered node pairs (k + 1)k in
  the group. So k(k + 1) here counts how many pairs the biggest cut separates; it is not the price of the cheapest cut. This
  covers the complete AND/AND all-ones system at k = 3..5 only.
- This corrects the "cheapest cut" wording in `cut_shapes` (see the note added there). Whether other rule pairs and
  the ring also tie was checked afterwards in `cut_ties`: OR/OR ties completely, the ring partly (6, 8, 5 partitions), AND/OR not at all.

## Not tested

Whether the tie holds for XOR rules. Done elsewhere: other rule pairs and the ring (`cut_ties`, `ring_ties`), k = 6 (`ring_k6_ties`, `pairs_cut`), and why the reported value is k(k + 1) (`pairs_cut`: raw φ equals the cut count for every partition, so it is the count of ordered node pairs).
