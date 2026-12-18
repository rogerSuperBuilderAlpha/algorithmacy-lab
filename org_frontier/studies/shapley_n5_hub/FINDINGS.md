# Shapley pivotality at five nodes (O02) — findings

**Verdict: SHAPLEY_HOLDS_N5.** On 150 five-node hub forms (four parties, one mediator), the exact Shapley
value predicts major-complex membership at rank-AUC 0.968, above single-node influence at 0.814. The
"negative Shapley means excluded" extreme is refuted by 8 small exceptions. Hypotheses locked in
`hypotheses.md` (commit `ceadb6f3`) before any script.

| hypothesis | result | number |
|---|---|---|
| H1 Shapley AUC ≥ 0.80 | **SUPPORTED** | 0.968 |
| H2 Shapley beats influence | **SUPPORTED** | 0.968 vs 0.814 |
| H3 categorical extremes | **REFUTED** | 8 nodes with Shapley < 0 are in the core; 0 nodes reach Shapley ≥ 0.5, so that half is untested |

## Results (750 node observations, 248 in a core)

| predictor | rank-AUC |
|---|---:|
| Shapley value | 0.968 |
| best-coalition marginal | 0.966 |
| single-node influence | 0.814 |
| grand-coalition marginal v(N) − v(N∖i) | 0.515 |

- Parties only (600 observations): Shapley 0.950, influence 0.714. The mediator is in the core in 109/150 forms.
- Membership by Shapley band: Shapley < 0, 8/278 in core; Shapley = 0, 0/205; 0 < Shapley < 0.5, 240/267.
- The 8 exceptions all have small negative Shapley values, from −0.0022 to −0.0582 (forms 34, 43, 46, 51,
  55, 80, 83, 145; listed in `results/analyze_output.txt`).

## Reading

At n = 3 the thread reported 0.870 and at n = 4 0.80. In this five-node hub family the Shapley value does
better (0.968), and its lead over single-node influence persists (0.154). The comparison crosses families:
these hub forms are sparser than the thread's fully random forms, so this does not show that Shapley gets
better with size. The best-coalition marginal nearly ties Shapley (0.966). The null-player corner holds
exactly (Shapley = 0 → 0/205 in core), but the sign law does not: a slightly negative Shapley value does
not guarantee exclusion.

O02 stays open: the coalition-formation account is not tested here.

## Limits

- One family (strict hub, no party–party links), 150 forms, seed 13.
- Coalition value is φ_s maximised over reachable states, as in the thread; the major complex forms at one
  state (see `org_frontier/threads/coalition_structure/THREAD.md`).
- No node reached Shapley ≥ 0.5, so "high Shapley guarantees inclusion" is untested at n = 5.
- In-silico. No claim about real organizations follows.

## Reproduce

```
python org_frontier/studies/shapley_n5_hub/run.py 0 2   # two workers, ~1 min each
python org_frontier/studies/shapley_n5_hub/run.py 1 2
python org_frontier/studies/shapley_n5_hub/analyze.py
```
