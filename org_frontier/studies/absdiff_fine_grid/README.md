# A finer grid for where the |W − C| triad loses its full core

A 0.002-step grid from r = 0.20 to r = 0.24 of the three-valued |W − C| triad, under uniform and
ordinal input noise, following `absdiff_core_loss`. Exact IIT 4.0 on the multivalued overlay
`third_party/pyphi_iit4_mv`.

```
python org_frontier/studies/absdiff_fine_grid/run.py --quick     # CI subset (the six control cells)
python org_frontier/studies/absdiff_fine_grid/run.py --write     # pre-registered run
```

Hypotheses are fixed in [hypotheses.md](hypotheses.md) and were pushed before any new rate was computed.
