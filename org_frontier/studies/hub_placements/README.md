# Hubs with noise in three places

Backlog item 3 of `hub_noise_laws/BACKLOG.md`: noise on the people, not on the hub's commit, for the conjunctive and parity hubs, plus noise in the
hub's reading of the people.

```
python org_frontier/studies/hub_placements/run.py --quick   # CI subset, ~2 s
python org_frontier/studies/hub_placements/run.py --write   # full run, ~5 min
```

**Result: nine of thirteen hypotheses supported; H3, H4, H8 refuted.** Reading noise on a parity hub equals commit noise at p_eff = (1 − (1 − 2r)^m)/2
(31/31). Conjunctive people noise follows `noise_formula` (41/41). For parity the order is people noise (mildest), commit noise, reading noise (12/12).
The first parity people-side formula failed in 11 of 32 cells; a repair fitted afterwards, φ = 2^(2−n) · min(a, F) / (a + q^m), predicted 20 of 20 new cells.

Files: [hypotheses.md](hypotheses.md), [hypotheses_followup.md](hypotheses_followup.md), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/results_first_run.json](results/results_first_run.json), [BACKLOG.md](BACKLOG.md).
