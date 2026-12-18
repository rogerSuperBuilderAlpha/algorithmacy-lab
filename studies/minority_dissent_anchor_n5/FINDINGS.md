# Findings: Stubborn Minority / Dissenting Anchor in a 5-Node Committee (`minority_dissent_anchor_n5`)

- **Study ID:** `minority_dissent_anchor_n5`
- **Branch:** `study/dec18-minority-dissent-n5`
- **Pre-registration:** `studies/minority_dissent_anchor_n5/hypotheses.md` (Commit `ee451ae`, pushed before any PyPhi execution)
- **Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi `1.2.1.dev1470+gb78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, exact structural `cm` verified bit-identical to default dense `cm`)
- **Scale:** **75 unique `n = 5` networks** (63 primary at `eps = 0.05` + 12 deterministic corner networks at `eps = 0.0, w = 1.0`), **55,702 exact `sia()` calls**, runtime **738.77 s** (`--jobs 2`).

---

## 1. Executive Summary & Hypothesis Verdicts

A stubborn committee member who refuses to listen (`s = 1.0`) is **never** integrated into the collective: under exact IIT 4.0, any unidirectional cut severing the committee's input to `D` costs zero, collapsing whole-system `Φ_5 = 0.0` and excluding `D` from every positive-`Φ` complex (`P(D ∈ C*) = 0.0%`). By contrast, a **contrarian red-teamer** who still listens to the committee and opposes its consensus (`D' = NOT f_r(H1, H2, A)`) stays inside the complex — preserving `100.0%` of conformist `Φ_5` under `XOR` and **more than doubling** whole-system `Φ_5` under `MAJ` at moderate influence `w = 0.5` (`0.051880` vs `0.024340` bits, **2.13×**), while collapsing `Φ_5` by **97.0%** under `AND` (`0.089565 → 0.002698` bits) because opposing unanimity breaks the all-ones fixed point.

| Hypothesis | Pre-Registered Criterion | Observed Result | Verdict |
|---|---|---|---|
| **H1** (Unidirectional Isolation Law) | `max Φ_5 ≤ 1e-9` and `P(D ∈ C*) = 0` across all isolated `eps = 0.05` networks | `39/39` isolated networks have `max Φ_5 = 0.000000` and `max P(D ∈ C*) = 0.0%` | **SUPPORTED** |
| **H2** (Contrarian Preserves ≥ 90% of Conformist `Φ_5`) | At `w = 1.0, eps = 0.05`, `contrarian` `Φ_5 > 0.01` and `≥ 0.90 × conformist` | Pooled `contrarian = 0.226151` vs `conformist = 0.255107` bits (**88.65%**, below 90% bar due to `AND` `-97.0%` drop) | **REFUTED** |
| **H3** (V-Shaped Contrarian Dip vs. Monotonic Stubborn Decay) | At `w = 1.0, eps = 0.05`, `contrarian` V-shape (`s = 0.5 → 0`) and both anchors strictly monotonic | `contrarian`: `0.255107 → 0.000000 → 0.226151`; `constant`: `0.255107 → 0.079266 → 0.000000`; `self_loop`: `0.255107 → 0.113838 → 0.000000` | **SUPPORTED** |
| **H4** (Self-Loop Memory > Constant Anchor at `s = 0.5`) | At `s = 0.5, w = 1.0, eps = 0.05`, `self_loop > constant` on both `Φ_5` and `P(D ∈ C*)` | `mean Φ_5`: `0.113838 > 0.079266` (`+43.6%`); `P(D ∈ C*)`: `34.78% > 33.20%` | **SUPPORTED** |
| **H5** (Loud Stubborn External Anchor Degrades `Φ*`) | At `s = 1.0, eps = 0.05`, `Φ*(w = 1) < Φ*(w = 0)` for BOTH anchors | `self_loop`: `0.450651 → 0.336499` (`-25.3%`); `constant`: `0.450651 → 0.498857` (**+10.7%**, lifted by `XOR` `+121.6%` 3-node phase-lock) | **REFUTED** |
| **H6** (Rule Ordering `XOR > AND > MAJ`) | Across all 24 non-isolated `eps = 0.05` networks, `Φ_5(XOR) > Φ_5(AND) > Φ_5(MAJ)` | `XOR (0.287422) > AND (0.027582) > MAJ (0.013771)` bits | **SUPPORTED** |

*(Note on grid count: the pre-registered primary grid contains 63 unique networks at `eps = 0.05`, which partition into 39 structurally isolated networks — 21 at `w = 0.0` plus 18 at `w ∈ {0.5, 1.0}` with `s = 1.0` anchors or `s = 0.5` contrarian — and 24 non-isolated networks.)*

---

