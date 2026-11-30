# When two cut families of a group of three or four tie, the score does not double

Pre-registered in commit `a93533d414ff66522bb0d77194cd940f8e28ff82` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Builds on `pair_in_context` (PR #1167), `triad_in_context` (PR #1170), `system_phi_closed_form`, and the backlog item of `whole_vs_parts` (PR #1174).

```
python org_frontier/studies/family_ties_r_ge2/run.py --quick           # CI: one pair tie and one stand-alone triad at its tie and a step past it, about 3 seconds
python org_frontier/studies/family_ties_r_ge2/run.py --write --jobs 6  # full grid (82 cells), about 10 seconds
python org_frontier/studies/family_ties_r_ge2/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: all three controls held. H1's match to the undoubled law held in all 25 designed ties (largest difference 6.7e-16); H2 held in all 25 (the reported cut was always one family, never both). The "equivalently |phi − 2 × law| > 0.05" clause of H1 is refuted as written on 2 of 25 cells, because those two undoubled values are themselves 0.0309 and 0.0402, both below 0.05; in both cells phi still matches the undoubled law to float precision and does not double.**
- For a pair, an exact tie of the two cut families still doubles the score and reports both links (7 of 7 fresh controls).
- For a group of three or four people, alone or inside a bigger hub, the same kind of exact tie does not double: the score is the ordinary (undoubled) law, and the reported cut is one family.
- A step of 0.001 off the tie, the undoubled law and the named family still match (50 of 50), and the two sides of the tie are opposite families (people->hub just before, hub->people just after).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).

<!-- nudge CI after snapshot pin -->
