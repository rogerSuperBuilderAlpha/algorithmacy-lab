# Findings: platforms that read each other

Hypotheses fixed in [hypotheses.md](hypotheses.md) before computing. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Controls passed: conjunctive triad
whole Φ 2.000000; the no-mutual-read baseline reproduces all six `multihoming_platforms` whole Φ values.

## Whole Φ and top unit, with and without platform-to-platform reads

| platform rule, shared rule | whole Φ without | whole Φ with | top φ with | pooled top ties with |
|---|---:|---:|---:|---|
| AND, AND | 2.0 | 2.0 | **6.0** | P1P2A2 |
| OR, OR | 2.0 | 2.0 | **6.0** | P1P2A2 |
| AND, OR | 0 | 0.415037 | 2.0 | P1A1, P1P2, P2A3, P1P2A1, P1P2A3, P1P2A1A3 |
| OR, AND | 0 | 0.415037 | 2.0 | same six as AND, OR |
| AND, XOR | 0 | 0 | 2.0 | P1A2, P2A2 |
| OR, XOR | 1.0 | **3.0** | 3.0 | P1P2A1A2A3 (the full group) |

Top φ without mutual reads is 2.0 in all six forms (as in `multihoming_platforms`). Reachable states: 16
without mutual reads, 9 with.

## Hypotheses

- H1 ((AND, AND) with mutual reads: whole Φ > 2.0 and the full group in top ties): **REFUTED**. Whole Φ is
  2.0, unchanged, and the full group is not in the top ties: the top unit is P1P2A2 at 6.0.
- H2 ((OR, OR) whole Φ equals (AND, AND)'s): **SUPPORTED** (both 2.0, same top unit and top φ).
- H3 (mismatched pairs: whole Φ 0): **REFUTED**. Both give 0.415037.
- H4 ((OR, XOR) whole Φ > 0 and (AND, XOR) whole Φ = 0): **SUPPORTED** (3.0 and 0).

## Post hoc (not pre-registered)

- The two platforms and the shared party form a three-node unit with φ = 6.0 in the matching forms. The exclusive parties A1 and A3 are in no top tie there.
- In both mismatched forms the shared party A2 is in no top tie at all; the top units are platform pairs and
  platform-plus-own-party sets at 2.0.
- OR/XOR is the only form where the whole group is the top unit with mutual reads (3.0).

## Limits

Binary, deterministic, synchronous; five nodes; same rule at both platforms; one wiring of the mutual read
(each platform reads the other once, with the same operator). Ties at 1e-9.

## Reproduce

```sh
python org_frontier/studies/platforms_read_each_other/run.py --quick
python org_frontier/studies/platforms_read_each_other/run.py --write   # rewrites results/results.json
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` or stored in `results/results.json`. No human review is claimed.