## 2. Controls (C1–C3)

- **C1 (TPM Bounds, Zero-Edge Invariance, CM Equivalence): PASS.** All 75 TPMs have exact shape `(32, 5)`, finite entries within `[eps, 1 - eps]`, `max_w0_diff = 0.0`, `max_s1_stubborn_diff = 0.0`, and exact bit-identical `sia()` between inferred structural `cm` and default dense `cm` (`cm_equiv_diff = 0.0`).
- **C2 (`H1 ↔ H2` Relabeling Symmetry): PASS.** Across 12 representative non-isolated networks × 32 states (**384 paired exact `sia()` checks**), clamped `Φ_5` has **0 / 384** asymmetries (`max_clamped_diff = 0.0`). Raw unclamped `sia.phi` exhibits **54 / 384** asymmetries (`max_raw_diff = 0.500864` bits), logged in Section 5.
- **C3 (Determinism & Read-Only PyPhi Integrity): PASS.** Re-evaluating `(contrarian, XOR, s = 1.0, w = 1.0, eps = 0.05)` reproduces bit-identical `mean_phi5` and `mean_phi_star` (`det_diff = (0.0, 0.0)`). SHA-256 checksums of all **77 / 77** `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` are unchanged (**0 / 77 modified**).

---

## 3. Core Empirical Results

### 3.1 Full Outgoing Influence (`w = 1.0, eps = 0.05`)

| Rule | Mode | `s` | `mean Φ_5` | `max Φ_5` | `Φ_5 > 0` states | `mean Φ*` | `P(D ∈ C*)` | `P(|C*| = 5)` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `MAJ` | `conformist` | 0.0 | 0.000000 | 0.000000 | 0/32 | 0.482307 | 71.4% | 0.0% |
| `MAJ` | `contrarian` | 1.0 | 0.000000 | 0.000000 | 0/32 | 0.440869 | 64.3% | 0.0% |
| `MAJ` | `self_loop_anchor` | 0.5 | 0.000000 | 0.000000 | 0/32 | 0.319237 | 35.7% | 0.0% |
| `MAJ` | `constant_anchor` | 0.5 | 0.000000 | 0.000000 | 0/32 | 0.315005 | 35.7% | 0.0% |
| `MAJ` | `self_loop_anchor` | 1.0 | 0.000000 | 0.000000 | 0/32 | 0.292314 | 0.0% | 0.0% |
| `MAJ` | `constant_anchor` | 1.0 | 0.000000 | 0.000000 | 0/32 | 0.257456 | 0.0% | 0.0% |
| `MAJ` | `contrarian` | 0.5 | 0.000000 | 0.000000 | 0/32 | 0.257456 | 0.0% | 0.0% |
| `XOR` | `conformist` | 0.0 | 0.675755 | 1.351509 | 16/32 | 0.872772 | 100.0% | 0.0% |
| `XOR` | `contrarian` | 1.0 | 0.675755 | 1.351509 | 16/32 | 0.872772 | 100.0% | 0.0% |
| `XOR` | `self_loop_anchor` | 0.5 | 0.322841 | 1.105487 | 16/32 | 0.627022 | 33.3% | 25.0% |
| `XOR` | `constant_anchor` | 0.5 | 0.219125 | 1.105487 | 16/32 | 0.818817 | 25.0% | 0.0% |
| `XOR` | `constant_anchor` | 1.0 | 0.000000 | 0.000000 | 0/32 | 0.966637 | 0.0% | 0.0% |
| `XOR` | `contrarian` | 0.5 | 0.000000 | 0.000000 | 0/32 | 0.966637 | 0.0% | 0.0% |
| `XOR` | `self_loop_anchor` | 1.0 | 0.000000 | 0.000000 | 0/32 | 0.426412 | 0.0% | 0.0% |
| `AND` | `conformist` | 0.0 | 0.089565 | 2.866083 | 1/32 | 0.388765 | 44.4% | 0.0% |
| `AND` | `contrarian` | 1.0 | 0.002698 | 0.086342 | 1/32 | 0.416076 | 44.4% | 0.0% |
| `AND` | `self_loop_anchor` | 0.5 | 0.018672 | 0.597509 | 1/32 | 0.320615 | 35.3% | 0.0% |
| `AND` | `constant_anchor` | 0.5 | 0.018672 | 0.597509 | 1/32 | 0.314195 | 38.9% | 0.0% |
| `AND` | `self_loop_anchor` | 1.0 | 0.000000 | 0.000000 | 0/32 | 0.290770 | 0.0% | 0.0% |
| `AND` | `constant_anchor` | 1.0 | 0.000000 | 0.000000 | 0/32 | 0.272478 | 0.0% | 0.0% |
| `AND` | `contrarian` | 0.5 | 0.000000 | 0.000000 | 0/32 | 0.272478 | 0.0% | 0.0% |

