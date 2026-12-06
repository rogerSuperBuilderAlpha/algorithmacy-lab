# early_offset_switch: a tight check of where the early jump gives way

Written and committed before any new Phi was computed at a new η. Status: pre-registered.

## Background

In `early_offset_formula` (#1208), a table formula for the early jump of states 01111 and 10000 on the rule (3,1,1,1), quota 4, held at η = 0.10 and η = 0.20. For state 01111 the jump was already at the ones-class place at η = 0.20; for state 10000 it was still early there. The same formula, applied to the transition table only, changes from an early jump to the ones-class place at a switch in reading noise. The backlog of that study asked for a tight check of those switches, given there as around η ≈ 0.176 for 01111 and around η ≈ 0.21 for 10000.

The solvers are the ones already committed in `early_offset_formula.derivation` (`predict_01111`, `predict_10000`). No new formula is introduced here. A table-only scan (no sia) of those solvers gives the switches at η ≈ 0.176134 for state 01111 and η ≈ 0.210112 for state 10000. At those exact switches the gap between the early place and the ones-class place is smaller than 10^{-6}, so a bracket of width 10^{-6} could not tell them apart. The scored tests therefore use nearby η where that gap is larger than 10^{-6}:

- State 01111 at η = 0.17 (still early; gap about 1.30 × 10^{-5}) and η = 0.18 (ones-class).
- State 10000 at η = 0.206 (still early; gap about 1.07 × 10^{-5}) and η = 0.212 (ones-class).

None of these four η was scored in #1208.

## Cases (new η; these are the scored tests)

Setup as before: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia`. Starting windows include both the predicted place and the ones-class place. Bisect to 10^{-6} on the MIP type (2-part vs 5-part). Predicted ε* from `derivation.predict_case`, which calls the already-committed solvers:

- A17: state 01111, η = 0.17, window (0.49415, 0.49616], predicted ε* = 0.4951485622760540. Ones-class is 0.4951615849018315 (early by about 1.30 × 10^{-5}).
- A18: state 01111, η = 0.18, window (0.49373, 0.49573], predicted ε* = 0.4947306363081926, equal to the ones-class place 0.4947306363081928 (difference is floating-point noise).
- B206: state 10000, η = 0.206, window (0.49262, 0.49463], predicted ε* = 0.4936159522006102. Ones-class is 0.4936266788723127 (early by about 1.07 × 10^{-5}).
- B212: state 10000, η = 0.212, window (0.49238, 0.49438], predicted ε* = 0.4933792832532674, equal to the ones-class place 0.4933792832532674.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10^{-6} satisfies lo − 10^{-7} ≤ ε* ≤ hi + 10^{-7}.

- H1 (80%): A17 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4951485622760540 lies in the bracket, and the ones-class place 0.4951615849018315 does not.
- H2 (80%): A18 has an up-step in its window with jump factor 4 within 2%, and the predicted place 0.4947306363081926 (the ones-class place) lies in the bracket.
- H3 (80%): B206 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4936159522006102 lies in the bracket, and the ones-class place 0.4936266788723127 does not.
- H4 (80%): B212 has an up-step in its window with jump factor 4 within 2%, and the predicted place 0.4933792832532674 (the ones-class place) lies in the bracket.
- H5 (80%): for each of the four cases, the partition just below the bracket is a 2-part cut of one weight-1 party's outputs (rows 2, 3 or 4) and just above it is the 5-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing up-step in the starting window counts as refuted for that hypothesis. Post-hoc findings, including any further formula work, are labelled and not scored.

## Limits written first

One rule, two states, four new η around the two derived switches. The solvers themselves were already committed in `early_offset_formula`. Recovery of already-measured places at other η is not scored. I will not search outside each case's starting window before scoring.
