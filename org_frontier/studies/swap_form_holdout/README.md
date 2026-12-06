# Fresh holdout for whole Φ = (1 − η)^n · W(0, ε)

Pre-registered test (hypotheses `e262e0c`) of the post-hoc form from `swap_state_switch` on noise values never used before
(η = 0.05, 0.15, 0.25; ε = 0.31, 0.33, 0.44) for OR3, OR4, OR5 and AND3, plus two non-extreme votes (MAJ3, weights (1,1,2) quota 2).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/swap_form_holdout/run.py --quick      # CI, ~10 s
python org_frontier/studies/swap_form_holdout/run.py --write      # all cases, ~6 min on a busy box
python org_frontier/studies/swap_form_holdout/posthoc.py --write
```

**Result:** H1 (26 of 26), H2 (4 of 4), H3 (26 of 26) and H5 (4 of 4) supported; H4 refuted (0 of 8): the form predicts 0 for the non-extreme
votes because W(0, ε) = 0 for them, while the measured whole Φ is 0.0084 to 0.0349. Post-hoc: for those votes whole Φ separates into a function of η times a function of ε.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
