# Do the hub laws say anything about triads versus dyads? (control failed: 34 of 35)

Pre-registered in commit `463659db62b5633bd3ca44cc5029a0f96d7fe7c0` (hypotheses, laws, predictions: made before the grid ran), pinned PyPhi b78d0e342. Fresh grid: commit noise p in {0.02, 0.08, 0.14, 0.25, 0.35} x people noise q in {0.02, 0.06, 0.10, 0.15, 0.20, 0.30, 0.40}, 35 cells, all-on hub.

```
python org_frontier/studies/triad_vs_dyad/run.py --quick          # CI: 2 cells, about 2 seconds
python org_frontier/studies/triad_vs_dyad/run.py --write --jobs 7  # full grid, about 6 seconds
```

**Result: the first control (C1) failed, so, as written, no triad-versus-dyad claim is made and there is no result post.** The closed form for the stand-alone two-party hub (the m = 1 extension of the laws) matched PyPhi in 34 of 35 cells; at (p = 0.02, q = 0.02) PyPhi's value, 1.864816, is exactly twice the formula's 0.932408. Hub laws for three and four parties matched PyPhi exactly in 35 of 35 cells each. Everything after C1 below was run in the same script and is reported only as description, not as a test of the laws: see [FINDINGS.md](FINDINGS.md). What it shows for the follow-up: the two-party pairs *inside* a triad are not the stand-alone dyad (all 35 cells differ), so the laws as written cannot answer "is the triad above its best pair" without a law for the in-context pair.

Files: [hypotheses.md](hypotheses.md) (with an erratum), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).
