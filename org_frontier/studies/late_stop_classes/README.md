# Late-stop classes

Which cells make PyPhi's walk over cuts stop late (after position 8) or never (backlog item of `early_stop_rule`): a derived rule for "never", a fitted description of "late", and a test on 768 fresh cells plus a 6-cell control.

```
python org_frontier/studies/late_stop_classes/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/late_stop_classes/run.py --write --jobs 6   # full run (774 cells), about 100 seconds
```

**Result: all four hypotheses held and the pre-registered control passed.** PyPhi's walk never stopped in exactly the 18 tight-uniform cells (hub and everyone off with k = 1, or hub and everyone on with k = m) and stopped in all 750 others (H1, 768/768). All 14 cells that stopped after position 8 were in the fitted late class (H2, 14/14), PyPhi's stop position equalled the closed-form position in 768/768 cells (H3) and the late stops were exactly the 14 predicted ones at the predicted positions (H4, 14/14). At p = 0.5, where the hub ignores its people, the six tight-uniform control cells stopped at position 1 in 6/6 (C1).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
