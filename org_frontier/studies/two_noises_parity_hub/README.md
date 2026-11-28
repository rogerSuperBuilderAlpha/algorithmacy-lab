# Do two kinds of noise compose in a parity hub?

Backlog item 5 of `hub_placements/BACKLOG.md`: with noise on the hub's output (p) and on the people's copies (q) at once, does φ follow the product of the two single-noise formulas?

```
python org_frontier/studies/two_noises_parity_hub/run.py --quick   # CI subset, ~4 s
python org_frontier/studies/two_noises_parity_hub/run.py --write   # full run, ~5 min
```

**Result: H1–H3 refuted, H4 supported.** The product held in 35 of 47 cells, exactly the ones at or below the old people-noise crossing, and failed in the 12 above it; commit noise moved the crossing (5 of 8 crossing cells on the predicted side); two noises hurt more than either alone in 47 of 47. A fitted candidate repair (post-hoc) matches all 55 cells and is tested in the next study.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
