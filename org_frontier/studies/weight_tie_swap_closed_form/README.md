# weight_tie_swap_closed_form

Exact equation for the (2,1,1) q2/q3 state swap found in #1452, written from IIT 4.0 quantities and checked
term by term against PyPhi; root η* = 0.227993543278700, confirmed by exact PyPhi bisection to width 9.47e-08.

- `hypotheses.md` — predictions and call rules (committed first, `0e1a68d0`)
- `study.py` — hand formulas, PyPhi checks, root, bisections, four-party test
- `census.py` — copied unchanged from #1452
- `results/` — `run_output.txt`, `results.json`
- `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.weight_tie_swap_closed_form.study --quick` (CI, under 2 min)
or `--jobs 2 --write` (full, 83 s).

