# Hypotheses: which cuts tie in the ring, and is the reported one special?

Fixed before any per-cut list for the ring is produced. Written 2026-11-28.

## Gap

`cut_ties` found that the ring AND/AND all-ones system has 6, 8, 5 partitions tied at the lowest normalized φ (k = 3, 4, 5), a
reported φ of 5, 5, 6, and a reported cut of the shape P1 | P2 | A P3..Pk. Its BACKLOG item 1 asks what the tied cuts are.

What I already know from `cut_ties/results/results.json` and so cannot predict honestly: the tie counts (6, 8, 5), the reported φ
(5, 5, 6), the reported cut at each k and the lowest raw φ (2.0, cut P1 | rest). Everything below is about the *contents* of the
tied set, which that file does not record.

## Model

For the ring AND/AND all-ones system at k = 3, 4, 5 (n = 4, 5, 6), every partition PyPhi (`b78d0e342`) enumerates is scored with
`new_big_phi.evaluate_partition`. The tied set is the partitions within 1e-9 of the lowest normalized φ. The "rotations" of the
reported cut are its k images under moving platform labels around the ring (P_i -> P_(i+1 mod k)). Control: k = 3 gives 6 tied
partitions and reported φ 5.0 (from `cut_ties`).

## Predictions

- H1: every tied partition has exactly three parts, with sorted sizes (1, 1, k − 1), at k = 3, 4, 5.
- H2: the tied set contains all k rotations of the reported cut at k = 3, 4, 5.
- H3: at k = 5 the tied set is exactly those 5 rotations.
- H4: at k = 3 and 4 the tied partitions that are not rotations of the reported cut all have a raw φ strictly below the reported φ.
- H5: all k rotations have the same raw φ (within 1e-9), so the reported cut is not the unique winner of the tie-break; at k = 3, 4, 5
  the reported cut is the earliest in PyPhi's enumeration order among the tied partitions with the largest raw φ.
- H6: the cut P1 | rest, the lowest-raw-φ partition, is not in the tied set at k = 3, 4, 5.

H1–H6 are guesses; any that fail will be reported as refuted.
