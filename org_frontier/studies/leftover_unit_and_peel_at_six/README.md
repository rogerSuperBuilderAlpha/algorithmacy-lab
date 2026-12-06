# leftover_unit_and_peel_at_six

Whether the leftover unit and the peel costs still hold at six platforms.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `61efd3e35`) before any six-platform leftover-unit or six-platform free-cut system was scored. Builds on `leftover_unit_follows_group_size` and `outgoing_cause_is_platform_count`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1 and H2 were supported. With six platforms and one XOR listener, a full search of 510,313 cuts gives score log2(128/127), and the cheapest cut isolates only the first platform. With two XOR listeners, a full search was not run because the one-listener scan took more than 20 minutes; the targeted leftover-unit cut has score 2 × log2(128/127). H3, the six-platform peel, was not computable in the pre-registered 30-minute cap.

```
python org_frontier/studies/leftover_unit_and_peel_at_six/run.py --write
python org_frontier/studies/leftover_unit_and_peel_at_six/run.py --quick
```
