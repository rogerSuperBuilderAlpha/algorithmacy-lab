# A coordinator that learns to trust

Fixed before this study's computation (Nov 28, 2026).

## Gap

`adaptive_quota` let the mediator's quota depend on its own last decision (six of nine rules bind at r = 0; the sticky
majorities (2,1) and (3,2) bind only with misreading, at 0.107922). The mediator's memory there is its own output. Open
question: what if the coordinator has a separate memory node that learns from what happened, and the quota depends on it?

## Model

Five nodes: mediator S, parties P1–P3, learner L. Parties copy S's last value. S reads the three parties (each misread
with probability r) and applies a quota: q_c (cautious) if L = 0, q_t (trusting) if L = 1. The learner has no input
from outside: **latch** variant, L' = L OR (S = 1 AND all three parties = 1), once trust is earned it stays;
**last-step** variant, L' = S AND all three parties, trust lasts only one step. Quota pairs (q_c, q_t) ∈ {(2,1), (3,1),
(3,2), (1,3)}, r ∈ {0, 0.1}, both variants: 16 cases. For every reachable state, φ of every subset from
`new_big_phi.reachable_subsystems`; whole Φ = largest full-group φ; top tie set = subsets within 1e-9 of the largest
subset φ.

Controls: for q_c = q_t ∈ {1, 2, 3} (latch, r = 0) L feeds nothing, so whole Φ is 0 (a gate; the run stops otherwise).
Reference values without a learner: `adaptive_quota` (2,1) r = 0.1: 0.107922.

## Outcomes (threshold 1e-9 unless stated)

- H1: latch, r = 0: whole Φ is 0 for (2,1) and (3,2), and positive for (3,1) and (1,3).
- H2: latch, r = 0.1, (2,1): whole Φ lies between 0.05 and 0.2.
- H3: memory matters: the latch and last-step whole Φ differ by more than 1e-6 in at least 5 of the 8 (pair, r) cells.
- H4: the learner joins the strongest unit rarely: the top tie set contains L in at most 7 of the 16 cases.
- H5: (3,1), latch, r = 0: whole Φ is at most 2.5 (below the 3.0 of the same rule without a learner).

The result is scored as stated; a refuted outcome is reported as refuted.

Disclosure: before this file was pushed, the script's `--quick` mode was run once as a smoke test; it printed the
full-group φ in the all-zero state for (3,1) latch r = 0 (0.000000) and (2,1) latch r = 0.1 (0.022626). The
hypotheses above were written before that and were not changed afterward.
