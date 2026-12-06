# The cause half of "raw φ is the cut count"

`cut_count_derivation` derived the effect half and left the cause half unexplained. Here the PyPhi source (`b78d0e342`) is read for how the cause value is built, the
reading is turned into predictions, and the repertoire values are checked partition by partition. Exact IIT 4.0.

```
python org_frontier/studies/cause_side_derivation/run.py --quick       # CI subset: k=3 control (about 2 s)
python org_frontier/studies/cause_side_derivation/run.py --write       # main run (about 40 s)
python org_frontier/studies/cause_side_derivation/post_hoc.py --write  # post hoc check (about 5 s)
```

**Result: H1 and H4 SUPPORTED; H2 and H3 REFUTED.**
- Reading the source: the whole-system cause value uses the *forward* probability that the current state follows the specified cause state (not a Bayesian "which past caused this").
  In AND/AND all-ones and OR/OR all-zeros (k = 2..5) that probability is 1.0 unpartitioned and 2^-count partitioned in every partition, so the cause half equals the count for the
  same reason as the effect half (H1).
- Elsewhere the cause value differs from the effect value (H2, H3 refuted): in AND/AND all-zeros, cause = effect in only 3 of 22, 19 of 150 and 130 of 1061 partitions; in
  OR/OR all-ones, 1, 4 and 14. Post hoc: the cause value is the effect-style log-ratio times a *selectivity* that is exactly 1 in the matched systems and 0.25, 1/11, 1/26 (k = 2, 3, 4) in the others.
- The partitioned cause probability matches the column (inputs) formula in every partition of every system, including OR/OR all-ones, where the specified cause state is not the current state (1, 1, 0, ...).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/), [post_hoc.py](post_hoc.py), [BACKLOG.md](BACKLOG.md).
