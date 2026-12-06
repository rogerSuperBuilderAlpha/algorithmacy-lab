# One-way flips: a relay that only ever turns a 1 into a 0 (or a 0 into a 1)

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_relay` gave the relay one flip rate q for both directions and found, at r = 0, whole Φ for OR3 = AND3 of
0.879699, 0.763197, 0.542458 at q = 0.05, 0.1, 0.2, and for noisy MAJ3 (r = 0.1) exactly (1 − q) × 0.026981.
Its backlog item 3 asks for asymmetric flips: a relay that drops a 1 to a 0 with probability a, and lifts a 0
to a 1 with probability b, with b = 0 (or a = 0). This also breaks the OR/AND tie that held in all 24
`noisy_relay` cells, since OR and AND are mirror images only if 0 and 1 are swapped.

## Model

The `noisy_relay` model (S over three parties, S misreads each party with probability r, one relay B1, parties
copy B1 exactly, five nodes) with B1's update: P(B1 = 0 | S = 1) = a and P(B1 = 1 | S = 0) = b.
Cases: (a, b) ∈ {(0.2, 0), (0, 0.2)} × forms OR3, MAJ3, AND3 × r ∈ {0, 0.1} = 12 cases.

Controls: (a, b) = (0, 0) reproduces `delay_quorum` d = 1 (OR3/AND3 1.0 and 0.729000, MAJ3 0 and 0.026981 at
1e-6), and (a, b) = (0.1, 0.1) reproduces `noisy_relay` at q = 0.1 (OR3 r=0 0.763197, OR3 r=0.1 0.556371, MAJ3 r=0.1
0.024283 at 1e-6).

For each reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ = maximum
full-group φ over states; top tie set = subsets within 1e-9 of the largest subset φ.

## Outcomes (threshold 1e-9 unless stated)

- H1 (mirror symmetry): for every form pair and r, whole Φ of OR3 at (a, b) equals whole Φ of AND3 at (b, a)
  to 1e-9, in all 4 (r, direction) combinations.
- H2: OR3 at r = 0 is direction-sensitive: whole Φ at (0.2, 0) and at (0, 0.2) differ by more than 0.01.
- H3: OR3 at r = 0: both one-way values lie strictly between the symmetric values at q = 0.1 (0.763197) and
  q = 0.2 (0.542458).
- H4: MAJ3 at r = 0.1: the ratio of whole Φ to 0.026981 lies in 0.88 to 0.92 for both directions (the symmetric
  q = 0.1 value is 0.90).
- H5: at r = 0 MAJ3 whole Φ is 0 for both directions (one-way noise does not rescue a majority).
- H6: in every cell with Φ > 0 the full group is not in the top tie set.

The result is scored as stated; a refuted outcome is reported as refuted.
