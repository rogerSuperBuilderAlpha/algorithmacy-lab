# four_voter_zeros

An exact scan of all 65,536 four-voter labellings for the two ties that give Φ = 0 (#1550): a gain that is exactly 0, and a voter set that is flat at the cause state. Of the 25,988 tables with f < ½ and no dummy voter, 993 labelled tables (**62 classes** under voter relabelling) can give Φ = 0: 28 classes with both ties, 22 effect side only, 12 cause side only. One representative per class was run through exact PyPhi at 292 points: Φ = 0 at all 249 predicted zeros (every class), and negative at the 43 other points. Predictions committed first (`hypotheses.md`). PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** H1–H7: 7 of 7 supported. `sia` equals the true minimum at 287 of 292 points (all 5 differences are negative-Φ points).

```
python -m org_frontier.studies.four_voter_zeros.study --quick
python -m org_frontier.studies.four_voter_zeros.study --compute --jobs 2
python -m org_frontier.studies.four_voter_zeros.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (the scan results and the prediction table), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-sixty-two-four-voter-rules-can-score-exactly-zero.md`](../../../substack/experiments/2026-12-14-sixty-two-four-voter-rules-can-score-exactly-zero.md).
