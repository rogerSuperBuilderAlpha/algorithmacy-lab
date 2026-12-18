# theta_bracket

Explicit closed-form bounds on the threshold θ of #1526, and the sign of Φ as an inequality on P1 (the table's η-polynomial), on 10 fresh tables (n = 3, 4; f < ½; state 0…0), 300 points: 120 on a regular grid and 180 chosen from the formulas to lie within 0.002 to 0.00001 of θ. No table was used in #1512, #1517, #1520, #1524 or #1526. Predictions committed first (`hypotheses.md`, b1eb8aec2). Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** the bounds F < lo1 ≤ lo2 ≤ θ ≤ hi2 ≤ hi1 < ½ hold at all 300 points. P1 ≥ hi2 or P1 ≤ lo2 decides σ at 298 of 300 points (232 at level 1, whose bracket is at most 0.0037 wide); PyPhi's effect state agreed at 298/298, and in the 2 points inside the level-2 bracket (at most 2.4e-05 wide) σ = 1 iff P1 > θ held. All 180 boundary points flipped σ on the predicted side of θ, down to 1e-05 away. The sign of Φ followed "some set of voters, once cut, moves the hub's reading towards σ" at 300/300. The single-voter shortcut of #1524 and #1526 was wrong at 33 points that the prediction table listed in advance (H9). Tally 9 of 9 supported. `sia` equals the true minimum at 243 of 300 points; at the other 57, all negative, it is above it.

```
python -m org_frontier.studies.theta_bracket.study --quick
python -m org_frontier.studies.theta_bracket.study --compute --jobs 2
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-the-threshold-in-two-lines.md`](../../../substack/experiments/2026-12-13-the-threshold-in-two-lines.md).
