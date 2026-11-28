# Hypotheses: do the ring's tied cuts stay the rotations at six platforms?

Fixed before any k = 6 ring partition is scored. Written 2026-11-28.

## Gap

`ring_ties` listed the cuts tied at the lowest normalized φ in the ring AND/AND all-ones system at k = 3, 4, 5: always the k rotations
of one grouping "P_i | P_(i+1) | A and the rest", with two cut matrices per grouping at k = 3, 4 and one at k = 5, and the same raw φ
(5, 5, 6) throughout. Its BACKLOG item 3 asks whether this continues at k = 6 (n = 7).

What I already know and so cannot predict honestly: the k = 3, 4, 5 results above, and the reported φ and the lowest raw φ (2.0) at
k = 3, 4, 5. I have not seen any k = 6 ring partition score.

## Model

Same scoring as `ring_ties` (every partition PyPhi `b78d0e342` enumerates, scored with `new_big_phi.evaluate_partition`, PHI_EPS = 1e-9)
for the ring AND/AND all-ones system at k = 6 (n = 7). The study reuses `ring_ties.run.analyse`. Control: k = 4 reproduces `ring_ties`
(1061 partitions, 8 tied, reported φ 5.0).

## Predictions

- H1: every tied partition has three parts with sorted sizes (1, 1, 5).
- H2: the tied groupings are exactly the 6 rotations of the reported grouping.
- H3: exactly one cut matrix per grouping ties, so 6 partitions tie in total (as at k = 5).
- H4: the reported φ is 6.0 and all tied partitions have that raw φ.
- H5: the lowest raw φ is 2.0 and its partition is not tied.
- H6: the minimum normalized φ is below the k = 5 value, 0.352941.
- H7: each of the 6 rotation groupings has exactly 13 partitions in total (as at k = 3, 4, 5).

H1–H7 are guesses; any that fail will be reported as refuted.
