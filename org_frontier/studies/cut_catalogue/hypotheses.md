# Hypotheses: every cut of the complete platform triangle

Fixed before any per-cut φ is computed. Written 2026-11-28.

## Gap

`cut_shapes` found that the cheapest cut of the complete AND/AND triangle (all-ones state) splits every one of the k + 1
nodes apart, with φ = k(k + 1) = 12, 20, 30, 42 at k = 3..6. It recorded only the minimum, so it said nothing about ties
or about what the other cuts cost. `triangle_k6` BACKLOG asked for a derivation of k(k + 1).

## Model

Complete AND/AND triangle (P1..Pk and A), all-ones state, k = 3, 4, 5 (n = 4, 5, 6). Every system partition PyPhi
(`b78d0e342`) enumerates under its configured scheme is evaluated on its own (`new_big_phi.sia(..., partitions=[p])`),
so each partition's φ is recorded, not just the minimum. Grouped by the sorted sizes of the parts.

## Predictions (threshold 1e-6 unless a range is given)

- H1: at k = 3 the minimum φ over all partitions is 12.0 and exactly one partition reaches it (no ties).
- H2: at k = 3, 4, 5 the all-singletons partition has φ = k(k + 1) = 12, 20, 30.
- H3: at k = 4 and k = 5 the minimum is again reached by exactly one partition (the all-singletons one).
- H4: at k = 3 the second-lowest distinct φ value is above 12.0 and at most 20.0.
- H5: at k = 3 the partition that isolates the shared party A alone (everything else together) has φ above 12.0.

H1–H5 are guesses, not derivations; any that fail will be reported as refuted. This study records costs; it does not derive
the formula.
