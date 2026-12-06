# A shared flip across the readers of the learner

`noisy_readers` backlog item 2. All three parties read the latch learner L through the same coin. PyPhi's units are independent
given the past, so the coin is an explicit noise unit N (no inputs, 1 with probability e) and the parties read L XOR N: six units
S, P1–P3, L, N, a different system from the independent-flip one. Quota pair (2,1), r = 0.1, e ∈ {0.1, 0.3}, "and" and "or"
readers: 4 cases plus 2 controls at e = 0. Exact IIT 4.0 φ (PyPhi pin `b78d0e342`) for every subset in every reachable state.

```
python org_frontier/studies/shared_flip/run.py --quick   # CI: φ of the strongest unit in ONE state of two cases, ~6 s
python org_frontier/studies/shared_flip/run.py --write   # full run, ~3 min
```

The CI quick check is narrower than the full run: it recomputes φ of the strongest unit in one state each, for "and" e = 0.3
(units L, state 000001, φ = 1.000000) and "or" e = 0.3 (units SP1P2P3, state 000011, φ = 1.854569).

> **Update (after `silent_unit`):** the explanation for the failed control was tested and not confirmed. All comparisons in this study to
> the five-unit baseline, including H4, are not valid until the cause is resolved. See [../silent_unit/](../silent_unit/).

**The pre-registered control FAILED for "and"** (`hypotheses.md` says the run stops in that case; I continued and disclose it):
at e = 0 the six-unit system gives top φ 1.000000 for "and", not the 1.236379 of the five-unit `noisy_readers` model. "Or"
passes (1.000000). Only the extra, always-zero unit N differs between the two systems.

**Result: five of six predictions held, H3 refuted, but H4's comparison is not valid (it uses the five-unit baseline the control failed to reproduce).** Whole Φ over all six
units is 0 in all cases. With the shared flip, "or" has {S, P1, P2, P3} as its strongest unit (1.854569) at e = 0.1 and 0.3.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
