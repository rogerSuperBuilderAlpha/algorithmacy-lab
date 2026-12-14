# four_voter_phi_crossing

In #1549's 12 windows where the hub's own next reading σ can match a four-voter-only point, at which η does the all-cuts minimum Φ change sign? Is it the window's left edge, the root of τ0 = f?

**Result:** yes. At 36 cells (12 windows × orientation a at p = 0.05 and 0.3, orientation b at p = 0.05) a 16-step PyPhi bisection puts the sign change within 4.2e-8 of the left edge, inside a bracket at most 1.5e-7 wide; it is the same for p = 0.05 and 0.3 and for both orientations. On a 144-point scan (η = 0.04 to 0.48, 12 per window) Φ is negative exactly when the formula lists a negative class (66 negative, 78 positive). `sia` equals the true minimum at 760 of 792 points, is above at 30 and below at 2 (both w11). 6 of 6 hypotheses supported.

```
python -m org_frontier.studies.four_voter_phi_crossing.study --quick
python -m org_frontier.studies.four_voter_phi_crossing.study --compute --jobs 2
python -m org_frontier.studies.four_voter_phi_crossing.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (method and prediction tables), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-where-tightness-crosses-zero.md`](../../../substack/experiments/2026-12-14-where-tightness-crosses-zero.md).
