# hub_dependent_incoming_both

Whether the incoming-only and both-ways forward-looking scores are 1 and 2 when the cut listener's next value depends on the hub.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `a6c4231d3`) before any new cut was scored for this question. Builds on `outgoing_effect_is_one`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1, H2, H3, and H4 were all supported. In every official system the incoming-only cut had effect φ = 1, the outgoing-only cut had effect φ = 1, and the both-ways cut had effect φ = 2. The official systems were a one-platform NAND listener, a two-platform not-A listener with an XOR partner, three platform-and-not-A listeners, and the cut of a later not-A pair at four platforms.

```
python org_frontier/studies/hub_dependent_incoming_both/run.py --write
python org_frontier/studies/hub_dependent_incoming_both/run.py --quick
```
