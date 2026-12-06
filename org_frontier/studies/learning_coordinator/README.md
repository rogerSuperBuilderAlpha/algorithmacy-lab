# A coordinator that learns to trust

Five nodes: mediator S, parties P1–P3 (copy S), and a learner L. S applies quota q_c while L = 0 and q_t once L = 1.
**Latch**: L stays 1 once S and all three parties have been 1 together. **Last-step**: L is 1 only right after that.
Quota pairs (q_c, q_t) ∈ {(2,1), (3,1), (3,2), (1,3)}, r ∈ {0, 0.1}. Exact IIT 4.0 φ for every subset in every reachable
state (16 cases plus 3 controls).

```
python org_frontier/studies/learning_coordinator/run.py --quick   # CI: full-group φ in ONE state of two cases, ~15 s
python org_frontier/studies/learning_coordinator/run.py --write   # full run, ~7 min
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in the all-zero state for
(3,1) latch r = 0 and (2,1) latch r = 0.1 only.

**Result: LEARNER_STAYS_OUT.** Two of five predictions held. Whole Φ is 0 in all 8 r = 0 cases (both variants), and at
r = 0.1 it is tiny with a permanent memory (0.000826 to 0.022626) and larger with one-step memory only in two cases
(0.121090 for (3,1), 0.110083 for (3,2)). The learner joins the strongest unit in 2 of 16 cases.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
