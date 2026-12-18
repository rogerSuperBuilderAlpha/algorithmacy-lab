# Findings: Algorithmic River-Basin Water Allocation & Compact Governance (n = 5)

- **Study directory:** `org_frontier/studies/algorithmic_water_basin_allocation_n5/`
- **Date:** 2026-12-18
- **Environment:** `/workspace/obgs-venv/bin/python`, pinned PyPhi `b78d0e342` (IIT 4.0 `pyphi.new_big_phi.sia`), `--jobs 2`, total runtime `526.83 s`.
- **PyPhi integrity:** All `77/77` `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi` remained untouched on disk (SHA-256 before and after: `452919a51cbba61310537ca451e77fc6ad8561589ba8340f784747f75d70bc20`).
- **Environment disclosure:** A minimal `graphillion` stub exists at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (raising `RuntimeError` if `setset` is instantiated) because `graphillion` could not be compiled on this box. Whole-system IIT 4.0 `pyphi.new_big_phi.sia()` and `maximal_complex()` never call `graphillion`; the stub remained unused throughout every run.
- **Scale:** `63` unique exact `n = 5` networks (`39` main-grid networks at `eps = 0.05` + `24` additional noise-sweep networks across `eps in {0.01, 0.15, 0.30, 0.50}`), `32` states × `26` multi-node subsets (`|S| >= 2`) = **`52,416` exact sweep `sia()` calls** (plus `576` control `sia()` calls and audit probes).

---

## 1. Summary of Pre-Registered Hypotheses (H1–H6)

| Hypothesis | Verdict | Exact Empirical Result |
|---|---|---|
| **H1** (Lock-in at `g=1.0, f=0.0`) | **Supported** | `{A, B}` uniquely wins **`100.0%`** across all 3 rules (`XOR`: `16/16`, `AND`: `8/8`, `MAJ`: `24/24`); `U = D = E = 0.0%`, `mean Phi_5 = 0.000000` bits. |
| **H2** (Veto recovery at `g=1.0, f=1.0`) | **Refuted** | Steward `E` recovers `>= 50%` in all 3 rules (`XOR 100.0%`, `MAJ 78.57%`, `AND 66.67%`), and `XOR` reaches `100.0%` for all 5 nodes (`8/8` unique `UDABE`, `mean Phi_5 = 0.172119` bits). However, water users `U` and `D` fall below `50%` under `AND` (`46.67%`, `unique 5-node = 6.67%`, `mean Phi_5 = 0.149988` bits) and `MAJ` (`39.29%`, `unique 5-node = 0.0%`, `mean Phi_5 = 0.000000` bits). |
| **H3** (Boundary `g=0` + `XOR` 5-node dominance at both anchors) | **Refuted** | At `g = 0.0`, `A = 0.0%` and `mean Phi_5 = 0.000000` across all `9/9` cells (`XOR` yields `100%` unique `UDBE`). At `(1.0, 1.0)`, `XOR` leads (`0.172119` bits, `100.0%` unique 5-node). **However**, at the hybrid interior `(0.5, 1.0)`, all 3 rules drop to `0.0%` unique 5-node wins and `AND` (`0.020854` bits) exceeds `XOR` (`0.006041` bits, below `0.05`; `MAJ = 0.002734` bits). |
| **H4** (Main-grid `mean Phi_5` ordering) | **Supported** | Main-grid mean clamped `Phi_5` strictly orders **`XOR (0.025146) > AND (0.022574) > MAJ (0.000511)`** bits. |
| **H5** (Monotonic noise decay to `0.0`) | **Supported** | All `6/6` anchor × rule curves decay monotonically across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` to `0.000000` bits at `eps = 0.50`. |
| **H6** (PyPhi 4.0 upstream audit on `n=5`) | **Supported** | **`8/8`** upstream PyPhi 4.0 defects reproduced with exact `file:line` references in `results/pyphi_audit.json`. |

---

## 2. Main `(g, f)` Grid Results (`eps = 0.05`)

### XOR Rule
| `(g, f)` | `mean Phi_5` (bits) | Unique `UDABE` | Unique `AB` | `U` incl. | `D` incl. | `A` incl. | `B` incl. | `E` incl. | Pos. states |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `(0.00, 0.00)` | `0.000000` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` | `16/32` |
| `(0.25, 0.00)` | `0.012664` | `0.0%` | `0.0%` | `87.5%` | `87.5%` | `0.0%` | `68.8%` | `59.4%` | `32/32` |
| `(0.50, 0.00)` | `0.003748` | `0.0%` | `31.3%` | `65.6%` | `65.6%` | `31.3%` | `46.9%` | `15.6%` | `32/32` |
| `(0.75, 0.00)` | `0.001152` | `0.0%` | `50.0%` | `50.0%` | `50.0%` | `50.0%` | `50.0%` | `0.0%` | `32/32` |
| `(1.00, 0.00)` | `0.000000` | `0.0%` | `100.0%` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.0%` | `16/32` |
| `(0.50, 0.50)` | `0.005948` | `0.0%` | `9.4%` | `78.1%` | `78.1%` | `9.4%` | `50.0%` | `40.6%` | `32/32` |
| `(0.50, 1.00)` | `0.006041` | `0.0%` | `0.0%` | `48.4%` | `48.4%` | `12.5%` | `71.9%` | `40.6%` | `32/32` |
| `(1.00, 0.25)` | `0.003044` | `0.0%` | `61.5%` | `7.7%` | `7.7%` | `69.2%` | `92.3%` | `34.6%` | `26/32` |
| `(1.00, 0.50)` | `0.008937` | `5.0%` | `35.0%` | `5.0%` | `5.0%` | `40.0%` | `100.0%` | `65.0%` | `20/32` |
| `(1.00, 0.75)` | `0.113248` | `21.9%` | `15.6%` | `37.5%` | `37.5%` | `81.3%` | `90.6%` | `84.4%` | `32/32` |
| `(1.00, 1.00)` | `0.172119` | `100.0%` | `0.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `8/32` |

