# Two relays with different flip rates, second pre-registration

Chain S → B1 → B2 → three parties, B1 flips with q1, B2 with q2 (OR3 r = 0, OR3 r = 0.1, MAJ3 r = 0.1). Tests the relation Φ2 = (1 − min q) × Φ1(max q) on rate pairs the earlier `unequal_relays` run never used: (0.15, 0.4), (0.4, 0.15), (0.02, 0.45), (0.45, 0.02). The earlier run was run and its outputs seen (`PRIOR_RUN.md`, hypotheses `aca6ce15`); it was not merged and is not re-scored. Controls come only from stored results of `noisy_relay`, `two_relays` and `delay_quorum`.

```
python org_frontier/studies/unequal_relays_v2/run.py --quick   # CI: full-group φ in ONE state of two cases, ~1 min
python org_frontier/studies/unequal_relays_v2/run.py --write   # full run, ~30 min (34 cases)
```

The CI quick check is narrower than the full run: it recomputes the full-group φ in the all-zero state only, for OR3 r = 0 at (0.15, 0.4) and (0.4, 0.15) (0.134148 both); it does not run the controls or the other cases.

**Result: four of five predictions held; H3 refuted.** The relation held in 12 of 12 new cases to 5e-16.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [PRIOR_RUN.md](PRIOR_RUN.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
