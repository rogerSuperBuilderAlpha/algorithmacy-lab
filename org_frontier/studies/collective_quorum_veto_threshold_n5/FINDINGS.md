# Findings: Collective k-of-3 Human Quorum Veto vs. Algorithmic Proposer (n = 5)

**Study ID:** `org_frontier/studies/collective_quorum_veto_threshold_n5`  
**Branch:** `study/dec18-collective-veto-quorum-n5`  
**Date:** 2026-12-18  
**Runtime:** `272.09 s` full sweep (`--jobs 2`); `13.21 s` quick verification (`--quick --jobs 2`)  
**Scale:** `84` exact `n = 5` networks (`20` main-grid + `60` extra noise-sweep + `4` C2 reversed-node networks), `60,770` exact `pyphi.new_big_phi.sia()` calls, plus `9,118` live `StateUnreachableError` catches at `eps = 0.0`.

---

## 1. Executive Summary

When three human stakeholders \((H_1, H_2, H_3)\) share governance over a binding institutional outcome \(O\) with an algorithmic proposer \(A\) in a 5-node star \((H_1, H_2, H_3, A, O)\):

1. **50/50 shared authority already triggers 100% human expulsion across every voting rule.** At `a = 0.50` and `a = 0.75` (`eps = 0.05`), the 2-node algorithmic dyad `{A, O}` uniquely wins **32/32 states (100%)** under `k1_OR`, `k2_MAJ`, `k3_AND`, and `PARITY_XOR`, driving human inclusion to **0.0%** everywhere. Because `A` has a direct 1-to-1 channel to `O` while the three humans share weight `1 - a` through a 3-input quorum bottleneck, `Phi_{A,O}` (`0.299362`–`0.316222` bits at `a = 0.50`) dwarfs whole-system `Phi_5` (`0.000000`–`0.005788` bits).
2. **2-of-3 majority (`k2_MAJ`) collapses to zero whole-system integration (`Phi_5 = 0.000000` bits) at every authority level.** Because any 2-of-3 majority state contains at least one redundant voter whose cut leaves `O` unchanged, both `Phi_5` and 4-node human-quorum `Phi_4` are identically `0.000000` bits across the entire main grid. Yet at `a = 0.25` (75% human weight), `k2_MAJ` preserves the highest *any-human* inclusion (**85.7%**) via fractured 2-node `{H_j, O}` pairs, whereas `PARITY_XOR` preserves the highest *per-human* inclusion (**40.0%**) via intact 4-node `{H_1, H_2, H_3, O}` complexes.
3. **Unilateral veto (`k1_OR`) and unanimity (`k3_AND`) are exact De Morgan twins** (`max |dTPM| = 1.11e-16`, `0/4,160` clamped `Phi` violations) and outperform `PARITY_XOR` on pure-human `a = 0.0` mean 4-node `Phi_4` (`0.116335` vs `0.054973` bits), while `PARITY_XOR` leads on main-grid `Phi_5` (`0.002237` vs `0.001438` bits) and is the **only** rule that keeps all three humans together in `{H_1, H_2, H_3, O}` on 100% (8/8) of positive-`Phi` states at `a = 0.0`.
4. **Stochastic resonance appears on 3 of 12 noise curves** (`k2_MAJ` at `a = 0.00`, and De Morgan twins `k1_OR`/`k3_AND` at `a = 0.50`), where small noise (`eps = 0.01`) unlocks states that are unreachable at `eps = 0.0`.
5. **PyPhi 4.0 `n = 5` upstream audit reproduced 8/10 defects**, including a `134.972x` `cm=None` slowdown with `0.283731`-bit drift, a live `ValueError` crash in `ExplicitTPM.conditionally_independent()` at `pyphi/tpm.py:341`, `992/1,023` (`96.97%`) asymmetric matrices from `_cut_matrices(5, symmetric=True)`, and `781/3,328` raw relabeling asymmetries.

---

## 2. Controls & Environment Integrity

