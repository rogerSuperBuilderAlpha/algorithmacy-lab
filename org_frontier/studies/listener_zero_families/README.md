# Do the two listeners-off families depend only on f(1,0)?

`listener_zero_sweep` found, after the run, that the leftover listener rules split on f(1,0): ignoring A while the platform is on (Family A) gave whole φ = 0; being a NOT of A (Family B) gave 3 × log2(16/15). This study is the first test of that split, on mixed rules, with the predictions committed (ca9abe51) before any mixed system was scored. Exact IIT 4.0.

```
python org_frontier/studies/listener_zero_families/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listener_zero_families/run.py --write   # full run (about 4 minutes)
```

**Result: H1 and H2 SUPPORTED. H3 REFUTED.** Mixed Family A still scores 0; mixed Family B still scores 0.279328. Mixing the two families also scored 0, not greater than 0 as predicted: the cheapest cut peeled off a Family A listener with its own platform. See [FINDINGS.md](FINDINGS.md).
