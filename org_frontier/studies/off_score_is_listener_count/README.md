# off_score_is_listener_count

Whether the listeners-off score 3 × log2(16/15), found when three Family B listeners are off, is the number of platforms or the number of Family B listeners.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `c115c10d`) before any system with fewer than three listeners, or with two platforms, was built or scored in this state. Builds on `listener_zero_sweep`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1 and H2 were supported: with three platforms, two XOR listeners score 2 × log2(16/15), and one scores 1 × log2(16/15), and the cheapest cut isolates only the platforms that have a listener. H3 was refuted: with two platforms and two XOR listeners the cut still isolates both platforms, but the score is 0.38529015588479165, not 2 × log2(16/15).

```
python org_frontier/studies/off_score_is_listener_count/run.py --write
python org_frontier/studies/off_score_is_listener_count/run.py --quick
```
