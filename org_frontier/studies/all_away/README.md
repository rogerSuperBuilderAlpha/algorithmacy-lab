# all_away

Is AND (with its complement) the only table where every single voter and every voter interaction point away from the hub's next move σ, for any number of voters? Proved by hand for every n and every η in (0, ½], checked by formulas on every table with up to four voters and on 201,072 five-voter tables, and tested with exact IIT 4.0 Φ on 7 structured five-voter tables (105 points). Predictions and proof committed first (`hypotheses.md`, 32cfc8ecc). PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** proved. If every Δ_j > 0 and every Δ_S ≥ 0 (σ = 0), the table is AND; the mirror case (σ = 1) gives its complement. The proof fixes one voter at 1, which leaves an all-away table on the other voters, and argues by induction; η ≤ ½ is needed only to rule out "AND or all-zero" at the last step, and for η > ½ the claim fails already with two voters ("both agree" qualifies). AND is all-away at every point of the model (σ = 0 always). Formula checks agreed everywhere. With five voters, PyPhi gave Φ > 0 and every voter-set class positive at all 15 AND points, and the class signs followed the set gains at all 3,255 classes. Tables close to AND were never all-away; adding one extra 1 to AND made Φ negative at all 45 points. Two other tables (at least 4 of 5; x0 x3 x4 (x1 or x2)) had Φ > 0 at all 30 points without being all-away, so all-away is enough for Φ > 0 but not needed. Hypotheses H1–H8: 8 of 8 supported.

```
python -m org_frontier.studies.all_away.study --quick
python -m org_frontier.studies.all_away.study --compute --jobs 2
python -m org_frontier.studies.all_away.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (with the proof), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-only-and-has-nothing-pushing.md`](../../../substack/experiments/2026-12-13-only-and-has-nothing-pushing.md).
