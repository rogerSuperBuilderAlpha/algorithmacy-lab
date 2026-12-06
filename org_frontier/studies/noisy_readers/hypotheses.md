# Parties that read the learner through noise

Fixed before this study's computation (Nov 28, 2026).

## Gap

`reader_mixes` found that whole Φ depends only on whether any party is an "and" reader (P' = S AND L): any "and" reader gives 0, and
copies plus "or" readers (P' = S OR L) give 0 at r = 0 and 0.005782 / 0.022785 at r = 0.1. Every reading there was exact. Its
backlog item 3 and `and_readers` backlog item 4: what if the reading of the learner is noisy?

## Model

Five nodes as in `learner_readers`: mediator S, parties P1–P3, latch learner L (L' = L OR (S = 1 AND all parties = 1)), S's quota
q_c while L = 0 and q_t while L = 1; all three parties read L. Each party sees L flipped with probability e, independently:
"or" readers P' = S OR (L seen), "and" readers P' = S AND (L seen). e ∈ {0.1, 0.2}; quota pairs (3,1), (2,1); r ∈ {0, 0.1}:
16 cases (2 variants × 2 pairs × 2 r × 2 e). For every reachable state, φ of every subset from `new_big_phi.reachable_subsystems`;
whole Φ = largest full-group φ; top tie set = subsets within 1e-9 of the largest subset φ.

Controls (a gate; the run stops otherwise): e = 0 reproduces `reader_mixes` or+or+or (0, 0, 0.005782, 0.022785) and and+and+and
(0, 0, 0, 0), cells in order (3,1) r=0, (2,1) r=0, (3,1) r=0.1, (2,1) r=0.1, to 1e-6.

## Outcomes (threshold 1e-9 unless stated)

- H1: "or", r = 0: whole Φ is above 1e-9 for both pairs and both e (4 cases).
- H2: "and", r = 0.1: whole Φ is above 1e-9 for both pairs and both e (4 cases).
- H3: "or", (2,1), r = 0.1: whole Φ at e = 0.1 is below the noiseless 0.022785.
- H4: the learner alone is the strongest unit (top tie set exactly {L}) in at most 4 of the 16 cases.
- H5: in every one of the 8 (variant, pair, r) cells, whole Φ at e = 0.2 differs from whole Φ at e = 0.1 by more than 1e-6.

The result is scored as stated; a refuted outcome is reported as refuted.
