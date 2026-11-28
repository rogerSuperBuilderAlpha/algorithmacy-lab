# What overtakes the swap law: a change of the strongest state

Pre-registered test (hypotheses committed first, `3d4c403c`) of whether the failures of the `noise_swap` law
W(η, ε) = (1 − min(η, ε))^n · W(max(η, ε), 0) come from a change in which state gives the whole group its largest Φ.
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), 1-of-n and n-of-n votes with n = 3, 4, 5.

```
python org_frontier/studies/swap_state_switch/run.py --quick     # CI, ~5 s
python org_frontier/studies/swap_state_switch/run.py --write     # full run, ~6 min on 8 cores
python org_frontier/studies/swap_state_switch/posthoc.py --write # post-hoc check, ~1 min
```

**Result:** H1 refuted (1 of 3 switch points exact), H4 refuted (one threshold); H1b, H2, H3, H5 supported.
Post-hoc: whole Φ = (1 − η)^n · W(0, ε) at 27 of 27 new cases and at the 5 earlier `noise_swap` misses.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
