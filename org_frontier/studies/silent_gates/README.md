# Which wirings of an always-off unit lower φ?

Follow-up to `silent_unit` (its backlog item 4). Same subgroup {S, P1, P2}, "and" readers, quota pair (2,1), r = 0.1, L = 1. A
sixth unit Z is always 0 and enters the parties through a gate: P' = S AND f(L, Z) with f = `L OR Z`, `L AND NOT Z`,
`L XOR Z`, or `L` (Z not wired in). With Z = 0 all four give the same visible dynamics; only the wiring differs.

```
python org_frontier/studies/silent_gates/run.py --quick   # CI: the two controls and the XOR gate, ~4 s
python org_frontier/studies/silent_gates/run.py --write   # full run (4 gates), ~5 s
```

The CI quick check is narrower than the full run: it recomputes the two controls (REF 1.2363795, WIRE 0.2906019) and the XOR gate
(0.2906019). The full run stops without scoring if either control is off by more than 1e-6 (it did not stop).

**Result: H1–H4 supported, H5 refuted.** OR and IGNORE give 1.2363795 (unchanged). ANDNOT gives 0.2863235 and XOR gives
0.2906019, the same as the shared-flip system. So an always-off unit lowers φ when the parties' output depends on it at the state
studied (L = 1), and does not when it cannot matter. H5 (order XOR < ANDNOT) is refuted: ANDNOT is slightly lower than XOR.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
