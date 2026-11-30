# Does the min triad ever lose its full core, and at what rate?

A 0.05-step grid from r = 0.40 to r = 1.00 of the three-valued min triad, under uniform and
ordinal input noise, following `ternary_ordinal_noise`. Exact IIT 4.0 on the multivalued overlay
`third_party/pyphi_iit4_mv`. Under uniform noise the full core is lost from r = 0.75 through
r = 0.95 and holds again at r = 1.00. Under ordinal noise it holds at every grid point. Four of
five pre-registered hypotheses were refuted.

```
python org_frontier/studies/min_triad_core_loss/run.py --quick     # CI subset (controls plus the uniform loss and the return)
python org_frontier/studies/min_triad_core_loss/run.py --write     # pre-registered run
```

Hypotheses are fixed in [hypotheses.md](hypotheses.md) and were pushed in `a574a779` before any new
rate was computed. Findings are in [FINDINGS.md](FINDINGS.md). The post is
[substack/experiments/2026-11-30-the-min-trio-can-be-lost-and-then-come-back.md](../../../substack/experiments/2026-11-30-the-min-trio-can-be-lost-and-then-come-back.md).
