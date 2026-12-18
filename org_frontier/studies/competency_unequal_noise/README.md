# competency_unequal_noise (FS-37)

What happens to the platform triad (A = arbiter, P = worker, C = client) when one party alone is a coin flip (η = 0.5) and the
others are not? Follow-up to #1454 `competency_ces_relations`, backlog item 1. Pinned PyPhi `b78d0e342`, at most 2 workers.

- `hypotheses.md` — pre-registered (`95950204`)
- `study.py` — `python -m org_frontier.studies.competency_unequal_noise.study --quick` (CI, ~3 s);
  `python -m org_frontier.studies.competency_unequal_noise.study --compute --jobs 2` (full, ~11 s; writes `results/results.json`)
- `results/` — `run_output.txt`, `results.json`
- `FINDINGS.md` — one coin-flip party sets whole Φ to 0 at once; a client or worker coin leaves a working pair, an arbiter coin leaves none
- Environment note: stub `graphillion` on the box venv is handled as in #1454 (checked by C1).
