# flip_default_rest: does the tie-order reading hold for the other 38 count profiles?

`flip_default_pick` explained the 16 count profiles whose default Φ differs from their flip's (and 8 controls) by the reversal of tie order. This study runs the
remaining 38 of the 62 non-constant five-party count profiles, so the reading is tested on all 62.

```
python org_frontier/studies/flip_default_rest/run.py --quick          # prints "remaining profiles 38"
python org_frontier/studies/flip_default_rest/run.py --write          # 38 tie tables (~24 min, 4 workers, shared machine)
python org_frontier/studies/flip_default_rest/score.py --write
```

**Result: all six pre-registered predictions held.** For all 38 profiles, the highest-pick Φ of the profile's own table equals the stored default Φ of its flip
(38 of 38) and the lowest-pick Φ equals its own stored default (38 of 38). No profile has an effect-side tie. Lowest and highest picks give the same Φ for all 38
(0 differ). Over all 62 profiles (24 + 38): lowest-pick matches own default 62 of 62 and highest-pick matches the flip's default 62 of 62. The run took 1,435 s (limit 45 min).
26 of the 38 profiles bind under a tie choice (Φ > 1e-9 under the lowest or the highest pick).

Files: [hypotheses.md](hypotheses.md) (commit `1b823588`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
