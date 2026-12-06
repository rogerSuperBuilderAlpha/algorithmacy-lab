# A finer grid for where the |W − C| triad loses its full core

Fixed before this study's computation.

## Gap

`absdiff_core_loss` placed the two thresholds on a 0.02 grid: under uniform noise the last
full-core rate was r_u = 0.20, and under ordinal noise it was r_o = 0.22. Item 1 of that study's
backlog asks for a tighter placement: uniform between 0.20 and 0.22, ordinal between 0.22 and 0.24.

Values already seen before this file, all from `absdiff_core_loss/results/results.json`: uniform
whole Φ 0.503242 with a full core at r = 0.20 and 0.459613 without a full core at r = 0.22;
ordinal 0.620013 with a full core at r = 0.22 and 0.564872 without a full core at r = 0.24.
Whole Φ fell at every 0.02 step, and ordinal sat above uniform at every shared rate. No rate
strictly between 0.20 and 0.22, or strictly between 0.22 and 0.24, has been computed.

## Model

Same triad and the same two noise shapes as `absdiff_core_loss`. Grid: r ∈ {0.200, 0.202, …, 0.240}
(steps of 0.002), both shapes. Whole Φ = largest full-system φ over reachable states. "Full core"
means the whole system is the maximal complex at every whole-Φ state. The cells at r = 0.20, 0.22
and 0.24 are controls.

## Controls (must pass)

- C1: r = 0.20, 0.22 and 0.24 match `absdiff_core_loss` to 1e-6 in whole Φ and in the full-core
  flag: uniform 0.503242 yes, 0.459613 no, 0.418424 no; ordinal 0.680000 yes, 0.620013 yes,
  0.564872 no.

## Outcomes (threshold 1e-9)

- H1: under uniform noise, the full-core flag has a single transition on this grid, and the last
  rate at which it holds satisfies 0.20 ≤ r_u < 0.22.
- H2: under ordinal noise, the full-core flag has a single transition on this grid, and the last
  rate at which it holds satisfies 0.22 ≤ r_o < 0.24.
- H3: r_o > r_u.
- H4: whole Φ is greater than 1e-9 at every grid point, for both shapes.
- H5: whole Φ is strictly decreasing in r, for each shape, on this grid.
- H6: at every grid point, ordinal whole Φ is greater than uniform whole Φ.
