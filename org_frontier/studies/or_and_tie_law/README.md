# or_and_tie_law

Tests whether the OR/AND near-tie pattern of #1371 holds as a law at 4 parties (OR and AND,
η 0.1/0.2) and at 5 parties, η = 0.1. The pattern: 2^n − 1 near-ties, raw φ m times the
one-party cut, and the reported φ n times it.

- `hypotheses.md`: pre-registration (commit `0415c852`)
- `run.py`: scored run (`--write` saves `results/results.json`; `--quick` runs the control and the 4-party cases, for CI)
- `FINDINGS.md`: results
- `BACKLOG.md`: next runs

Plain-language post: `substack/experiments/2026-12-07-the-tie-pattern-is-a-rule.md`.
