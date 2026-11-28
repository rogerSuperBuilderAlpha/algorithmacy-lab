# Triangle with an exclusive party on every platform (m = 3)

`triangle_exclusive` attached one or two exclusive parties to the three-platform complete triangle and whole Φ fell
from 12.0 to 2.0. This study attaches one to every platform (m = 3, n = 7, exact IIT 4.0, three systems plus the
bare-triangle control).

```
python org_frontier/studies/triangle_m3/run.py --quick   # CI subset: AND/AND m = 3, all-ones state: P1P2P3A and the full group
python org_frontier/studies/triangle_m3/run.py --write   # full run (about 10 minutes)
```

**Result: five of six predictions SUPPORTED, one REFUTED.** I predicted the whole group would stay at 2.0 and it
scores **3.0** for both AND/AND and OR/OR. OR/XOR climbs to 4.0 as predicted. The three platforms plus A inside
still score 12.0 (OR/XOR: the three platforms, 6.0).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
