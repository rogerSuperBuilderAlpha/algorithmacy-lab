# Where the |W − C| triad loses its full core

Fixed before this study's computation.

## Gap

`ternary_ordinal_noise` found that the three-valued |W − C| triad is bound as a whole at every
whole-Φ state from r = 0.01 through r = 0.2, under both uniform and ordinal (neighbour-only) input
noise, and is not bound as a whole at r = 0.4 under either shape. Item 1 of that study's backlog asks
where between 0.2 and 0.4 the full core is lost, and whether the two shapes lose it at the same place.

Values already seen before this file, all from `ternary_ordinal_noise/FINDINGS.md` and
`results/results.json`: at r = 0.2, uniform whole Φ 0.503242 with a full core and ordinal 0.680000
with a full core; at r = 0.4, uniform 0.169599 without a full core and ordinal 0.275868 without a
full core. Whole Φ fell with r on that earlier grid, and ordinal sat above uniform at every shared
rate, including 0.4. No rate strictly between 0.2 and 0.4 has been computed.

## Model

Same triad as `ternary_ordinal_noise`: nodes W, S, C on {0,1,2}; W and C copy S; S commits |W − C|
of its readings. Two noise shapes at rate r. Uniform: a misreading goes to either other value with
chance r/2 each. Ordinal: 0 → 1 and 2 → 1 with chance r; 1 → 0 or 2 with chance r/2 each; never
0 ↔ 2. Grid: r ∈ {0.20, 0.22, 0.24, 0.26, 0.28, 0.30, 0.32, 0.34, 0.36, 0.38, 0.40}, both shapes.
Whole Φ = largest full-system φ over reachable states. "Full core" means the whole system is the
maximal complex at every whole-Φ state. The r = 0.20 and r = 0.40 cells are controls.

## Controls (must pass)

- C1: r = 0.20 and r = 0.40 match the earlier study to 1e-6 in whole Φ and in the full-core flag:
  uniform 0.503242 yes and 0.169599 no; ordinal 0.680000 yes and 0.275868 no.

## Outcomes (threshold 1e-9)

- H1: under uniform noise, the full-core flag has a single transition on this grid: it holds at
  every r at or below some r_u and fails at every r above r_u.
- H2: under ordinal noise, the same: a single transition at some r_o.
- H3: r_o ≥ r_u (ordinal keeps a full core at least as far along the grid as uniform does).
- H4: whole Φ is greater than 1e-9 at every grid point, for both shapes.
- H5: whole Φ is strictly decreasing in r, for each shape, on this grid.
- H6: at every grid point, ordinal whole Φ is greater than uniform whole Φ.
