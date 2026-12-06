# A tighter placement of where the min triad loses its full core and gets it back

Fixed before this study's computation.

## Gap

`min_triad_core_loss` found, on a 0.05 grid, that under uniform noise the min triad's full core
holds at r = 0.70, fails from r = 0.75 through r = 0.95, and holds again at r = 1.00. Under ordinal
noise it held at every point, including those four. Item 2 of that study's backlog asks for a
tighter placement of the two uniform edges: the loss between 0.70 and 0.75, and the return between
0.95 and 1.00. No rate strictly between those pairs has been computed.

Values already seen, all from `min_triad_core_loss/results/results.json`: uniform whole Φ 0.017245
with a full core at r = 0.70, 0.047791 without a full core at r = 0.75, 0.230572 without a full
core at r = 0.95, and 0.292481 with a full core at r = 1.00; ordinal 0.401207, 0.610558, 0.288582
and 0.271928, all with a full core.

## Model

Same min triad and the same two noise shapes as `min_triad_core_loss`. Grid: r ∈ {0.70, 0.71, …,
0.75} ∪ {0.95, 0.96, …, 1.00} (steps of 0.01), both shapes. Whole Φ = largest full-system φ over
reachable states. "Full core" means the whole system is the maximal complex at every whole-Φ state.
The cells at r = 0.70, 0.75, 0.95 and 1.00 are controls.

## Controls (must pass)

- C1: r = 0.70, 0.75, 0.95 and 1.00 match `min_triad_core_loss` to 1e-6 in whole Φ and in the
  full-core flag: uniform 0.017245 yes, 0.047791 no, 0.230572 no, 0.292481 yes; ordinal 0.401207
  yes, 0.610558 yes, 0.288582 yes, 0.271928 yes.

## Outcomes (threshold 1e-9)

- H1: under uniform noise, the full-core flag has a single transition on {0.70, 0.71, …, 0.75},
  and the last rate at which it holds satisfies 0.70 ≤ r_loss < 0.75.
- H2: under uniform noise, the full-core flag has a single transition on {0.95, 0.96, …, 1.00},
  and the first rate at which it holds again satisfies 0.95 < r_back ≤ 1.00.
- H3: under ordinal noise, the full core holds at every point on this grid.
- H4: whole Φ is greater than 1e-9 at every grid point, for both shapes.
