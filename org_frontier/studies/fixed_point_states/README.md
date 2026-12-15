# fixed_point_states: is a triad integrated only at states it would stay in? (no; never at a state it cannot reach)

Is a mediator triad integrated (Φ > 0) only at states it would stay in? Exact IIT 4.0 Φ at all 8 states of 64 mediator
forms (η = 0.1, 0.2) and 256 forms with party memory (η = 0.1).

- `hypotheses.md`: pre-registered (commit 2ff68c37), pushed before any script.
- `run.py`: the scored run (`--write` saves `results/results.json`; `--quick` is the CI check).
- `posthoc.py`: post-hoc reachability analysis, `results/posthoc.json`.
- `FINDINGS.md`: H4 held; H1–H3 and H5–H8 refuted. Post hoc: 0 of 1,468 unreachable states integrate.

Post: `substack/experiments/2026-12-13-a-triad-only-holds-where-it-can-arrive.md`.
