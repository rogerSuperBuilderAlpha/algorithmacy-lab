# Why the best one-edge cut jumps by 4 at four relays

Fixed before this study's computation (Nov 28, 2026).

## Gap

`relay_cut_edges` found the largest cut-matrix size among cuts that cut exactly one real edge (L_1) is 3, 6, 9, 12 at k = 0..3 relays and **16** at k = 4 (I had predicted 15, H5 there was refuted).
Its backlog asks why. Chain: S → B1..Bk → P1–P3 → S ("or", quota 1, r = 0), n = k + 4 nodes.

## What I did before writing this (disclosure, not blind)

For k = 2, 3 and 4 I printed the cuts that cut exactly one real edge with the largest cut-matrix size (k = 2: 9, k = 3: 12, k = 4: 16). Every one of them is a two-part split
{A, B} whose cut matrix is the full block A × B (|A|·|B| entries), with exactly one real edge going from A to B. With a hand-written edge list (not PyPhi's connectivity matrix) I also
computed, for k = 0..10, the largest |A|·|B| over splits with exactly one real edge from A to B: 3, 6, 9, 12, 16, 20, 25, 30, 36, 42, 49. That equals floor((k + 4)² / 4) for k >= 1
(the largest product of two numbers adding to n = k + 4) and 3 instead of 4 at k = 0. So the "+3 each relay" pattern was a coincidence of small k: the increments of floor(n²/4) are 3, 3, 4, 4, 5, 5, 6, ….
I also ran `run.py --quick` once (the two-part search with PyPhi's connectivity matrix at k = 0..4: 3, 6, 9, 12, 16, so H1 is known). No PyPhi connectivity matrix has been used for k >= 5, and no full enumeration of cuts has been run at k = 5.

## Model

`three_relays.run.net_for("OR3", 1, 0.0, (0,)*k)` (the `delay_quorum` chain), PyPhi's connectivity matrix for the real edges, PyPhi's partition enumerator for full enumeration.

Controls (a gate; the run stops as written otherwise): stored `delay_quorum` whole Φ at d = 0, 1, 2 for OR3 r = 0 is 3.0, 1.0, 1.0 (1e-6), and the stored `relay_cut_edges` L_1 at k = 0..4 is 3, 6, 9, 12, 16.

## Outcomes (exact integer equality)

- H1 (known, not blind): using PyPhi's connectivity matrix, the best one-edge two-part split has |A|·|B| = 3, 6, 9, 12, 16 at k = 0..4 (the stored L_1).
- H2 (fresh): the same two-part search using PyPhi's connectivity matrix gives floor((k + 4)² / 4) for k = 5..10: 20, 25, 30, 36, 42, 49.
- H3 (fresh): a full enumeration of every PyPhi partition at k = 5 (nine nodes) gives L_1 = 20.
- H4 (fresh): the k = 5 full enumeration and the k = 5 two-part search agree: both give L_1 = 20.

H2 and H3 are limited: H2 is a two-part search only (not all cuts), H3 is one k. The k = 5 table for two or more cut edges is recorded but no prediction is made for it. Only the all-zero state's cut structure is examined; PyPhi φ itself is not
re-evaluated here. A refuted outcome is reported as refuted.
