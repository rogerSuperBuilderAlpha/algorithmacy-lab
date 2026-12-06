# System phi in any present state

System phi of a threshold hub (commit noise p, people noise q) in every present state, predicted from first principles, and an explanation of why PyPhi's reported cut is often not the minimum.

```
python org_frontier/studies/system_phi_any_state/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/system_phi_any_state/run.py --write --jobs 4   # full run (512 cells), about a minute
python org_frontier/studies/system_phi_any_state/posthoc.py   # post-hoc tie analysis, needs results/results.json
```

**Result: H1-H5 held, H6 refuted by a hair.** In the 100 cells where the specified states are unambiguous, PyPhi's cause and effect states, system phi (including 22 negative values), and reported cut all matched in 100/100; in all 64 cells where PyPhi was predicted to stop at a cut that is not the global minimum it did, and flipping every bit while swapping k for m+1-k left phi unchanged in 100/100. In the 412 cells with tied specified states the prediction held in 369 (89.6%, just under the 90% bar I set); the misses are cells where PyPhi picks a different tied state, and post-hoc phi matches the prediction for some tied choice in 412/412.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [posthoc.py](posthoc.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
