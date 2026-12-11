# Switch reachability

Is the `gate_census_r1` gain (switch copies the reader R1 instead of the platform P) just a change in which
states the group can reach? Fourth pre-registered candidate. All 48 (platform, gate) forms of `gate_census`,
both drivers; exact IIT 4.0 full-group φ in every reachable state of each network, compared on the states
both can reach.

```
python org_frontier/studies/switch_reachability/run.py --quick   # CI subset, ~30 s
python org_frontier/studies/switch_reachability/run.py --write   # full run, ~12 min
```

**Result: REFUTED, all four hypotheses.** On the 16 forms where whole Φ rises, the maximum over the states
both networks can reach is not the old value in any of them (0 of 16): it is already 0.830075 (4 forms) or
2.0 (8 forms) there, or 0.415037 (4 forms). In 8 of the 12 XOR forms, the P-driven states are all reachable under R1
too, and those same states still give φ = 0.5 against 2.0. The gain is in the transition
table, not in which states are visited. A side result: the P-driven state set is not inside the R1-driven
one in any of the 32 AND and OR forms.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
