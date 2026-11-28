# Noisy relays: a go-between that sometimes miscopies the coordinator's decision

Fixed before this study's computation (Nov 28, 2026).

## Gap

`delay_quorum` put exact-copy relays between the mediator and the parties: with one relay OR3 and AND3 fall
from whole Φ 3.0 to 1.0 (0.729000 = 0.9³ at r = 0.1) and noisy MAJ3 is unchanged at 0.026981. Its
backlog item 2 is "noisy relays: each relay miscopies with probability q". Noise so far has always been on
the mediator's reading; none of the studies puts it on the go-between.

## Model

Mediator S over three parties; S commits OR3, MAJ3 or AND3 over the parties' bits, misreading each party
with probability r ∈ {0, 0.1}. One relay B1 sits between S and the parties: B1 copies S's last value but
flips it with probability q ∈ {0.05, 0.1, 0.2}; the parties copy B1 exactly. (Five nodes. Conditionally
independent: only S and B1 are random given the previous state.) q = 0 is the `delay_quorum` d = 1 model.
3 forms × 2 values of r × 3 values of q = 18 cases, plus q = 0 controls.

For each reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ = maximum
full-group φ over states; top tie set = subsets within 1e-9 of the largest subset φ.

Controls: q = 0 reproduces the `delay_quorum` values: OR3 1.0, AND3 1.0, MAJ3 0 at r = 0; OR3 0.729000,
AND3 0.729000, MAJ3 0.026981 at r = 0.1 (1e-6).

## Outcomes (threshold 1e-9)

- H1: OR3 at r = 0: whole Φ is strictly below 1.0 and strictly decreasing in q, and at q = 0.1 it lies
  between 0.6 and 0.9.
- H2: MAJ3 at r = 0: whole Φ ≤ 1e-9 at all three q (relay noise does not rescue a majority).
- H3: OR3 and AND3 have equal whole Φ in every cell (as in `delay_quorum`).
- H4: MAJ3 at r = 0.1: whole Φ at q = 0.2 is within 20% of 0.026981 (0.0216 to 0.0324).
- H5: at r = 0.1, OR3 whole Φ at q = 0.1 is below 0.729000 times the r = 0, q = 0.1 value.

The result is scored as stated; a refuted outcome is reported as refuted.
