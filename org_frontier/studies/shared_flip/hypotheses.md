# A shared flip across the readers of the learner

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_readers` flipped the learner L independently for each party. Its backlog item 2: all three parties see the same flipped L.

## Model

PyPhi's units are independent given the past, so a coin shared by the three parties cannot be written as an independent flip.
We add an explicit noise unit N (a source unit with no inputs, equal to 1 with probability e at each step) and the parties read
L XOR N: "and" readers P' = S AND (L XOR N), "or" readers P' = S OR (L XOR N). Six units: S, P1–P3, L, N. Quota pair (2,1)
only, r = 0.1, e ∈ {0.1, 0.3}, both readings: 4 cases (plus 2 controls at e = 0, where N is always 0). Whole Φ is the largest
full-group φ over reachable states, now over all six units, so it includes N; the strongest unit is the top tie set over subsets
within 1e-9 of the largest subset φ. This is a different system from the independent-flip one (it has a sixth unit), not
only a different noise pattern.

Controls (a gate; the run stops otherwise): at e = 0 the largest subset φ equals the `noisy_readers` e = 0 value, 1.236379 for
"and" and 1.000000 for "or", to 1e-6.

## Outcomes (threshold 1e-9 unless stated)

- H1: the noise unit N is never in the strongest unit's top tie set (4 cases).
- H2: whole Φ over all six units is at most 1e-9 in all 4 cases (N has no inputs, so the full six-unit group is reducible).
- H3: "or": the learner alone is the strongest unit (top tie set exactly {L}) at both e.
- H4: "and" at e = 0.1: the largest subset φ is below the noiseless 1.236379.
- H5: "and": the largest subset φ at e = 0.3 is at most its value at e = 0.1.
- H6: the learner alone is the strongest unit in at least 2 of the 4 cases.

The result is scored as stated; a refuted outcome is reported as refuted.