### AND Rule (Key Regime Points)
| `(g, f)` | `mean Phi_5` (bits) | Unique `UDABE` | Unique `AB` | `U` / `D` incl. | `A` incl. | `B` incl. | `E` incl. |
|---|---:|---:|---:|---:|---:|---:|---:|
| `(0.00, 0.00)` | `0.000000` | `0.0%` | `0.0%` | `77.3%` | `0.0%` | `54.5%` | `9.1%` |
| `(0.50, 1.00)` | `0.020854` | `0.0%` | `0.0%` | `71.2%` | `0.0%` | `57.7%` | `26.9%` |
| `(1.00, 0.00)` | `0.000000` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` | `0.0%` |
| `(1.00, 0.50)` | `0.021994` | `4.3%` | `8.7%` | `17.4%` | `71.7%` | `73.9%` | `58.7%` |
| `(1.00, 0.75)` | `0.069395` | `4.5%` | `0.0%` | `20.5%` | `59.1%` | `68.2%` | `68.2%` |
| `(1.00, 1.00)` | `0.149988` | `6.7%` | `0.0%` | `46.7%` | `80.0%` | `66.7%` | `66.7%` |

### MAJ Rule (Key Regime Points)
| `(g, f)` | `mean Phi_5` (bits) | Unique `UDABE` | Unique `AB` | `U` / `D` incl. | `A` incl. | `B` incl. | `E` incl. |
|---|---:|---:|---:|---:|---:|---:|---:|
| `(0.00, 0.00)` | `0.000000` | `0.0%` | `0.0%` | `75.0%` | `0.0%` | `50.0%` | `25.0%` |
| `(0.50, 1.00)` | `0.002734` | `0.0%` | `0.0%` | `68.8%` | `25.0%` | `25.0%` | `37.5%` |
| `(1.00, 0.00)` | `0.000000` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` | `0.0%` |
| `(1.00, 0.50)` | `0.000000` | `0.0%` | `12.5%` | `25.0%` | `81.3%` | `50.0%` | `37.5%` |
| `(1.00, 1.00)` | `0.000000` | `0.0%` | `0.0%` | `39.3%` | `35.7%` | `78.6%` | `78.6%` |

