# Does the min triad ever lose its full core, and at what rate?

A 0.05-step grid from r = 0.40 to r = 1.00 of the three-valued min triad, under uniform and
ordinal input noise, following `ternary_ordinal_noise`. Exact IIT 4.0 on the multivalued overlay
`third_party/pyphi_iit4_mv`.

```
python org_frontier/studies/min_triad_core_loss/run.py --quick     # CI subset (the two control cells)
python org_frontier/studies/min_triad_core_loss/run.py --write     # pre-registered run
```

Hypotheses are fixed in [hypotheses.md](hypotheses.md) and were pushed before any new rate was computed.
