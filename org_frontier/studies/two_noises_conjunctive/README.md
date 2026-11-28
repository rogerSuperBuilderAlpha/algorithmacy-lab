# Two kinds of noise on the "all yes" hub

Backlog item 2 of `two_noises_repair/BACKLOG.md`: do commit noise (p) and people noise (q) at once give the smaller of two cut values for the conjunctive hub, as for the parity hub?

```
python org_frontier/studies/two_noises_conjunctive/run.py --quick   # CI subset, ~2 s
python org_frontier/studies/two_noises_conjunctive/run.py --write   # full run, ~1 min
```

**Result: five of five hypotheses supported.** Effect φ = min(V_P, V_H) matched PyPhi in 45 of 45 grid cells and 12 of 12 crossing cells, the minimum cut switched at the predicted rate in 12 of 12, and each cut's value matched its own term (24 of 24).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
