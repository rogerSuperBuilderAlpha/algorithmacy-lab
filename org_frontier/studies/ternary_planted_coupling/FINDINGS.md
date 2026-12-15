# Ternary coupling condition with planted failures — findings

**Verdict: COUPLING_NECESSARY_TERNARY.** With three-state parties, a node that does not both read and get
read is never in the major complex. This fills the gap left by PR #1433, whose random panels had 0 such
nodes. Hypotheses locked in `hypotheses.md` (commit `5df1e08d`) before any script.

| hypothesis | result | number |
|---|---|---|
| H1 non-bidirectional nodes never in core (Panel P) | **SUPPORTED** | 0/437 |
| H2 zero-influence parties never in core (Panel Q) | **SUPPORTED** | 0/400 |
| H3 no three-node core when one node is cut off (Panel P) | **SUPPORTED** | 320 forms with a 2-node core, 80 with none, 0 with 3 |
| H4 the other party still binds in ≥ 50% of mediated forms (Panel Q) | **SUPPORTED** | 339/400 = 84.8% |

## Detail

- Panel P (400 forms, seed 21). Planted "deaf" nodes (own update constant): 0/200 in core. Planted
  "unread" nodes (no one reads them): 0/200 in core. Another 37 non-planted nodes were non-bidirectional
  by chance; 0 of them are in the core. Bidirectional nodes are in the core 640/763 times.
- Panel Q (400 forms, seed 22). The mediator ignores W (even forms) or C (odd forms). The ignored party is
  in the core 0/400 times. The other party is in the core 339/400 times; it never had zero influence.

## Reading

Together with #1433 this gives the three-state picture for O04: the coupling condition holds categorically
(0 exceptions in 837 planted or chance cases), while the graded influence condition weakens (#1433: AUC
0.603 / 0.588, full influence puts a party in the core 254/404 times).

## Limits

- Three nodes, three states, deterministic updates; failures planted one node per form.
- Same tie handling as #1433 (first strict maximum in state order).
- In-silico. No claim about real organizations follows.

## Reproduce

```
python org_frontier/studies/ternary_planted_coupling/run.py P 400 21   # ~1 min
python org_frontier/studies/ternary_planted_coupling/run.py Q 400 22   # ~1 min
python org_frontier/studies/ternary_planted_coupling/analyze.py
```
