# Noise on the relay and on the last hop together

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_relay` (relay B1 flips its copy of the mediator's decision with probability q) and `last_hop_noise` (each party
flips its copy of an exact B1 with probability p) were run separately. In OR3 = AND3 at r = 0 the last-hop cost is
exactly (1 − p)³ and the relay cost is the one-relay Φ1(q) (0.763197 at q = 0.1, 0.542458 at q = 0.2). Backlog item 3 of
`last_hop_noise` asks: with both noises on, is whole Φ the product of the two factors?

## Model

`delay_quorum` d = 1 model (five nodes: mediator S, parties P1–P3, relay B1; S misreads each party with probability r),
B1 copies S's last value and flips it with probability q, each party copies B1's last value and flips it with
probability p. Cells: OR3 r = 0, OR3 r = 0.1, MAJ3 r = 0.1 (MAJ3 r = 0 has whole Φ 0 in every earlier study); (q, p) ∈
{(0.1, 0.1), (0.2, 0.1), (0.1, 0.2), (0.2, 0.2)}: 12 cases. For every reachable state, φ of every subset from
`new_big_phi.reachable_subsystems`; whole Φ = largest full-group φ; top tie set = subsets within 1e-9 of the largest
subset φ.

Controls: q = p = 0 reproduces `delay_quorum` d = 1 (OR3 r = 0 1.0, OR3 r = 0.1 0.729000, MAJ3 r = 0.1 0.026981, 1e-6); p = 0 at q = 0.1
reproduces `noisy_relay` (OR3 r = 0 0.763197); q = 0 at p = 0.1 reproduces `last_hop_noise` (OR3 r = 0 0.729000).

## Outcomes (threshold 1e-6)

- H1: OR3 r = 0: whole Φ = (1 − p)³ × Φ1(q) to 1e-6: 0.556371, 0.395452, 0.390757, 0.277738 for (q, p) = (0.1, 0.1), (0.2, 0.1),
  (0.1, 0.2), (0.2, 0.2).
- H2: OR3 r = 0.1: the same product with Φ1 at r = 0.1 (0.556371 at q = 0.1, 0.395452 at q = 0.2): 0.405594, 0.288285,
  0.284862, 0.202471 to 1e-6.
- H3: MAJ3 r = 0.1: whole Φ = (1 − q) × (last-hop value at p) with last-hop values 0.026944 (p = 0.1) and 0.026566 (p = 0.2), to 1e-6:
  0.024250, 0.021555, 0.023909, 0.021253.
- H4: the full group is in the top tie set in none of the 12 cases.
- H5: OR3 r = 0 at (q, p) = (0.1, 0.1) equals OR3 r = 0.1 with a noisy relay only at q = 0.1 (0.556371), within 1e-5. (Both are 0.729 × 0.763197.)

The result is scored as stated; a refuted outcome is reported as refuted.
