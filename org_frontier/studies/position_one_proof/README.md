# Position-one proof

Why PyPhi's walk over cuts never stops at position 1 (backlog item 1 of `early_stop_rule`): a derivation, a closed form for the value of that cut, and a test on 640 fresh cells plus a 64-cell control.

```
python org_frontier/studies/position_one_proof/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/position_one_proof/run.py --write --jobs 4   # full run (704 cells), about a minute
```

**Result: all four hypotheses held and the pre-registered control passed.** PyPhi's specified states had the derived form in 640/640 cells (H1), phi at position 1 was strictly positive in 640/640 (H2) and equal to the closed form to within 1e-6 in 640/640 (H3; the largest difference is 2.7e-15), and the walk never pulled exactly two cuts, i.e. never stopped at position 1 (H4, 640/640). At p = 0.5, where the derivation says the value is exactly zero, phi at position 1 was 0 in 64/64 control cells (C1). The smallest positive value in the test grid is 1.1e-4 (p = q = 0.49).

Files: [hypotheses.md](hypotheses.md) (the derivation), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