| Control | Scope | Outcome | Exact Metrics |
|---|---|---|---|
| **C1** TPM/CM/noise boundary | All 84 networks | **PASS** | All shapes `(32, 5)`, entries in `[0, 1]`, `eps = 0.50` gives `TPM = 0.5` and `Phi = 0.0`; `CM[A, :]=0` at `a=0`, `CM[H1:H3, :]=0` at `a=1`. |
| **C2** Node-relabeling invariance | 4 quorums at `a=0.50, eps=0.05` (`3,328` paired calls) | **PASS (clamped)** | `0/3,328` clamped asymmetries (`max |dPhi_clamped| = 0.0`); **781/3,328 raw asymmetries** up to `0.729214` bits. |
| **C3** Exact De Morgan duality | `k1_OR(s)` vs `k3_AND(1-s)` across 5 `a` values (`4,160` paired calls) | **PASS (clamped)** | `max |dTPM| = 1.11e-16`, `0/4,160` clamped violations (`max |dPhi_clamped| = 0.0`); **275/4,160 raw violations** up to `0.766405` bits. |

**PyPhi On-Disk Integrity & Environment Disclosure:**
- Combined SHA-256 across all **77** `site-packages/pyphi/**/*.py` files was identical before and after the run: `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52` (`0/77` files modified on disk).
- The virtual environment `/workspace/obgs-venv` contains an unused `graphillion.py` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not invoke `graphillion`.

---

## 3. Pre-Registered Hypotheses Verdicts (H1–H6: 2 Supported, 4 Refuted)

| Hypothesis | Verdict | Evidence from `results/summary.json` & `results/pyphi_audit.json` |
|---|---|---|
| **H1** Full authority (`a=1.0`) expels all humans | **SUPPORTED** | `{A, O}` uniquely wins `32/32` states (`100%`, `mean Phi_{A,O} = 1.671429` bits) across all 4 quorums; human inclusion `0.0%`; `Phi_5 = 0.000000` bits. |
| **H2** `Phi_5` ordering `PARITY_XOR > k2_MAJ > k1_OR, k3_AND` | **REFUTED** | `k2_MAJ` collapses to `0.000000` everywhere. Main-grid `Phi_5`: `PARITY_XOR (0.002237) > k1_OR = k3_AND (0.001438) > k2_MAJ (0.000000)`. At `a = 0.50`: `PARITY_XOR (0.005788) > k1_OR = k3_AND (0.004325) > k2_MAJ (0.000000)`. |
| **H3** `PARITY_XOR` leads human inclusion at `a = 0.50, 0.75` (`>= 50%` at `0.50`) | **REFUTED** | Total human expulsion already occurs at `a = 0.50` and `a = 0.75`: `{A, O}` wins `32/32` (`100%`) and human inclusion is `0.0%` across all 4 quorums. |
| **H4** At `a = 0.0`, `Phi_4` orders `PARITY_XOR > k2_MAJ > k1_OR = k3_AND` | **REFUTED** | `A` inclusion is `0.0%` and De Morgan duality holds (`k1_OR = k3_AND = 0.116335`), but `Phi_4` orders `k1_OR = k3_AND (0.116335) > PARITY_XOR (0.054973) > k2_MAJ (0.000000)` bits. |
| **H5** Monotonic noise decay across all 12 curves | **REFUTED** | `9/12` curves decay monotonically to `0.0` at `eps = 0.50`. `3/12` show stochastic resonance from `eps = 0.0` to `0.01`: `k2_MAJ a=0.00` (`0.0 -> 0.203860`) and `k1_OR/k3_AND a=0.50` (`0.350717 -> 0.360414`). |
| **H6** PyPhi 4.0 `n = 5` upstream audit (`>= 6` defects, `0/77` modified) | **SUPPORTED** | **8/10** probes reproduced with exact `file:line` references; `0/77` `site-packages/pyphi/` files modified. |

---

## 4. Main-Grid Results (20 Cells, `eps = 0.05`)

