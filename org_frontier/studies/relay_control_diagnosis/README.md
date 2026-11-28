# Why did three_relays fail its control? A diagnosis

`three_relays` stopped on its control: OR3 whole Φ was 2.000000 (r = 0) and 1.458000 (r = 0.1) with the relays never flipping, where the
control expected 1.0 and 0.729 ("`delay_quorum` d = 3"). Exactly twice, while MAJ3 matched. This study decides between a wrong expectation and a
factor-2 bug, by code inspection plus a hand-checkable case, without re-scoring the original run.

```
python org_frontier/studies/relay_control_diagnosis/run.py --quick   # CI: inspection items and the one-relay all-zero state, ~10 s
python org_frontier/studies/relay_control_diagnosis/run.py --write   # full run, ~15 min (a full search of 61,888 cuts at three relays)
```

The CI quick check is narrower than the full run: it recomputes only the inspection items (the rows `delay_quorum` has, and that the two
TPM builders agree) and φ at one relay in the all-zero state (1.000000). The full run stops without scoring if the control (stored
`delay_quorum` values) is off by more than 1e-6 (it was not).

**Verdict: wrong control expectation.** H1–H4 supported, H5 refuted. `delay_quorum` has rows for d = 0, 1, 2 only. `three_relays`' code
agrees with it everywhere it has data (6 of 6). At three relays `delay_quorum`'s own builder gives φ = 2.0 at the all-zero state, and a full
search over all 61,888 cuts finds the same φ as PyPhi's `sia`. The hand-checkable link count (H5) was wrong: the cut matrices have 6, 9 and 26
ones, not 1, 1 and 2.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
