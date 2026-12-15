# branch_b_condition

When does the input-severing cut (branch B) beat #1511's cut (branch A)? One equation: B wins iff A(ε⃗) > κ_a V_0 (1 + e^{−D}), with A the branch-A sum and κ_a free of every ε_j. Exact IIT 4.0, 8 rules, n ≤ 4, fresh ε vectors near #1518's 0.22 counterexample.
Result: 7 of 7 pre-registered hypotheses supported. The sign of A − K matched 30,300 of 30,300 derived combinations and PyPhi's true minimum at 1,676 of 1,676 cut points; PyPhi switched branch at all 26 predicted roots; B wins with a disagreeing voter as reliable as ε = 0.2.

- `hypotheses.md` — predictions (`824e62ae`, before any code)
- `derive.py` — derivation and the condition (no PyPhi); `cuts.py` — derived cut list (copied from #1518)
- `study.py` — checks against PyPhi
- `results/` — `run_output.txt`, `results.json`; `FINDINGS.md`, `BACKLOG.md`

Run from the repo root: `python -m org_frontier.studies.branch_b_condition.study --quick` (CI) or `--jobs 2 --write` (full).

