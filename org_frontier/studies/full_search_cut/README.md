# Full-search cut

A full search over every cut, compared with the cut PyPhi reports after its early stop (open item 4 of `system_phi_any_state`): 384 threshold-hub cells plus 300 random networks.

```
python org_frontier/studies/full_search_cut/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/full_search_cut/run.py --write --jobs 4   # full run (684 networks), about 10 minutes
python org_frontier/studies/full_search_cut/posthoc.py   # post-hoc re-prediction of H2, needs results/results.json
```

**Result: nine of ten hypotheses held, H2 refuted as written (329/384 = 85.7%, bar 90%).** The full-search score matched the prediction in 384/384 cells (H1); PyPhi's score is above the full-search minimum in 316 cells (H3, predicted 316, bar 300 to 332) and PyPhi reports exactly 0 where the full search finds a negative phi in 50 cells (H4, predicted 50). In the random networks the full search found a lower score than PyPhi in 103 of 300 (34%, R3's guess was 2% to 40%); every one of those 103 has PyPhi phi <= 0 (R4), and PyPhi's verdict "phi positive or not" never differs from the full search's (R1, R2, H5, H6 all 100%; these four follow from the early stop by a short argument, see FINDINGS). H2's 55 misses are exactly the 55 cells where PyPhi's specified cause state differs from my tie pick (from `specified_state_ties`).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [posthoc.py](posthoc.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/first_run_scores.json](results/first_run_scores.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
