# Findings: Heterogeneous Rule Mismatch (n = 4)

**Study:** `org_frontier/studies/heterogeneous_rule_mismatch_n4`  
**Branch:** `study/dec18-heterogeneous-rules-n4`  
**Pre-registration Commit:** `66afe940994e20b6a195d6b4378015e0c1b20ca0` (`hypotheses.md` pushed alone before any PyPhi execution)  
**Engine:** Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`), `pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`.

---

## 1. Executive Summary

We tested whether **mechanism-rule mismatch** between human nodes `{H1, H2}` and algorithmic/outcome nodes `{A, O}` fragments whole-system integration in an `n = 4` recurrent ring-plus-chords network (`d_in = (2, 3, 3, 2)`, `d_out = (2, 2, 3, 3)`, no self-loops, `10` directed edges). Across **67 unique networks** (**74** logical evaluations: 32 main-grid + 42 corner-noise) and **13,648 exact `sia()` calls** (runtime `120.60 s`):

- **Controls:** **C1 PASS**, **C2 (clamped) PASS** (`0/704` clamped asymmetries; `67/704` raw asymmetries due to PyPhi's negative-`sia` tie/short-circuit defect), **C3 PASS** (`0/60` `infer_cm` mutations; `0/77` PyPhi `.py` files modified).
- **Hypotheses:** **3 supported (H1, H3, H6), 3 refuted (H2, H4, H5)**:
  - **H1 SUPPORTED:** Homogeneous diagonal mean `Phi_4 = 0.254631` bits vs. heterogeneous off-diagonal `0.066766` bits (**`+0.187865` bits**, `>= 0.15`; a `3.81x` homogeneous advantage).
  - **H2 REFUTED:** `Phi_4(AND, XOR) = 0.050926` bits vs. `Phi_4(XOR, AND) = 0.036986` bits — right sign, but gap `+0.013941` bits falls below the `+0.05` threshold. (By contrast, `(MAJ, XOR)` vs. `(XOR, MAJ)` exhibits a massive `9.01x` directional asymmetry: `0.204483` vs. `0.022696` bits.)
  - **H3 SUPPORTED:** Under heterogeneous rule mismatch (`12` off-diagonal pairs at `c = 1.0, eps = 0.05`), mean AI-subsystem `{A, O}` inclusion is **`56.51%`** vs. human `{H1, H2}` inclusion **`29.43%`** (**`+27.08 pp`**, far exceeding the `+5.0 pp` threshold).
  - **H4 REFUTED:** `(XOR, XOR)` achieves the highest full-system win rate and **`12/12`** heterogeneous pairs win `<= 25%` (with `9/12` at `0.0%`), but `(XOR, XOR)` itself wins only **`50.0%`** (`8/16` states; the other `8/16` have zero multi-node integration), below the pre-registered `>= 75%` bar.
  - **H5 REFUTED:** All 3 homogeneous corners AND all 4 mixed corners are strictly monotonically non-increasing in `eps` (`0/4` mixed-corner noise bumps `> 1e-4`).
  - **H6 SUPPORTED:** **`9/11`** catalogued PyPhi 4.0 upstream defects reproduced (threshold `>= 7`).

---

## 2. Controls & Environment Disclosure (C1–C3)

| Control | Criterion | Result | Exact Numbers |
|---|---|---|---|
| **C1** | `eps = 0.50` null (`p = 0.5` everywhere) | **PASS** | `7/7` corner networks: `max_clamped_phi = 0.000000` |
| **C2** | Node-relabeling invariance (`pi = (2, 3, 0, 1)`, 4 networks, 704 pairs) | **PASS (clamped)** / **Raw defect reproduced** | Clamped: `0/704` asymmetries (`max = 1.33e-15`). Raw: `67/704` asymmetries (`max = 0.925996` bits) |
| **C3** | Analytic CM exactness + PyPhi source purity | **PASS** | `0/60` `infer_cm` mutations on `eps < 0.5` networks; **`0/77`** PyPhi `.py` files modified vs. `pyphi-1.2.1.dev1470+gb78d0e342.dist-info/RECORD` |

**Unused stub disclosure:** The box environment `/workspace/obgs-venv/lib/python3.13/site-packages/` contains a 401-byte `graphillion.py` stub whose `setset` class raises `RuntimeError` if invoked (because `graphillion` could not be compiled on this Linux box). Whole-system `pyphi.new_big_phi.sia()` never calls `graphillion.setset`; all `13,648` exact `sia()` calls executed without touching this stub.

---

## 3. Main 16-Pair Grid (`c = 1.0, eps = 0.05`)

| `(r_H, r_A)` | Type | Mean `Phi_4` | Mean Winning `Phi` | Full-System Win Rate | Human `{H1,H2}` Incl. | AI `{A,O}` Incl. | Winner Sizes `{0,2,3,4}` |
|---|---|---:|---:|---:|---:|---:|---|
| `(AND, AND)` | Diag | 0.182093 | 0.418751 | 0.0% | 28.1% | 34.4% | `{0:7, 2:7, 3:2, 4:0}` |
| `(AND, OR)` | Off | 0.009238 | 0.090306 | 0.0% | 0.0% | 25.0% | `{0:12, 2:4, 3:0, 4:0}` |
| `(AND, MAJ)` | Off | 0.015346 | 0.194866 | 0.0% | 21.9% | 62.5% | `{0:4, 2:9, 3:3, 4:0}` |
| `(AND, XOR)` | Off | 0.050926 | 0.537696 | 0.0% | 21.9% | 78.1% | `{0:2, 2:10, 3:4, 4:0}` |
| `(OR, AND)` | Off | 0.009238 | 0.090306 | 0.0% | 0.0% | 25.0% | `{0:12, 2:4, 3:0, 4:0}` |
| `(OR, OR)` | Diag | 0.182093 | 0.418751 | 0.0% | 28.1% | 34.4% | `{0:7, 2:7, 3:2, 4:0}` |
| `(OR, MAJ)` | Off | 0.015346 | 0.194866 | 0.0% | 21.9% | 62.5% | `{0:4, 2:9, 3:3, 4:0}` |
| `(OR, XOR)` | Off | 0.135601 | 0.530358 | 0.0% | 15.6% | 81.3% | `{0:2, 2:11, 3:3, 4:0}` |
| `(MAJ, AND)` | Off | 0.094279 | 0.212750 | 0.0% | 31.3% | 40.6% | `{0:6, 2:7, 3:3, 4:0}` |
| `(MAJ, OR)` | Off | 0.094279 | 0.212750 | 0.0% | 31.3% | 40.6% | `{0:6, 2:7, 3:3, 4:0}` |
| `(MAJ, MAJ)` | Diag | 0.000000 | 0.350729 | 0.0% | 43.8% | 50.0% | `{0:2, 2:12, 3:2, 4:0}` |
| `(MAJ, XOR)` | Off | 0.204483 | 0.580683 | 12.5% | 37.5% | 87.5% | `{0:0, 2:10, 3:4, 4:2}` |
| `(XOR, AND)` | Off | 0.036986 | 0.351215 | 6.3% | 56.3% | 56.3% | `{0:4, 2:1, 3:10, 4:1}` |
| `(XOR, OR)` | Off | 0.112772 | 0.308886 | 12.5% | 56.3% | 53.1% | `{0:4, 2:3, 3:7, 4:2}` |
| `(XOR, MAJ)` | Off | 0.022696 | 0.283090 | 0.0% | 59.4% | 65.6% | `{0:0, 2:8, 3:8, 4:0}` |
| `(XOR, XOR)` | Diag | 0.654337 | 0.654337 | 50.0% | 50.0% | 50.0% | `{0:8, 2:0, 3:0, 4:8}` |

At weaker coupling `c = 0.5, eps = 0.05`, `Phi_4` drops roughly `3-6x` across every pair (`(XOR, XOR) = 0.203599`, `(MAJ, XOR) = 0.048963`, `(AND, AND) = 0.031212`, `(MAJ, MAJ) = 0.000000`), while the AI-over-human inclusion gap persists across heterogeneous pairs (e.g., `(AND, XOR)`: `75.0%` AI vs `15.6%` human; `(OR, XOR)`: `75.0%` vs `28.1%`). Interestingly, `(MAJ, XOR)` at `c = 0.5` doubles its full-system win rate from `12.5%` to `25.0%` (`H_inc = 75.0%, AI_inc = 75.0%`).

### Key Structural Findings

1. **Rule mismatch severely depresses whole-system `Phi_4`, with one striking exception:** Homogeneous diagonal pairs average `0.254631` bits vs. `0.066766` off-diagonal (`3.81x`), and `(AND, OR)`/`(OR, AND)` collapse to `0.009238` bits (a `94.9%` drop from homogeneous `(AND, AND)`/`(OR, OR)`) with **`0.0%` human inclusion**. Yet homogeneous `(MAJ, MAJ)` has `Phi_4 = 0.000000` (fragmenting entirely into 2- and 3-node sub-complexes), whereas mismatching `MAJ` humans with an `XOR` algorithm `(MAJ, XOR)` raises `Phi_4` to `0.204483` bits — the **second-highest** in the entire 16-pair grid.
2. **Algorithmic subsystem dominance under mismatch:** Across the 12 heterogeneous pairs at `c = 1.0`, `{A, O}` out-includes `{H1, H2}` by **`+27.08 pp`** (`56.51%` vs. `29.43%`). Whenever `r_A = XOR` and `r_H != XOR`, AI inclusion jumps to `78.1%-87.5%` while human inclusion stays at `15.6%-37.5%`: the non-monotone, higher-fanout `{A, O}` pair forms a tightly integrated 2-node or 3-node core that excludes at least one human in most states.
3. **Boolean duality holds cleanly:** `(AND, AND)` == `(OR, OR)` (`0.182093`), `(AND, OR)` == `(OR, AND)` (`0.009238`), `(AND, MAJ)` == `(OR, MAJ)` (`0.015346`), and `(MAJ, AND)` == `(MAJ, OR)` (`0.094279`). However, `(AND, XOR) = 0.050926` != `(OR, XOR) = 0.135601` and `(XOR, AND) = 0.036986` != `(XOR, OR) = 0.112772` because `XOR` is not self-dual under bit-inversion on even-in-degree (`k = 2`) nodes (`XOR(1-x1, 1-x2) = XOR(x1, x2)`, whereas `XOR(1-x1, 1-x2, 1-x3) = 1 - XOR(x1, x2, x3)`).

---

## 4. Corner Noise Sweeps (`c = 1.0`, `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

