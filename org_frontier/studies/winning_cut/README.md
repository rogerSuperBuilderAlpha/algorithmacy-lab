# winning_cut

Which cut class wins, and when Φ turns negative, predicted from the rule table (with p, q, η) and tested on 22 fresh tables (n = 3, 4; f ≤ ½; state 0…0; 440 points) not used in #1512, #1517 or #1520. Predictions committed first (`hypotheses.md`, 4e167606f). Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** Φ is negative exactly when some voter, by its current vote, pulls the hub away from the hub's own predicted next output (440/440 points; 286 negative, 154 positive). This single-voter "push" test uses only the table and η, plus the hub's predicted state σ. The predicted winning cut was right at 286/286 negative points and, within the family of voter→hub cuts plus the cut of the hub's signal to all voters, at 440/440. The cause-only shortcut for positive points missed 1 of 154 (H7 refuted). Tally 9 of 10. `sia` equals the true minimum at 341 of 440 points; at the other 99 (all negative) it is above it.

```
python -m org_frontier.studies.winning_cut.study --quick
python -m org_frontier.studies.winning_cut.study --compute --jobs 2
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-which-cut-wins.md`](../../../substack/experiments/2026-12-13-which-cut-wins.md).
