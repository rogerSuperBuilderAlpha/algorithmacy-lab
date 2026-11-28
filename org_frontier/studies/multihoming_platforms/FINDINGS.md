# Findings: multi-homing platforms

Hypotheses fixed in [hypotheses.md](hypotheses.md) before computing. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Controls passed: conjunctive triad
whole Φ 2.000000; single AND platform with two answered parties top φ 2.000000.

## Whole Φ (largest full five-node φ over reachable states)

| platform rule \ shared-party rule | AND | OR | XOR | P1 only | keep |
|---|---:|---:|---:|---:|---:|
| AND | 2.0 | 0 | 0 | 0 | 0 |
| OR | 0 | 2.0 | 1.0 | 0 | 0 |

Top φ over all subsets is 2.0 in all 10 forms. Reachable states: 16 in eight forms, 20 in the two "keep"
forms.

## Top units (pooled over the states that attain the top value)

- AND/AND and OR/OR: 10 subsets tie, from P1A1 up to the full group P1P2A1A2A3 (the full group is in the
  top ties).
- AND/OR, AND/XOR, OR/AND, OR/XOR: six subsets: P1A1, P1A2, P2A2, P2A3, P1A1A2, P2A2A3. The shared party A2
  joins each platform's unit separately; no unit contains both platforms.
- P1-only (both platform rules): P1A1, P1A2, P2A3, P1A1A2. P2 never binds with A2.
- keep (both platform rules): P1A1 and P2A3 only; A2 is in no top unit.

## Hypotheses

- H1 ((AND, AND) whole Φ 2.0, full group in top ties): **SUPPORTED**.
- H2 ((OR, OR) same): **SUPPORTED**.
- H3 (P1-only: whole 0, top 2.0, pooled ties exactly P1A1A2 and P2A3): **REFUTED**. Whole 0 and top 2.0 held;
  the pooled tie set also contains P1A1 and P1A2 (they tie with P1A1A2 at 2.0 in some states).
- H4 (keep: whole 0, top 2.0, ties exactly P1A1 and P2A3, A2 in none): **SUPPORTED**.
- H5 (XOR: whole Φ ≥ 1.0 for both platform rules): **REFUTED**. OR/XOR is 1.0; AND/XOR is 0.
- H6 (mixed AND/OR and OR/AND: whole 0): **SUPPORTED**.

## Post hoc (not pre-registered)

- The only forms with positive whole Φ are the ones where the shared party uses the platforms' own rule, plus
  OR/XOR. The AND/XOR and OR/XOR difference is the one asymmetry between the AND and OR platforms found in
  this panel.
- The "keep" forms have 20 reachable states, against 16 elsewhere, but the top units are the same two units
  P1A1 and P2A3 in both.

## Limits

Binary, deterministic, synchronous; five nodes; one shared party; both platforms use the same rule; the
platforms do not read each other. Ties at 1e-9.

## Reproduce

```sh
python org_frontier/studies/multihoming_platforms/run.py --quick
python org_frontier/studies/multihoming_platforms/run.py --write   # rewrites results/results.json
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` or stored in `results/results.json`. No human review is claimed.
