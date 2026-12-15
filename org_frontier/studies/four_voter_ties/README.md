# four_voter_ties

Why 20 four-voter classes (203 labelled tables) give Φ = 0 only at η = 0.25 or 0.40 (#1554): every tie is a root of an integer polynomial in η, and over all 25,988 four-voter tables those polynomials have rational roots in (0, ½) only at **1/6, 1/5, 1/4, 1/3, 3/8, 2/5, 5/12**. An exact scan at all 244 rationals a/b < ½ with b ≤ 40 finds isolated zero candidates only at 1/6, 1/4, 1/3 and 2/5 (2, 15, 53 and 5 classes). The 20 accidental classes are the 15 at 1/4 and the 5 at 2/5. The 0.01 grid hid 55 more classes (2 at 1/6, 53 at 1/3). 175 PyPhi points: Φ = 0 at all 94 predicted zeros (including all 55 new classes) and at none of the 81 others. Predictions committed first (`hypotheses.md`). PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** H1–H7: 5 of 7 supported; **H2 and H3 refuted** at one point (three exactly tied lowest-T states; PyPhi took another one than the lowest; Φ unaffected). `sia` equals the true minimum at 167 of 175 points (all 8 differences are negative-Φ points).

```
python -m org_frontier.studies.four_voter_ties.study --quick
python -m org_frontier.studies.four_voter_ties.study --compute --jobs 2
python -m org_frontier.studies.four_voter_ties.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (the explanation, the numbers and the prediction table), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-why-some-four-voter-rules-tie-only-at-one-quarter-and-two-fifths.md`](../../../substack/experiments/2026-12-14-why-some-four-voter-rules-tie-only-at-one-quarter-and-two-fifths.md).
