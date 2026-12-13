# competency_ces_noise

The cause-effect structure (distinctions and relations) of the 16 platform competency forms, swept across six
noise levels (η = 0.01 to 0.4), compared with system Φ. Follow-up to PR #1427 (`competency_ces`, η = 0.1 only).

- Hypotheses: `hypotheses.md` (commit b850bd28, pushed before `run.py` existed).
- Run: `python -m org_frontier.studies.competency_ces_noise.run --write` → `results/results.json`
  (about 5 s on an idle machine, about 3 min on a heavily loaded one). CI runs `--quick` (four integrated
  forms at η = 0.1 and 0.4).
- Findings: `FINDINGS.md`. H1–H7 supported; H8 refuted (0.0018 short, at η = 0.4).
- Backlog: `BACKLOG.md`.
- Post: `substack/experiments/2026-12-13-the-structure-gap-survives-the-noise.md`.
