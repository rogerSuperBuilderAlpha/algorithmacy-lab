# Mixed readers of the learner

Fixed before this study's computation (Nov 28, 2026).

## Gap

`learner_readers`, `partial_readers` and `and_readers` tried one reading rule at a time. Results so far (latch learner, quota pairs
(3,1) and (2,1)): with "or" readers (P' = S OR L) whole Φ is 0 at r = 0 and 0.005782 / 0.022785 at r = 0.1 for any 1, 2 or 3 readers;
with "and" readers (P' = S AND L) it is 0 in every cell for any 1, 2 or 3 readers; with no readers it is 0, 0, 0.000826, 0.022626.
Open question (`and_readers` backlog item 3): what happens when the readers use different rules at the same time?

## Model

Five nodes: mediator S, parties P1–P3, latch learner L (L' = L OR (S = 1 AND all parties = 1)), S's quota q_c while L = 0 and q_t while
L = 1. Each party is one of three types: copy (P' = S), and (P' = S AND L), or (P' = S OR L). All 10 multisets of three types,
assigned to P1, P2, P3 in the order copy, and, or (the model is symmetric in the parties). Quota pairs (3,1), (2,1); r ∈ {0, 0.1}:
40 cases. For every reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ = largest full-group φ;
top tie set = subsets within 1e-9 of the largest subset φ.

Controls (a gate; the run stops otherwise): (copy, copy, copy) reproduces 0, 0, 0.000826, 0.022626; (or, or, or) reproduces
0, 0, 0.005782, 0.022785; (and, and, and) reproduces 0, 0, 0, 0 (cells in order (3,1) r=0, (2,1) r=0, (3,1) r=0.1, (2,1) r=0.1; 1e-6).

## Outcomes (threshold 1e-9 unless stated)

- H1: every mix with at least one "and" party has whole Φ = 0 in all four cells (6 mixes, 24 cells).
- H2: every mix with no "and" party and at least one "or" party equals the (or, or, or) values in all four cells to 1e-6
  (3 mixes, 12 cells).
- H3: whole Φ is 0 at r = 0 in all 20 r = 0 cases.
- H4: the learner alone is the strongest unit (top tie set exactly {L}) in at most 4 of the 24 cells with at least one "and" party.
- H5: across all 40 cases there are exactly 5 distinct whole-Φ values when rounded to 6 decimals (0, 0.000826, 0.022626, 0.005782, 0.022785).

The result is scored as stated; a refuted outcome is reported as refuted.
