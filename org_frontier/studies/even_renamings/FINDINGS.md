# Four parties: the binding renamings always form a union of two-element cosets, so the count is even

Analysis of the real PyPhi results stored by `numbering_anatomy` (pin `b78d0e342`), threshold 1e-9. Hypotheses
(`hypotheses.md`, first pushed as commit `e4c48baa` on `study/even-renamings`) were fixed before `run.py` produced any
number; `run.py` was pushed in the same commit and not edited afterwards. Disclosure: I knew the counts of binding
renamings per class but nothing about which renamings bind. There is no new PyPhi run; the renaming model was validated
in `numbering_anatomy` on 1,152 of 1,152 directly computed tables.

## Results

B = set of the 24 renamings under which a class binds by default. R = {g : B∘g = B}, L = {g : g∘B = B}.

| Prediction | Result |
|---|---|
| H1 at least 20 of 26 sensitive classes have \|R\| >= 2 | **held**: 26 of 26 |
| H2 at least 20 of 26 have \|L\| >= 2 | **held**: 22 of 26 |
| H3 all 26 have max(\|R\|, \|L\|) >= 2 | **held**: 26 of 26 |
| H4 the 8 classes with \|B\| of 10 or 14 have max stabiliser exactly 2 | **held**: 8 of 8 |
| H5 at least 9 of the 18 classes with \|B\| of 4, 8 or 12 have max stabiliser >= 4 | **refuted**: 6 of 18 |
| H6 split 38 empty / 64 full / 26 sensitive | **held** |

## After the fact (post hoc)

- Stabiliser orders by (|B|, |R|, |L|): (4, 4, 4) in 6 classes, (8, 2, 2) in 8, (10, 2, 2) in 6, (12, 2, 1) in 4, (14, 2, 2) in 2.
  The 6 classes with |B| = 4 have order-4 stabilisers; the 8 classes with |B| = 8 have only order 2.
- 22 classes have both stabilisers, 4 only the right one, none only the left.
- Every non-identity element found is a swap of two parties or a swap of two pairs (parties numbered from 0; 8 different elements occur:
  (1 3) in 11 classes, (0 2) in 11, (0 2)(1 3) in 5, (0 1) in 3, (2 3) in 3, (1 2) in 2, (0 3) in 2, (0 3)(1 2) in 1).
  No single element is shared by all 26 classes.
- This describes the structure but does not explain why a swap of two parties should leave the verdict unchanged; that
  remains open (see BACKLOG).
