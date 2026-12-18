# Findings — Macro-Timescale Φ Stability (`macro_timescale_phi_stability`)

- **Date**: 2026-12-17
- **Branch**: `study/dec17-macro-timescale`
- **Engine**: Exact IIT 4.0 PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, Python 3.13; one-file stub `graphillion.py` disclosed—never called by `new_big_phi`).
- **Pre-registration**: Locked in Commit 1 (`hypotheses.md`, `be350bc5c`) prior to writing or executing `study.py`.
- **Runtime**: 200.36 s (`--jobs 2`), 1,056 rows across 132 forms (100 `n = 3` + 32 `n = 4`) × 4 timescales $k \in \{1, 2, 3, 4\}$ across $\varepsilon \in \{0, 0.05\}$ (528 deterministic $\Phi$ evaluations, 464 noisy projected $\Phi$ evaluations, 64 noisy CI-only diagnostics).

## Executive Verdict

**Tally**: `H1 S, H2 R, H3 R, H4 R, H5 S, H6 S, H7 S` (4 supported, 3 informative refutations; both controls **PASS**).

| ID | Pre-registered claim | Observed result | Verdict |
|---|---|---|---|
| **C1** | Pure 3-cycle $P_1^3 = I_8 \Rightarrow \Phi(3)=0$, $P_1^4 = P_1 \Rightarrow \Phi(4)=\Phi(1)$; pure 4-cycle $P_1^4 = I_{16} \Rightarrow \Phi(4)=0$; $k=1$ `sbs == sbn` | Max error $0.0$ ($\varepsilon=0$), $4.44\times 10^{-16}$ ($\varepsilon=0.05$), $\text{CI}_{L_\infty}(P_1) = 1.11\times 10^{-16}$ | **PASS** |
| **C2** | `CONST_0` has $\Phi = 0$ for $k=1..4$; `strict_mediation:AND` at $k=2$ decouples $S$ from $\{W, C\}$ with $\Phi = 0$ | `CONST_0`: `[0, 0, 0, 0]`; `AND` $k=2$ CM has zero cross-edges to $S$, $\Phi = 0.0$ | **PASS** |
| **H1** | Deterministic collapse: $\ge 35\%$ of $k=1$ triads collapse at $k=2$; $\ge 50\%$ at any $k \in \{2,3,4\}$ | **45/81 (55.56%)** at $k=2$; **58/81 (71.60%)** at any $k \in \{2,3,4\}$ | **SUPPORTED** |
| **H2** | (a) 100% of $k=1$-triadic hubs collapse at $k=2$; (b) pure $n$-cycles survive iff $n \nmid k$ | (a) **11/11 (100%)** hubs collapse at $k=2$; (b) pure 3-cycle passes, **pure 4-cycle collapses at $k=2$ AND $k=4$** ($\gcd(4,2)=2 > 1$) | **REFUTED** |
| **H3** | Zero deterministic macro-timescale emergence from $k=1$ dyads ($\Phi = 0$) | **1/51** deterministic dyad emerged: `n3_dir1_C_xor_S_S_AND` ($\Phi(1)=0, \Phi(2)=0, \Phi(3)=0.830075, \Phi(4)=0$). Noisy: **15/46 (32.6%)** emerged! | **REFUTED** |
| **H4** | Under $\varepsilon=0.05$ ($T_k^{\text{proj}}$): (a) $k=2$ collapse drops by $\ge 15$ pp; (b) $n=3$ median $\Phi$ decays monotonically | (a) **55.56% $\to$ 37.14% (-18.41 pp)** (passes); (b) medians `[0.336772, 0.0, 0.013976, 0.001207]` bounce back at $k=3$ | **REFUTED** |
| **H5** | At $\varepsilon=0$: $\ge 40\%$ of $k=1$ full-core forms lose full core at $k=2$; $\ge 20\%$ of surviving triads change modal `maximal_complex` | **35/60 (58.33%)** lose full core at $k=2$; **21/36 (58.33%)** surviving triads drift modal subset | **SUPPORTED** |
| **H6** | At $\varepsilon=0.05, k=2$: $\ge 70\%$ violate CI in `Network(P_2)`; `sbs2sbn` / `VALIDATE_CI=False` silently accept 100% with 0 warnings; median TV $\ge 0.01$ | **126/132 (95.45%)** raise `ConditionallyDependentError`; **126/126 (100%)** silently accepted with 0 warnings; median TV **0.129008** (max **0.297148**) | **SUPPORTED** |
| **H7** | PyPhi `tpm.py` bugs: (a) 100% 2D `conditionally_independent()` crash; (b) $\ge 1$ spurious `infer_cm()` edge on noisy $P^k$ | (a) **14/14 (100%)** crash with `ValueError`; (b) **934 spurious edges** across **184/396 (46.5%)** noisy $k \ge 2$ rows | **SUPPORTED** |

