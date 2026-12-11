# Four parties: one numbering predicts the default verdict under all 24, and no-symmetry classes only ever bind through lucky ties

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), tie-aware, threshold 1e-9. Hypotheses (`hypotheses.md`, first pushed as commit
`6ef2437e` on `study/numbering-anatomy`) were fixed before the run (`run.py` was pushed in the same commit and not edited
afterwards). Disclosures: I knew the `default_tie_rule` counts (renamings that bind by default per class: 0 in 10 of 48
classes, 4 in 2, 8 in 3, 10 in 3, 12 in 3, 14 in 1, 24 in 26) before writing the predictions; H6 (all counts even) was suggested by those 48 counts and is checked on all 128 (80 of them new).
A seventh draft prediction (about the number of PyPhi calls) was dropped before the commit because it could not be stated
in a testable way.

## Setup

128 no-symmetry binder classes of the four-party family (P_i' = S, S' = h). For each: canonical numbering only, every
reachable state, every tied cause state and the Φ of each tie choice (4,608 PyPhi `sia` calls in total, 36 per class).
Model: under renaming p, cause-state bit m moves to bit p[m]; the default pick is the lowest-index tied state in the new
numbering; the class's default Φ is the best state's Φ at that pick.

## Results

| Prediction | Result |
|---|---|
| H1 verdict for 1,152 stored tables; Φ within 1e-6 in at least 1,150 | **held**: 1,152 of 1,152; Φ within 1e-6 in 1,152 |
| H2 per-class binding-renaming count equal in 48 of 48 | **held**: 48 of 48 (12 sensitive classes) |
| H3 all 12 sensitive classes have a partial state; classes with an all-bind state bind under 24 of 24 | **held**: 12 of 12 have a partial state. The second part is vacuous: 0 of 48 (0 of 128) classes have an all-bind state |
| H4 the 10 never-binding classes have no all-bind state; at least 8 have a partial state | **held**: 10 of 10 and 10 of 10 |
| H5 sensitive classes among 128 in [24, 40]; never-binding in [18, 36] | **half refuted**: sensitive 26 (held); never-binding 38 (refuted) |
| H6 count of binding renamings is even in 128 of 128 | **held**: 128 of 128 |

Counts of renamings that bind by default over all 128 classes: 0 in 38, 4 in 6, 8 in 8, 10 in 6, 12 in 4, 14 in 2, 24 in 64.

## After the fact (post hoc)

- Every one of the 128 classes is "partial only" (some tie choices bind, some do not, in every state that binds at all).
  That is what no symmetry means here, consistent with 0 of 114 every-tie classes having symmetric ties.
- By construction the 24-renaming brute force needs 24 times the model's 4,608 `sia` calls (110,592) if the renamed
  forms have the same states and tie counts; that is an inference, not measured.
- Why counts are always even is not explained.
