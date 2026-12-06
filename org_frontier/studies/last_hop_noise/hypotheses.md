# Noise on the last hop: the people sometimes miscopy the relay

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_relay` put the noise on the relay B1 (it flips the coordinator's decision) and `two_relays` stacked two
of them. In none of these did the three people themselves make mistakes when copying the relay. Earlier
studies put noise on the coordinator's reading of the people (r). This asks about the third place noise can
sit: the last hop from relay to person.

## Model

The `delay_quorum` d = 1 model (S over three parties P1–P3, S misreads each party with probability r, one
perfect relay B1 copying S, five nodes) except that each party copies B1 but flips it independently with
probability p ∈ {0.05, 0.1, 0.2}. The relay is exact (q = 0). 3 forms (OR3, MAJ3, AND3) × r ∈ {0, 0.1} ×
3 values of p = 18 cases.

Controls: p = 0 reproduces `delay_quorum` d = 1 (OR3/AND3 1.0 and 0.729000, MAJ3 0 and 0.026981 at 1e-6).

For each reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ = maximum
full-group φ over states; top tie set = subsets within 1e-9 of the largest subset φ.

## Outcomes (threshold 1e-9 unless stated)

- H1: OR3 at r = 0: whole Φ is strictly below 1.0 and strictly decreasing in p, and at p = 0.1 it lies between
  0.5 and 0.9.
- H2: MAJ3 at r = 0: whole Φ ≤ 1e-9 at all three p (party noise does not rescue a majority).
- H3: OR3 and AND3 have equal whole Φ in every cell.
- H4: MAJ3 at r = 0.1: the ratio of whole Φ to 0.026981 at p = 0.2 lies between 0.6 and 0.9.
- H5: OR3 at r = 0.1: whole Φ is 0.729000 times the r = 0 value at the same p, within 1e-6, at all three p.
- H6: in every cell with Φ > 0 the full group is not in the top tie set.

The result is scored as stated; a refuted outcome is reported as refuted.
