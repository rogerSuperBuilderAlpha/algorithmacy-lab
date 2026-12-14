# three_voter_sets

Can a voter set of two or more move the hub's reading toward σ when no single voter does, with only three voters? Settled from the set-gain formula (exact, all 256 three-voter tables) and confirmed with exact IIT 4.0 Φ on 1,171 points: all 26 three-voter classes (f < ½, no dummy input), 6 fresh four-voter tables, the four-voter AND, and 44 boundary points. Also: a three-number test for triples, and the positive side of #1533's screen. Predictions committed first (`hypotheses.md`, 352d53d7f). PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** yes, but only for two table classes. Exactly 8 of the 256 three-voter tables (two classes with f < ½) have a set-only window: **X** = 01101000 ("exactly one voter reads 1"), σ = 0, η in ((3 − √5)/4, 1/3] = (0.190983, 0.333333], where all three voters together move the reading (a pair joins in above η = 0.271286); and **Y** = 10010001 (ones at 000, 110, 111), σ = 1, η in ((7 − √33)/4, (3 − √5)/2] = (0.313859, 0.381966], where the pair {0, 1} does. PyPhi's sign followed the formula at all 1,171 points and in every one of the 10,997 voter-set classes; all 29 predicted three-voter set-only points were set-only, none of the other 792 three-voter points was. The all-voter cut moves the reading toward σ exactly when F < P1 < θ (164 points, 164 of 164). A triple moves the reading iff u²c + uB > A; when no single and no pair flips, B > 0 (35 of 35 in PyPhi, 8,552 of 8,552 over all four-voter tables on an η grid). The screen's positive side applies only to AND and its complement: 80 of 80 such points have Φ > 0 and every class value positive. Hypotheses H1–H11: 11 of 11 supported.

```
python -m org_frontier.studies.three_voter_sets.study --quick
python -m org_frontier.studies.three_voter_sets.study --compute --jobs 2
python -m org_frontier.studies.three_voter_sets.study --formulas
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-three-voters-can-still-need-a-group.md`](../../../substack/experiments/2026-12-13-three-voters-can-still-need-a-group.md).
