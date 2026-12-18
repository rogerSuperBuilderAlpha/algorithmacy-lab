# theta_two_voters

Two parts. (1) A proof that the hub's threshold θ sits a smaller share of the way from F to ½ when p is smaller (ρθ rises with p), which makes #1543's η_sup = 0.2580725 for table X a proved supremum and gives Y an exact bound q > q_env(η). (2) Two voters: no table has a set-only point (proof plus an exact scan of all 16 tables), and exact PyPhi on the four non-dummy two-voter tables with f < ½ (144 points). Predictions and proofs committed first (`hypotheses.md`). PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** H1–H8: 8 of 8 supported. ρθ < c ln2/(1 + c ln2) < ln2/(1 + ln2) = 0.409384 strictly for every p < ½, q > 0. For two voters, "both singles away" always forces the pair away too; PyPhi found no set-only point at 144 points, AND all-away with Φ > 0 at 36/36, NOR positive at 33 points without being all-away, and `sia` equal to the true minimum at 144/144.

```
python -m org_frontier.studies.theta_two_voters.study --quick
python -m org_frontier.studies.theta_two_voters.study --compute --jobs 2
python -m org_frontier.studies.theta_two_voters.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (both proofs and the prediction table), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-the-limit-is-exact-and-two-voters-never-need-a-group.md`](../../../substack/experiments/2026-12-14-the-limit-is-exact-and-two-voters-never-need-a-group.md).
