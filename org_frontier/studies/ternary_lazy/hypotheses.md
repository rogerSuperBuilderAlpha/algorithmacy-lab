# Three-valued votes with memory: do the lazy-update results carry over to three answer values?

Fixed before this study's computation (Nov 28, 2026).

## Gap

`lazy_update` (binary hubs) found: noisy MAJ3 whole Φ stays at 0.026981 for a lazy mediator up to
λ = 0.5; lazy parties raise it; OR3 loses Φ fast under a lazy mediator and slowly under lazy parties.
`ternary_ordinal_noise` and `shared_mediator_ternary` studied three-valued median and min hubs only
with every node updating every step. Nobody has put memory on a three-valued hub; the `lazy_update`
and `ternary_majority_noise` backlogs both leave it open.

## Model

Mediator S over three parties, each with values {0, 1, 2}; parties copy S. S commits the median (the
three-valued majority) or the min (the three-valued AND) of the parties' values it reads, misreading
each party uniformly with total probability r = 0.1 (the `ternary_ordinal_noise` uniform shape). Laziness
λ: a lazy node keeps its own last value with probability λ, else updates as usual, in one of three places:
mediator, party (all three parties), all four nodes. λ ∈ {0, 0.1, 0.25, 0.5, 0.75}. 2 rules × 3
placements × 4 nonzero λ + 2 controls = 26 cases. Exact IIT 4.0 Φ on the multivalued overlay
`third_party/pyphi_iit4_mv`; whole Φ = maximum full-group φ over reachable states.

Controls: λ = 0 median whole Φ is 0.022209 and min is 3.133882 (1e-6, `ternary_ordinal_noise`).

## Outcomes (threshold 1e-9)

- H1: min, mediator laziness: whole Φ at λ = 0.1 is between 30% and 60% of the λ = 0 value (0.94 to 1.88),
  and whole Φ strictly falls as λ rises through 0.1, 0.25, 0.5, 0.75.
- H2: median, mediator laziness: whole Φ is within 1e-4 of 0.022209 at λ = 0.1 and λ = 0.25.
- H3: median, party laziness: whole Φ at λ = 0.25 is above 0.022209.
- H4: min, party laziness: whole Φ at λ = 0.1 is within 1e-4 of 3.133882.
- H5: the full group is never the strongest unit for the median hub at any λ and any placement.
- H6: min, all four nodes lazy: whole Φ at each λ is below the same-λ value for party laziness alone.

The result is scored as stated; a refuted outcome is reported as refuted.
