# Two noisy relays in a row

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_relay` put one go-between B1 between the mediator and the parties and found that its flip rate q scales
the Φ: OR3 (= AND3) at r = 0 goes 1.0 → 0.879699, 0.763197, 0.542458 at q = 0.05, 0.1, 0.2, and noisy MAJ3 is
exactly (1 − q) × 0.026981. Its backlog item 2 asks: with two relays in a row, each flipping with
probability q, what happens? Two flips in a row cancel with probability q² + (1 − q)², so the pair of relays
passes the wrong value with probability 2q(1 − q) (0.18 at q = 0.1, 0.32 at q = 0.2).

## Model

Mediator S over three parties, misreading each party with probability r. Chain S → B1 → B2 → parties:
B1 copies S's last value and flips it with probability q, B2 copies B1's last value and flips it with
probability q, the parties copy B2 exactly. Six nodes. Forms OR3 and MAJ3 (AND3 equals OR3 in every earlier
cell, so it is skipped here), q ∈ {0.1, 0.2}. Cases: OR3 at r = 0 and r = 0.1, MAJ3 at r = 0.1 (MAJ3 at r = 0 is
0 in every earlier study), 3 cases × 2 values of q = 6 cases.

For comparison I also run the one-relay `noisy_relay` model at the pair's equivalent flip rate
q_eq = 2q(1 − q) ∈ {0.18, 0.32}, for the same three cells (6 more cases).

Controls: q = 0 two-relay reproduces the `delay_quorum` d = 2 values: OR3 1.0 at r = 0 and 0.729000 at r = 0.1,
MAJ3 0.026981 at r = 0.1 (1e-6). The one-relay model is also checked at q = 0.1 against the `noisy_relay`
value 0.763197.

For each reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ = maximum
full-group φ over states; top tie set = subsets within 1e-9 of the largest subset φ.

## Outcomes (threshold 1e-9)

- H1: OR3 at r = 0: two-relay whole Φ is below the one-relay value (0.763197 at q = 0.1, 0.542458 at q = 0.2)
  at both q.
- H2: OR3 at r = 0, q = 0.1: two-relay whole Φ lies between 0.5 and 0.7.
- H3: the two relays act like one relay at q_eq: in all three cells at both q, the two-relay whole Φ is within
  5% of the one-relay whole Φ at q_eq.
- H4: MAJ3 at r = 0.1: the ratio of two-relay whole Φ to 0.026981 lies between 0.78 and 0.84 at q = 0.1.
- H5: MAJ3 at r = 0.1: that ratio equals (1 − q)² to 1e-6 at both q (0.81 and 0.64).
- H6: in every cell with Φ > 0 the strongest unit is the 4-node chain {S, B1, B2, P_k} (three-way tie over k),
  and the full group is never in the top tie set.

The result is scored as stated; a refuted outcome is reported as refuted.
