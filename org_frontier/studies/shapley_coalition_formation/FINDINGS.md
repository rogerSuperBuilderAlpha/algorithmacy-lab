# Coalition-formation account of Shapley membership at n = 4 and n = 5 (O02) — findings

**Verdict: COALITION_ACCOUNT_REFUTED** (under the O02 thread's $v(\{i\}) = 0$ coalition game). Across 240
exact IIT-4.0 structured-topology forms ($n = 4$ and $n = 5$, 221 usable with $\Phi > 0$, 995 usable node
observations) plus an audit of all 8 negative-Shapley core members from `shapley_n5_hub`, the
coalition-formation mechanism behind negative-Shapley core membership is cleanly resolved—and testing
structured topologies with self-loops exposed a structural flaw in the O02 thread's singleton-zeroing
convention. Hypotheses locked in `hypotheses.md` (commit `04b1fc13c`) before any script was written.

| hypothesis | result | key number |
|---|---|---|
| H1 two-mechanism + positive core marginal | **SUPPORTED** | 8/8 `shapley_n5_hub` exceptions and 0 non-tied structured exceptions have $\Delta_{C^*, x^*} \le 0$; Mechanism A = 31 (7 in `n5_hub`), Mechanism B = 7 (1 in `n5_hub`) |
| H2 $\phi^{\text{Sh}}_{x^*} > \phi^{\text{Sh}}_{\text{agg}} >$ influence (all 6 cells) | **SUPPORTED** | Pooled AUC: 0.964 vs 0.812 vs 0.697; strict ordering holds in 6/6 cells |
| H3 `blocking_antagonistic` highest negative-Shapley core rate | **REFUTED** | `veto_player` highest (11.60% agg / 2.21% fixed-state) vs `blocking_antagonistic` (8.28% / 1.18%) and `sequential_entry` (2.08% / 0.69%) |
| H4 coalition-formation rules (argmax 100%, stability, greedy ≥ 80%) | **REFUTED** | Argmax match 214/221 (96.83%), 1 non-tied zero-marginal core member, greedy condensation optimal 213/221 (96.38%) |

## Per-cell results (221 usable forms, 995 node observations)

| topology | $n$ | usable | AUC ($\phi^{\text{Sh}}_{\text{agg}}$) | AUC ($\phi^{\text{Sh}}_{x^*}$) | AUC (influence) | core nodes | neg-Shapley in core (agg) | neg-Shapley in core ($x^*$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `sequential_entry` | 4 | 30 | 0.861 | 0.988 | 0.821 | 70 | 3 | 1 |
| `sequential_entry` | 5 | 31 | 0.906 | 0.975 | 0.787 | 74 | 0 | 0 |
| `veto_player` | 4 | 40 | 0.857 | 0.966 | 0.741 | 88 | 9 | 1 |
| `veto_player` | 5 | 40 | 0.824 | 0.938 | 0.727 | 93 | 12 | 3 |
| `blocking_antagonistic` | 4 | 40 | 0.751 | 0.965 | 0.624 | 81 | 4 | 1 |
| `blocking_antagonistic` | 5 | 40 | 0.718 | 0.947 | 0.643 | 88 | 10 | 1 |
| **Pooled** | **4–5** | **221** | **0.812** | **0.964** | **0.697** | **494** | **38** | **7** |

Pooled best-coalition marginal AUCs: 0.929 at $x^*$ and 0.754 aggregated.

## Exact mechanism explaining negative-Shapley core members

Inspecting all 8 negative-Shapley core members in `shapley_n5_hub` (`results/n5_hub_exceptions.csv`) and
all 38 negative-Shapley core members in the 240 structured forms reveals **three distinct mechanisms**
(two of which operate even at a single fixed state $x^*$):

1. **Mechanism A — State-aggregation artifact ($\phi^{\text{Sh}}_{\text{agg}} < 0$, $\phi^{\text{Sh}}_{x^*} \ge 0$):**
   Accounts for **7/8 (87.5%)** of `shapley_n5_hub` exceptions (forms 34, 43, 46, 51, 55, 80, 145) and
   **31/38 (81.6%)** of structured-form exceptions. Maximizing $v(S)$ across different reachable states
   penalizes a node for coalitions that peak in other states; evaluating at $x^*$ removes the negative sign
   and raises pooled rank-AUC from 0.812 to 0.964.
2. **Mechanism B1 — Fixed-state cross-coalition antagonism ($\phi^{\text{Sh}}_{x^*} < 0$ AND $\Delta_{C^*, x^*} > 0$):**
   Accounts for **1/8** in `shapley_n5_hub` (form 83, node `P3`: $\phi^{\text{Sh}}_{x^*} = -0.0139$,
   $\Delta_{C^*, x^*} = +0.1514$) and **4/7** fixed-state structured exceptions:
   - `veto_player` $n=5$ form 22 (`N3`): $\phi^{\text{Sh}}_{x^*} = -0.0500$, $\Delta_{C^*, x^*} = +2.0000$
   - `veto_player` $n=5$ form 31 (`N4`): $\phi^{\text{Sh}}_{x^*} = -0.1123$, $\Delta_{C^*, x^*} = +2.0000$
   - `blocking_antagonistic` $n=4$ form 32 (`N3`): $\phi^{\text{Sh}}_{x^*} = -0.1250$, $\Delta_{C^*, x^*} = +2.0000$
   - `blocking_antagonistic` $n=5$ form 22 (`N2`): $\phi^{\text{Sh}}_{x^*} = -0.0997$, $\Delta_{C^*, x^*} = +1.0000$
   In every case, the node is strictly pivotal to the winning complex $C^*$ ($+0.15$ to $+2.00$ bits) while
   degrading 2–3 rival or mixed coalitions at the same state $x^*$.
3. **Mechanism B2 — Tied-complex passenger ($\phi^{\text{Sh}}_{x^*} < 0$ AND $\Delta_{C^*, x^*} = 0$ in a tied complex):**
   Accounts for the remaining **3/7** fixed-state structured exceptions:
   - `sequential_entry` $n=4$ form 0 (`N2`): core `N0,N1,N2,N3`, $\Phi^* = 2.0$, 5-way tie, $\phi^{\text{Sh}}_{x^*} = -0.1667$, $\Delta_{C^*, x^*} = 0.0000$ (0 positive marginals across all coalitions)
   - `veto_player` $n=4$ form 6 (`N3`): core `N0,N1,N3`, $\Phi^* = 2.0$, 4-way tie, $\phi^{\text{Sh}}_{x^*} = -0.4167$, $\Delta_{C^*, x^*} = 0.0000$ (0 positive marginals)
   - `veto_player` $n=5$ form 18 (`N2`): core `N0,N2,N4`, $\Phi^* = 2.0$, 5-way tie, $\phi^{\text{Sh}}_{x^*} = -0.0321$, $\Delta_{C^*, x^*} = 0.0000$
   Because PyPhi's `maximal_complex` iterates `powerset(..., reverse=True)` and keeps the first element
   achieving $\max \varphi_s$, it silently selects a larger tied superset containing a zero-marginal passenger
   node over an equal-$\Phi$ proper subset.

## Why H4 was refuted — and what it reveals about the O02 game definition

All **7/221** argmax misses (and the sole non-tied zero-marginal core member, `blocking_antagonistic`
$n=4$ form 12 node `N0`) are **singleton major complexes** with self-loops:
- `veto_player` $n=4$ forms 8, 18, 27 (`core = N3`, $\Phi^* = 1.000000$) and form 11 (`core = N3`, $\Phi^* = 0.276692$)
- `blocking_antagonistic` $n=4$ form 12 (`core = N0`), form 23 (`core = N1`), form 24 (`core = N2`), all $\Phi^* = 1.000000$

The O02 thread (`org_frontier/threads/shapley_membership/_harness.py`) hardcoded $v(\{i\}) = 0$ for
singletons. In IIT 4.0 (with PyPhi's default `SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI = True`),
a self-looping single node has strictly positive $\varphi_s(\{i\})$ (up to 1.0 bit) and can win
`maximal_complex`. In a post-hoc check across all 221 usable forms, **107/221 (48.4%)** have at least one
singleton with $\varphi_s(\{i\}, x^*) > 0$, and including exact singleton values restores argmax match from
214/221 (96.83%) to **221/221 (100.00%)**.

## Environment and PyPhi upstream audit

- **Environment:** Exact IIT-4.0 calculations run with `/workspace/obgs-venv/bin/python`, PyPhi pinned at
  `b78d0e342`, with stub `graphillion` (`setset` is unused by `new_big_phi.sia` and `maximal_complex`).
- **PyPhi upstream issues observed during this run:**
  1. **Dead-code bug in `sia()`** (`pyphi/new_big_phi/__init__.py:350-352`): `if partitions is None:`
     is immediately followed by `if partitions == "GENERAL":` (always `False`; typo for
     `partition_scheme == "GENERAL"`), making `is_disconnecting_partition` unreachable dead code.
  2. **Silent largest-subset tie-breaking in `maximal_complex()`** (`pyphi/new_big_phi/__init__.py:578-582`,
     `pyphi/compute/network.py:21-24`): `max()` over `powerset(..., reverse=True)` silently injects
     zero-marginal negative-Shapley passengers into tied complexes with no tie metadata.
  3. **212 negative `sia(sub).phi` values on deterministic Boolean networks at reachable full-network states**
     (e.g., `veto_player` $n=4$ form 3, `st=(1,0,1,1)`, `S=(1,2)`, `phi=-0.29248125`, `cause.phi=-0.29248125`,
     `effect.phi=1.0`). `bool(sia)` is `False` so `irreducible_complexes` drops them, but direct
     `sia(sub).phi` callers receive unclamped negative floats.

## Limits

- Three synthetic Boolean topologies at $n = 4, 5$ (40 seeded forms per cell, seed 17); in-silico only.
- Pre-committed H1–H4 were evaluated under the O02 thread's $v(\{i\}) = 0$ game; re-running the full
  Shapley game with exact singleton values $v(\{i\}) = \varphi_s(\{i\})$ is logged in `BACKLOG.md`.

## Reproduce

```
python org_frontier/studies/shapley_coalition_formation/run.py 0 2
python org_frontier/studies/shapley_coalition_formation/run.py 1 2
python org_frontier/studies/shapley_coalition_formation/analyze.py
```
