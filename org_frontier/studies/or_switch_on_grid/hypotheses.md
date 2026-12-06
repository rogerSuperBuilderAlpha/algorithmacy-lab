# Where "or" readers switch on, on a 0.01 grid

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_readers_fine` found the "or" readers' whole Φ at r = 0.1 is 0 at flip probability e = 0.75 and above 0 at e = 0.80
for (3,1), and 0 at e = 0.80 but above 0 at e = 0.85 for (2,1). Its backlog items 1 and 2: where exactly between those points
does "or" switch on, and is (2,1) at 0.85 really a peak (0.017006 at 0.85, 0.010443 at 0.90)?

## Model

Exactly the `noisy_readers` model (mediator S, parties P1–P3, latch learner L; r = 0.1; "or" readers, P' = S OR L, each party
seeing L flipped with probability e). Pairs (3,1) and (2,1). Grid e = 0.75, 0.76, …, 0.90 (16 points) for both pairs: 32 cases.
Code imported from `noisy_readers.run`. Whole Φ = largest full-group φ over reachable states.

Controls (a gate; the run stops as written otherwise): the grid points that coincide with `noisy_readers_fine` and
`noisy_readers_beyond` reproduce their whole Φ to 1e-6: (3,1) at e = 0.75, 0.80, 0.85, 0.90 and (2,1) at e = 0.75, 0.80, 0.85, 0.90
(0, 0.000561, 0.000524, 0.000489 and 0, 0, 0.017006, 0.010443 to 6 places).

Disclosure: before writing this I had seen one extra number while timing the run, whole Φ for "or" (3,1) at e = 0.78 is 0.000800
(more than at 0.80). H1 and H3 are therefore not blind at that one point. Nothing else on the new grid has been computed.

## Outcomes (threshold 1e-9 for "on" unless stated)

- H1: for (3,1), the first grid point with whole Φ above 1e-9 is 0.76, 0.77 or 0.78. (0.78 is on, 0.75 is off.)
- H2: for (2,1), the first grid point with whole Φ above 1e-9 is 0.82, 0.83 or 0.84 (so it switches on before 0.85).
- H3: for (3,1), whole Φ never rises from one grid point to the next after the first on point (its peak is the first on point).
- H4: for (2,1), the largest whole Φ on the grid is at e = 0.84, 0.85 or 0.86 (an interior peak, not the first on point).
- H5: for both pairs the on points are one contiguous run up to 0.90 (single switch-on, no return to 0).
- H6: for both pairs, at every on point the state with the largest full-group φ is 01110 (S = 0, P1–P3 = 1, L = 0).

The result is scored as stated; a refuted outcome is reported as refuted. Post-hoc findings are labelled.
