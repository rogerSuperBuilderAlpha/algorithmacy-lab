# Ring at six platforms: the 5.0, 5.0, 6.0 sequence gets one more point

In the ring wiring each platform reads the shared party A and only the next platform. Whole Φ was 5.0 at k = 3 and 4
and 6.0 at k = 5. This study predicted k = 6 (n = 7 nodes, 65 reachable states per system, exact IIT 4.0) and
computed the full-group φ in every reachable state for AND/AND and OR/OR. It does not explain the sequence.

```
python org_frontier/studies/ring_k6/run.py --quick   # CI subset: k = 3 control and the k = 6 all-ones full-group φ
python org_frontier/studies/ring_k6/run.py --write   # full run (about 15 minutes)
```

**Result: four of five predictions SUPPORTED, one REFUTED.** I predicted 7.0 and the ring scores **6.0** at k = 6 for
both rule pairs, from a single state each (all-ones for AND/AND, all-zeros for OR/OR). The ring sequence for
k = 2 to 6 is now 6.0, 5.0, 5.0, 6.0, 6.0.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
