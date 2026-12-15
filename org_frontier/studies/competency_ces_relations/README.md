# competency_ces_relations (FS-33)

Where the cause-effect structure of the platform triad (A = arbiter, P = worker, C = client) collapses as noise approaches 0.5, and what its
39 relations are made of. Direct follow-up to PR #1447 (`competency_ces_noise`), answering the first two items of its backlog.

- Hypotheses: `hypotheses.md` (commit 8b4130e5, the first commit on the branch, pushed before `study.py` existed).
- Run: `python -m org_frontier.studies.competency_ces_relations.study --compute --jobs 2` → `results/results.json`
  (18 noise levels × 8 form-gate cells; about 10 s). `--report` re-prints every table and verdict from `results.json`.
  `--extreme` is an exploratory run at four levels between 0.499999 and 0.499999999 (`results/extreme.json`).
  CI runs `--quick` (controls C1–C4 plus S+I+K AND at η = 0.45 and 0.499).
- Findings: `FINDINGS.md`. H1–H5, H9 and H10 supported; H6, H7 and H8 refuted.
- Backlog: `BACKLOG.md`.
- Post: `substack/experiments/2026-12-13-competency-ces-relations.md`.
- Environment note: the pinned box venv has a stub `graphillion`; `study.py` then enumerates overlapping distinction sets in pure Python
  (checked against #1447's 39 relations by control C1). With real graphillion, as in CI, PyPhi runs unmodified.
