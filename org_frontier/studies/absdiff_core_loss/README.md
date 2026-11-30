# Where the |W − C| triad loses its full core

A fine grid between r = 0.2 and r = 0.4 of the three-valued |W − C| triad from
`ternary_ordinal_noise`, under uniform and ordinal input noise. Exact IIT 4.0 on the
multivalued overlay `third_party/pyphi_iit4_mv`.

```
python org_frontier/studies/absdiff_core_loss/run.py --quick     # CI subset, ~5 s
python org_frontier/studies/absdiff_core_loss/run.py --write     # pre-registered run, ~9 s
```

**Result: CORE_LOST_JUST_AFTER_0_2.** Under uniform noise the whole trio is the strongest unit at
every top-scoring state at r = 0.20 (whole Φ 0.503242) and not at r = 0.22 (0.459613). Under
ordinal noise it still is at r = 0.22 (0.620013) and is not at r = 0.24 (0.564872). Whole Φ falls
at every step, and ordinal stays above uniform at every rate. All six pre-registered predictions
held.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/),
[BACKLOG.md](BACKLOG.md).
