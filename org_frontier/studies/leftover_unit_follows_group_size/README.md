# leftover_unit_follows_group_size

Whether the listeners-off leftover unit is log2(2^r / (2^r − 1)) when the leftover group has r people, tested at leftover sizes other than the already-published r = 3 and r = 4.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `d69aada8`) before any leftover size other than 3 or 4 was scored in this state. Builds on `off_score_is_listener_count`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1, H2, and H3 were supported: at r = 2 the score is log2(4/3), at r = 5 with one listener it is log2(32/31), and at r = 5 with two listeners it is 2 × log2(32/31). The cheapest cut isolates only the platforms that have a listener.

```
python org_frontier/studies/leftover_unit_follows_group_size/run.py --write
python org_frontier/studies/leftover_unit_follows_group_size/run.py --quick
```
