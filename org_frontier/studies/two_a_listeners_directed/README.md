# two_a_listeners_directed

Whether the later Family A incoming-free scores, and the Family B 1-1-2 scores, still hold when two Family A listeners are present.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `ba3bd494e`) before any new cut was scored for this question. Builds on `later_a_and_swapped_b`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1, H2, H3, and H4 were all supported. In the two official later Family A systems with a second Family A listener present, the incoming-only cut had effect φ = 0, the outgoing-only cut had effect φ = 1, and the both-ways cut had effect φ = 1. In the two official Family B systems among two Family A listeners, the three scores were 1, 1, and 2.

```
python org_frontier/studies/two_a_listeners_directed/run.py --write
python org_frontier/studies/two_a_listeners_directed/run.py --quick
```