---

## 1. Macro-Timescale Collapse & Periodicity Across Families

### Deterministic ($arepsilon = 0$) Per-Family Breakdown

| $n$ | Family | $N$ | Triadic at $k=1, 2, 3, 4$ | Collapse at $k=2$ | Collapse at any $k \in \{2,3,4\}$ |
|---|---|---:|---|---:|---:|
| 3 | `strict_mediation` | 16 | 6 / 0 / 4 / 0 | 6 / 6 (100%) | 6 / 6 (100%) |
| 3 | `cycles` | 12 | 12 / 12 / 8 / 12 | 0 / 12 (0%) | 4 / 12 (33.3%) |
| 3 | `directive_and_peer` | 16 | 9 / 7 / 8 / 5 | 2 / 9 (22.2%) | 4 / 9 (44.4%) |
| 3 | `sc_canalizing` | 24 | 17 / 6 / 8 / 7 | 11 / 17 (64.7%) | 15 / 17 (88.2%) |
| 3 | `seeded_random_n3` | 32 | 14 / 4 / 7 / 3 | 10 / 14 (71.4%) | 12 / 14 (85.7%) |
| 4 | `cycles_n4` | 8 | 8 / 2 / 7 / 2 | 6 / 8 (75.0%) | 6 / 8 (75.0%) |
| 4 | `star_hubs_n4` | 8 | 5 / 0 / 5 / 0 | 5 / 5 (100%) | 5 / 5 (100%) |
| 4 | `two_mediator_n4` | 8 | 6 / 2 / 5 / 2 | 4 / 6 (66.7%) | 4 / 6 (66.7%) |
| 4 | `seeded_random_n4` | 8 | 4 / 3 / 2 / 3 | 1 / 4 (25.0%) | 2 / 4 (50.0%) |
| **All** | **Combined** | **132** | **81 / 36 / 54 / 34** | **45 / 81 (55.56%)** | **58 / 81 (71.60%)** |

**Exact GCD refinement of H2b**: Stepping a pure directed $n$-cycle by $k$ splits the cycle into $\gcd(n, k)$ disjoint cycles of length $n / \gcd(n, k)$. For $n = 4$ and $k = 2$, $\gcd(4, 2) = 2$, splitting `n4_cyc_pure_4cyc` into two disconnected 2-cycles (`{P0, P2}` and `{P1, S}`, `modal_mc = TIE(P0+P2|P1+S)`) with exact whole-system $\Phi = 0.0$. Thus a pure $n$-cycle remains irreducibly integrated at macro timescale $k$ if and only if $\gcd(n, k) = 1$, not merely $n \nmid k$.

### Noisy ($\varepsilon = 0.05$, Projected $T_k^{\text{proj}}$) Per-Family Breakdown

| $n$ | Family | $N$ | Triadic at $k=1, 2, 3, 4$ | Collapse at $k=2$ |
|---|---|---:|---|---:|
| 3 | `strict_mediation` | 16 | 6 / 0 / 4 / 0 | 6 / 6 (100%) |
| 3 | `cycles` | 12 | 12 / 12 / 8 / 12 | 0 / 12 (0%) |
| 3 | `directive_and_peer` | 16 | 9 / 8 / 10 / 8 | 1 / 9 (11.1%) |
| 3 | `sc_canalizing` | 24 | 17 / 14 / 18 / 19 | 5 / 17 (29.4%) |
| 3 | `seeded_random_n3` | 32 | 14 / 11 / 16 / 16 | 6 / 14 (42.9%) |
| 4 | `cycles_n4` | 4 | 4 / 2 / 4 / 2 | 2 / 4 (50.0%) |
| 4 | `star_hubs_n4` | 4 | 3 / 0 / 3 / 0 | 3 / 3 (100%) |
| 4 | `two_mediator_n4` | 4 | 3 / 0 / 2 / 0 | 3 / 3 (100%) |
| 4 | `seeded_random_n4` | 4 | 2 / 3 / 1 / 3 | 0 / 2 (0%) |
| **All** | **Combined ($\Phi$ computed)** | **116** | **70 / 50 / 66 / 60** | **26 / 70 (37.14%)** |

