# set_flips

When does a set of two or more voters move the hub's reading toward σ although every single voter pushes the other way? This study gives the inequality, tests it against exact IIT 4.0 Φ on 13 fresh four-voter tables (f < ½, no dummy input, state 0…0), 278 points: 234 on a regular grid and 44 chosen from the formulas to lie 5e-05 and 2e-04 either side of the point where a voter pair starts to flip the sign. No table was used in #1512, #1517, #1520, #1524, #1526 or #1530. Predictions committed first (`hypotheses.md`, d175b8e9a). Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** with u = ½ − η and Δ_S the mixed difference of the table over the voter set S (averaged over the other voters read through noise η), a pair {j, k} whose single voters both push away from σ moves the reading toward σ iff **(½ − η) s Δ_jk > −s (Δ_j + Δ_k)**; for a general set K it is **Σ over non-empty S in K of (½ − η)^|S| s Δ_S > 0**. At all 4,170 voter-set classes (15 per point) PyPhi's per-class effect value was negative exactly when that sum was positive; the pair inequality held on all 1,119 pairs tested (45 flip). A set moves the reading while no single voter does at 56 of the 278 points (56 of the 179 negative points), all on 7 of the 13 tables; at those 56 the single-voter rule of #1524/#1526/#1530 gives the wrong sign and the voter-set rule the right one. In 34 of them a pair is the smallest flipping set, in 22 a triple. If no interaction term points toward σ the single-voter rule is exact (6 of 6 points, D tables only: nearly every table has such a term). Hypotheses H1–H10: 10 of 10 supported.

```
python -m org_frontier.studies.set_flips.study --quick
python -m org_frontier.studies.set_flips.study --compute --jobs 2
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-when-a-group-moves-what-no-voter-does.md`](../../../substack/experiments/2026-12-13-when-a-group-moves-what-no-voter-does.md).
