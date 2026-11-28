# Parties that read the learner through heavy noise

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_readers` used flip probabilities e = 0.1 and 0.2. Its backlog item 3: larger e (0.3, 0.5). At e = 0.5 a party's view of the
learner L is a fair coin, so the parties no longer carry any information about L. Does whole Φ settle, keep moving, or return to
some earlier value?

## Model

Exactly the `noisy_readers` model (five nodes: mediator S, parties P1–P3, latch learner L; quota pairs (3,1) and (2,1); misread
probability r ∈ {0, 0.1}; "and" readers P' = S AND (L seen), "or" readers P' = S OR (L seen)), with e ∈ {0.3, 0.5}: 16 cases
(2 variants × 2 pairs × 2 r × 2 e). Whole Φ = largest full-group φ over reachable states; top tie set = subsets within 1e-9 of the
largest subset φ. The code is imported from `noisy_readers.run`.

Controls (a gate; the run stops otherwise): e = 0.1 reproduces `noisy_readers` whole Φ for the 8 (variant, pair, r) cells, to 1e-6.

## Outcomes (threshold 1e-9 unless stated)

- H1: "or", (3,1), r = 0.1: whole Φ at e = 0.3 and e = 0.5 equals 0.0057823642 to 1e-6 (it did not move at e = 0.1, 0.2).
- H2: "and", (2,1), r = 0.1: whole Φ rises with e: value(e=0.5) > value(e=0.3) > 0.015000 (the e = 0.2 value).
- H3: "or", (2,1), r = 0.1: whole Φ falls with e: value(e=0.5) < value(e=0.3) < 0.022626 (the e = 0.2 value).
- H4: every r = 0 case (8 of 8) has whole Φ at most 1e-9.
- H5: the learner alone is the strongest unit (top tie set exactly {L}) in at most 8 of the 16 cases.
- H6: "and", (3,1), r = 0.1: whole Φ at e = 0.5 is above its e = 0.2 value 0.000554.

The result is scored as stated; a refuted outcome is reported as refuted.
