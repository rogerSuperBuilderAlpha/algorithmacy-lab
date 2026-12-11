# Why the stop position tells you about disagreement

I was asked to derive why PyPhi's stop position "doesn't matter" for the miss predictor (PR #1154 had found that permuting each stop feature alone cost nothing). Looking at the data first, the premise was wrong, so this study derives why the stop position does matter, and tests it on 3,000 fresh 3-node and 800 fresh 4-node random networks (seeds 20261208, 20261209). Pre-registered (hypotheses, bars, controls, frozen models) in commits `d4545d7bc764c75451e2dc767b95ff5e4a5bb13e` and `6c0e03f21ccb357ea94eaee30c578e85ee5d72bc`, before any fresh network ran. Pinned PyPhi b78d0e342.

```
python org_frontier/studies/stop_position_matters/run.py --quick   # CI subset (2 networks)
python org_frontier/studies/stop_position_matters/run.py --write --jobs 7   # full run (3,800 networks), about 5 minutes
python org_frontier/studies/stop_position_matters/run.py --from-results   # analysis only, from the stored rows
python org_frontier/studies/stop_position_matters/fit_models.py   # refit A, B, C (writes models.json)
python org_frontier/studies/stop_position_matters/posthoc.py   # post-hoc: the same permutations on the #1154 rows, 4-node stop table
```

**Result: H0, H1, H2, H4, H5, H6 and H7 held; H3 was refuted as written; all three controls passed.** The reported cut is the cut PyPhi stopped at (2,793 of 2,793). Whenever only one cut in the whole list has phi <= 0 (K = 1) the reported cut cannot be beaten: 0 disagreements in 658 three-node and 145 four-node networks. A later stop means fewer such cuts, so the share of K = 1 networks rises with the stop position (3 nodes: 0%, 22%, 28%, 61% for stops 0, 1-2, 3-4, 5-8) and disagreement falls with it. Adding the stop features to the score features raises accuracy by 3.9 points at 3 nodes and 3.3 at 4 nodes; an oracle rule "agree iff K = 1" is 79.1% accurate at 3 nodes (B: 76.2%). The H3 redundancy story failed on its details (correlation 0.74, not 0.9; single-column drops 2.2 and 1.8 points, not under 1.5), but the headline held: permuting both stop columns together costs 8.1 points. Post-hoc, the same joint permutation on #1154's rows costs 5.2 points, so #1154's "the stop features do nothing" was wrong; corrected in this PR. Details: [FINDINGS.md](FINDINGS.md).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [models.json](models.json), [gen.py](gen.py), [fit_models.py](fit_models.py), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [posthoc.py](posthoc.py), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
