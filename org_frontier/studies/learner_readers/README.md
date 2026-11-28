# Parties that read the learner

`forgetful_learner` backlog item 5. Latch learner L (L' = L OR (S and all three parties = 1)) sets S's quota (q_c while L = 0,
q_t while L = 1). New: the three parties also read L. Variants: **and** (P' = S AND L) and **or** (P' = S OR L); the old
**copy** model (P' = S) is the control. Quota pairs (3,1) and (2,1), r ∈ {0, 0.1}: 8 cases plus 4 controls.
Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/learner_readers/run.py --quick   # CI: full-group φ in ONE state of two cases, ~10 s
python org_frontier/studies/learner_readers/run.py --write   # full run, ~1 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in one state each for "or" (2,1) r = 0.1
(state 01110) and "or" (3,1) r = 0.1 (state 10000), the two states that give each case's whole Φ.

**Result: four of five predictions held; H2 refuted.** Whole Φ is 0 in all four r = 0 cases for both variants. With
misreading, "or" gives 0.005782 for (3,1) and 0.022785 for (2,1); "and" gives 0. The learner is in the strongest unit's tie
set in 4 of 8 cases, but always **alone**, never together with the others.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
