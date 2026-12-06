# Triangle with exclusive parties: does the two-platform effect carry over to three platforms?

`mutual_core` found that attaching an exclusive party (one only a single platform listens to) drops the two-platform
core's whole Φ from 6.0 to 2.0. This study attaches one or two exclusive parties to the three-platform complete
triangle (n = 5 and 6, exact IIT 4.0, nine systems including the bare-triangle baseline).

```
python org_frontier/studies/triangle_exclusive/run.py --quick   # CI subset: m = 1 AND/AND plus the m = 0 control
python org_frontier/studies/triangle_exclusive/run.py --write   # full run (a few minutes)
```

**Result: all five predictions SUPPORTED.** The triangle, which scores 12.0 alone, scores whole Φ 2.0 once an
exclusive party is attached (m = 1 and m = 2), while the three platforms plus A inside it still score 12.0.
OR/XOR climbs 1.0, 2.0, 3.0 with 0, 1, 2 exclusive parties.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
