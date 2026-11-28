# Finer flip chances between 0.7 and 0.9

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_readers_beyond` found the "or" readers' whole Φ at r = 0.1 is exactly 0 at flip probabilities e = 0.55, 0.60 and 0.70
and returns at e = 0.90 (0.000488706 for (3,1), 0.010442591 for (2,1)); "and" (2,1) is flat at 0.025460564 from e = 0.60 and
"and" (3,1) rises (0.000805154 at 0.70, 0.000825259 at 0.90). Its backlog item 1: where between 0.7 and 0.9 does "or" come back?

## Model

Exactly the `noisy_readers` model (mediator S, parties P1–P3, latch learner L; pairs (3,1), (2,1); r = 0.1; "and" and "or"
readers) with e ∈ {0.75, 0.80, 0.85}: 12 cases. Values at e = 0.7 and 0.9 are read from `noisy_readers_beyond/results`. The code
is imported from `noisy_readers.run`. Whole Φ = largest full-group φ over reachable states.

Controls (a gate; the run stops otherwise): e = 0.9 for the four r = 0.1 cells reproduces `noisy_readers_beyond` to 1e-6.

## Outcomes (threshold 1e-6 unless stated)

- H1: "or" at e = 0.75 is at most 1e-9 for both pairs.
- H2: "or" at e = 0.85 is above 1e-9 for both pairs.
- H3: "or" at e = 0.80 and 0.85 is at most the e = 0.90 value (0.000488706 and 0.010442591) for both pairs, plus 1e-6.
- H4: "and" (2,1) equals 0.025460564 at all three e.
- H5: "and" (3,1) rises strictly across 0.70 < 0.75 < 0.80 < 0.85 < 0.90.
- H6: the learner alone is the strongest unit (top tie set exactly {L}) in at most 6 of the 12 cases.

The result is scored as stated; a refuted outcome is reported as refuted.
