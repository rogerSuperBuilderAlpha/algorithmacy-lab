# Findings: disjoint read and answer sets

Hypotheses fixed in [hypotheses.md](hypotheses.md) before computing. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Controls passed: conjunctive triad
whole Φ 2.000000; four-party AND hub whole Φ 4.000000.

## Results

P' = AND (or OR) of the read set R; parties in the answered set T copy P, the rest keep their own state.

| form | R | T | loop R ∩ T | whole Φ | top φ | pooled top ties | reachable states |
|---|---|---|---|---:|---:|---|---:|
| F1 | 1,2,3 | 3,4,5 | {3} | 0 | 2.0 | PA3 | 10 |
| F2 | 1,2,3,4 | 2,3,4,5 | {2,3,4} | 0 | 3.0 | PA2A3A4 | 6 |
| F3 | 1–5 | 1–5 | {1–5} | 5.0 | 5.0 | PA1A2A3A4A5 | 4 |
| F4 | 1,2 | 3,4,5 | none | 0 | 1.0 | A1, A2 | 8 |
| F5 | 1–5 | 1–4 | {1,2,3,4} | 0 | 4.0 | PA1A2A3A4 | 6 |
| F6 | 1–4 | 1–5 | {1,2,3,4} | 0 | 4.0 | PA1A2A3A4 | 4 |
| F7 | 1,2,3 | 1–5 | {1,2,3} | 0 | 3.0 | PA1A2A3 | 4 |
| F8 | 4,5 | 1–5 | {4,5} | 0 | 2.0 | PA4, PA5, PA4A5 | 4 |
| F3-OR | 1–5 | 1–5 | {1–5} | 5.0 | 5.0 | PA1A2A3A4A5 | 4 |

## Hypotheses

- H1 (whole Φ > 0 only in F3 and F3-OR, and equal to 5.0): **SUPPORTED**.
- H2 (loop size ≥ 3, forms F2, F5, F6, F7: top φ = loop size, and the one top tie is P plus the loop):
  **SUPPORTED**.
- H3 (loop size 1 or 2, F1 and F8: top φ 2.0, every tie is P plus a non-empty part of the loop, F1's tie
  exactly PA3): **SUPPORTED**.
- H4 (no loop, F4: P in no top tie, top φ 1.0): **SUPPORTED**.

## Reading

The `who_hears_back` rule held on every form here. In F5, P reads A5 but does not answer it; in F6 and F7 it
answers parties it does not read. Neither kind ever joins the top unit. F1 has an overlap of one party that is
not the first in either set, and the result is the same as an overlap of A1. The top φ follows the loop size
exactly as before: 2.0 for a loop of 1 or 2 parties, then 3.0, 4.0, 5.0 for 3, 4, 5.

## Post hoc (not pre-registered)

- The reachable-state counts are small (4 to 10 of 64), because all answered parties copy P, so their
  states are tied together after one step. Whole Φ is therefore a maximum over few states in these forms.
- In F4, the top units are the two parties that read-only and keep their own state (A1, A2), not P and not the
  followers.

## Limits

Binary, deterministic, synchronous; one platform; same rule (AND or OR) at P; nine forms of the 1,024
possible (R, T) pairs (32 × 32 subsets), so this is a spot check of the law, not a census.

## Reproduce

```sh
python org_frontier/studies/disjoint_read_answer/run.py --quick
python org_frontier/studies/disjoint_read_answer/run.py --write   # ~2 min; rewrites results/results.json
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` or stored in `results/results.json`. No human review is claimed.
