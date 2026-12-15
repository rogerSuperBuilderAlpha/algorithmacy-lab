# five_party_high_noise_swap (FS-38)

Does the weighted five-voter hub (2,1,1,1,1) swap its best state at high noise, as (2,1,1) does at η ≈ 0.228, and does a joint cut of
all four light voters appear? Follow-up to #1452 `five_party_weight_tie`, backlog item 1. Pinned PyPhi `b78d0e342`, at most 2 workers.

- `hypotheses.md` — pre-registered (`c4809214`)
- `study.py` — `python -m org_frontier.studies.five_party_high_noise_swap.study --quick` (CI: C1 + C3, ~35 s);
  `python -m org_frontier.studies.five_party_high_noise_swap.study --jobs 2 --write` (full, ~11 min with 2 workers)
- `census.py` — copied unchanged from #1452
- `results/` — `run_output.txt`, `results.json`
- `FINDINGS.md` — no swap of the (2,1,1) kind, no joint four-light cut; the only state change is q2 going negative at η = 0.40
