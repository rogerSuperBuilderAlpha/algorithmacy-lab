# Parties that read the learner

Fixed before this study's computation (Nov 28, 2026).

## Gap

`learning_coordinator` and `forgetful_learner` found that a learner node that only feeds S's quota never joins the strongest
unit (0 of 8 for the forgetful version) and leaves whole Φ at 0 for r = 0. The learner's only output was S's quota; nothing
else read it. `forgetful_learner` backlog item 5 asks what happens if the parties read the learner too.

## Model

As `learning_coordinator`, latch learner (L' = L OR (S = 1 AND all three parties = 1)), mediator S with quota q_c while L = 0
and q_t while L = 1, five nodes. What changes is how each party P1–P3 updates, in three variants:
**copy** (P' = S, the old model, used as a control), **and** (P' = S AND L, parties act only once trust is earned) and
**or** (P' = S OR L, parties are forced to 1 once trust is earned). Quota pairs (q_c, q_t) ∈ {(3,1), (2,1)}, r ∈ {0, 0.1}:
8 cases for "and"/"or" plus 4 control cases for "copy". For every reachable state, φ of every subset from
`new_big_phi.reachable_subsystems`; whole Φ = largest full-group φ; top tie set = subsets within 1e-9 of the largest subset φ.

Control (a gate): "copy" reproduces `learning_coordinator` latch whole Φ: 0, 0, 0.000826, 0.022626 for (3,1) r = 0,
(2,1) r = 0, (3,1) r = 0.1, (2,1) r = 0.1 (to 1e-6).

## Outcomes (threshold 1e-9 unless stated)

- H1: "and", r = 0: whole Φ is 0 for both pairs (the learner can never switch on from the resting state, so the parties never
  all say yes).
- H2: "or", r = 0: whole Φ is above 1e-9 for both pairs.
- H3: the learner is in the strongest unit's tie set in at least 4 of the 8 "and"/"or" cases (it is now read by the parties).
- H4: "and", (2,1), r = 0.1: whole Φ is below the "copy" value 0.022626.
- H5: all eight "and"/"or" whole-Φ values are at most 1.0.

The result is scored as stated; a refuted outcome is reported as refuted.
