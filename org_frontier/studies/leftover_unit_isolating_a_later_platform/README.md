# leftover_unit_isolating_a_later_platform

Whether the listeners-off leftover unit still holds when the off listeners sit on a later platform, not the first in label order.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `14964b2f`) before any such later-platform leftover-unit system was scored. Builds on `leftover_unit_follows_group_size`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1–H3 were all supported. With three platforms and one XOR listener on P2, the score is log2(16/15) and the cheapest cut isolates only P2. With four platforms and one XOR listener on P3, the score is log2(32/31) and the cheapest cut isolates only P3. With four platforms and XOR listeners on P2 and P4, the score is 2 × log2(32/31) and the cheapest cut isolates P2 and P4.

```
python org_frontier/studies/leftover_unit_isolating_a_later_platform/run.py --write
python org_frontier/studies/leftover_unit_isolating_a_later_platform/run.py --quick
```