### Institutional Interpretation of Refutations (H2 & H3)
1. **Why H2 was refuted (Steward-vs-User Split):** Under full algorithmic allocation + full compact/steward veto `(1.0, 1.0)`, the Environmental Trust `E` is robustly pulled back into the winning complex across every rule (`66.7%`–`100.0%`) because `E` directly gates both `A` and `B`. Upstream farmers `U` and downstream cities `D`, however, only recover above `50%` under synergistic parity (`XOR`, `100.0%`). Under conjunctive (`AND`, `46.7%`) and majority/linear (`MAJ`, `39.3%`) rules, the compact-steward core `{B, E}` and `{A, B, E}` out-competes the full 5-node basin in most states, leaving both water-user groups outside the dominant complex more than half the time.
2. **Why H3 was refuted (Hybrid Dilution vs Full Veto):** In the hybrid interior `(0.5, 1.0)`, splitting authority 50/50 between direct user-compact coordination and algorithmic-veto mediation breaks parity coherence: `XOR` drops from `0.172119` bits at `(1.0, 1.0)` to `0.006041` bits at `(0.5, 1.0)`, while `AND` reaches `0.020854` bits—and **zero** unique 5-node complexes win under any rule at `(0.5, 1.0)` as dyads `{U, D}` and `{B, E}` split the state space.

---

## 3. Noise Sweep (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`)

| Anchor & Rule | `eps = 0.01` | `eps = 0.05` | `eps = 0.15` | `eps = 0.30` | `eps = 0.50` | Monotonic? |
|---|---:|---:|---:|---:|---:|---|
| `(1.0, 1.0) XOR` | `0.184724` | `0.172119` | `0.129304` | `0.050520` | `0.000000` | Yes |
| `(1.0, 1.0) AND` | `0.207403` | `0.149988` | `0.072419` | `0.015306` | `0.000000` | Yes |
| `(1.0, 1.0) MAJ` | `1.34e-17` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | Yes |
| `(0.5, 1.0) XOR` | `0.007152` | `0.006041` | `0.003563` | `0.001083` | `0.000000` | Yes |
| `(0.5, 1.0) AND` | `0.027520` | `0.020854` | `0.009604` | `0.002240` | `0.000000` | Yes |
| `(0.5, 1.0) MAJ` | `0.003093` | `0.002734` | `0.001879` | `0.000777` | `0.000000` | Yes |

Note the crossover at `(1.0, 1.0)`: at very low noise (`eps = 0.01`), `AND` (`0.207403` bits) slightly exceeds `XOR` (`0.184724` bits), but `AND` decays much more steeply under noise so `XOR` leads at `eps >= 0.05`.

---

## 4. Controls (C1–C3)

