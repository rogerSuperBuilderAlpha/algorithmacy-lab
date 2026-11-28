# Platforms that read each other

`multihoming_platforms` plus platform-to-platform reads: P1' = op(A1, A2, P2), P2' = op(A2, A3, P1), A1' = P1,
A3' = P2, shared party A2' = s(P1, P2). Platform rule AND/OR, shared-party rule AND/OR/XOR: 6 forms, each run
with and without the mutual reads (the no-mutual baseline reproduces the merged study as a control). Exact IIT
4.0 φ for every subset in every reachable state.

```
python org_frontier/studies/platforms_read_each_other/run.py --quick   # CI subset, ~15 s
python org_frontier/studies/platforms_read_each_other/run.py --write   # full run, ~35 s
```

**Result: H2 and H4 SUPPORTED, H1 and H3 REFUTED.** With mutual reads the matching AND/AND and OR/OR forms keep
whole Φ at 2.0 but the strongest unit shrinks to the two platforms plus the shared party, at φ = 6.0 (the
exclusive parties A1, A3 drop out). The mismatched forms no longer give 0: whole Φ is 0.415037. OR platforms
with an XOR shared party jump from 1.0 to 3.0 and become fully bound; AND/XOR stays at 0.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
