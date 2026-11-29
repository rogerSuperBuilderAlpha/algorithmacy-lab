# The best one-edge cut is the biggest two-part split with one real edge across it: floor((k + 4)² / 4), so the +3 steps were a coincidence of small k

Exact cut-matrix sizes for the "or" chain S → B1..Bk → P1–P3 → S (PyPhi pin `b78d0e342`, mediator quota 1, r = 0). Hypotheses committed first (`8377261575eb6f7e9f722f92b6764a40d693f92c`).
Control passed: stored `delay_quorum` whole Φ at d = 0, 1, 2 is 3.0, 1.0, 1.0, and the stored `relay_cut_edges` L_1 at k = 0..4 is 3, 6, 9, 12, 16.
Disclosure: before committing I had printed the best one-edge cuts at k = 2, 3, 4, computed the hand-edge-list version of the two-part search for k = 0..10, and ran `--quick` once (k = 0..4). H1 is therefore known. H2–H4 were fresh.

**Scores: H1–H4 all supported.**

- **H1 SUPPORTED (known).** With PyPhi's connectivity matrix, the best two-part split with exactly one real edge from A to B has |A|·|B| = 3, 6, 9, 12, 16 at k = 0..4.
- **H2 SUPPORTED (fresh).** The same search gives 20, 25, 30, 36, 42, 49 at k = 5..10, which is floor((k + 4)² / 4) in every case.
- **H3 SUPPORTED (fresh).** Enumerating all 4,419,572 PyPhi partitions at k = 5 gives L_1 = 20.
- **H4 SUPPORTED (fresh).** The k = 5 full enumeration and the two-part search agree (both 20).

## Why (the reading)

In the best one-edge cuts I printed at k = 2, 3, 4 (the first six of each list), the partition is a two-part split {A, B} whose cut matrix is the whole block A × B, so its size is |A|·|B|, with exactly one real edge from A to B. For n = k + 4 nodes the largest possible product is floor(n² / 4),
and the two-part search found a split with one real edge across it that reaches the balanced product for every k from 1 to 10 (for example cutting the chain at a link between two relays). I have not proved this for all k. At k = 0 the four nodes cannot be split 2 + 2 with one real edge (S sends three edges to the parties), so L_1 = 3, not 4.
floor(n² / 4) goes 6, 9, 12, 16, 20, 25, 30, … at k = 1, 2, …: steps of 3, 3, 4, 4, 5, 5, …. The earlier "3 per relay" pattern was true only up to k = 3.

## Post-hoc (not scored)

- The same full enumeration at k = 5 gives, for cuts that cut 2, 3, 4, 5 real edges, largest cut-matrix sizes 46, 54, 58, 62 (L_2 = 46; the earlier k = 0..4 values were 6, 10, 16, 26, 36). L_2 > 2·L_1 still holds at k = 5 (46 > 40). I have no law for L_2.

## Limits

L_1 only; the full enumeration was run at k = 5, the two-part search is a restricted search for k = 6..10 (not all cuts). No claim about L_2 or about φ itself beyond what `relay_cut_edges` showed. Only the all-zero state's cut structure.

## Reproduce

`python org_frontier/studies/relay_one_edge_cuts/run.py --quick`, then `run.py --write` (about 25 minutes; progress is saved under /workspace/partials and a rerun resumes).
