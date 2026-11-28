# An adaptive coordinator: the quota depends on its own last decision

Fixed before this study's computation (Nov 28, 2026).

## Gap

Timing and memory studies so far put memory on the parties (`memory_rules`) or made nodes randomly keep
their state (`lazy_update`); the coordinator's rule itself never depended on what the coordinator decided
last. Real coordinators have hysteresis: it can take more agreement to switch on than to stay on (sticky),
or the reverse (jumpy). `lazy_update` and `memory_rules` both list deterministic mediator memory as open.

## Model

Mediator S over three parties; parties copy S. S turns on at the next step if at least q0 parties are on
while S is off, and stays on if at least q1 parties are on while S is on, with (q0, q1) ∈ {1,2,3}². The
diagonal q0 = q1 is the plain quorum: (1,1) = OR3, (2,2) = MAJ3, (3,3) = AND3. Sticky: q0 > q1. Jumpy:
q0 < q1. S misreads each party independently with probability r ∈ {0, 0.1}. 9 rules × 2 = 18 cases.

For each reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ = maximum
full-group φ over states; top tie set = subsets within 1e-9 of the largest subset φ.

Controls: the diagonal rules at r = 0 reproduce whole Φ 3.0, 0, 3.0; at r = 0.1 the diagonal TPMs equal
probe 464's `input_tpm` (1e-12) and MAJ3 whole Φ is 0.026981 (1e-6).

## Outcomes (threshold 1e-9)

- H1: all six off-diagonal rules have whole Φ > 1e-9 at r = 0.
- H2: bit-flip duality: whole Φ of (q0, q1) equals whole Φ of (4 − q1, 4 − q0) at both r (tolerance 1e-9).
  Reason: swapping 0 and 1 everywhere maps one rule to the other, and Φ should not depend on labels.
- H3: at r = 0.1 the two sticky majorities (2,1) and (3,2) have whole Φ above plain MAJ3's 0.026981.
- H4: at r = 0.1 the full group is in the top tie set for every off-diagonal rule.
- H5: at r = 0 the sticky rule (3,1) has whole Φ strictly different from the jumpy rule (1,3).

The result is scored as stated; a refuted outcome is reported as refuted.
