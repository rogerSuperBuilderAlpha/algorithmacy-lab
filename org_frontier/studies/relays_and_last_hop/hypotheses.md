# Two relays and the last hop together

Fixed before this study's computation (Nov 28, 2026).

## Gap

`two_relays` found (post hoc) that two relays flipping with probability q each give whole Φ = (1 − q) × the one-relay value.
`double_noise` found that adding last-hop noise p (each party flips its copy of the last relay) multiplies "any yes" by
(1 − p)³, and a noisy majority by (1 − p)³ / ((1 − p)³ + p³) (post hoc: 729/730 at p = 0.1, 64/65 at p = 0.2). Its backlog item 3 asks
whether these compose: two relays plus last-hop noise.

## Model

Mediator S over three parties (misreading each with probability r), chain S → B1 → B2 → parties. B1 and B2 each copy their input
and flip it with probability q; each party copies B2 and flips it with probability p. Six nodes. Cells: OR3 r = 0, OR3 r = 0.1,
MAJ3 r = 0.1; (q, p) ∈ {0.1, 0.2}²: 12 cases. Only the full group is computed: whole Φ = largest full-group φ over reachable states.
Nothing here says which unit is strongest.

Controls: p = 0 reproduces `two_relays` (OR3 r = 0 0.686877 and 0.433966, OR3 r = 0.1 0.500734 and 0.316361, MAJ3 r = 0.1
0.021854 and 0.017268, each to 1e-6); q = p = 0 reproduces `delay_quorum` d = 2 (OR3 1.0, OR3 r = 0.1 0.729, MAJ3 r = 0.1 0.026981).

## Outcomes (threshold 1e-6 against the product of the run's own p = 0 value)

- H1: OR3 r = 0: whole Φ = (1 − p)³ × the p = 0 two-relay value: 0.500733, 0.316361 at p = 0.1 for q = 0.1, 0.2 and 0.351681, 0.222191 at p = 0.2.
- H2: OR3 r = 0.1: the same product: 0.365035, 0.230627 at p = 0.1 and 0.256376, 0.161977 at p = 0.2.
- H3: MAJ3 r = 0.1: whole Φ = (1 − p)³ / ((1 − p)³ + p³) × the p = 0 value: 0.021824, 0.017244 at p = 0.1 and 0.021518, 0.017002 at p = 0.2.
- H4: relay noise costs more than last-hop noise: in all three cells whole Φ at (q, p) = (0.2, 0.1) is lower than at (0.1, 0.2)
  (OR3 r = 0: 0.316361 against 0.351681).
- H5: OR3 r = 0 at (q, p) = (0.1, 0.1) equals OR3 r = 0.1 with two relays and p = 0 at q = 0.1 (0.500734) within 1e-5.

The result is scored as stated; a refuted outcome is reported as refuted.
