# The swap symmetry is not a symmetry of the tie structure; it acts state by state

Analysis of the real PyPhi results stored by `numbering_anatomy` (pin `b78d0e342`), threshold 1e-9. Hypotheses
(`hypotheses.md`, first pushed as commit `576f824c` on `study/swap-mechanism`) were fixed before `run.py` produced any
number; `run.py` was pushed in the same commit and not edited afterwards. Disclosure: I knew the stabiliser elements of
the 26 classes from `even_renamings` but had not tested M1 or M2. No new PyPhi run.

## Results

| Prediction | Result |
|---|---|
| H1 M1 holds for at least 50% of the 38 (class, g) pairs | **refuted**: 0 of 38 |
| H2 M2 holds for at least 80% of the 38 pairs | **refuted**: 0 of 38 |
| H3 at least 20 of 26 classes have an element satisfying M2 | **refuted**: 0 of 26 |
| H4 at least 10 of 26 have an element satisfying M1 | **refuted**: 0 of 26 |
| H5 at least 50% of the 102 other classes have a non-identity g satisfying M2 | **refuted**: 0 of 102 |
| H6 for the 4 classes with only a right stabiliser, M2 explains at least 3 | **refuted**: 0 of 4 |

## After the fact (post hoc, not pre-registered)

Chosen after the six refutations; `posthoc.py` reproduces the counts.

- Sanity: M1 and M2 hold for the identity swap in every class.
- **Per-state invariance holds.** For all 38 pairs, every reachable state's own verdict (is the lowest-index tied cause
  state, after renaming, inside its binding subset?) is the same for renaming p and for p∘g, for all 24 p. So the symmetry
  acts state by state, not on the whole family.
- **But g never preserves a state's tied set**: 0 of 58 binding states have g·T_s = T_s.
- g fixes every binding choice in 34 of 58 binding states and maps the binding subset to itself in 40 of 58.
- Classes have 1 or 2 binding states (58 in total over the 38 pairs), with tied sets of 4 to 10 states and binding subsets
  of 1 to 3 states.
- What makes g invisible to the pick in the remaining binding states is not identified.
