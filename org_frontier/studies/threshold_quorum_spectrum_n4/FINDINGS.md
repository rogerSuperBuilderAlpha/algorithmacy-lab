# Findings: Threshold / Quorum Spectrum of Human vs Algorithmic Nodes (n = 4)

- **Study path**: `org_frontier/studies/threshold_quorum_spectrum_n4/`
- **Branch**: `study/dec18-threshold-spectrum-n4`
- **Pre-registration**: Commit 1 (`fd29e59a7d3d92567b1dc003e8c495d55dfdb56d`, `hypotheses.md` alone, before any PyPhi code was written or run)
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia()` on pinned PyPhi `1.2.1.dev1470+gb78d0e342`
- **Scale**: **78** unique 4-node networks (**13,728** exact `sia()` calls across all 11 multi-node subsets $\times$ 16 states, plus **7,040** C2 relabeling calls) in **173.80 s** (`--jobs 2`).
- **Controls**: **3/3 PASSED** (`C1`, `C2` clamped relabeling invariance, `C3` PyPhi disk SHA-256 unchanged).
- **Verdicts**: **3 SUPPORTED** (`H2`, `H3`, `H6`), **3 REFUTED** (`H1`, `H4`, `H5`).

---

## 1. Headline Result

**What matters is whether the humans and the algorithmic/outcome nodes use the same kind of threshold, not how strict the threshold is. When every node uses OR ($k = 1$) or every node uses AND ($k = 3$), the whole 4-node system integrates (`0.518736` bits). When the two groups use opposite thresholds, $(1,3)$ or $(3,1)$, the whole system integrates at exactly `0.000000` and splits into a human pair `{H1, H2}` and an algorithmic pair `{A, O}`.**

Mean clamped whole-system $\Phi_4$ at $\varepsilon = 0.05$ (bits), rows = human threshold $k_H$, columns = algorithmic/outcome threshold $k_A$:

| Topology, coupling | $k_H$ | $k_A = 1$ (OR) | $k_A = 2$ (MAJ) | $k_A = 3$ (AND) |
|---|---|---:|---:|---:|
| `K4`, $c = 1.0$ | 1 | **0.518736** | 0.058215 | 0.000000 |
| | 2 | 0.058215 | 0.476421 | 0.058215 |
| | 3 | 0.000000 | 0.058215 | **0.518736** |
| `K4`, $c = 0.5$ | 1 | 0.078054 | 0.012425 | 0.000000 |
| | 2 | 0.012425 | 0.100817 | 0.012425 |
| | 3 | 0.000000 | 0.012425 | 0.078054 |
| `K4P`, $c = 1.0$ | 1 | **0.518736** | 0.039702 | 0.000000 |
| | 2 | 0.039702 | 0.000000 | 0.000000 |
| | 3 | 0.000000 | 0.000000 | 0.000000 |
| `K4P`, $c = 0.5$ | 1 | 0.078054 | 0.008401 | 0.000000 |
| | 2 | 0.008401 | 0.000000 | 0.000000 |
| | 3 | 0.000000 | 0.000000 | 0.000000 |

`K4P` homogeneous extension $(4,4)$ (AND over 4 inputs including self): `0.518736` at $c = 1.0$, `0.078054` at $c = 0.5$.

- **Matched extremes integrate; opposite extremes split.** On `K4`, $c = 1.0$, the mismatched corners $(1,3)$ and $(3,1)$ have $\Phi_4 = 0.000000$ but mean winning-complex $\Phi = 0.311498$: the winners are the pairs `{H1, H2}` (3 states) and `{A, O}` (3 states), with 1 tie. The one-step mismatches involving majority (`(1,2)`, `(2,1)`, `(2,3)`, `(3,2)`) keep a small whole-system value, `0.058215`.
- **The table is symmetric under swapping the two groups and under swapping OR with AND** ($(k_H, k_A) \leftrightarrow (4 - k_A, 4 - k_H)$ on `K4`), as De Morgan duality predicts.
- **Coupling scales but does not reshape.** Halving the coupling ($c = 0.5$) lowers every positive `K4` value (e.g. $(1,1)$: `0.518736 → 0.078054`; $(2,2)$: `0.476421 → 0.100817`) and leaves the zero cells at zero.
- **Self-loops change the meaning of the threshold.** On `K4P` a node also reads itself, so $k = 3$ means "at least 3 of 4" and $k = 4$ is AND. $(1,1)$ (OR with self-memory) is unchanged at `0.518736`, but $(3,3)$ drops to `0.000000` while $(4,4)$ recovers `0.518736`.

---

## 2. Exact Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Observed Result |
|---|---|---|
| **H1** (`K4`: homogeneous majority $(2,2)$ has strictly higher $\Phi_4$ than $(1,1)$ and $(3,3)$, both couplings) | **REFUTED** | $c = 1.0$: $(2,2) = 0.476421 < (1,1) = (3,3) = 0.518736$. $c = 0.5$: $(2,2) = 0.100817 > (1,1) = (3,3) = 0.078054$, which satisfies H1. Fails at full coupling. |
| **H2** (Exact OR/AND duality: `K4` $(1,1) \equiv (3,3)$; `K4P` $(1,1) \equiv (4,4)$ and $(2,2) \equiv (3,3)$) | **SUPPORTED** | All 8 predicted dual comparisons agree on clamped $\Phi$ in every subset $\times$ state (`0` clamped mismatches out of `176` each; max clamped diff $\le 1.4 \times 10^{-15}$). `K4` $(1,1)$ vs $(3,3)$: `0.518736` = `0.518736` ($c = 1.0$), `0.078054` = `0.078054` ($c = 0.5$). The bit flip also maps `K4` $(1,3)$ to $(3,1)$, and they agree. Non-dual `K4P` $(1,1)$ vs $(3,3)$ differ (`0.518736` vs `0.000000`), as expected. Raw `sia.phi` differs in predicted duals (e.g. `79/176` for `K4P` $(2,2)$ vs $(3,3)$, $c = 1.0$, max `0.552234`), logged as a PyPhi defect. |
| **H3** (`K4`, $c = 1.0$: mismatched corners $(1,3)$ and $(3,1)$ below the homogeneous-diagonal mean) | **SUPPORTED** | Diagonal mean $(0.518736 + 0.476421 + 0.518736)/3 = 0.504631$; $(1,3) = 0.000000$; $(3,1) = 0.000000$. Also holds at $c = 0.5$ (`0.085642` vs `0.000000`, `0.000000`) and on `K4P` (`0.172912` vs `0.000000` at $c = 1.0$; `0.026018` vs `0.000000` at $c = 0.5$). |
| **H4** ($c = 1.0$: $\Phi_4$ strictly lower on `K4P` than on `K4` for every one of the 9 pairs) | **REFUTED** | **6/9** pairs strictly lower. $(1,1)$: `0.518736` = `0.518736` (unchanged); $(1,3)$ and $(3,1)$: `0.000000` = `0.000000`. Lower: $(1,2)$ and $(2,1)$ `0.058215 → 0.039702`; $(2,2)$ `0.476421 → 0.000000`; $(2,3)$ and $(3,2)$ `0.058215 → 0.000000`; $(3,3)$ `0.518736 → 0.000000`. Same 6/9 at $c = 0.5$. |
| **H5** (`K4`, $c = 1.0$: human-pair inclusion higher under permissive $k_H = 1$ than strict $k_H = 3$) | **REFUTED** | Averaged over $k_A$: $k_H = 1$: `0.270130`; $k_H = 3$: `0.270130` (equal, by duality); $k_H = 2$: `0.533333`. Any-human inclusion: `0.560173`, `0.866667`, `0.560173`. On `K4P`, $c = 1.0$, the permissive threshold does include more (`0.500000` vs `0.416667`), but that was not the primary test. |
| **H6** ($\ge 7/10$ PyPhi defects reproduced, disk untouched) | **SUPPORTED** | **8/10** reproduced; all 77 `site-packages/pyphi/**/*.py` files byte-identical. |

### Corner noise sweeps ($c = 1.0$, mean winning-complex clamped $\Phi$)

| Curve | $\varepsilon=0.0$ | $0.01$ | $0.05$ | $0.15$ | $0.30$ | $0.50$ | Monotone |
|---|---:|---:|---:|---:|---:|---:|---|
| `K4 (1,1)` | 0.750000 | **0.927814** | 0.684892 | 0.313194 | 0.088470 | 0.000000 | no |
| `K4 (3,3)` | 0.750000 | **0.927814** | 0.684892 | 0.313194 | 0.088470 | 0.000000 | no |
| `K4 (1,3)` | 0.752562 | 0.442099 | 0.311498 | 0.163054 | 0.046705 | 0.000000 | yes |
| `K4 (3,1)` | 0.752562 | 0.442099 | 0.311498 | 0.163054 | 0.046705 | 0.000000 | yes |
| `K4P (1,1)` | 0.750000 | 0.696777 | 0.518736 | 0.240062 | 0.060025 | 0.000000 | yes |
| `K4P (1,3)` | 0.128413 | **0.170118** | 0.150676 | 0.107917 | 0.045267 | 0.000000 | no |
| `K4P (3,1)` | 0.128413 | **0.170118** | 0.150676 | 0.107917 | 0.045267 | 0.000000 | no |
| `K4P (3,3)` | 0.000000 | **0.157022** | 0.146665 | 0.120644 | 0.074342 | 0.000000 | no |

At $\varepsilon = 0.0$, `1,084` subset-state evaluations across the sweep raised `StateUnreachableError` (deterministic dynamics leave states unreachable); these are counted as $\Phi = 0$. The non-monotone curves rise from $\varepsilon = 0.0$ to $0.01$ when small noise makes those states reachable.

---

## 3. Pre-Registration Notes and Deviations

- **Coupling definition.** The task specified coupling $c \in \{0.5, 1.0\}$ without a formula. It was fixed before running as $P(j' = 1 \mid s) = (1 - 2\varepsilon)\,[\tfrac12 + c\,(f_j(s) - \tfrac12)] + \varepsilon$: $c = 1.0$ is the standard noisy threshold channel, and $c = 0.5$ halves the rule's swing toward chance.
- **Corner noise sweeps** were run on the four corner pairs $\{(1,1), (1,3), (3,1), (3,3)\}$ on both topologies at $c = 1.0$.
- **C2 scope.** As pre-registered, homogeneous cells were checked under human swap, `A`/`O` swap, and reversal. On heterogeneous cells $(1,3)$ and $(3,1)$, reversal swaps the human and algorithmic groups and is not a symmetry, so only the human swap and the `A`/`O` swap were checked there. Every checked relabeling was verified to preserve both `CM` and the threshold assignment.
- No hypotheses were amended after Commit 1.

---

## 4. Controls (C1–C3)

- **C1 (Analytical TPM/CM & $\varepsilon = 0.50$ null)**: **PASS**. All networks `(16, 4)`, values in `[0, 1]`, max analytical error `0.0`, no functional dependence outside the structural CM, `0` structurally wired but inert edges; max clamped $\Phi = 0.000000$ across all 8 networks at $\varepsilon = 0.50$.
- **C2 (Relabeling invariance, raw + clamped)**: **PASS on clamped $\Phi$** (`0/5,104` clamped asymmetries, max `0.0`). Raw `sia.phi`: **`346/5,104`** asymmetries, worst `K4P (3,1)` human swap, full system, state `(1,0,0,0)`: `-1.632603 → 0.0`.
- **C3 (PyPhi disk integrity & quick determinism)**: **PASS**. Combined SHA-256 over **77** files is `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` before and after. `--quick --jobs 2` completes in about **7 s** (`< 45 s`).

### Environment Disclosure
The environment (`/workspace/obgs-venv/bin/python`) contains an unused `graphillion.py` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. This study never imports or calls `graphillion`; all computations use exact `pyphi.new_big_phi.sia()`.

---

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (8/10 Reproduced)

| # | Defect | Reproduced | Source Reference | Observed Evidence |
|---|---|---|---|---|
| 1 | Negative raw `sia.phi` | **YES** | `pyphi/new_big_phi/__init__.py:297` (`sia`) | **1,766 / 13,728** calls negative; min `-3.883057` bits on `K4P (1,1) c=1.0 eps=0.01`, subset `H1H2O`, state `(1,0,0,0)`. |
| 2 | Relabeling asymmetry | **YES** | `pyphi/new_big_phi/__init__.py:290-330` | **346 / 5,104** raw asymmetries up to `1.632603` bits; `0/5,104` clamped. Extra probe: De Morgan duals that agree on clamped $\Phi$ still differ in raw `sia.phi` (e.g. `79/176`, max `0.552234`). |
| 3 | `infer_cm()` altered CM | NO | `pyphi/tpm.py:478` (`ExplicitTPM.infer_cm`) | `0 / 38` main-grid networks changed (every wired edge is functionally active under threshold rules with $\varepsilon = 0.05$). |
| 4 | `cm=None` slowdown & drift | NO | `pyphi/network.py:98` (`Network.__init__`) | `cm=None` assumes all-to-all **including self-loops**, so on `K4` it yields 4 spurious self-loop edges; here `1.037×` time (`2.797 s → 2.900 s`), `0.0` drift on `K4 (2,2)`. |
| 5 | `1e-9` ghost edge | **YES** | `pyphi/tpm.py:478` | `+1e-9` on the absent self-loop `H1→H1` in `K4 (2,2)` adds 1 edge and shifts raw $\Phi$ by up to `0.635228` bits (`1.369×` time). |
| 6 | `maximal_complex()` / `NullPhiStructure` | **YES** | `pyphi/new_big_phi/__init__.py:519,578` | 288 states: **62** singleton winners, **102** `NullPhiStructure` `AttributeError`s on `.node_indices`, **60** reversal winner flips. |
| 7 | `StateUnreachableError` pickle doubling | **YES** | `pyphi/exceptions.py:16-19` (`StateUnreachableError.__init__`) | **1,084** live occurrences; pickle and `ProcessPoolExecutor` produce `"The state The state (1, 0, 1, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."` |
| 8 | `conditionally_independent()` on 2D TPM | **YES** | `pyphi/tpm.py:329` | `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`. |
| 9 | `_cut_matrices(4, symmetric=True)` asymmetry | **YES** | `pyphi/partition.py:721` | **32 / 63** matrices asymmetric. |
| 10 | `jsonify.dumps(sia)` warnings / tie drop | **YES** | `pyphi/jsonify.py:186` | **7** `PyPhiWarning`s; `ties` dropped. |

Ergonomics: `maximal_complex()` can return a `NullPhiStructure`, which has no `node_indices`, so callers must check the type first (102 hits here). `cm=None` silently adds self-loops (defect 4 note). `pyphi` prints a welcome banner on import unless `PYPHI_WELCOME_OFF` is set.

---

## 6. Reproduction

```bash
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.threshold_quorum_spectrum_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.threshold_quorum_spectrum_n4.study --quick --jobs 2
```