| Quorum | `a` | Mean `Phi_5` | Mean `Phi_4(H,O)` | Mean `Phi_{A,O}` | Mean Win `Phi` | Per-Human Inc | Any-Human Inc | `A` Inc | Unique `{A,O}` Wins | Unique `{H1,H2,H3,O}` Wins |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `k1_OR` | 0.00 | 0.000000 | 0.116335 | 0.000000 | 0.281042 | 41.7% | 100.0% | 0.0% | 0 / 16 | 2 / 16 |
| `k1_OR` | 0.25 | 0.001367 | 0.036694 | 0.066098 | 0.156711 | 22.2% | 50.0% | 50.0% | 12 / 24 | 2 / 24 |
| `k1_OR` | 0.50 | 0.004325 | 0.012164 | 0.316222 | 0.316222 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `k1_OR` | 0.75 | 0.001496 | 0.003638 | 0.540312 | 0.540312 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `k1_OR` | 1.00 | 0.000000 | 0.000000 | 1.671429 | 1.671429 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `k2_MAJ` | 0.00 | 0.000000 | 0.000000 | 0.000000 | 0.188540 | 33.3% | 100.0% | 0.0% | 0 / 24 | 0 / 24 |
| `k2_MAJ` | 0.25 | 0.000000 | 0.000000 | 0.056860 | 0.166411 | 28.6% | 85.7% | 14.3% | 4 / 28 | 0 / 28 |
| `k2_MAJ` | 0.50 | 0.000000 | 0.000000 | 0.299362 | 0.299362 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `k2_MAJ` | 0.75 | 0.000000 | 0.000000 | 0.558505 | 0.558505 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `k2_MAJ` | 1.00 | 0.000000 | 0.000000 | 1.671429 | 1.671429 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `k3_AND` | 0.00 | 0.000000 | 0.116335 | 0.000000 | 0.281042 | 41.7% | 100.0% | 0.0% | 0 / 16 | 2 / 16 |
| `k3_AND` | 0.25 | 0.001367 | 0.036694 | 0.066098 | 0.156711 | 22.2% | 50.0% | 50.0% | 12 / 24 | 2 / 24 |
| `k3_AND` | 0.50 | 0.004325 | 0.012164 | 0.316222 | 0.316222 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `k3_AND` | 0.75 | 0.001496 | 0.003638 | 0.540312 | 0.540312 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `k3_AND` | 1.00 | 0.000000 | 0.000000 | 1.671429 | 1.671429 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `PARITY_XOR` | 0.00 | 0.000000 | 0.054973 | 0.000000 | 0.054973 | 100.0% | 100.0% | 0.0% | 0 / 8 | 8 / 8 |
| `PARITY_XOR` | 0.25 | 0.002699 | 0.036738 | 0.056860 | 0.079384 | 40.0% | 40.0% | 60.0% | 12 / 20 | 8 / 20 |
| `PARITY_XOR` | 0.50 | 0.005788 | 0.019692 | 0.299362 | 0.299362 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `PARITY_XOR` | 0.75 | 0.002699 | 0.003740 | 0.558505 | 0.558505 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |
| `PARITY_XOR` | 1.00 | 0.000000 | 0.000000 | 1.671429 | 1.671429 | 0.0% | 0.0% | 100.0% | 32 / 32 | 0 / 32 |

---

## 5. Noise Sweep & Stochastic Resonance (12 Curves)

Mean winning clamped `Phi` across `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`:

| Curve | `eps = 0.0` | `eps = 0.01` | `eps = 0.05` | `eps = 0.15` | `eps = 0.30` | `eps = 0.50` | Monotonic? |
|---|---:|---:|---:|---:|---:|---:|---|
| `k1_OR \| a=0.00` | 0.764392 | 0.364428 | 0.281042 | 0.140932 | 0.041889 | 0.000000 | Yes |
| `k1_OR \| a=0.50` | 0.350717 | **0.360414** | 0.316222 | 0.218485 | 0.102269 | 0.000000 | **No (resonance)** |
| `k1_OR \| a=1.00` | 2.000000 | 1.931778 | 1.671429 | 1.106198 | 0.475718 | 0.000000 | Yes |
| `k2_MAJ \| a=0.00` | 0.000000 | **0.203860** | 0.188540 | 0.145952 | 0.076257 | 0.000000 | **No (resonance)** |
| `k2_MAJ \| a=0.50` | 0.339799 | 0.331758 | 0.299362 | 0.218297 | 0.105895 | 0.000000 | Yes |
| `k2_MAJ \| a=1.00` | 2.000000 | 1.931778 | 1.671429 | 1.106198 | 0.475718 | 0.000000 | Yes |
| `k3_AND \| a=0.00` | 0.764392 | 0.364428 | 0.281042 | 0.140932 | 0.041889 | 0.000000 | Yes |
| `k3_AND \| a=0.50` | 0.350717 | **0.360414** | 0.316222 | 0.218485 | 0.102269 | 0.000000 | **No (resonance)** |
| `k3_AND \| a=1.00` | 2.000000 | 1.931778 | 1.671429 | 1.106198 | 0.475718 | 0.000000 | Yes |
| `PARITY_XOR \| a=0.00` | 0.250000 | 0.060978 | 0.054973 | 0.040447 | 0.019688 | 0.000000 | Yes |
| `PARITY_XOR \| a=0.50` | 0.339799 | 0.331758 | 0.299362 | 0.218297 | 0.105895 | 0.000000 | Yes |
| `PARITY_XOR \| a=1.00` | 2.000000 | 1.931778 | 1.671429 | 1.106198 | 0.475718 | 0.000000 | Yes |

