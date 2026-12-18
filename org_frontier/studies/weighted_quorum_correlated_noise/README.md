# weighted_quorum_correlated_noise

Wave 2 follow-up to `weighted_quorum_core_census` (PR #1570) and `quorum_correlated_errors`.
Sweeps shared-error correlation `ρ ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` at `η ∈ {0.10, 0.20, 0.40}` across all 12 complement-distinct non-dummy monotone weighted-quorum classes for `n ∈ {3, 4}` (180 cells, exact IIT 4.0 via PyPhi pin `b78d0e342`).

- Pre-registered hypotheses (Commit 1, `802d13a2`): [`hypotheses.md`](hypotheses.md)
- Main findings and PyPhi upstream audit: [`FINDINGS.md`](FINDINGS.md)
- Open follow-ups: [`BACKLOG.md`](BACKLOG.md)
- Data: [`results/results.json`](results/results.json), [`results/summary.csv`](results/summary.csv), [`results/run_output.txt`](results/run_output.txt), [`results/pyphi_audit.json`](results/pyphi_audit.json)

## Quick CI Check

```sh
python -m org_frontier.studies.weighted_quorum_correlated_noise.study --quick --jobs 2
```
