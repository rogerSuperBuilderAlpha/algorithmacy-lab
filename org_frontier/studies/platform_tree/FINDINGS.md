# Findings: platform tree

Hypotheses fixed in [hypotheses.md](hypotheses.md) before computing. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Controls passed: conjunctive triad
whole Φ 2.000000; flat four-party AND hub whole Φ 4.000000.

## Whole Φ (largest full five-node φ over reachable states)

| root rule, middle rule | leaves answered | leaves keep |
|---|---:|---:|
| AND, AND | 2.0 | 0 |
| OR, OR | 2.0 | 0 |
| AND, OR | 0 | 0 |
| OR, AND | 0 | 0 |

Top φ over all subsets is 2.0 in all 8 forms. Reachable states: 16 (answered), 14 (keep).

## Top units (pooled over the states that attain the top value)

- Answered, matching rules: 10 subsets tie, up to the full group RM1M2L1L2.
- Answered, mixed rules: six subsets (RM1, RM2, M1L1, M2L2, RM1L1, RM2L2); no unit holds both middle
  platforms with the root and a leaf as one.
- Keep, all four rule pairs: RM1, RM2 and RM1M2 (the root with its middle platforms). No leaf is in any
  top tie.

## Hypotheses

- H1 ((AND, AND) answered: whole 2.0, full group in top ties): **SUPPORTED**.
- H2 ((OR, OR) answered: same): **SUPPORTED**.
- H3 (mixed pairs answered: whole 0): **SUPPORTED**.
- H4 (matching rules, leaves keep: whole 0, top 2.0, no leaf in any tie): **SUPPORTED**.
- H5 ((AND, AND) answered whole Φ below the flat hub's 4.0): **SUPPORTED** (2.0 < 4.0).

## Post hoc (found after H1–H5 were scored; not pre-registered)

- **The answered tree is the `multihoming_platforms` graph relabelled.** Map R ↔ shared party A2, M1, M2 ↔
  P1, P2, L1, L2 ↔ A1, A3; the middle rule is the platform rule and the root rule is the shared-party rule.
  For all four rule pairs the whole Φ, top φ, reachable-state count, top-state count and number of pooled top
  ties are identical (results.json `post_hoc_isomorphism`, all `same: true`). So H1–H3 repeat that study's
  result under new names; they are consistent with it, not independent evidence.
- What is new here is only the leaf-"keep" half (H4) and the comparison with the flat hub (H5): in the
  keep forms the top units are the root with its middle platforms, and putting the same four parties on a
  tree halves whole Φ from 4.0 to 2.0 in this model.

## Limits

Binary, deterministic, synchronous; five nodes; one root; same rule at both middle platforms. The H5
comparison is one tree against one flat hub.

## Reproduce

```sh
python org_frontier/studies/platform_tree/run.py --quick
python org_frontier/studies/platform_tree/run.py --write   # rewrites results/results.json
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` or stored in `results/results.json`. No human review is claimed.