| Pair | `eps=0.0` (`unreach`) | `eps=0.01` | `eps=0.05` | `eps=0.15` | `eps=0.30` | `eps=0.50` | Monotone? |
|---|---:|---:|---:|---:|---:|---:|---|
| `(XOR, XOR)` | 0.750000 (92) | 0.731510 | 0.654337 | 0.446326 | 0.164310 | 0.000000 | Yes |
| `(AND, AND)` | 0.250000 (129) | 0.234982 | 0.182093 | 0.090497 | 0.024227 | 0.000000 | Yes |
| `(MAJ, MAJ)` | 0.000000 (34) | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | Yes |
| `(XOR, AND)` | 0.048161 (102) | 0.045756 | 0.036986 | 0.020286 | 0.006307 | 0.000000 | Yes |
| `(AND, XOR)` | 0.064215 (106) | 0.061411 | 0.050926 | 0.029832 | 0.010373 | 0.000000 | Yes |
| `(XOR, MAJ)` | 0.025937 (45) | 0.025311 | 0.022696 | 0.015730 | 0.006129 | 0.000000 | Yes |
| `(MAJ, XOR)` | 0.265322 (60) | 0.251900 | 0.204483 | 0.117326 | 0.039370 | 0.000000 | Yes |

Every single corner — homogeneous and mixed alike — decays smoothly and monotonically to `0.000000` at `eps = 0.50`. Despite `568` total `StateUnreachableError` exceptions at `eps = 0.0`, adding `eps = 0.01` noise never produces a net increase in mean `Phi_4`.

