# A tighter placement of where the min triad loses its full core and gets it back

A 0.01-step grid of the two uniform edges found in `min_triad_core_loss`: r ∈ {0.70, 0.71, …, 0.75}
and r ∈ {0.95, 0.96, …, 1.00}, under uniform and ordinal input noise. Exact IIT 4.0 on the
multivalued overlay `third_party/pyphi_iit4_mv`.

```
python org_frontier/studies/min_triad_fine_window/run.py --quick     # CI subset (the eight control cells)
python org_frontier/studies/min_triad_fine_window/run.py --write     # pre-registered run
```

Hypotheses are fixed in [hypotheses.md](hypotheses.md) and were pushed before any new rate was computed.
