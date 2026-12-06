# Fresh test of the 3k − 2 core-to-whole ratio at five answer values

The mediator + three parties median hub of `alphabet_ladder_hub`, now with k = 5 answer values.
Exact IIT 4.0 on the multivalued overlay `third_party/pyphi_iit4_mv`. The maximal complex is
computed at every whole-Φ state, the procedure that found the ratio 10 at k = 4.

```
python org_frontier/studies/median_ratio_k5/run.py --quick     # CI subset: the k=2,3,4 controls
python org_frontier/studies/median_ratio_k5/run.py --write     # pre-registered run
```

Hypotheses are fixed in [hypotheses.md](hypotheses.md) and were pushed in `2547f9fc` before any
k = 5 value was computed. Findings are in [FINDINGS.md](FINDINGS.md). The best-core-to-whole ratio
is 13 at every noisy rate, matching 3k − 2. All five predictions held.
