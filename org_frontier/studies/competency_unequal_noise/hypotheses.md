# competency_unequal_noise (FS-37) — hypotheses

Committed before any script for this study exists and before any computation for it.

## Question

Backlog item 1 of `competency_ces_relations` (#1454): *Unequal noise. Every node there has the same η, so everything
reaches the coin-flip limit together. Put η = 0.5 on one node only (the client, then the worker, then the arbiter) and
ask whether a finite collapse appears: which distinctions and relations survive when a single party is already a coin flip?*

#1454 found no collapse below η = 0.5 with equal noise: S+I+K AND keeps 6 distinctions, 39 relations and {A, P, C}
to η = 0.49999.

## Model and design (fixed here)

Model identical to #1447 / #1454: nodes A (arbiter), P (worker), C (client); A' = gate(P, C), P' = A AND P (S+I+K),
P' = A (S+I), C' = A; same connectivity matrices. The only change: each node has its own noise rate. A node with rate
η_X is on with probability 1 − η_X when its rule says on and η_X when it says off.

- Forms: S+I+K AND (main), S+I AND, S+I+K XOR.
- **Part 1 (coin party):** one node X ∈ {C, P, A} at η_X = 0.5; the other two at base η ∈ {0.01, 0.1, 0.2, 0.3, 0.4, 0.45, 0.49}.
  3 forms × 3 coin nodes × 7 levels = 63 cells.
- **Part 2 (approach):** S+I+K AND, the other two at 0.1, η_X ∈ {0.4, 0.45, 0.49, 0.499, 0.4999, 0.5} for X ∈ {C, P, A}.
- Measures per cell: whole-system Φ of {A, P, C} (`new_big_phi.sia`) at all 8 states; the cause-effect structure
  (distinctions, relations, Σφ_d, Σφ_r, Φ_structure = Σφ_d + Σφ_r) at the **reference state** of #1454 (111 for the AND forms,
  011 for S+I+K XOR), computed whether or not whole Φ is 0; and the surviving complex: the subsystem of ≥ 2 nodes with the
  largest Φ over all 8 states (ties: larger subsystem, then first in order).
- PyPhi `1.2.1.dev1470+gb78d0e342`, at most 2 worker processes; the pinned venv's stub graphillion is handled exactly as in
  #1454 (pure-Python overlap enumeration, checked by C1). Tolerance 1e-9 for "Φ = 0", 1e-6 for reproductions.

## Controls (must pass before scoring)

- **C1** Equal noise η = 0.4 on all three nodes reproduces #1454: S+I+K AND 111 Φ 0.089648, 6 distinctions, Σφ_d 0.646282,
  39 relations, Σφ_r 1.638687; S+I AND Φ 0.089648, 4 / 8; S+I+K XOR 011 Φ 0.056815, 2 / 1.
- **C2** All three nodes at 0.5: Φ = 0, no distinctions, no relations (all three forms).
- **C3** Each relation list sums to its reported count and Σφ_r.

## Hypotheses and predicted verdicts

- **H1 (finite collapse of the whole).** With any one node at η = 0.5, whole-system Φ of {A, P, C} is 0 (≤ 1e-9) at every
  state, every base η and every form. *Predicted: SUPPORTED.*
- **H2.** With any one node at 0.5, no distinction whose mechanism contains that node exists at the reference state; in
  particular {A, P, C} is gone (all forms, all base η). *Predicted: SUPPORTED.*
- **H3.** Some structure survives: in S+I+K AND, for each coin node, at least one distinction with φ > 0 remains at the
  reference state at every base η. *Predicted: SUPPORTED.*
- **H4.** In S+I+K AND the surviving complex is {A, P} when C is the coin, {A, C} when P is the coin, and there is none
  (every subsystem of ≥ 2 nodes has Φ ≤ 1e-9 at every state) when A is the coin, at every base η. *Predicted: SUPPORTED.*
- **H5.** The arbiter is the most damaging coin: in S+I+K AND, Φ_structure at the reference state is smallest with A as
  the coin, at every base η. *Predicted: SUPPORTED.*
- **H6 (no collapse before the limit).** Part 2: for each X, whole Φ > 0 and {A, P, C} present at every η_X ≤ 0.4999; both
  gone at η_X = 0.5. *Predicted: SUPPORTED.*
- **H7.** Part 2: for each X, the log-log slope of whole Φ against δ_X = 1 − 2η_X between η_X = 0.499 and 0.4999 lies in
  [0.9, 1.1]. *Predicted: SUPPORTED.*

## Values seen beforehand

#1454's published tables (equal noise), used in C1. No unequal-noise value of this model has been computed before this commit.