### 3.2 Moderate Outgoing Influence (`w = 0.5, eps = 0.05`, Non-Isolated) — Where Contrarian Dissent Breaks Groupthink

At full influence `w = 1.0`, `MAJ` has `Φ_5 = 0.000000` across every mode. At **moderate influence `w = 0.5`**, however, `MAJ` integrates across all 5 nodes — and the **contrarian red-teamer (`s = 1.0`) more than doubles whole-system `Φ_5` over the adaptive conformist (`0.051880` vs `0.024340` bits, `+113.1%`, `2.13×`)**:

| Rule | Mode | `s` | `mean Φ_5` | `mean Φ*` | `P(D ∈ C*)` | `P(|C*| = 5)` |
|---|---|---:|---:|---:|---:|---:|
| `MAJ` | `conformist` | 0.0 | 0.024340 | 0.288048 | 25.0% | 0.0% |
| `MAJ` | `contrarian` | 1.0 | **0.051880** | 0.254556 | 12.5% | 0.0% |
| `MAJ` | `constant_anchor` | 0.5 | 0.023833 | 0.259043 | 18.8% | 0.0% |
| `MAJ` | `self_loop_anchor` | 0.5 | 0.010115 | 0.246860 | 25.0% | 0.0% |
| `XOR` | `conformist` | 0.0 | 0.130135 | 0.172538 | 87.5% | 12.5% |
| `XOR` | `contrarian` | 1.0 | 0.130135 | 0.172538 | 87.5% | 12.5% |
| `XOR` | `constant_anchor` | 0.5 | 0.125555 | 0.167983 | 87.5% | 12.5% |
| `XOR` | `self_loop_anchor` | 0.5 | 0.020076 | 0.164854 | 50.0% | 0.0% |
| `AND` | `conformist` | 0.0 | 0.050142 | 0.332261 | 16.7% | 0.0% |
| `AND` | `constant_anchor` | 0.5 | 0.018672 | 0.320810 | 12.5% | 0.0% |
| `AND` | `self_loop_anchor` | 0.5 | 0.018672 | 0.331027 | 4.3% | 0.0% |
| `AND` | `contrarian` | 1.0 | 0.003565 | 0.333954 | 20.8% | 0.0% |

### 3.3 Why H5 Was Refuted: Background Bias vs. Self-Loop Inertia (`s = 1.0, w = 0 → 1`)

When `D` is fully stubborn (`s = 1.0`) and causally outside the committee complex (`P(D ∈ C*) = 0.0%`), turning up its broadcast megaphone from `w = 0.0` to `w = 1.0` degrades committee `Φ*` under both `MAJ` and `AND`, and expels the AI node `A` under `MAJ` (`25% → 0%`). Under `XOR`, however, `constant_anchor` (`D' = 1`) expels `A` (`100% → 0%`) and phase-locks the remaining triad `{H1, H2, O}`, **more than doubling `Φ*` from `0.436225` to `0.966637` bits (`+121.6%`)**, which flips the pooled `constant_anchor` average positive (`0.450651 → 0.498857`, `+10.7%`) while `self_loop_anchor` drops across all three rules (`0.450651 → 0.336499`, `-25.3%`).

| Mode (`s = 1.0`) | Rule | `Φ*(w = 0.0)` | `Φ*(w = 1.0)` | `ΔΦ*` | AI Inclusion `P(A ∈ C*)` |
|---|---|---:|---:|---:|---|
| `constant_anchor` | `MAJ` | 0.330634 | 0.257456 | `-22.1%` | `25% → 0%` |
| `constant_anchor` | `XOR` | 0.436225 | **0.966637** | **`+121.6%`** | `100% → 0%` |
| `constant_anchor` | `AND` | 0.585094 | 0.272478 | `-53.4%` | `9% → 9%` |
| `self_loop_anchor` | `MAJ` | 0.330634 | 0.292314 | `-11.6%` | `25% → 0%` |
| `self_loop_anchor` | `XOR` | 0.436225 | 0.426412 | `-2.2%` | `100% → 100%` |
| `self_loop_anchor` | `AND` | 0.585094 | 0.290770 | `-50.3%` | `9% → 9%` |

### 3.4 Deterministic Corner Slice (`eps = 0.0, w = 1.0`)

