# Hypotheses: what the minimum cut looks like in the ring and the complete wiring

Fixed before any cut of a five-, six- or seven-node system is looked at. Written 2026-11-28.

## Gap

The ring wiring's whole Φ was 5.0, 5.0, 6.0, 6.0 at k = 3..6 and the complete wiring's was k(k + 1) (`platform_triangle`,
`triangle_k5`, `triangle_k6`, `ring_k6`). Nobody has looked at the partition of the full group that gives the minimum:
`ring_k6` BACKLOG item 1 and `triangle_k6` BACKLOG item 4 ask for it. **Disclosure (peek):** before writing this file I printed
the minimum partition of the AND/AND ring, all-ones state, for k = 3 and k = 4 only: each is a three-part partition in
which two single platforms (P1 and P2) are each alone and the remaining nodes form one part. I did not look at k = 5, 6 or at
the complete wiring. Predictions below concern only what I have not seen.

## Model

`platform_triangle`'s AND/AND ring and complete wirings in the all-ones state (the state where the full group has positive
φ), k = 3..6. For each system the full group's minimum-information partition from PyPhi `b78d0e342` (`new_big_phi.sia`) is
recorded: its number of parts, which parts are single nodes, and the φ. Eight systems, each one exact computation.

Control: the ring k = 3 and k = 4 full-group φ are 5.0 and 5.0, as in `platform_triangle`.

## Predictions

- H1: ring, k = 5, the minimum partition has three parts.
- H2: ring, k = 6, the minimum partition has three parts.
- H3: ring, k = 5 and k = 6, exactly two of the parts are single platforms and the third holds every other node
  (the same shape as k = 3, 4).
- H4: complete wiring, k = 3, 4, 5, 6: every minimum partition has exactly two parts, one of which is a single node.
- H5: complete wiring, in all four cases the single node is a platform (not A).

H1–H5 are guesses, not derivations; any that fail will be reported as refuted. Ties between equally small partitions are
not enumerated: PyPhi returns one of them, and the result says only that this partition reaches the minimum.
