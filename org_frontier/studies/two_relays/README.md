# Two noisy relays

Chain S → B1 → B2 → three parties, each relay flips its input with probability q ∈ {0.1, 0.2}. OR3 and MAJ3
at r ∈ {0, 0.1}. Exact IIT 4.0 φ for every subset in every reachable state; one-relay comparison at
q_eq = 2q(1 − q).

```
python org_frontier/studies/two_relays/run.py --quick   # CI: full-group φ in the strongest state of two cases, ~1 min
python org_frontier/studies/two_relays/run.py --write   # full run, ~35 min
```

**Result: SECOND_RELAY_COSTS_ONE_MINUS_Q.** Two relays are not one relay at the combined flip rate (H3
refuted). After the run: two-relay whole Φ = (1 − q) × one-relay whole Φ in all six cells (OR3 r = 0 0.763197
→ 0.686877, 0.542458 → 0.433966; MAJ3 r = 0.1 0.021854 and 0.017268 = 0.81 and 0.64 × 0.026981).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
