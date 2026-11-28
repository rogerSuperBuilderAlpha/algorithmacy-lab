# Two relays with different flip rates

Fixed before this study's computation (Nov 28, 2026).

## Gap

`two_relays` set both relays to the same flip rate q and found, after the run (post hoc), that two-relay whole Φ =
(1 − q) × one-relay whole Φ at that q. With equal rates the factor cannot be traced to B1 or B2. Its backlog item 3
asks: with different rates, is the factor 1 − q for the first relay, the second, or neither?

## Model

Chain S → B1 → B2 → three parties (six nodes), B1 flips with q1, B2 with q2, parties copy B2. Cells: OR3 r = 0,
OR3 r = 0.1, MAJ3 r = 0.1. Pairs (q1, q2) = (0.1, 0.2) and (0.2, 0.1) in all three cells (6 cases), plus (0.05, 0.3) and
(0.3, 0.05) for OR3 r = 0 (2 cases). Whole Φ = largest full-group φ over reachable states; subsets are not
computed. One-relay full-group values Φ1(q) are computed at q = 0.05, 0.1, 0.2, 0.3 for each cell as inputs.

Controls: Φ1 at q = 0.1, 0.2 reproduces `noisy_relay` (OR3 r = 0: 0.763197, 0.542458; MAJ3 r = 0.1: 0.024283,
0.021584), and equal rates (0.1, 0.1) OR3 r = 0 reproduces 0.686877 from `two_relays`.

Candidate rules for OR3: (a) Φ2(q1, q2) = (1 − q2) × Φ1(q1), the second relay's factor on top of the first
relay's one-relay value; (b) Φ2(q1, q2) = (1 − q1) × Φ1(q2). Both reduce to `two_relays` at q1 = q2. I commit to (a).

## Outcomes (threshold 1e-6)

- H1: order matters for OR3: at r = 0 the whole Φ of (0.1, 0.2) and (0.2, 0.1) differ by more than 5%.
- H2: rule (a) holds in all eight cases to 1e-6 (so rule (b) fails). Numbers: OR3 r = 0: (0.1, 0.2) 0.610558,
  (0.2, 0.1) 0.488212; OR3 r = 0.1: (0.1, 0.2) 0.445097, (0.2, 0.1) 0.355907 (from Φ1 0.556371 and 0.395452).
- H3: MAJ3 r = 0.1: both orders give (1 − q1)(1 − q2) × 0.026980609 = 0.019426 to 1e-6, so order does not matter.
- H4: OR3 r = 0, (0.1, 0.2) lies strictly between the equal-rate values 0.686877 (0.1, 0.1) and 0.433966 (0.2, 0.2),
  and so does (0.2, 0.1).
- H5: the reachable states with positive full-group φ are the same four as at equal rates (S = 0, parties 0, both
  relays free) in every case, with equal φ across them to 1e-9.

The result is scored as stated; a refuted outcome is reported as refuted.
