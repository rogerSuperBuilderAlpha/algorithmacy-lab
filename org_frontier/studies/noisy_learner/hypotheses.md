# Noise on the learner's own update

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_readers` put the noise on how the parties see the latch learner L. Its backlog item 1: put it on the learner's own
update instead.

## Model

The `noisy_readers` model with exact readers (e = 0): mediator S, parties P1–P3, latch learner L (L' = L OR (S = 1 AND all
parties = 1) in the noiseless case), S's quota q_c while L = 0 and q_t while L = 1; "and" readers P' = S AND L and "or" readers
P' = S OR L; all three parties read L. New: each step the learner's new value is flipped with probability g, so
P(L' = 1) = (1 − g) × latch value + g × (1 − latch value). g ∈ {0.05, 0.1, 0.2}; pairs (3,1), (2,1); r ∈ {0, 0.1}: 24 cases.
For every reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ = largest full-group φ; top tie
set = subsets within 1e-9 of the largest subset φ. The code patches `noisy_readers.run.learner_tpm` and reuses its `read`.

Controls (a gate; the run stops otherwise): g = 0 reproduces `reader_mixes` or (0, 0, 0.005782, 0.022785) and and (0, 0, 0, 0),
cells in order (3,1) r=0, (2,1) r=0, (3,1) r=0.1, (2,1) r=0.1, to 1e-6.

## Outcomes (threshold 1e-9 unless stated)

- H1: "and" at r = 0: whole Φ is at most 1e-9 for both pairs and all three g (6 cases).
- H2: "and" at r = 0.1: whole Φ is above 1e-9 for both pairs and all three g (6 cases).
- H3: "or" (3,1) at r = 0.1: whole Φ at g = 0.1 differs from the noiseless 0.0057823642 by more than 1e-6.
- H4: "or" (2,1) at r = 0.1: whole Φ at g = 0.1 is below the noiseless 0.022785.
- H5: "or" (2,1) at r = 0.1: whole Φ at g = 0.2 is at most its value at g = 0.05.
- H6: the learner alone is the strongest unit (top tie set exactly {L}) in at most 10 of the 24 cases.

The result is scored as stated; a refuted outcome is reported as refuted.
