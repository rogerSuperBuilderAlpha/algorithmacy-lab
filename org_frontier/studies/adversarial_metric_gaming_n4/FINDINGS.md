# Findings: Goodhart's Law & Adversarial Metric Gaming Triad (n = 4)

**Study:** `org_frontier/studies/adversarial_metric_gaming_n4/`  
**Branch:** `study/dec18-adversarial-gaming-triad-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` on pinned PyPhi `b78d0e342` (unmodified on disk; combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files = `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` before and after).  
**Environment disclosure:** The virtual environment contains an unused `graphillion` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`.

---

## 1. Executive Summary & Scale

We tested Goodhart's Law ("when a measure becomes a target, it ceases to be a good measure") and direct auditor recalibration in an exact 4-node discrete-time Markov model with nodes `(U, P, A, T)` = Strategic Agent, Proxy Metric, Scoring Algorithm, and True Outcome.

- **Scale:** **105 unique sweep networks** (45 main-grid cells across $g \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times r \in \{0.0, 0.50, 1.0\} \times \{\text{AND}, \text{XOR}, \text{MAJ}\}$ at $\varepsilon = 0.05$, plus 72 noise-sweep cells across 4 corners $\times$ 3 rules $\times$ 6 noise levels $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$ with 12 overlaps) plus **12 C2 reversed-relabeling networks** = **117 network evaluations** and **20,592 exact `sia()` calls** (120.14 s wall time at `--jobs 2`).
- **Pre-registered hypothesis verdicts:** **3 SUPPORTED (H1, H3, H6), 3 REFUTED (H2, H4, H5)**.
- **Controls:** **C1 PASSED** (`max clamped Φ = 0.0` at $\varepsilon = 0.50$ across 12 networks / 2,112 calls), **C3 PASSED** (`0` analytical-vs-empirical CM mismatches; `77/77` PyPhi files untouched), and **C2 EXPOSED PYPHI 4.0 ASYMMETRY** (`124/2,112` raw `sia.phi` relabeling asymmetries up to `1.733574` bits and `14/2,112` clamped relabeling asymmetries up to `0.878901` bits).

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

| ID | Hypothesis | Verdict | Key Empirical Evidence |
|---|---|---|---|
| **H1** | Goodhart severance & self-referential `{U, P, A}` bubble at $(g=1, r=0, \varepsilon=0.05)$ | **SUPPORTED** | `T = 0.00%` across `AND`, `XOR`, `MAJ`; `mean Φ_4 = 0.000000` bits; 100% of positive-$\Phi$ wins strictly inside `{U, P, A}`; `XOR` hits **100.00% (8/8)** unique `{U, P, A}` wins (`mean win Φ = 0.438635` bits). |
| **H2** | Auditor recalibration $(g=1, r=1, \varepsilon=0.05)$ re-integrates `T` ($\ge 50\%$, $\Phi_4 > 0$) across all rules | **REFUTED** | `XOR` achieves 100% `T` and `Φ_4 = 0.416703` bits, and `AND` restores `T = 100%` (via 2-node `{A, T}`, `Φ_4 = 0.000000`), **but** `MAJ` leaves `T = 42.86%` (< 50%) and `Φ_4 = 0.000000` (splitting `AT:3, PA:2, UP:2`). |
| **H3** | `XOR` maximizes 4-node integration at $(g=1, r=1, \varepsilon=0.05)$ | **SUPPORTED** | `XOR` unique 4-node = **100.00% (8/8)** and `mean Φ_4 = 0.416703` bits vs `AND` (`0.00%`, `0.000000`) and `MAJ` (`0.00%`, `0.000000`). |
| **H4** | Global main-grid ordering `XOR > AND > MAJ` and aligned baseline `T >= 50%` | **REFUTED** | Baseline $(0, 0)$ achieves `T = 100.00%` across all 3 rules, **but** main-grid mean $\Phi_4$ orders **`XOR (0.287579) > MAJ (0.057013) > AND (0.017408)`** bits (`MAJ` exceeds `AND` by `3.28×`). |
| **H5** | Monotonic noise decay across all 12 corner curves to `0.0` at $\varepsilon = 0.50$ | **REFUTED** | All 12/12 reach `0.0` at $\varepsilon = 0.50$, and 5/12 decay monotonically (all 4 `XOR` + `(0, 1) AND`), **but 7/12** (all 4 `MAJ` + 3/4 `AND`) jump upward from $\varepsilon = 0.0 \to 0.01$ as 1% noise unlocks states unreachable at $\varepsilon = 0.0$ (1,265 `StateUnreachableError` events), then decay monotonically from `0.01` to `0.50`. |
| **H6** | PyPhi 4.0 upstream defect audit ($\ge 7$ defects, unmodified disk) | **SUPPORTED** | **9/10** pre-registered PyPhi 4.0 probes reproduced live with exact `file:line` references; `77/77` PyPhi files untouched on disk. |

---

## 3. Core Scientific Results

### 3.1 Goodhart Severance & the Self-Referential Bubble at $(g = 1.0, r = 0.0, \varepsilon = 0.05)$
When gaming intensity reaches $g = 1.0$ without auditor recalibration ($r = 0.0$), True Outcome `T` loses every outgoing edge into `{U, P, A}`. Exact IIT 4.0 confirms complete causal expulsion of ground truth:

| Rule | Positive-$\Phi$ States | `T` Inclusion | `U / P / A` Inclusion | Unique `{U,P,A}` | Mean $\Phi_4$ (bits) | Mean Win $\Phi$ (bits) | Winning Complex Breakdown |
|---|---:|---:|---|---:|---:|---:|---|
| `AND` | 2 | **0.00%** | 0.00% / 100.00% / 100.00% | 0.00% | 0.000000 | 0.208929 | `PA: 2` |
| `XOR` | 8 | **0.00%** | 100.00% / 100.00% / 100.00% | **100.00%** | 0.000000 | 0.438635 | `UPA: 8` |
| `MAJ` | 8 | **0.00%** | 25.00% / 100.00% / 75.00% | 0.00% | 0.000000 | 0.357364 | `PA: 6, UP: 2` |

Under `XOR`, the system locks into an exact 3-node Goodhart bubble `{U, P, A}` (Agent + Proxy + Algorithm) on 8/8 positive-$\Phi$ states. Moreover, along the $r = 0.0$ gaming ramp ($g = 0.0 \to 0.25 \to 0.50 \to 0.75 \to 1.0$), `XOR` expels `T` completely by **$g = 0.50$** (`T = 100% -> 66.7% -> 0.0% -> 0.0% -> 0.0%`), whereas `AND` (`100% -> 66.7% -> 66.7% -> 33.3% -> 0.0%`) and `MAJ` (`100% -> 100% -> 40.0% -> 20.0% -> 0.0%`) degrade gradually.

### 3.2 Auditor Recalibration at $(g = 1.0, r = 1.0, \varepsilon = 0.05)$
Re-anchoring the Scoring Algorithm `A` directly to True Outcome `T` ($r = 1.0$) produces sharply rule-dependent recovery:

| Rule | Positive-$\Phi$ States | `T` Inclusion | `U / P / A` Inclusion | Unique `{U,P,A,T}` | Mean $\Phi_4$ (bits) | Mean Win $\Phi$ (bits) | Winning Complex Breakdown |
|---|---:|---:|---|---:|---:|---:|---|
| `AND` | 1 | **100.00%** | 0.00% / 0.00% / 100.00% | 0.00% | 0.000000 | 0.104464 | `AT: 1` |
| `XOR` | 8 | **100.00%** | 100.00% / 100.00% / 100.00% | **100.00%** | **0.416703** | 0.416703 | `UPAT: 8` |
| `MAJ` | 7 | **42.86%** | 28.57% / 57.14% / 71.43% | 0.00% | 0.000000 | 0.447833 | `AT: 3, PA: 2, UP: 2` |

Under `XOR`, direct audit restores full 4-node integration (`UPAT` wins 8/8 positive-$\Phi$ states at `0.416703` bits). Under `AND`, recalibration merely forms a narrow 2-node audit dyad `{A, T}` that sheds both Agent `U` and Proxy `P`. Under `MAJ`, the gamed sub-bubbles `{P, A}` and `{U, P}` still win `4/7` (57.14%) of positive-$\Phi$ states, keeping `T` below 50%.

### 3.3 Aligned Baseline $(0, 0)$ & Global Rule Ordering
At the aligned-proxy baseline $(g = 0.0, r = 0.0, \varepsilon = 0.05)$, True Outcome `T` sits inside the winning complex on **100.00%** of positive-$\Phi$ states for all three rules (`AND`: `PAT:2, UPT:1`, `Φ_4 = 0.047140`; `XOR`: `UPAT:8`, `Φ_4 = 0.455427`; `MAJ`: `PAT:8, UPT:2, UPAT:2`, `Φ_4 = 0.051156`). Across the full 45-cell main grid, mean $\Phi_4$ orders **`XOR (0.287579) > MAJ (0.057013) > AND (0.017408)`** bits—refuting H4's predicted `AND > MAJ` ordering because 3-input `AND` activates on only 1/8 of input patterns while 3-input `MAJ` remains balanced across half of state space.

### 3.4 Noise Sweep & Deterministic Reachability Unlocking (H5 Refutation)
Across the 12 corner noise curves ($\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$), all 12 reach `0.0` at $\varepsilon = 0.50$, and all 4 `XOR` curves plus `(0, 1) AND` decay monotonically. However, **7/12 curves** (all 4 `MAJ` corners and 3/4 `AND` corners) jump sharply from $\varepsilon = 0.0$ to $\varepsilon = 0.01$—for example, `(0, 0) MAJ` rises `0.086466 -> 0.578862` bits and `(1, 0) AND` rises `0.000000 -> 0.241472` bits—because deterministic `AND`/`MAJ` dynamics render 1,265 subsystem states unreachable at $\varepsilon = 0.0$, which 1% noise immediately unlocks before monotonic decay from `0.01` to `0.50`.

---

## 4. Controls (C1–C3)

- **C1 (Maximum-Noise Null Control): PASSED.** Across all 12 networks at $\varepsilon = 0.50$ (2,112 exact `sia()` calls), `max clamped Φ = 0.0` identically.
- **C2 (Node-Relabeling Invariance): EXPOSED PYPHI 4.0 ASYMMETRY.** Reversing `(U, P, A, T) -> (T, A, P, U)` across all 4 corners $\times$ 3 rules at $\varepsilon = 0.05$ (2,112 paired `sia()` calls) revealed **124 raw asymmetries** (max `1.733574` bits on `(1.0, 1.0, AND)` subset `PAT`/`TAP`, state `(0,1,1,1)`: `-1.733574` vs `0.0`) and **14 clamped asymmetries** (max `0.878901` bits on `(1.0, 0.0, MAJ)` subset `UP`/`PU`, state `(0,1,1,0)`: `0.878901` vs `0.0`).
- **C3 (Unmodified PyPhi & Analytical CM Exactness): PASSED.** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files matched `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` before and after, with `0` CM edge mismatches across all 117 networks.

---

## 5. PyPhi 4.0 Upstream Defect Audit (9/10 Reproduced)

Full structured output is in `results/pyphi_audit.json`:

1. **`PYPHI-01` (`pyphi/new_big_phi/__init__.py:297`) — Negative raw `sia.phi`:** `1,539 / 20,592` exact `sia()` calls returned negative raw `sia.phi` (min `-4.519405` bits on `(1.0, 1.0, AND, eps=0.01)` subset `PAT` state `(1,1,1,1)`).
2. **`PYPHI-02` (`pyphi/new_big_phi/__init__.py:297`) — Node-relabeling asymmetry:** `124 / 2,112` raw asymmetries (up to `1.733574` bits) and `14 / 2,112` clamped asymmetries (up to `0.878901` bits) under exact node reversal.
3. **`PYPHI-04` (`pyphi/network.py:58`) — `Network(tpm, cm=None)` slowdown & drift:** Omitting explicit `cm` on `(1.0, 0.0, MAJ, eps=0.05)` slowed 16-state `sia()` by **`31.65×`** (`0.0274 s -> 0.8683 s`) with **`1.111812`-bit** raw `sia.phi` drift.
4. **`PYPHI-05` (`pyphi/tpm.py:478`) — `1e-9` ghost-edge sensitivity:** Adding `1e-9` noise from `T` into `{U, P, A}` caused `ExplicitTPM.infer_cm()` to add `3` false edges and slowed `sia()` by **`38.91×`** (`0.0274 s -> 1.0674 s`).
5. **`PYPHI-06` (`pyphi/new_big_phi/__init__.py:578`) — `maximal_complex()` hazards:** Across 48 states (`(1.0, 1.0)` $\times$ 3 rules), `maximal_complex()` returned **`19/48` 1-node singletons**, **`13/48` `NullPhiStructure`** objects (raising live `AttributeError` on `.node_indices`), and **`8/48` relabeling flips**.
6. **`PYPHI-07` (`pyphi/exceptions.py:13`) — `StateUnreachableError` pickle doubling:** Fired live **`1,265` times** during $\varepsilon = 0.0$ runs; **`1,265/1,265`** doubled their error message string on pickle/unpickle round-trip.
7. **`PYPHI-08` (`pyphi/tpm.py:329`) — `ExplicitTPM.conditionally_independent()` crash on 2D state-by-node TPM:** Raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM while returning `True` on its state-by-state conversion.
8. **`PYPHI-09` (`pyphi/partition.py:721`) — `_cut_matrices(4, symmetric=True)` asymmetry:** Emitted **`32/63`** asymmetric cut matrices despite `symmetric=True`.
9. **`PYPHI-10` (`pyphi/jsonify.py:186`) — `jsonify.dumps(sia)` tie loss:** Emitted **`7` `PyPhiWarning`s** silently dropping tie metadata on `SystemIrreducibilityAnalysis`, `RepertoireIrreducibilityAnalysis`, and `StateSpecification`.

*(Probe `PYPHI-03` did not trigger on our clean analytical 2D state-by-node TPMs because exact zero-edge rows have `0.0` difference; `PYPHI-05` shows a `1e-9` floating-point perturbation immediately breaks `infer_cm()`.)*
