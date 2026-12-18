# light_voter_predicate — findings

Exact IIT 4.0 Φ of the all-off state, PyPhi pin `b78d0e342`. Hypotheses, census and predicate were
committed first (`2a2988c6`, `hypotheses.md`). Scored output: `results/eta0.1.log` and
`results/eta0.2.log` (all 48 rules at each noise level, scored once, first run); `results/summarize.py`
collects them into `results/results.json`. C1 passed: (2,1,1) q3 at η = 0.1 gives Φ = 0.016637715.

**Scores: H1 supported, H2 refuted, H3 supported (2 of 3), identical at η = 0.1 and η = 0.2.**

The 48 rules are every distinct 5-party weighted threshold rule with weights 1–3 in which every party
matters, less OR and AND. The predicate flagged 8.

## H1 — flagged rules fail: SUPPORTED

All 8 flagged rules have exact Φ above the naive value, at both noise levels (gap above 1e-6 in 16 of
16 runs). The ratio exact Φ / naive Φ is 1.556 to 2.104.

| weights | quota | η = 0.1 exact Φ | η = 0.1 naive Φ | ratio | η = 0.2 exact Φ | η = 0.2 naive Φ | ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| (2,2,2,1,1) | 3 | 0.030334328 | 0.018939127 | 1.602 | 0.034388195 | 0.020252278 | 1.698 |
| (2,2,2,1,1) | 5 | 0.001156904 | 0.000741685 | 1.560 | 0.002899946 | 0.001770851 | 1.638 |
| (2,2,2,1,1) | 7 | 0.000027867 | 0.000017913 | 1.556 | 0.000155457 | 0.000095608 | 1.626 |
| (3,2,2,1,1) | 3 | 0.023051652 | 0.014520992 | 1.587 | 0.025976240 | 0.015488397 | 1.677 |
| (3,3,1,1,1) | 4 | 0.016667284 | 0.008685760 | 1.919 | 0.019402577 | 0.009220982 | 2.104 |
| (3,3,1,1,1) | 7 | 0.000349615 | 0.000187278 | 1.867 | 0.000900444 | 0.000444941 | 2.024 |
| (3,3,2,1,1) | 3 | 0.013476549 | 0.008572063 | 1.572 | 0.015045415 | 0.009101382 | 1.653 |
| (3,3,2,1,1) | 6 | 0.000812065 | 0.000521083 | 1.558 | 0.002027667 | 0.001241302 | 1.634 |

## H2 — unflagged rules match: REFUTED

At each noise level, 36 of the 40 unflagged rules match the naive value (largest gap 9.541e-17 across
the 72 matching runs). Four unflagged rules fail, at both noise levels:

| weights | quota | η = 0.1 exact Φ | η = 0.1 naive Φ | ratio | η = 0.2 exact Φ | η = 0.2 naive Φ | ratio | weakest cut (same at both η) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| (2,2,1,1,1) | 3 | 0.018781457 | 0.010205844 | 1.840 | 0.022118208 | 0.011588904 | 1.909 | {S,P1,P2,P3} / {P4} / {P5} |
| (3,1,1,1,1) | 4 | 0.006117845 | 0.002703312 | 2.263 | 0.007625923 | 0.002999026 | 2.543 | {S,P1,P2} / {P3} / {P4} / {P5} |
| (3,2,1,1,1) | 4 | 0.011326470 | 0.004030244 | 2.810 | 0.015018717 | 0.005255001 | 2.858 | {S,P1,P2} / {P3} / {P4} / {P5} |
| (3,2,2,1,1) | 6 | 0.000846097 | 0.000471528 | 1.794 | 0.002212831 | 0.001197859 | 1.847 | {S,P1,P2,P3} / {P4} / {P5} |

The predicate is therefore too narrow, not wrong in direction: it caught all 8 failures it named but
missed 4. In (3,2,1,1,1) q4 and (3,2,2,1,1) q6 the weakest cut isolates exactly the light voters, yet
a winning coalition holds two of them, so the predicate said "no failure". In (2,2,1,1,1) q3 the
lightest-by-swings set is P3, P4, P5 but the cut isolates only P4 and P5. In (3,1,1,1,1) q4 the lightest
set is P2–P5 (the four weight-1 voters) but the cut keeps P2 with S and P1.

## H3 — the cut: SUPPORTED

In all 16 flagged runs the weakest cut has one part holding S and every non-light party, and each light
voter alone in its own part (3-part cuts for the two-light rules, 4-part for (3,3,1,1,1)).

## What this means

Across all 12 failing rules (8 flagged, 4 unflagged) the weakest cut is a 3- or 4-part cut that keeps S
with the heavier voters and puts at least two light voters in their own parts; on every rule that
matches, the weakest cut is a single-voter cut. So the rule "light voters matter only by joining a heavy
one, and one is enough" picks out most failures on five parties but not all. The failing set at 5
parties is 12 of 48 rules (25%).

## Limits

Five parties, weights 1–3, all-off state, two noise levels, one noise model. The predicate and the
four misses are descriptive; no refined predicate or closed form for the many-part cut is tested here.
`run.py --quick` (the CI check) runs C1 under PyPhi and re-checks the committed scored rows (naive
values recomputed, flags recomputed, counts above); it does not rerun the 96 PyPhi scores (about 40
minutes). `run.py` was edited after the scored run only to add `--quick` and drop an unused
`--write` option; scoring code is unchanged.
