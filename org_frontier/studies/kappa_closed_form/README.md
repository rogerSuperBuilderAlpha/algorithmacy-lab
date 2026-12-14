# kappa_closed_form

Closed form for the branch-B constant κ_a at lone-dissenter states, and the threshold log2(2ε_D) = n κ_a (1 − ε_D) that it gives when the other voters are reliable. Exact IIT 4.0, 13 rules, n = 2..5, new η 0.1–0.4, PyPhi at 28 roots.
Result: 4 of 7 supported, 3 refuted. κ_a = −(2^n f_{s0}/q0) P_a(x) log2((1 + R)/2)/n holds at 848 of 848; PyPhi switches at all 28 roots. The five-voter early switch of #1525 is explained by n κ_a (−4.14 vs −1.72), but it is state-specific: with a dissenting 0 among 1s a fifth voter usually raises the threshold (H5 refuted). H3 and H4 failed on scoring slips (n = 2 ambiguity, scan range).

- `hypotheses.md` — predictions (`6ee2cc93`, before any code)
- `derive.py`, `cuts.py` — derivation copied from #1525 (no PyPhi); `study.py` — the closed forms and the PyPhi checks
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.kappa_closed_form.study --quick` (CI) or `--jobs 2 --write` (full).

