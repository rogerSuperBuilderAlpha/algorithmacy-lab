# Why is raw φ exactly the cut count in AND/AND and OR/OR?

`pairs_cut` found that raw φ equals the number of cut connections for every partition. Here the cause value and the effect value are
read separately for every partition, together with the two probabilities the derivation uses. Exact IIT 4.0.

```
python org_frontier/studies/cut_count_derivation/run.py --quick   # CI subset: k=3 control (about 3 s)
python org_frontier/studies/cut_count_derivation/run.py --write   # full run (about 1 minute)
```

**Result: H1, H2, H3, H4 all SUPPORTED** (H3 was first printed as REFUTED by a readout mistake of mine; see FINDINGS).
- Complete AND/AND (all ones) and OR/OR (all zeros), k = 2..5: for every partition (22, 150, 1061, 7896 each) the effect value, the cause
  value and the raw φ are each the cut count. The unpartitioned probability of the state is 1 and the partitioned one is 2^-count.
- Derivation (effect side): an input cut away becomes a fair coin, so a node with c cut inputs keeps the state with probability 2^-c;
  the product over nodes is 2^-count, and the value is log2(1 / 2^-count) = count.
- The same system in the other state (AND/AND all zeros, k = 2..4) matches the derivation's different formula for the effect value
  and never equals the cut count (all 22, 150 and 1061 partitions differ).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/first_run_output.txt](results/first_run_output.txt), [BACKLOG.md](BACKLOG.md).
