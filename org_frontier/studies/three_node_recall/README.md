# Three-node recall of the disagreement predictor

Can predictor v2's recall on three-node networks (60% to 64%) be raised, and is it extra information or only a different cut-off? Models frozen from a 4,000-network training set (seed 20261206), tested on 2,500 fresh random three-node networks (seed 20261207). Pre-registered (hypotheses, bars, controls, frozen coefficients) in commits `80570230a89b5422d964a1dd23613da0593a32ac` and `7f8b23f942b787153acfe37a196300aa5ff6d78c`, before any test network ran. Pinned PyPhi b78d0e342.

```
python org_frontier/studies/three_node_recall/run.py --quick   # CI subset (2 networks)
python org_frontier/studies/three_node_recall/run.py --write --jobs 7   # full test run (2,500 networks), about 1.5 minutes
python org_frontier/studies/three_node_recall/run.py --from-results   # analysis only, from the stored rows
python org_frontier/studies/three_node_recall/gen_data.py --seed 20261206 --count 4000 --out org_frontier/studies/three_node_recall/results/train.json --jobs 7   # training data
python org_frontier/studies/three_node_recall/fit_models.py   # refit M1, M2 (writes models.json)
python org_frontier/studies/three_node_recall/posthoc.py   # post-hoc paired test and threshold sweep
```

**Result: all six hypotheses held as written and all three controls passed.** Refitting v2's four features on three-node data and predicting "disagree" above probability 0.4 (M1) raised recall from 62.8% (v2, 568 of 904) to 82.4% (745 of 904) at precision 74.3% (v2: 83.4%); accuracy 77.1% against 75.3%. The longer feature list (M2) added nothing (accuracy 77.2%, +0.2 points). So the gain is a different point on the recall-precision trade-off, not new information. Post-hoc: M1's accuracy gain over v2 is not significant (paired exact test p = 0.088). Details: [FINDINGS.md](FINDINGS.md).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [models.json](models.json), [gen_data.py](gen_data.py), [fit_models.py](fit_models.py), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [posthoc.py](posthoc.py), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
