# why_score_doubles_in_smallest_group

Why, with one platform and a platform-and-not-A listener, the cheapest cut isolates all three people and the raw score is 2 × log2(4/3), and whether that exception still appears at two or three platforms.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `4062228b`) before any two-platform or three-platform platform-and-not-A leftover-unit system was scored. Builds on `leftover_unit_platform_and_not_a`. PyPhi IIT 4.0 (pin `b78d0e342`).

A disclosed peek of the already-run one-platform system showed that the partitioned forward Pr is 9/16 because A still reads P1, while P1 and E1 are each off with probability 3/4. H1 and H2 were both supported: at two platforms the score is log2(8/7) and at three platforms it is log2(16/15), and in both cases the cheapest cut isolates only the platform that has a listener.

```
python org_frontier/studies/why_score_doubles_in_smallest_group/run.py --write
python org_frontier/studies/why_score_doubles_in_smallest_group/run.py --quick
```
