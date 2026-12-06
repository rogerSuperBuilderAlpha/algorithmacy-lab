# Parties that read the learner through different amounts of noise

Follow-up to `noisy_readers`: each of the three parties sees the learner L flipped with its own probability e_i (independently).
Quota pair (2,1), r = 0.1, "and" and "or" readers, 8 flip-chance patterns each (16 cases). Exact IIT 4.0 whole Φ (PyPhi pin `b78d0e342`),
the largest full-group φ over reachable states of the five units.

```
python org_frontier/studies/party_flips/run.py --quick   # CI: the two controls only (uniform e = 0.1), ~5 s
python org_frontier/studies/party_flips/run.py --write   # full run, ~1 min
```

The CI quick check is narrower than the full run: it recomputes only the two controls ("and" 0.0104311, "or" 0.0227622). The full run
stops without scoring if either is off by more than 1e-6 (it did not stop).

**Result: all six predictions held.** The order of parties does not matter ((0.3,0.1,0.1) and (0.1,0.1,0.3) agree to 1e-9). Mixed
patterns fall strictly between the matching uniform cases for the cases predicted. Post hoc: with two perfect readers, "and" gives
whole Φ exactly 0 and "or" gives 0.022785081, the same as with no noise at all.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
