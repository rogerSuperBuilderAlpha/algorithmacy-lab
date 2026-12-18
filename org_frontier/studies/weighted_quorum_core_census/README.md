# Complete weighted-quorum core census (n = 3, 4; O01)

Complete exact IIT 4.0 census of all 12 complement-distinct non-dummy monotone weighted-quorum classes
for `n = 3` (3 classes) and `n = 4` (9 classes) across 9 input-noise rates
`η ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45, 0.5}` (108 cases).

- Pre-registration: [`hypotheses.md`](hypotheses.md) (commit `d4dae5789`)
- Results and verdicts: [`FINDINGS.md`](FINDINGS.md) (C1/C2 pass; H1, H2, H3 supported; H4, H5, H6 refuted)
- Next questions: [`BACKLOG.md`](BACKLOG.md)
- Data: [`results/results.json`](results/results.json), [`results/run_output.txt`](results/run_output.txt)

```sh
python -m org_frontier.studies.weighted_quorum_core_census.study --quick --jobs 2
python -m org_frontier.studies.weighted_quorum_core_census.study --write --jobs 2
```
