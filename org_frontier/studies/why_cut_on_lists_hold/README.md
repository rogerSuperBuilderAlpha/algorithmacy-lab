# Why is the previous-state list unchanged at some on-states after the incoming-only cut?

`why_l0_cause_still_matches` backlog item 3, leftover from `why_incoming_zero_cause` H4. The 32-slot cause repertoire is unchanged by the incoming-only cut at 01111 and 11111 in each "and" network, and it changes everywhere else. This study asks whether the list stays the same exactly when the after-the-cut mass on previous on-states is 1.0, because the on-rows themselves do not change.

```
python org_frontier/studies/why_cut_on_lists_hold/run.py --quick   # CI: stored φ, MIP, incoming φ = 0 at 00001, and the published off-score at 00000, ~5 s
python org_frontier/studies/why_cut_on_lists_hold/run.py --write   # all reachable L = 1 states of six networks, ~5 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0) only.

**Result: H1–H3 all held.** Every on-row of the next-state table is unchanged by the incoming-only cut. The previous-state list is unchanged exactly at the states whose after-the-cut mass on previous on-states is 1.0, which are 01111 and 11111 in each "and" network. In "or", that after-the-cut mass is never 1.0, and every list changes.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
