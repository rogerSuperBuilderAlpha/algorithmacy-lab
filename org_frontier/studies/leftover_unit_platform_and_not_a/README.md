# leftover_unit_platform_and_not_a

Whether the listeners-off leftover unit m × log2(2^r / (2^r − 1)) also holds for a platform-and-not-A listener, the remaining Family B rule.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `9475ca67`) before any platform-and-not-A leftover-unit system was scored. Builds on `leftover_unit_other_family_b`. PyPhi IIT 4.0 (pin `b78d0e342`).

H2 was supported: at four platforms and one listener, the score is log2(32/31) and the cheapest cut isolates only that platform. H1 was refuted: at one platform the cheapest cut isolates all three people, and the score is 2 × log2(4/3), not log2(4/3).

```
python org_frontier/studies/leftover_unit_platform_and_not_a/run.py --write
python org_frontier/studies/leftover_unit_platform_and_not_a/run.py --quick
```
