# The shared flip against its own coin-off baseline

`shared_flip` compared its six-unit results to the five-unit baseline; `silent_unit` and `silent_gates` showed the two systems are not
like-for-like. Part A re-scores the (2,1) shared-flip results against each case's own e = 0 value (data already seen, no new
computation). Part B is new: quota pair (3,1), r = 0.1, e ∈ {0, 0.1, 0.3}, "and" and "or" (6 cases), predictions fixed first.

```
python org_frontier/studies/shared_flip_fair/run.py --quick   # CI: the three controls only, ~3 s
python org_frontier/studies/shared_flip_fair/run.py --write   # full run (controls, part A, part B), ~20 s
```

The CI quick check is narrower than the full run: it recomputes only the three controls (φ({L}) at e = 0 for "and" and "or", and the
shared-flip φ({S,P1,P2}) 0.2906019). The full run stops without scoring if any is off by more than 1e-6 (none was).

**This is the second pre-registration.** The first stopped on a mis-specified gate; see [FIRST_ATTEMPT.md](FIRST_ATTEMPT.md).

**Result.** Part A: against its own e = 0 baseline the (2,1) "and" top is unchanged by the shared flip (1.000000) and the "or" top rises
by 0.854569. Part B, (3,1): H1 and H2 refuted, H3–H7 supported. In (3,1) the shared flip raises the "and" top too, from 1.000000 (L alone)
to 1.854569 ({S,P1,P2,P3}); "or" does the same.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
