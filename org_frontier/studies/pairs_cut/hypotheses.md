# Hypotheses: is k(k + 1) just the number of ordered node pairs?

Fixed before any per-partition table of this kind is produced. Written 2026-11-28.

## Gap

`cut_catalogue` found that in the complete AND/AND all-ones triangle every partition has normalized φ exactly 1.0 (k = 3, 4, 5), the
lowest raw φ is 3, 4, 5 and the reported φ, the largest raw φ, is 12, 20, 30 = k(k + 1). Normalized φ is raw φ divided by the number
of connections the partition cuts (`cut_ties` found this equals the number of ones in the partition's cut matrix for the ring). If
raw φ is exactly the cut-connection count for every partition, then the reported value is the largest possible count, the number of
ordered pairs of distinct nodes, n(n − 1) = (k + 1)k. BACKLOG items of `cut_catalogue` and `cut_ties` ask for this derivation.

What I already know and so cannot predict honestly: for k = 3, 4, 5 the normalized φ of every AND/AND partition is 1.0, the lowest raw φ
is 3, 4, 5 and the reported φ is 12, 20, 30. The new ground is the stated identity per partition (raw φ against the cut-matrix count),
k = 2 and k = 6 (the six-platform score 42 is known from the six-platform post, its partition table is not), and OR/OR.

## Model

Complete wiring, matching rules: AND/AND all-ones state and OR/OR all-zeros state, k = 2, 3, 4, 5, 6 (n = 3 to 7; 150, 1061, 7896 and 61888
partitions at k = 3 to 6, and whatever PyPhi `b78d0e342` enumerates at k = 2). Every partition is scored with
`new_big_phi.evaluate_partition`, as in `cut_ties`, and its cut-matrix ones are counted. PHI_EPS = 1e-9. Control: k = 3 AND/AND, 150
partitions.

## Predictions

- H1: in every system, every partition has raw φ equal to its cut-matrix count (within 1e-9).
- H2: the largest cut-matrix count is k(k + 1) = n(n − 1), and the reported φ equals it, for every system and k.
- H3: exactly one partition reaches the largest count, in every system and k, and it is the one with every node alone.
- H4: the reported cut is that all-nodes-alone partition.
- H5: the smallest cut-matrix count is k in every system and k, including k = 2 and k = 6.

H1–H5 are guesses; any that fail will be reported as refuted.
