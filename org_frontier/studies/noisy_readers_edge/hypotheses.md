# Where does the loose reader's plateau end?

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_readers_wide` found that the "or" readers' whole Φ at r = 0.1 is flat up to flip probability e = 0.3 (0.0057823642 for
(3,1); 0.0226255853 for (2,1)) and is exactly 1/8 and 1/2 of that at e = 0.5 (0.000722795526 and 0.011312792634). Its backlog
item 1: where between 0.3 and 0.5 does it fall, and is it a step or a slope?

## Model

Exactly the `noisy_readers` model (mediator S, parties P1–P3, latch learner L; pairs (3,1), (2,1); r = 0.1; "and" and "or"
readers) with e ∈ {0.35, 0.40, 0.45}: 12 cases. The values at e = 0.3 and 0.5 are read from `noisy_readers_wide/results`.
The code is imported from `noisy_readers.run`. Whole Φ = largest full-group φ over reachable states.

Controls (a gate; the run stops otherwise): e = 0.3 for the four r = 0.1 cells reproduces `noisy_readers_wide` to 1e-6.

## Outcomes (threshold 1e-6 unless stated)

- H1: "or" (3,1) at e = 0.35 equals the plateau 0.0057823642.
- H2: "or" (3,1) at e = 0.45 is below the plateau and at or above 0.000722795526.
- H3: the "or" fall is a step: every one of the 6 "or" values (2 pairs × 3 e) equals either its plateau or its e = 0.5 value.
- H4: "and" (2,1) rises with e across 0.3 < 0.35 < 0.40 < 0.45 < 0.5 (strictly, using the e = 0.3 and 0.5 values from `noisy_readers_wide`).
- H5: "and" (3,1) rises with e across the same five points (strictly).
- H6: the learner alone is the strongest unit (top tie set exactly {L}) in at most 6 of the 12 cases.

The result is scored as stated; a refuted outcome is reported as refuted.
