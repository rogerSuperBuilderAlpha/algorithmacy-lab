# Past the guesswork point: flip probabilities above one half

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_readers_edge` found the "or" readers' whole Φ at r = 0.1 sits on a plateau (0.0057823642 for (3,1); 0.0226255853 for (2,1))
at every e up to 0.45 and drops to 1/8 and 1/2 of it exactly at e = 0.5, where the parties' view of L is independent of L. Its
backlog item 1: above 0.5 (a view that is more often wrong than right, i.e. the memory read upside-down), is the plateau back?

## Model

Exactly the `noisy_readers` model (mediator S, parties P1–P3, latch learner L; pairs (3,1), (2,1); r = 0.1; "and" and "or"
readers) with e ∈ {0.55, 0.60, 0.70, 0.90}: 16 cases. Values at e = 0.5 come from `noisy_readers_wide/results`. The code is
imported from `noisy_readers.run`. Whole Φ = largest full-group φ over reachable states.

Controls (a gate; the run stops otherwise): e = 0.5 for the four r = 0.1 cells reproduces `noisy_readers_wide` to 1e-6.

## Outcomes (threshold 1e-6 unless stated)

- H1: "or" at e = 0.55 equals the plateau for both pairs (0.0057823642 and 0.0226255853).
- H2: "or" at e = 0.70 and e = 0.90 equals the plateau for both pairs (4 values).
- H3: "and" (2,1) at e = 0.55 is above its e = 0.5 value 0.020127.
- H4: "and" (3,1) rises strictly across 0.5 < 0.55 < 0.60 < 0.70 < 0.90.
- H5: "and" (2,1) rises strictly across the same five points.
- H6: the learner alone is the strongest unit (top tie set exactly {L}) in at least 8 of the 16 cases.

The result is scored as stated; a refuted outcome is reported as refuted.
