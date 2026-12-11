# Disagreement predictor v2

A better pre-registered predictor of which networks have a lower-scoring cut in the full search than the cut PyPhi reports (backlog items 1 and 2 of `disagreement_predictor`, PR #1132), tested on 950 fresh random networks, plus 384 structured non-hub networks (parity hub, line, two disjoint pairs; backlog item 3).

```
python org_frontier/studies/disagreement_predictor_v2/fit_v2.py      # refits v2 on the 677 stopped networks of PR #1132, prints the frozen coefficients
python org_frontier/studies/disagreement_predictor_v2/run.py --quick   # CI subset (2 networks)
python org_frontier/studies/disagreement_predictor_v2/run.py --write --jobs 7   # full run (1,334 networks), about 9 minutes
python org_frontier/studies/disagreement_predictor_v2/posthoc.py     # post-hoc numbers in FINDINGS (permutation test, structured families)
```

**Result: all six hypotheses held and both pre-registered controls passed.** On the 597 stopped random 3- and 4-node networks v2 was right in 436 (73.0%; bar 68%), against 392 (65.7%) for rule R (H1, H2: +7.4 points). It caught 202 of the 293 disagreements (68.9%; R caught 90, 30.7%) with precision 202/272 (74.3%) (H3). Accuracy was 222/310 (71.6%) at four nodes and 81/120 (67.5%) at five (H4); the best constant guess scored 304/597 (50.9%) (H5). On the 202 stopped structured networks scored, v2 was right in 182 (90.1%) (H6), but guessing "disagree" every time would have scored 194, so that number says little. **Correction:** 28 of those 202 were line networks whose reported score was floating-point noise (about 1e-16); without them v2 was right in 154 of 174 (88.5%) against 166 for always guessing "disagree" (see FINDINGS and `line_position_one`). Control C1 (no stop means equal to the full search) 269/269; C2 (label-shuffled fit) 348/597 = 58.3% (cap 60%), which passed but is a weak control: in a post-hoc run of 300 shuffled fits the accuracy ranged up to 74.5% (sd 10.6 points), 2 of 300 at or above v2's 73.0%.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [fit_v2.py](fit_v2.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [posthoc.py](posthoc.py), [BACKLOG.md](BACKLOG.md).