At `eps = 0.0`, deterministic feedback `H1 = H2 = H3 = A = O(t-1)` restricts reachable states to the 4 unanimous states `(0,0,0,0,0), (0,0,0,0,1), (1,1,1,1,0), (1,1,1,1,1)` (triggering 9,118 live `StateUnreachableError` catches across the 28 unreachable states). Under `k2_MAJ` at `a = 0.00`, no single voter is pivotal in a unanimous state, so `winPhi = 0.0`; adding `eps = 0.01` noise unlocks the 2-1 split states and jumps `winPhi` to `0.203860` bits.

---

## 6. PyPhi 4.0 `n = 5` Upstream Software-Engineering Audit (8/10 Reproduced)

| Probe | Reproduced? | PyPhi `file:line` | Observed `n = 5` Evidence |
|---|---|---|---|
| **D1** Negative raw `sia.phi` | **Yes** | `pyphi/new_big_phi/__init__.py:297` | `4,649 / 60,770` (`7.65%`) negative calls; min `-4.307221` bits (`k1_OR, a=0, eps=0.01, state=(0,1,1,1,0), subset={H1,H2,H3,O}`). |
| **D2** C2 node-relabeling asymmetry | **Yes** | `pyphi/new_big_phi/__init__.py:297` | `781 / 3,328` raw asymmetries up to `0.729214` bits (`0` clamped asymmetries). |
| **D3** C3 De Morgan duality violation | **Yes** | `pyphi/new_big_phi/__init__.py:297` | `275 / 4,160` raw duality violations up to `0.766405` bits (`0` clamped violations; `max |dTPM| = 1.11e-16`). |
| **D4** `ExplicitTPM.infer_cm()` mutation | No | `pyphi/tpm.py:478` | `0/20` main-grid star networks mutated (`0` false edges; star edges have large marginal effects). |
| **D5** `Network(tpm, cm=None)` slowdown & drift | **Yes** | `pyphi/network.py:58` | **`134.972x` slowdown** (`0.0086 s -> 1.1541 s`, 7 true edges -> 25 dense edges) and **`0.283731`-bit `Phi` drift** on `n = 5`. |
| **D6** `1e-9` ghost edge | **Yes** | `pyphi/tpm.py:478` | `+1e-9` perturbation on `H1 -> O` adds `1` false edge (`5 -> 6`) and causes **`31.576x` `sia()` slowdown** (`0.00089 s -> 0.02799 s`). |
| **D7** `maximal_complex()` anomalies | No | `pyphi/new_big_phi/__init__.py:578 / :519` | `0/24` singletons, `0` `NullPhiStructure`, `0` relabeling flips on `a = 0.50` where `{A, O}` dominates cleanly. |
| **D8** `ExplicitTPM.conditionally_independent()` | **Yes** | `pyphi/tpm.py:329` (crash at `pyphi/tpm.py:341`) | **Live crash** on valid 2D `(32, 5)` state-by-node TPM: `ValueError: operands could not be broadcast together with shapes (32,5) (2,2,2,2,2,5)`. |
| **D9** `StateUnreachableError` pickle doubling | **Yes** | `pyphi/exceptions.py:13` | `9,118` live catches at `eps = 0.0`; pickle & `ProcessPoolExecutor` double message length (`61 -> 107` chars). |
| **D10** `_cut_matrices(5, symmetric=True)` | **Yes** | `pyphi/partition.py:721` | **`992 / 1,023` (`96.97%`) asymmetric matrices** returned when `symmetric=True` at `n = 5`. |

---

## 7. Reproduction

```bash
# Fast CI verification (~13 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.collective_quorum_veto_threshold_n5.study --quick --jobs 2

# Full exact n = 5 sweep (~4.5 min)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.collective_quorum_veto_threshold_n5.study --jobs 2
```
