# A tighter placement of where the min triad loses its full core and gets it back

A 0.01-step grid of the two uniform edges found in `min_triad_core_loss`. Last full-core rate before
the loss: r_loss = 0.72. First full-core rate on the return: r_back = 1.00 (still lost at 0.99).
Under ordinal noise the full core holds at every point. All four pre-registered hypotheses held.

```
python org_frontier/studies/min_triad_fine_window/run.py --quick     # CI subset (controls plus the two edges)
python org_frontier/studies/min_triad_fine_window/run.py --write     # pre-registered run
```

Hypotheses are fixed in [hypotheses.md](hypotheses.md) and were pushed in `a271e7ab` before any new
rate was computed. Findings are in [FINDINGS.md](FINDINGS.md). The post is
[substack/experiments/2026-11-30-the-min-trio-is-lost-at-0-73-and-comes-back-only-at-1.md](../../../substack/experiments/2026-11-30-the-min-trio-is-lost-at-0-73-and-comes-back-only-at-1.md).
