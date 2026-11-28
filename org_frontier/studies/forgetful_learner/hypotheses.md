# A learner that can forget

Fixed before this study's computation (Nov 28, 2026).

## Gap

`learning_coordinator` found that a latch learner (trust stays on once everyone said yes together) leaves the whole
group unbound at r = 0 for all four quota pairs, and at r = 0.1 only barely bound (0.000826 for (3,1), 0.022626 for
(2,1)). Reading after the fact (not tested): the latch is one-way, so once L = 1 it never depends on anything. Backlog
item 1 asks: if the learner can forget, does the whole group bind?

## Model

As `learning_coordinator`, five nodes (mediator S, parties P1–P3 copying S, learner L), S applies quota q_c while L = 0 and
q_t while L = 1. The learner is a latch that forgets: L' = 1 with probability (1 − f) if (L = 1 or [S = 1 and all three
parties = 1]), and L' = 0 otherwise or with probability f. Quota pairs (3,1) and (2,1), r ∈ {0, 0.1}, forgetting rate
f ∈ {0.1, 0.5}: 8 cases. For every reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ =
largest full-group φ; top tie set = subsets within 1e-9 of the largest subset φ.

Controls: f = 0 reproduces `learning_coordinator` (latch) whole Φ: (3,1) r = 0.1 0.000826, (2,1) r = 0.1 0.022626, both r = 0 values 0.

## Outcomes (threshold 1e-9 unless stated)

- H1: forgetting makes the whole group bind where the latch did not: whole Φ > 0 for (3,1) and (2,1) at r = 0, at both f.
- H2: more forgetting costs: at f = 0.5 whole Φ is below its f = 0.1 value in at least 3 of the 4 (pair, r) cells.
- H3: (3,1), r = 0.1, f = 0.1: whole Φ is above the latch value 0.000826 and above the plain majority 0.026981.
- H4: the learner joins the strongest unit in at least 3 of the 8 cases.
- H5: whole Φ is at most 1.0 in every case (the largest whole Φ the earlier learner study produced was 0.121090; forgetting should not exceed what the one-step memory reached by much, so I predict it stays below 1.0).

The result is scored as stated; a refuted outcome is reported as refuted.
