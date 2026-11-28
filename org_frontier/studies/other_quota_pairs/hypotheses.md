# Other quota pairs for the noisy readers

Fixed before this study's computation (Nov 28, 2026).

## Gap

Every `noisy_readers` study used only the two quota pairs (3,1) and (2,1): the mediator S needs q_c yes votes when the learner L is 0
and q_t when L is 1. `or_switch_on_grid` backlog item 2 and `noisy_readers_fine` backlog item 2 ask about other quota pairs.

## Model

Exactly the `noisy_readers` model (S, parties P1–P3, latch learner L; r = 0.1; "and" and "or" readers; each party sees L flipped with
probability e). New pairs (q_c, q_t): (3,2), the "raising" pairs (1,2), (1,3), (2,3), and the equal pairs (1,1), (2,2), (3,3), where L does
not change S's quota. e ∈ {0.0, 0.1, 0.5, 0.9}. That is 7 pairs × 2 readers × 4 e = 56 new cells. Code imported from `noisy_readers.run`.
Whole Φ = largest full-group φ over reachable states.

Controls (a gate; the run stops as written otherwise): the 16 cells of (3,1) and (2,1), both readers, e ∈ {0.0, 0.1, 0.5, 0.9} at r = 0.1
reproduce the stored whole Φ in `noisy_readers`, `noisy_readers_wide` and `noisy_readers_beyond` to 1e-6.

Disclosure: no new-pair cell has been computed. I have read the stored (3,1) and (2,1) values (for example "or" at e = 0.0: 0.005782, 0.022785;
"and" at e = 0.0: 0 for both) before writing these predictions.

## Outcomes (threshold 1e-9 for "positive" unless stated)

- H1: for each of the equal pairs (1,1), (2,2), (3,3), "or" at e = 0.0 has whole Φ above 1e-9.
- H2: "and" at e = 0.0 is at most 1e-9 for all 7 new pairs.
- H3: for (3,2), "or" at e = 0.0 is between 0.003 and 0.03.
- H4: the largest whole Φ over all 56 new cells is below 0.2.
- H5: "or" at e = 0.9 is above 1e-9 for at least 5 of the 7 new pairs.
- H6: for (3,2), "or" is above 1e-9 at all four e values (0.0, 0.1, 0.5, 0.9).

The result is scored as stated; a refuted outcome is reported as refuted. Post-hoc findings are labelled.
