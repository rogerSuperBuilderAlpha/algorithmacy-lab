# two_clause_three_nodes: the two-list rule for a state's pair set does not fully carry over to three-node networks

Follow-up to `why_five_shapes`. The two-clause rule that reads a state's determining pair set from its tied cause states was pre-registered on the three-node networks of `three_node_state_patterns` (whose stored results had verdicts only). This run also stores the tie tables.

```
python org_frontier/studies/two_clause_three_nodes/run.py --write --jobs 2
python org_frontier/studies/two_clause_three_nodes/score.py
python org_frontier/studies/two_clause_three_nodes/posthoc.py
```

**Result: H1 and H4–H7 held; H2 and H3 refuted.** On 502 in-scope states, the cheapest choices are the support-minimal strings (502 of 502) and the feature graphs are only empty, one pair, or two pairs sharing a node (502 of 502). The two union lists are disjoint in 454 of 502, not all. The two-clause rule matches the true feature set in 455 of 502: all 454 disjoint states, and 1 of the 48 overlapping states. In the other 47, each list has two parties and they share one, and the true feature is the single pair of the two unshared parties.

Disclosure: `run.py` was patched after the hypotheses commit (`84abc1fd`) to fix a `frozenset` intersection crash in the overlap clause; the registered rule was not changed. The scored run used the patched runner.

Files: [hypotheses.md](hypotheses.md) (commit `f8e466ba`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [posthoc.py](posthoc.py), [BACKLOG.md](BACKLOG.md).
