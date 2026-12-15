# platform_competency_four_node

Round 2 of the platform competency track (FS-29). Extends `platform_competency_triad` (#1407), with the noise
sweep (#1420) and client removals (#1421), in two directions:

1. **Four parties.** Add a second worker (W2) or a second client (C2) to the arbiter–worker–client triad, under an
   AND arbiter (all inputs on) and an XOR arbiter (odd number on).
2. **Other memory rules.** Compare Keeping Track as P' = A AND P (original) with P' = A OR P and P' = A XOR P.

```
python -m org_frontier.studies.platform_competency_four_node.run --quick           # controls + Part 2 + S+I four-node, ~3 s
python -m org_frontier.studies.platform_competency_four_node.run --jobs 2          # full run, every subset, ~6 s
python -m org_frontier.studies.platform_competency_four_node.run --jobs 2 --write  # also save results/results.json
```

`--jobs` is capped at 2. Files: `hypotheses.md` (pre-registered), `run.py`, `results/results.json`,
`FINDINGS.md`, `BACKLOG.md`. Post: `substack/experiments/2026-12-13-platform-competency-four-node.md`.

Headline: Keeping Track's zero gain under AND is a three-party coincidence of the AND memory rule. At four parties
it adds +0.204777, and on the triad the OR and XOR memory rules drop Φ to 0 under AND.
