# outgoing_effect_is_one

Whether the outgoing-only and both-ways directed cuts have forward-looking score 1.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `2a858301`) before any new cut was scored for this question. Builds on `outgoing_cause_is_platform_count`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1 was supported. H2 and H3 were refuted. H4 was not computable in the pre-registered 30-minute cap. The outgoing-only cut had effect φ = 1 in every scored system. The incoming-only and both-ways cuts had effect φ = 0 and 1 only for the one-platform NOR listener; with all-NAND listeners, and with the cut of a later XOR pair, they scored 1 and 2.

```
python org_frontier/studies/outgoing_effect_is_one/run.py --write
python org_frontier/studies/outgoing_effect_is_one/run.py --quick
```
