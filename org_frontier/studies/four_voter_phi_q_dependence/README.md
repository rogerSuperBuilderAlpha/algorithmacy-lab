# four_voter_phi_q_dependence

Does the η at which the all-cuts minimum Φ changes sign (found at the left edge of each reachable window, the root of τ0 = f, in #1556 at one q per window) depend on q, including q just above q* where the hub's reading σ flips?

**Result:** no. In three windows (w01, w05, w21), at six q each from 0.05 to 0.499622 (four with σ = 0 across the bracket, two where σ flips to 1 inside it), a 14-step PyPhi bisection puts the crossing at the same place within 6.1e-7 and within 2e-7 of the left edge; Φ keeps its sign pattern across the σ flip (54 inner points as predicted) and only changes in size with q. `sia` equals the true minimum at 322 of 342 points and is above it (never below) at the 20 points with σ = 1. 6 of 6 hypotheses supported.

```
python -m org_frontier.studies.four_voter_phi_q_dependence.study --quick
python -m org_frontier.studies.four_voter_phi_q_dependence.study --compute --jobs 2
python -m org_frontier.studies.four_voter_phi_q_dependence.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (method and prediction tables), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-tightness-sign-change-does-not-move-with-q.md`](../../../substack/experiments/2026-12-14-tightness-sign-change-does-not-move-with-q.md).
