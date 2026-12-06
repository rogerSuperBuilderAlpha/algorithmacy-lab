# later_a_and_swapped_b

Whether a later Family A pair among two different Family B partners is still free to cut incoming, looking forward, and whether swapping Family B rules still gives incoming-only effect φ = 1, outgoing-only effect φ = 1, and both-ways effect φ = 2.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `29de472d3`) before any new cut was scored for this question. Builds on `hub_dependent_incoming_both`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1, H2, H3, and H4 were all supported. In the two official later Family A systems, the incoming-only cut had effect φ = 0, the outgoing-only cut had effect φ = 1, and the both-ways cut had effect φ = 1. In the two official swapped or later Family B systems, the three scores were 1, 1, and 2.

```
python org_frontier/studies/later_a_and_swapped_b/run.py --write
python org_frontier/studies/later_a_and_swapped_b/run.py --quick
```
