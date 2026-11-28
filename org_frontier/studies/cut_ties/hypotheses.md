# Hypotheses: do normalized-φ ties happen outside AND/AND?

Fixed before any per-cut φ of these systems is computed. Written 2026-11-28.

## Gap

`cut_catalogue` found that in the complete AND/AND all-ones triangle every partition has normalized φ exactly 1.0 (k = 3, 4, 5),
so PyPhi's reported cut (minimum normalized φ, ties broken by the largest raw φ) is a tie-winner. Its BACKLOG item 1 asks whether
that holds for other rule pairs and for the ring.

## Model

Every system partition PyPhi (`b78d0e342`) enumerates is scored on its own (`new_big_phi.evaluate_partition`), as in
`cut_catalogue`, for the full group at k = 3, 4, 5 (n = 4, 5, 6): complete wiring OR/OR in the all-zeros state, complete wiring
AND/OR in the all-ones state, and the ring wiring AND/AND in the all-ones state. These are the states in which the full group's
φ is positive (`platform_triangle`, `ring_k6`). Control: the complete AND/AND all-ones k = 3 system has all 150 partitions at
normalized φ 1.0 and reported φ 12.0 (from `cut_catalogue`).

## Predictions (threshold 1e-9 unless stated)

- H1: complete OR/OR (all-zeros): every partition ties at the minimum normalized φ (number at minimum = number of partitions) at
  k = 3, 4, 5, and the reported φ is k(k + 1) = 12, 20, 30.
- H2: complete AND/OR (all-ones): not every partition ties; the number at the minimum normalized φ is smaller than the number of
  partitions at k = 3, 4, 5.
- H3: ring AND/AND (all-ones): not every partition ties at k = 3, 4, 5.
- H4: in all nine systems the reported φ equals the largest raw φ among the partitions at the minimum normalized φ.
- H5: for the ring at k = 3 the reported φ is 5.0 and some partition has a raw φ below 5.0.

H1–H5 are guesses; any that fail will be reported as refuted.