- **C1 (Decoupled Node `A` at `g = 0.0`): PASS.** Across all `9/9` `g = 0.0` cells (`3 f-values × 3 rules`), `A` has `0` structural edges in `cm`, `A` inclusion is `0.0%`, and `mean Phi_5 = 0.000000` bits.
- **C2 (Permutation / Mirror Symmetry): TPM EXACT (`max_diff = 0.0`); CLAMPED `Phi_5` INVARIANT (`max_diff = 8.88e-16`); RAW `sia.phi` & `maximal_complex()` BREAK SYMMETRY IN PYPHI.** Across `192` states (`6` anchor networks × `32` states), the TPM is exactly invariant under `U <-> D` swap (`max_diff = 0.0`), and clamped `Phi_5` is invariant (`0.0` under `U <-> D`, `8.88e-16` under full reversal). However, PyPhi's raw `sia.phi` exhibits `54/192` `U <-> D` mismatches (up to `1.770333` bits on `(1.0, 1.0, AND)`) and `76/192` reversal mismatches (up to `1.297252` bits) — all on non-positive states where one permutation yields `0.0` and the other yields a negative raw `sia.phi` — and `maximal_complex()` flips winning complexes on `6/96` states under `U <-> D` swap (logged under `PYPHI-WB-06`).
- **C3 (Maximum Noise Collapse at `eps = 0.50`): PASS.** Across all `6/6` `eps = 0.50` networks, `mean Phi_5 = 0.000000` bits and `pos_states_any = 0/32`.

---

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`, 8/8 Reproduced)

| ID | Location | Reproduced Finding on `n = 5` |
|---|---|---|
| **PYPHI-WB-01** | `pyphi/network.py` (`cm=None` default) | `Network(tpm, cm=None)` defaults to a full 25-edge `cm`, causing an **`88.63x` slowdown** on `(0.0, 0.0, XOR)` (`0.271888 s` vs `0.003068 s`, `0.043021`-bit drift) and **`37.97x` slowdown** on `(1.0, 0.0, XOR)` (`0.393389`-bit drift). |
| **PYPHI-WB-02** | `pyphi/new_big_phi/__init__.py:297-413` | **`7,415 / 52,416` (`14.15%`)** sweep `sia()` calls return negative raw `phi` (min **`-4.160217` bits** at `(1.0, 1.0, AND, eps=0.01)`, state `(0,1,1,1,1)`, subset `UDABE`). |
| **PYPHI-WB-03** | `pyphi/convert.py:218-391`; `pyphi/tpm.py:478-488` | `sbn2sbs -> sbs2sbn` round-trip drift (`max = 3.33e-16`) mutates **`39/39` (`100%`)** main-grid networks in `ExplicitTPM.infer_cm()`, injecting **`349` false edges**. |
| **PYPHI-WB-04** | `pyphi/partition.py:721` | `partition._cut_matrices(5, symmetric=True)` yields **`992 / 1,023` (`96.97%`)** asymmetric matrices (`m != m.T`). |
| **PYPHI-WB-05** | `pyphi/new_big_phi/__init__.py:519-526` | `NullPhiStructure` returned by `maximal_complex()` lacks `.node_indices` on **`32/32`** zero-`Phi` states. |
| **PYPHI-WB-06** | `pyphi/new_big_phi/__init__.py:578-582` | Despite exact `U <-> D` TPM invariance (`max_diff = 0.0`), `maximal_complex()` flips winning complexes on **`6/96`** states under `U <-> D` swap (e.g., `[1,2,3,4]` -> `[0,2,3,4]` on `(1.0, 1.0, AND)` state `(1,1,0,1,0)`), and raw `sia.phi` has `54/192` `U <-> D` and `76/192` reversal mismatches. |
| **PYPHI-WB-07** | `pyphi/tpm.py:329-347` | `ExplicitTPM(tpm).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (32,5) (2,2,2,2,2,5)` on valid 2D state-by-node TPMs. |
| **PYPHI-WB-08** | `pyphi/exceptions.py:13-19` | `StateUnreachableError((0,0,0,0,0))` doubles its error message upon `pickle.loads(pickle.dumps(err))`. |

---

## 6. Reproducibility

```bash
# Fast CI verification (< 20 s):
/workspace/obgs-venv/bin/python org_frontier/studies/algorithmic_water_basin_allocation_n5/run.py --quick

# Full exact n = 5 sweep + controls + PyPhi audit (~8.8 min with --jobs 2):
/workspace/obgs-venv/bin/python org_frontier/studies/algorithmic_water_basin_allocation_n5/run.py --jobs 2
```
