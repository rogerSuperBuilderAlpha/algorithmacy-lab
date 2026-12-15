# reachability_holdout: does "a triad is integrated only at a state some state leads to" hold on new forms? (yes; the two guesses about crowding do not)

Pre-registered out-of-sample test of the post-hoc reachability rule from `fixed_point_states` (PR #1436). Exact IIT 4.0 Φ
at every state of 1,024 three-node forms with asymmetric parties (8,192 cells) and 512 four-node forms (8,192 cells), η = 0.1.

- `hypotheses.md`: pre-registered (commit 460c1574), pushed before any script.
- `run.py`: the scored run (`--write` saves `results/part_a.csv`, `results/part_b.csv`; `--quick` is the CI check).
- `score.py`: scores H1–H6 from the saved CSVs (`results/score_output.txt`).
- `posthoc.py`: post-hoc descriptives (`results/posthoc_output.txt`).
- `FINDINGS.md`: H1, H2, H3, H6 supported; H4, H5 refuted. 0 of 9,551 unreachable cells integrate.

Post: `substack/experiments/2026-12-13-reachable-is-needed-but-not-enough.md`.
