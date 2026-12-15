# weak_interactions

When is an interaction that points toward the hub's next move too weak to make Φ negative? Answer: exactly when no group of voters, taken together, moves the hub's reading toward that move; equivalently, when the all-noise corner is the highest (or lowest) point of the table's output chance over the box where voters' chances run from η to ½. Proved for single-minterm tables (NOR, AND) and for tables whose voters all push one way (increasing, decreasing, mixed), and tested with exact PyPhi at 932 points (two-voter NOR, 26 three-voter classes, eight four-voter tables, five five-voter tables incl. "at least 4 of 5"). Predictions and proofs committed first (`hypotheses.md`). PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** H1–H7: 6 of 7 supported, 1 refuted. The criterion predicted every negative sign (932/932), and unate tables behaved exactly as proved (492/492). H6 was refuted: of 472 "weak" points (interaction toward σ, no moving set) 432 are positive but 40 are exactly 0 (24 from a zero-slope tie, 16 from a cause-side zero on the three-voter all-or-none table). `sia` equals the true minimum at 783/932 points (all differences are at negative-Φ points).

```
python -m org_frontier.studies.weak_interactions.study --quick
python -m org_frontier.studies.weak_interactions.study --compute --jobs 2
python -m org_frontier.studies.weak_interactions.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (proofs and the prediction table), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-a-pull-toward-the-hubs-next-move-can-be-too-weak-to-matter.md`](../../../substack/experiments/2026-12-14-a-pull-toward-the-hubs-next-move-can-be-too-weak-to-matter.md).
