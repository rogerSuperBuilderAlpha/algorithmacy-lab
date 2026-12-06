# Three noisy relays in a row

Fixed before this study's computation (Nov 28, 2026).

## Gap

`two_relays` found, after its run and labelled post hoc, that a second relay multiplies the one-relay whole Φ by
exactly 1 − q: OR3 (= AND3) at r = 0 goes 0.763197 → 0.686877 (q = 0.1) and 0.542458 → 0.433966 (q = 0.2); MAJ3
is (1 − q)² × 0.026981. Its backlog item 1 asks whether the step repeats with a third relay. This study tests
that rule on new cases, with the numbers below written first.

## Model

Mediator S over three parties, misreading each party with probability r. Chain S → B1 → B2 → B3 → parties; each
relay copies its input and flips it with probability q; the parties copy B3 exactly. Seven nodes, 32 reachable
states. Cells: OR3 r = 0, OR3 r = 0.1, MAJ3 r = 0.1, with q ∈ {0.1, 0.2}: 6 cases.

Quantity: whole Φ = the largest full-group (all seven nodes) φ over reachable states. Only the full group is
computed (subsets at seven nodes are too slow), so this study says nothing about which unit is strongest.

Controls: q = 0 three-relay reproduces `delay_quorum` d = 3 (OR3 1.0, OR3 r = 0.1 0.729, MAJ3 r = 0.1 0.026981); a
full-group-only two-relay OR3 r = 0, q = 0.1 run reproduces 0.686877 from `two_relays`.

## Outcomes (threshold 1e-6)

- H1: OR3, r = 0: three-relay whole Φ = 0.618189 at q = 0.1 (0.9 × 0.686877) and 0.347173 at q = 0.2
  (0.8 × 0.433966), each to 1e-6.
- H2: in all six cases the three-relay whole Φ divided by the two-relay whole Φ from `two_relays` equals 1 − q to
  1e-6 (OR3 r = 0.1 two-relay values 0.500734 and 0.316361; MAJ3 0.021854 and 0.017268).
- H3: MAJ3, r = 0.1: three-relay whole Φ = (1 − q)³ × 0.026980609, i.e. 0.019669 at q = 0.1 and 0.013814 at
  q = 0.2, each to 1e-6.
- H4: in every case exactly 8 of the 32 reachable states have positive full-group φ, namely the states with S = 0
  and all three parties 0 (relays free), and the φ is the same in all 8 to 1e-9.
- H5: ordering of OR3 r = 0 at q = 0.1 across chain length: whole Φ falls strictly with each relay,
  1.0 > 0.763197 > 0.686877 > three-relay value.

The result is scored as stated; a refuted outcome is reported as refuted.