All qualitative patterns replicate at zero noise (`eps = 0.0`): `XOR` `conformist` and `contrarian` match identically (`Φ_5 = 0.750000`, `Φ* = 1.000000`, `P(D ∈ C*) = 100.0%`); `AND` `contrarian` drops `-97.7%` (`0.125000 → 0.002910`); `MAJ` `Φ_5 = 0.0` across all four corners while `conformist` (`Φ* = 0.944173`) and `contrarian` (`Φ* = 0.821503`) strongly out-integrate `constant_anchor` (`0.311683`) and `self_loop_anchor` (`0.392293`). Across the 12 deterministic networks, PyPhi raised **6,698** `StateUnreachableError`s (209 on full 5-node states).

---

## 4. MIP Structure

Across every state where `Φ_5 > 0` in the entire primary grid, `mip_d_isolated_pos = 0` (`0/16` on `XOR`, `0/1` on `AND`): whenever the 5-node system actually integrates (`Φ_5 > 0`), the minimum information partition does **not** single out `{D}` alone. Conversely, whenever `D` refuses to listen (`s = 1.0` anchors) or ceases to broadcast (`w = 0.0`), `D` is completely severed from every positive-`Φ` complex (`Φ_5 = 0.0`, `P(D ∈ C*) = 0.0%`).

---

## 5. Read-Only PyPhi 4.0 Upstream Defect Audit

Inspected `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` strictly read-only (**0 / 77 files modified**). **7 / 8** automated checks in `results.json` reproduced directly, plus direct verification of `StateUnreachableError` message doubling (making **8 / 8** defects verified):

1. **D1 — Negative raw `sia.phi` (`pyphi/new_big_phi/__init__.py:199-278`):** Reproduced **4,217 / 55,702** exact `sia()` calls returning negative raw `phi` (minimum **`-1.565120`** bits).
2. **D2 — Raw `sia.phi` node-relabeling asymmetry (`pyphi/new_big_phi/__init__.py:290-395`):** Under exact `H1 ↔ H2` swap (C2), **54 / 384** paired calls differed in raw `sia.phi` (up to **`0.500864`** bits), while clamped `max(0, sia.phi)` had **0 / 384** asymmetries.
3. **D3 — `StateUnreachableError` pickle message doubling (`pyphi/exceptions.py:13-19`):** **6,698** live `StateUnreachableError`s occurred on the `eps = 0.0` slice. Note: the in-loop check in `study.py` inspected `unpickled.state` (which Python's `BaseException.__reduce__` restores via `__dict__` after re-running `__init__`, recording `0` in `results.json`), while direct verification on a live `StateUnreachableError((0,0,0,0,0))` confirms `str(pickle.loads(pickle.dumps(exc)))` doubles the message to `"The state The state (0, 0, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`.
4. **D4 — `_cut_matrices(5, symmetric=True)` asymmetry (`pyphi/partition.py:721-745`):** Reproduced **992 / 1,023 (96.97%)** asymmetric matrices returned when `symmetric=True` is requested.
5. **D5 — `VALIDATE_SUBSYSTEM_STATES = False` bypass (`pyphi/subsystem.py:110-113` → `pyphi/tpm.py:675-709`):** Reproduced: setting `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` still raises `StateUnreachableError: The state (0, 0, 0, 0, 0) cannot be reached in the given TPM.` inside `_backward_tpm`.
6. **D6 — `NullSystemIrreducibilityAnalysis.to_json()` crash & `jsonify.dumps` warnings (`pyphi/new_big_phi/__init__.py:159-165`, `pyphi/jsonify.py:186`):** Reproduced `KeyError: '_ties'` on `NullSystemIrreducibilityAnalysis().to_json()` and **7** `PyPhiWarning` tie-dropping warnings on `pyphi.jsonify.dumps(sia)`.
7. **D7 — `copy.deepcopy(Subsystem)` strips `ExplicitTPM` subclass (`pyphi/tpm.py`):** Reproduced `AttributeError: 'numpy.ndarray' object has no attribute 'condition_tpm'` when calling `sia(copy.deepcopy(sub))`.
8. **D8 — `k_partitions` with `k > n` (`pyphi/partition.py:347-368`):** Reproduced `k_partitions([0, 1, 2], 4)` yielding non-empty output containing empty partitions.
9. **Environment disclosure — unused `graphillion.py` stub:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is a minimal stub present in the box venv because the native `graphillion` wheel could not be built. Whole-system `pyphi.new_big_phi.sia()` never invokes `graphillion.setset` (`used_by_sia = False`), so it has zero effect on any calculation in this study.

---

## 6. Reproducibility

- Full study: `/workspace/obgs-venv/bin/python studies/minority_dissent_anchor_n5/study.py --jobs 2`
- Fast CI check (`~20 s`): `/workspace/obgs-venv/bin/python studies/minority_dissent_anchor_n5/study.py --quick`
- Data files: `studies/minority_dissent_anchor_n5/results.json`, `studies/minority_dissent_anchor_n5/results.csv`