---

## 5. PyPhi 4.0 Upstream Defect Audit (`9/11` Reproduced)

Full structured output is in `results/pyphi_audit.json`:

| ID | File:Line | Reproduced | Evidence in This Study |
|---|---|---|---|
| `PYPHI-01` | `new_big_phi/__init__.py:297-413` | **YES** | `770` negative raw `sia.phi` values across `11,792` sweep calls (min `-4.118731` bits) |
| `PYPHI-02` | `new_big_phi/__init__.py:297-413`, `subsystem.py:1039-1056`, `new_big_phi/__init__.py:369-409` | **YES** | `67/704` raw relabeling asymmetries (max `0.925996` bits); `0/704` clamped asymmetries (max `1.33e-15`) |
| `PYPHI-03` | `tpm.py:478` | No | `0/60` `infer_cm` mutations across clean `eps < 0.5` networks |
| `PYPHI-04` | `network.py:58-75` | No | `cm=None` slowdown `1.169x` (`3.5832 s` vs `3.0644 s`), `0/48` clamped drift (max `2.22e-16`) |
| `PYPHI-05` | `tpm.py:478` | **YES** | `1e-9` single-entry TPM perturbation adds `1-2` ghost edges in `3/3` probes |
| `PYPHI-06` | `new_big_phi/__init__.py:578` | **YES** | `maximal_complex()` returns `NullPhiStructure` on `13/48` states (`0` singletons, `0` relabeling flips) |
| `PYPHI-07` | `new_big_phi/__init__.py:519-526` | **YES** | `NullPhiStructure` lacks `.node_indices` (`AttributeError`), hit `13` times in `maximal_complex()` |
| `PYPHI-08` | `tpm.py:329` | **YES** | `ExplicitTPM(tpm_2d).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` |
| `PYPHI-09` | `exceptions.py:13-19` | **YES** | `StateUnreachableError` message doubles on pickle round-trip (`568/568` live exceptions; direct `58 -> 104` chars) |
| `PYPHI-10` | `partition.py:721` | **YES** | `_cut_matrices(4)` returns `4,032/4,095` asymmetric matrices |
| `PYPHI-11` | `validate.py:121-132`, `subsystem.py:110-111` | **YES** | On `(XOR, XOR)` at `eps = 0.0`, `VALIDATE_SUBSYSTEM_STATES=True` raises `92` subset `StateUnreachableError`s (including `4` on states reachable in the full system) vs `88` with validation off |
