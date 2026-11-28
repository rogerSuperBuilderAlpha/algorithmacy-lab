# Which cut decides the whole φ when the A-copying listener is added?

`listeners_matching_reader` found that the A-copying listener E4 (read by P1) adds 1.0 to the whole φ with AND-rule E1..E3 and 0 with OR-rule E1..E3, without a reason. This study
scans every partition of the four systems (base and with E4, each AND and OR; 61888 and 510313 partitions) and looks at which ones decide the value. Exact IIT 4.0. Descriptive; a derivation test follows.

```
python org_frontier/studies/a_copy_listener_cuts/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/a_copy_listener_cuts/run.py --write   # full scan (about 30 minutes, six processes)
python org_frontier/studies/a_copy_listener_cuts/post_hoc.py --write   # tied partitions and isolate-a-listener costs (about 30 minutes)
```

**Result: H1, H3, H4 SUPPORTED; H2 REFUTED (by its wording).**
- The full scan reproduces 3.0, 1.245112 (base) and 4.0, 1.245112 (with E4).
- With E4, 17 partitions tie at the minimum normalized φ in the AND system and 7 in the OR system.
- H2: the chosen OR cut lists links that touch E4 (E4>E1, E4>E2, E4>E3), so H2 is refuted as written. Those are not real connections; post hoc, no real link of E4 is cut.
- Post hoc: the tied cuts isolate subsets of listeners. Every listener whose isolation is cheapest per cut link is in the family; the reported value is the sum over that family. E4 is in it for AND and not for OR.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
