# Why some whole-group scores are negative when the learner is on

Fixed before this study's computation (Nov 30, 2026). Follow-up to `quota_ls_rule_L1_side`, backlog item 3, and to the mechanism in `negative_phi_source` (a different system).

## Gap

`quota_ls_rule_L1_side` found that at some states with the learner L on, PyPhi's whole-group φ is below zero, for example −0.162124 for quota pair (2,1) and −0.178687 for (3,1) at state 00001. IIT 4.0 does not define a negative value; we report PyPhi's output and ask where the minus comes from in this model.

`negative_phi_source` already traced one negative value in a different system (OR3 at high input noise, a two-node subset) to PyPhi's signed formula, with no floor: system φ is the minimum of the cause-side and effect-side values, and each side is selectivity × log2(forward / partitioned). There the minus was on the effect side. That mechanism is disclosed; it is not assumed to hold here.

## What I did before writing this (disclosure, not blind)

I read the stored `quota_ls_rule_L1_side` whole-group scores (listed below) and the published `negative_phi_source` decomposition. I have not computed a MIP, a cause-side or effect-side value, a selectivity, or a partition list at any L = 1 state of the learner-mediator model.

## Model

Exactly the `noisy_readers` model (S, P1–P3, latch learner L; r = 0.1), code from `quota_equality_cause.run`. Two cells, using the L = 1 states already published:

- "and" readers, e = 0.0, state 00001
- "or" readers, e = 0.5, state 00001

In each cell, six quota pairs: the three with a published negative whole-group φ, (2,1), (3,1), (3,2), and the three with a published whole-group φ of 0 at the same state, (2,3), (1,2), (2,2). For each, PyPhi's `sia` is decomposed as in `negative_phi_source` (cause φ, effect φ, selectivity, forward and partitioned repertoires, the product), and all 1,061 partitions are scored so that the minimum can be compared with `sia.phi`.

Stored whole-group φ (from `quota_ls_rule_L1_side`, disclosed):

- "and" e = 0.0, state 00001: (2,1) = −0.16212407515427057, (3,1) = −0.17868701092283154, (3,2) = −0.01934236982944921, and (2,3) = (1,2) = (2,2) = 0
- "or" e = 0.5, state 00001: (2,1) = −0.16212407515427074, (3,1) = −0.1786870109228317, (3,2) = −0.004835592457362302, and (2,3) = (1,2) = (2,2) = 0

L = 0 counterparts: the same two cells at state 00000, `sia` only, for the three negative pairs, if that state is reachable (checked with no φ computed). Unreachable counterparts are skipped and H5 is scored only on the analysed ones.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate, and at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9.

## Outcomes

A partition (or side) counts as negative if φ < −1e-12, and as non-negative if φ ≥ −1e-12. A GID product matches if the relative error is ≤ 1e-10.

- H1: in every published-negative case, system φ equals the stored value (1e-9), equals the minimum of the MIP's cause-side and effect-side φ (1e-12), and that minimum is negative.
- H2 (risky): in every published-negative case, the MIP's cause-side φ is negative and the effect-side φ is non-negative, so system φ equals the cause side. (Motivated by the untested reading in `quota_ls_rule_L1_side` that the cause side sees L = 0 pasts. This is the opposite split from `negative_phi_source`.)
- H3: in every published-negative case, on the side that equals system φ, log2(forward / partitioned) at the specified state is negative, selectivity is positive, and their product equals that side's φ and system φ (relative error ≤ 1e-10).
- H4: in every published-zero case at these L = 1 states, every one of the 1,061 partitions has φ ≥ −1e-12, and system φ is within 1e-12 of 0. (PyPhi takes the minimum with no floor, so a zero SIA means no negative partition.)
- H5: in every analysed L = 0 counterpart (state 00000, same cell and pair), system φ is non-negative.
- H6: in every published-negative case, system φ equals the minimum φ among all 1,061 partitions (1e-12).

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
