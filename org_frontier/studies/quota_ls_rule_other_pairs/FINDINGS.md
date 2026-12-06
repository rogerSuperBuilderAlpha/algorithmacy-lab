# The L → S rule carries over to (2,x); for equal pairs the L → S entry never changes φ, but PyPhi's cut uses it in only some cells

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, at each cell's best state for the base pair ((2,1) in group C, (1,2) in group D), every one of the 1,061 partitions evaluated for all three pairs. Hypotheses committed first (`8a6d2a756ab7e392676cd41e1d0fb01096148808`).
Control passed: `sia` of the base pair reproduces its stored full-group φ in all 12 analysed cells (1e-9). Four "and" cells in D and one in C have no positive state (skipped: C 1, D 3).
Disclosures: (1) before committing I printed the connectivity matrices (L → S is a real edge for (2,1), (2,3); not for (2,2), (1,1)). (2) The first run crashed on a cell where PyPhi returns no cut (a null `sia`, `partition` is None); I had by then seen the output of the first two cells of group C (and e = 0.1: (2,1) 0.010431, (2,2) 0.0, (2,3) −0.019342). I patched `analyse` to record `cuts_LS = None` for such cells and to leave them out of H1 and H4, and re-ran (finished cells were reused). That handling was not in the hypotheses.

**Scores: H1–H3 supported, H4 refuted.**

- **H1 SUPPORTED.** In the 5 group-C cells with no null cut (all have L = 0), the base and (2,3) full-group φ are equal exactly when neither chosen cut cuts L → S: equal in "and" e = 0.9 (0.025461, neither cuts); different in the other four, where the (2,3) cut cuts L → S and the (2,1) cut does not.
- **H2 SUPPORTED.** In all 12 analysed cells (all have L = 0), the 323 of 1,061 partitions that do not cut L → S have the same φ for all three pairs.
- **H3 SUPPORTED.** In all 12 cells, for the equal pairs, partitions that differ only in the L → S entry (44 groups of such partitions per cell) have identical φ.
- **H4 REFUTED.** Equal-pair chosen cut: cuts L → S in 5 cells (C "and" e = 0.1, C "or" e = 0.0, 0.1, 0.9, D "or" e = 0.9), does not in 4 (C "and" e = 0.9, D "and" e = 0.9, D "or" e = 0.0, 0.1), and there is no cut at all in 3 (C "and" e = 0.5, C "or" e = 0.5, D "or" e = 0.5).

## Post-hoc (not scored)

- Equal-pair full-group φ equals the base value in 4 cells (C "and" e = 0.9; D "and" e = 0.9, "or" e = 0.0, 0.1) and is 0.0 or negative in the rest (for example (2,2) 0.0 in six of the seven C cells; (1,1) −0.000519 at D "or" e = 0.9). I did not look into why.
- (2,3) has negative full-group φ in six of the seven C cells (for example −0.019342 at "and" e = 0.1, −0.004870 at "or" e = 0.0), always with a cut that cuts L → S. Why PyPhi's chosen cut has negative φ there was not tested.
- In group D, (1,2) vs (1,3) repeats the `quota_equality_cause` finding (same cells, same values).

## Limits

r = 0.1 only, one state per cell (the best for the base pair), all analysed states have L = 0, so the L = 1 side of the rule (the second quota is used without any cut) is not tested. Three pairs per group.

## Reproduce

`python org_frontier/studies/quota_ls_rule_other_pairs/run.py --quick`, then `run.py --write` (about 25 minutes; per-cell results are saved under /workspace/partials and reused).
