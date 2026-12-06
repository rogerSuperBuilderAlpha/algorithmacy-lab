# A finer grid for where the |W − C| triad loses its full core

A 0.002-step grid from r = 0.20 to r = 0.24 of the three-valued |W − C| triad, under uniform and
ordinal input noise, following `absdiff_core_loss`. Exact IIT 4.0 on the multivalued overlay
`third_party/pyphi_iit4_mv`. Last full-core rates: r_u = 0.200 under uniform noise, r_o = 0.224
under ordinal noise. All six pre-registered hypotheses held.

```
python org_frontier/studies/absdiff_fine_grid/run.py --quick     # CI subset (controls plus the two transitions)
python org_frontier/studies/absdiff_fine_grid/run.py --write     # pre-registered run
```

Hypotheses are fixed in [hypotheses.md](hypotheses.md) and were pushed in `f3ef922e` before any new
rate was computed. Findings are in [FINDINGS.md](FINDINGS.md). The post is
[substack/experiments/2026-11-30-the-first-break-is-at-0-202.md](../../../substack/experiments/2026-11-30-the-first-break-is-at-0-202.md).
