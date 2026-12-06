# why_11110_negative_mip

Why `sia` reported a 2-part cut of rows 0, 1 and 2, with a slightly negative score, for state 11110 of (3,1,1,1), quota 4.

- `hypotheses.md` was committed first.
- `derivation.py` locates the cut in the SET_UNI/BI list (no sia).
- `run.py` scores four new (η, ε) points.

Reproduce: `python org_frontier/studies/why_11110_negative_mip/derivation.py`, then `run.py --quick`, then `run.py --write`.