Notice why H4b was refuted: even with 5% micro-step noise, bipartite strict-mediation hubs (`strict_mediation`, `star_hubs_n4`) and two-mediator stacks STILL collapse 100% at $k = 2$ and revive at $k = 3$. That parity oscillation lifts the $n = 3$ median $\max_s \Phi$ back up from `0.0` at $k = 2$ to `0.013976` at $k = 3$ (before dropping to `0.001207` at $k = 4$).

---

## 2. Macro-Timescale Emergence (Refutation of H3)

### Deterministic Emergence (1 / 51)
`n3_dir1_C_xor_S_S_AND` — a one-sided directive system ($W' = S$, $S' = W \land C$, $C' = C \oplus S$) — is **strictly reducible ($\Phi = 0$) at both $k = 1$ and $k = 2$**, yet **emerges as irreducibly triadic at $k = 3$**:

| $\varepsilon$ | $k$ | `max_whole_phi` | `mean_whole_phi` | Positive states | Exact CM edges | Strongly connected | Modal MC |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 1 | 0.000000 | 0.000000 | 0 | 5 | 1 | `C` |
| 0.00 | 2 | 0.000000 | 0.000000 | 0 | 7 | 1 | `S` |
| **0.00** | **3** | **0.830075** | **0.103759** | **1** | **8** | **1** | `C` |
| 0.00 | 4 | 0.000000 | 0.000000 | 0 | 6 | 0 | `C` |
| 0.05 | 1 | 0.000000 | 0.000000 | 0 | 5 | 1 | `C` |
| 0.05 | 2 | 0.000000 | -0.030460 | 0 | 7 | 1 | `S` |
| **0.05** | **3** | **0.196688** | **-0.081675** | **1** | **8** | **1** | `C` |
| 0.05 | 4 | 0.000000 | -0.009244 | 0 | 9 | 1 | `C` |

At $k = 1$, $W$ only copies $S$ and $S$ is conjunctive ($W \land C$), leaving a zero-TV directional cut across the 3-node graph despite strong connectivity. Composing the dynamics 3 steps ($f^3$) densifies the effective wiring from 5 to 8 directed edges (mixing $C$'s XOR accumulator with $S$'s AND gate), creating an irreducibly triadic 3-step transition ($\Phi = 0.830075$ at $\varepsilon = 0$, persisting at $\Phi = 0.196688$ under $\varepsilon = 0.05$).

### Noisy Macro-Timescale Emergence (15 / 46 = 32.6%)
Under $\varepsilon = 0.05$ (projected $T_k^{\text{proj}}$), **15 of 46** $k = 1$-reducible forms emerge with $\max_s \Phi > 0$ at macro timescales $k \in \{2, 3, 4\}$ (14 at $n = 3$, 1 at $n = 4$):
- Largest noisy emergence: `n3_rand_24` ($\Phi = [0, 0.347674, 0.020578, 0.014764]$), `n3_dir1_C_xor_S_S_AND` ($[0, 0, 0.196688, 0]$), `n3_dir1_C_or_S_S_AND` and `n3_sc_can_09..12` ($[0, 0, 0.032973, 0.001207]$), `n3_sc_can_07, 08` ($[0, 0.021956, 0.030992, 0.032674]$), `n3_rand_01, 04, 06, 16, 18`, and `n4_rand_03` ($n = 4$, $[0, 0.009800, 0, 0.014370]$).
- **Disclosure**: Because $T_k^{\text{proj}} = \text{sbs2sbn}(P_1^k)$ discards cross-node shared-noise correlations (median TV loss $0.129$ at $k = 2$), noisy macro-emergence must be interpreted as emergence under PyPhi's node-marginal conditional-independence projection, whereas the deterministic emergence of `n3_dir1_C_xor_S_S_AND` at $k = 3$ has **zero** CI projection error ($\text{CI}_{L_\infty} = 0$).

---

## 3. Standing Rule — PyPhi 4.0 Upstream Issue Audit (`b78d0e342`)

Full machine-readable audit is in `results/pyphi_audit.json`. Seven distinct issues were observed and reproduced directly on `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`:

1. **`PYPHI-MACRO-01` (High) — `pyphi/tpm.py:329-341`**: `ExplicitTPM.conditionally_independent()` crashes with `ValueError: operands could not be broadcast together with shapes (8,3) (2,2,2,3)` on **14 / 14 (100%)** tested 2D state-by-node TPMs.
   - *Reproducer*: `ExplicitTPM(np.zeros((8, 3))).conditionally_independent()`
   - *Fix*: Convert `tpm` with `convert.to_multidimensional(tpm)` before subtracting `there_and_back_again` (or return `True` directly for state-by-node TPMs).
2. **`PYPHI-MACRO-02` (High) — `pyphi/tpm.py:470-476`**: `ExplicitTPM.infer_edge()` / `infer_cm()` uses exact floating-point inequality (`tpm[a_off][b] != tpm[a_on][b]`). On matrix-powered TPMs $P^k$, floating-point rounding ($10^{-17}$ to $3\times 10^{-16}$) caused `infer_cm()` to invent **934 spurious edges** across **184 / 396 (46.5%)** noisy $k \in \{2, 3, 4\}$ rows (e.g., 3 spurious edges on `n3_sm_CONST_0` at $k = 2$ with $\max|\Delta p| = 2.78\times 10^{-17}$; 5 spurious edges on `n3_sm_AND` at $k = 3$ with $\max|\Delta p| = 3.33\times 10^{-16}$).
   - *Fix*: Replace `!=` with `not np.isclose(tpm[a_off][b], tpm[a_on][b], rtol=0.0, atol=1e-12)`.
3. **`PYPHI-MACRO-03` (Medium) — `pyphi/tpm.py:329-347` & `pyphi/convert.py:218-275`**: At $\varepsilon = 0.05, k = 2$, **126 / 132 (95.45%)** forms raise `ConditionallyDependentError` in default `pyphi.Network(P_2)`, with **zero diagnostic** (no residual, TV distance, or worst row). Meanwhile, calling `convert.state_by_state2state_by_node(P_2)` or setting `VALIDATE_CONDITIONAL_INDEPENDENCE = False` silently accepts **126 / 126 (100%)** with **0 warnings**, discarding a median max-row TV distance of **0.129008** (max **0.297148**).
   - *Fix*: Include max residual, max-row TV distance, and offending row index in `ConditionallyDependentError`; emit a `RuntimeWarning` when `VALIDATE_CONDITIONAL_INDEPENDENCE = False` drops non-trivial dependence.
4. **`PYPHI-MACRO-04` (Medium) — `pyphi/convert.py:288-293` vs `374, 388`**: `state_by_node2state_by_state()` docstring states that output rows and columns follow the **big-endian** convention, whereas the code outputs **little-endian** (verified live: state `(1, 0)` maps to column `1`, not `2`).
5. **`PYPHI-MACRO-05` (Low) — `pyphi/tpm.py:279`**: `ExplicitTPM._validate_shape()` accepts non-power-of-2 square matrices (e.g., `3x3`) as valid state-by-state TPMs.
6. **`PYPHI-MACRO-06` (Low) — `pyphi/tpm.py:254-256`**: `_validate_probabilities()` sets `atol=1e-15` while leaving NumPy's default `rtol=1e-5`, silently accepting rows summing to `1.000008`.
7. **`PYPHI-MACRO-07` (Medium) — `pyphi/tpm.py:699` & `pyphi/subsystem.py:113`**: Setting `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` does **not** prevent `StateUnreachableError` inside `backward_tpm()` (reproduced on `n3_sm_CONST_0` at state `(1, 0, 0)`).

---

## Reproduction

```bash
# Fast CI check (~25s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.macro_timescale_phi_stability.study --quick --jobs 2

# Full study (~3.4 min)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.macro_timescale_phi_stability.study --jobs 2
```
