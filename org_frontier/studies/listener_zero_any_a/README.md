# Is one Family A listener enough to make the listeners-off score zero?

`listener_zero_families` found, after the run, that a mix of Family A and Family B listeners still scored 0, and that the cheapest cut peeled a Family A listener off with its own platform. This study is the first test of that cut: one Family A listener and two XOR listeners, with the Family A rule and its position varied. Predictions were committed (9177e195) before any of these nine systems was scored, except the one already reported as S3. Exact IIT 4.0.

```
python org_frontier/studies/listener_zero_any_a/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listener_zero_any_a/run.py --write   # full run (about 5 minutes)
```

**Result: H1 and H2 both SUPPORTED.** All nine systems have whole φ = 0, and in each the cheapest cut peels the Family A listener off with its own platform. See [FINDINGS.md](FINDINGS.md).
