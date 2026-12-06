# Listeners with a rule of their own on the mismatched triangle

Private listeners that just copy their platform leave the mismatched triangle (k = 3, AND/OR) at whole Φ 0.192645. Here each
listener reads its platform **and** the shared party A and applies AND (one family) or OR (the other): m = 1, 2, 3, n = 5, 6, 7,
exact IIT 4.0.

```
python org_frontier/studies/listeners_own_rule/run.py --quick   # CI subset: the copy-listener control only
python org_frontier/studies/listeners_own_rule/run.py --write   # full run (about 15 minutes)
```

**Result: four of five predictions SUPPORTED, one REFUTED.** Whole Φ is **exactly 0.19264507794239583 in all six systems**, the
same as with copy listeners and with none. I predicted a change (H1) and there is none. The three platforms still score 6.0.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
