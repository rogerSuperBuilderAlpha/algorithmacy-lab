# Does the min triad ever lose its full core, and at what rate?

Fixed before this study's computation.

## Gap

`ternary_ordinal_noise` found that the three-valued min triad still had a full core at r = 0.4
under both noise shapes (uniform whole Φ 0.610558, ordinal 0.842346). The absdiff triad had already
lost its full core by then (`absdiff_core_loss`, `absdiff_fine_grid`). Item 3 of the
`absdiff_core_loss` backlog, still open after `absdiff_fine_grid`, asks whether the min triad ever
loses that full core, and at what rate. No rate above 0.4 has been computed for this triad.

## Model

Same min triad and the same two noise shapes as `ternary_ordinal_noise`. Grid: r ∈ {0.40, 0.45, …,
1.00} (steps of 0.05), both shapes. r = 1 is a complete misreading: the true value is never seen.
Whole Φ = largest full-system φ over reachable states. "Full core" means the whole system is the
maximal complex at every whole-Φ state. The cells at r = 0.40 are controls.

## Controls (must pass)

- C1: r = 0.40 matches `ternary_ordinal_noise` to 1e-6 in whole Φ and in the full-core flag:
  uniform 0.610558 yes; ordinal 0.842346 yes.

## Outcomes (threshold 1e-9)

- H1: under each shape, the full-core flag on this grid is a single prefix of "yes" followed by
  "no" (including the all-yes and all-no cases): once it is lost, it does not come back.
- H2: under each shape, the full core is lost at some rate on this grid (it does not still hold at
  r = 1.00).
- H3: whole Φ is greater than 1e-9 at every grid point, for both shapes.
- H4: whole Φ is strictly decreasing in r, for each shape, on this grid.
- H5: at every grid point, ordinal whole Φ is greater than uniform whole Φ.
