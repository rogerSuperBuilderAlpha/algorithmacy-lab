# Disagreement predictor

Which networks have a lower score in the full search than in the cut PyPhi reports (backlog item 1 of `full_search_cut`): a fitted rule on the size of the reported cut, a derived null, and a test on 1,068 fresh networks (400 random 3-node, 400 random 4-node, 100 random 5-node, 168 ring networks).

```
python org_frontier/studies/disagreement_predictor/run.py --quick   # CI subset (2 networks)
python org_frontier/studies/disagreement_predictor/run.py --write --jobs 6   # full run (1,068 networks), about 3.5 minutes
```

**Result: the rule is precise but misses most disagreements, and one hypothesis was refuted.** Whenever rule R (the reported cut severs at least 2 x (n - 1) links) predicted that the full search is lower, it was: 92 of 92 random 3- and 4-node networks (H1), and 8 of 8 at five nodes (too few to count as a test, H4). But R's accuracy over the 596 stopped random 3- and 4-node networks was 385/596 = 64.6%, just under the 65% bar, so H2 is refuted as written (73.1% at three nodes, 55.9% at four). The null that treats the cuts as in random order overshot as predicted: 521.7 expected disagreements against 303 observed (H3, +72%). The share of stopped networks that disagree was 50.8% (H6, inside 35% to 60%). Control C1 passed: in all 391 networks where PyPhi read every cut, it equalled the full search. The 168 ring networks never stopped the walk, so the ring test (H5) had nothing to test.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
