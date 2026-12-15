# set_only_reach

Where in (p, q, η) are #1538's two three-voter set-only tables (X = 01101000 and Y = 10010001) reachable with the right hub reading σ, and why does σ = 0 stop X early? Closed form derived and registered first (`hypotheses.md`, `3fcc95b28`), then tested with exact IIT 4.0 Φ at 82 points on both sides of the boundary. PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** σ = 1 iff c(q) < c* = h0(P1, F)/(1 − 2 P1), a threshold in q. X is set-only with σ = 0 for q < q*(p, η), only below η = 0.2580725 (a supremum reached as p → ½, q → 0); Y is set-only with σ = 1 for q > q*(p, η), q* rising from 0.3201 to 0.4898 across its whole window. The reason σ = 0 stops X: set-only needs P1 between F and the hub's threshold θ, and θ is never more than ln2/(1 + ln2) = 0.409 of the way from F to ½, while P1 passes that point at η = 0.2581. Hypotheses H1–H7: 7 of 7 supported. 35 of 35 in-region points were set-only in PyPhi; 35 of 35 points just outside, and 12 of 12 beyond 0.2581, were not.

```
python -m org_frontier.studies.set_only_reach.study --quick
python -m org_frontier.studies.set_only_reach.study --compute --jobs 2
python -m org_frontier.studies.set_only_reach.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (derivation and prediction table), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-where-only-a-group-moves-the-hub.md`](../../../substack/experiments/2026-12-14-where-only-a-group-moves-the-hub.md).
