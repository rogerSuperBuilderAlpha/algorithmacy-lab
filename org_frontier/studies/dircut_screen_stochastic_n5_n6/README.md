# Stochastic Directional-Cut Screen & Partition Pre-Ordering (n = 4, 5, 6)

Follow-up to PR #1575 (`dircut_exact_screen_n6`). Tests exact product-Bernoulli directional-cut total variation (`state_min_dircut_tv`) as an exact necessity screen, empirical upper-envelope bound, and PyPhi `new_big_phi.sia` partition pre-ordering heuristic across continuous/stochastic `n = 4, 5, 6` TPMs (`noisy_bool`, `logistic`, `weak_coupling`; `ε ∈ {1e-3, 1e-2, 0.05, 0.10, 0.20}`).

## Files

- `hypotheses.md` — Pre-registered hypotheses (H1–H6) and controls (C1–C3), committed prior to running study code.
- `study.py` — Exact IIT-4.0 runner (`--rebuild --jobs 2`), fast CI check (`--quick`), and CSV analysis.
- `FINDINGS.md` — Full empirical results, tables, hypothesis verdicts, and PyPhi upstream issue audit.
- `BACKLOG.md` — Follow-up questions and upstream PyPhi PR items.
- `results/` — Saved state/form CSVs (`S4_*`, `S5_*`, `S6_*`, `B45_bench.csv`), `results.json`, `pyphi_audit.json`, and `run_output.txt`.

## Reproduction

```bash
# Fast CI verification (<15s): live C1/C2 controls, live n=4 C3 spot-check, saved CSV verification
/workspace/obgs-venv/bin/python org_frontier/studies/dircut_screen_stochastic_n5_n6/study.py --quick

# Full exact PyPhi rebuild (~8 min with --jobs 2)
/workspace/obgs-venv/bin/python org_frontier/studies/dircut_screen_stochastic_n5_n6/study.py --rebuild --jobs 2
```
