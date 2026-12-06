# dual_quota_symmetry: is "quota q and quota W − q + 1 give the same whole Φ" a bit-flip symmetry?

Tests the idea (from `maj3_other_rules`' post-hoc finding R1 = R2, R3 = R4) that the equality is the symmetry "flip every node's 0 and 1": the dual of a vote rule f is f′(x) = 1 − f(¬x), and for threshold rules with total weight W it is the rule with quota W − q + 1. Hypotheses committed first (`9b667aed2cc4a07ac4677e772f139ccf68014034`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states. Two points (η, ε) = (0.25, 0.43) and (0.15, 0.30); six weight families (three and four parties), all quotas; 12 random three-party truth tables and their duals; one-sided flip noise as the symmetry-breaking control.

- `hypotheses.md` — five predictions and a stop-as-written control.
- `run.py` — control, then all jobs. `--quick` is the CI check (OR3 and AND3 at η = 0.25, ε = 0.43); `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: groups tables by orbit under party permutation and duality (reads `results/results.json`, no Φ computed). `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` points were chosen after the full run (the CI line is OR3 and AND3, the case that started the question). No result number is affected.

```sh
python org_frontier/studies/dual_quota_symmetry/run.py --quick
python org_frontier/studies/dual_quota_symmetry/run.py --write
python org_frontier/studies/dual_quota_symmetry/posthoc.py --write
```
