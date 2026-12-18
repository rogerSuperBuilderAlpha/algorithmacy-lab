# O03 n=4 construct boundary: algorithmacy vs. directive management at n = 4

Exact IIT-4.0 PyPhi follow-up to Wave 1 (`org_frontier/studies/o03_construct_boundary/`), testing whether
irreducibly integrated coordination (`Φ_MIP > 0`, full 4-node core in `top_ties`) remains strictly distinct
from directive algorithmic management at `n = 4` across two organizational architectures:

- **Architecture A (152 systems):** 3 parties + 1 platform `(P1, P2, P3, S)`
- **Architecture B (124 systems):** 2 parties + 2 bidirectionally coupled mediators `(W, S1, S2, C)`

- Pre-registered hypotheses: [`hypotheses.md`](hypotheses.md)
- Findings and PyPhi upstream audit: [`FINDINGS.md`](FINDINGS.md)
- Next questions: [`BACKLOG.md`](BACKLOG.md)
- Reproduce full study (276 systems, ~291 s with `--jobs 2`):
  `python -m org_frontier.studies.o03_n4_nondirective_boundary.study --jobs 2 --write`
- Fast deterministic CI check (14 systems, ~23 s):
  `python -m org_frontier.studies.o03_n4_nondirective_boundary.study --quick --jobs 2`
