# exact_zeros

Why Φ is exactly 0 on some tables where #1547 predicted it positive, and which of the 80 labelled three-voter tables do it. Three explanations, each tested with exact PyPhi: (1) table 00011000 has two voters whose push at the all-noise corner is exactly 0 (and they are also flat on the cause side); (2) the three-voter all-or-none table has voters that can be flipped without changing the cause state's chance, a cause-side zero; (3) the four-voter all-or-none table has a unique cause state, so no zero; the rule is "zero exactly when the number of voters is odd" (tested at 3, 4, 5). An exact scan of all 80 tables finds exactly four that can give Φ = 0 (three relabellings of 00011000, and 10000001). Predictions and explanations committed first (`hypotheses.md`). PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** H1–H7: 6 of 7 supported, 1 refuted (H2 part (d): at 48 negative-Φ points some partitions cutting voters in the other direction are negative; no zero or positive result is affected). The sign of Φ (negative / zero / positive) was predicted correctly at 1,960 of 1,960 points (1,257 / 96 / 607). `sia` equals the true minimum at 1,563 of 1,960; all 397 differences are negative-Φ points.

```
python -m org_frontier.studies.exact_zeros.study --quick
python -m org_frontier.studies.exact_zeros.study --compute --jobs 2
python -m org_frontier.studies.exact_zeros.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (explanations and the prediction table), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-why-some-tight-systems-score-exactly-zero.md`](../../../substack/experiments/2026-12-14-why-some-tight-systems-score-exactly-zero.md).
