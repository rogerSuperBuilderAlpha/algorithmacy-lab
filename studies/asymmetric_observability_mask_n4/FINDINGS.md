# Findings: `asymmetric_observability_mask_n4`

- **Study ID:** `asymmetric_observability_mask_n4`
- **Branch:** `study/dec18-asymmetric-obs-n4`
- **Instrument:** Exact IIT 4.0 via pinned PyPhi (`b78d0e342`, `pyphi.new_big_phi.sia()`), `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`.
- **Scope:** `140` exact 4-node networks (`7` observability-mask architectures `× 4` update rules `{MAJ, OR, AND, XOR}` `× 5` noise levels `eps ∈ {0.0, 0.05, 0.10, 0.20, 0.30}`), `24,640` exact `sia()` calls (`16` states `× 11` candidate subsystems of size `|S| ≥ 2` per network), runtime `404.14 s`.
- **Controls:** **C1 PASS**, **C2 PASS**, **C3 PASS**.
- **Pre-Registered Verdict Tally:** **1 supported (H1), 5 refuted (H2, H3, H4, H5, H6)**.
- **PyPhi 4.0 Upstream Audit:** **8/9** defects reproduced (`0/77` PyPhi files modified on disk).

---

## 1. Executive Summary

One-sided algorithmic omniscience does **not** preserve organizational integration — it shatters it. Across every noise level and rule family, **symmetric observability dominates asymmetric observability**:

1. **Full symmetric transparency (`sym_k3`) dominates one-sided omniscience by 6.6×–7.6× on full-system `Φ_4`:** Pooled across `eps > 0`, `sym_k3` averages `Φ_4 = 0.631365` bits (`1.132706` at `eps = 0.05`), compared with `0.092924` (`asym_k2`), `0.095279` (`asym_k1_O`), and `0.095279` (`asym_k1_A`). Even at partial observability (`k = 2`), symmetric `sym_k2` (`0.097687` pooled `eps > 0`, `0.160048` at `eps = 0.05`) beats asymmetric `asym_k2` (`0.092924` pooled, `0.149790` at `eps = 0.05`).
2. **Symmetric 1-input observability (`sym_k1`, directed 4-cycle) is the single highest-integration architecture overall:** With every node restricted to one unique predecessor, `sym_k1` achieves `100.0%` full-system wins (`320/320` state evaluations), `100.0%` inclusion for all four nodes, and pooled `Φ_4 = 1.081957` bits (`1.508465` bits at `eps = 0.05`). By contrast, restricting only `H` and `R` to `k = 1` while keeping `A` and `O` omniscient (`asym_k1_O`, `asym_k1_A`) drops `Φ_4` **9.4×** to `0.114927` bits and collapses full-system wins to **`5.6%`** (`18/320`).
3. **Why H2 failed — Asymmetric masking expels `H` and `R` by `-35.63 pp`, but ALSO degrades `A`:** Human/regulator mean inclusion plunges from `50.31%` (`sym_k3`) to `14.69%` (`asym_k1_O`, `asym_k1_A`), exceeding the `20 pp` expulsion bar. However, `A` does **not** hold `≥ 75%` inclusion: `A` drops to `31.25%` under `asym_k1_O` and `49.38%` under `asym_k1_A`, because over half of all states (`162/320 = 50.6%`) collapse to zero integration (`NONE`) and the surviving core is anchored on whichever node `H` and `R` actually observe (`O = 49.38%` in `asym_k1_O`, `A = 49.38%` in `asym_k1_A`).
4. **Why H3 failed — Exact graph-isomorphism identity (`asym_k1_O ≡ asym_k1_A`):** Because both `A` and `O` observe all 3 other nodes under identical rules, swapping `A ↔ O` is an exact isomorphism. Consequently, `asym_k1_O` and `asym_k1_A` yield identical pooled `Φ* = 0.261688` bits and `Φ_4 = 0.114927` bits, with `A` and `O` inclusion rates swapping cleanly (`31.25% ↔ 49.38%`).
5. **Why H4 failed — Regulator rescue lifts `Φ_4` by `+51.1%` AND pulls `H` partially back in:** Restoring full 3-input visibility to `R` alone (`asym_H_masked_R_full`) increases pooled `Φ_4` from `0.114927` to `0.173650` bits (**`+51.10%`**, more than double the `+25%` criterion). Yet `R`'s inclusion (`34.38%`) exceeds `H`'s (`25.63%`) by only **`+8.75 pp`** (below the `+15 pp` criterion), because giving `R` visibility into `H` partially **rescues `H` itself** (`H` inclusion rises from `17.50%` to `25.63%`).
6. **Why H5 failed — `MAJ` falls below `AND = OR` under asymmetric masking:** Exact `0 ↔ 1` bit-flip duality holds to machine precision (`|Φ_4(AND) - Φ_4(OR)| = 0.000000`), but the pooled asymmetric rule ordering reverses to **`XOR (0.314687) > AND (0.078896) = OR (0.078896) > MAJ (0.043531)`**. At `eps = 0.05`, `asym_k1_O` and `asym_k1_A` under `MAJ` produce `Φ_4 = 0.000000` (zero 4-node integration) even though winning sub-complexes retain `Φ* = 0.444842` bits.
7. **Why H6 failed — Strong interior stochastic resonance at `eps = 0.05`:** Across `15` interior `(arch, rule, eps)` points (`9` architecture–rule pairs), adding `5%` noise strictly **increases** winning-complex `Φ*` over `eps = 0.0`. The largest jump occurs on `asym_k1_O, MAJ` and `asym_k1_A, MAJ`, where deterministic unreachability suppresses `eps = 0.0` to `0.034586` bits while `eps = 0.05` unlocks all 16 states and lifts `Φ*` **12.9×** to `0.444842` bits (`+0.410256` bits).

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

| ID | Hypothesis | Verdict | Exact Quantitative Evidence |
|---|---|---|---|
| **H1** | Symmetric transparency dominates (`sym_k3 > asym_*` and `sym_k2 > asym_k2`) | **SUPPORTED** | Pooled `eps > 0`: `sym_k3 = 0.631365` vs `asym_k2 = 0.092924`, `asym_k1_O = 0.095279`, `asym_k1_A = 0.095279`; `sym_k2 = 0.097687 > asym_k2 = 0.092924`. At `eps = 0.05`: `sym_k3 = 1.132706`, `sym_k2 = 0.160048 > asym_k2 = 0.149790`. |
| **H2** | `A` inclusion `≥ 75%` and `(H+R)/2` drop `≥ 20 pp` under `k = 1` opacity | **REFUTED** | `(H+R)/2` drops **`-35.63 pp`** (`50.31% → 14.69%`, passing the drop bar), **but** `A` inclusion is only `31.25%` (`asym_k1_O`) and `49.38%` (`asym_k1_A`), far below `75%`. |
| **H3** | Outcome-summary (`asym_k1_O`) beats AI-mediated (`asym_k1_A`) on `Φ*` and `Φ_4` | **REFUTED** | Exact graph isomorphism (`A ↔ O`): identical `Φ* = 0.261688` and `Φ_4 = 0.114927` bits. |
| **H4** | Regulator rescue lifts `Φ_4 ≥ +25%` and `P(R) - P(H) ≥ +15 pp` | **REFUTED** | `Φ_4` rises **`+51.10%`** (`0.114927 → 0.173650`, passing the `Φ_4` bar), **but** `P(R) - P(H) = 34.38% - 25.63% = +8.75 pp` (below `+15 pp` because `R` also lifts `H` from `17.50%` to `25.63%`). |
| **H5** | Asymmetric rule hierarchy `XOR > MAJ > AND ≈ OR` | **REFUTED** | Exact duality `|AND - OR| = 0.000000`, **but** ordering is `XOR (0.314687) > AND (0.078896) = OR (0.078896) > MAJ (0.043531)`. |
| **H6** | Monotonic noise decay (no interior resonance `> 0.005` above `eps = 0.0`) | **REFUTED** | **15** interior resonance points across **9** arch–rule pairs, peaking at `+0.410256` bits on `asym_k1_O/A, MAJ` at `eps = 0.05` (`0.034586 → 0.444842`). |

---

## 3. Core Architecture & Rule Tables

### 3.1 Pooled Metrics Across All 4 Rules and 5 Noise Levels (`320` State Evaluations per Architecture)

| Architecture | Mean `Φ_4` (bits) | Mean `Φ*` (bits) | Full-System Win Rate | `P(H ∈ C*)` | `P(A ∈ C*)` | `P(O ∈ C*)` | `P(R ∈ C*)` | Top Winning Complexes |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `sym_k3` | `0.811219` | `0.891247` | `28.1%` | `62.5%` | `54.4%` | `46.2%` | `38.1%` | `HAOR (90), NONE (88), HA (60)` |
| `sym_k2` | `0.118623` | `0.201346` | `15.6%` | `46.9%` | `46.9%` | `23.1%` | `23.1%` | `NONE (146), HA (84), HAOR (50)` |
| `sym_k1` | `1.081957` | `1.081957` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `HAOR (320)` |
| `asym_k2` | `0.112506` | `0.270476` | `9.4%` | `33.1%` | `43.1%` | `34.4%` | `18.8%` | `NONE (148), HA (40), AO (36)` |
| `asym_k1_O` | `0.114927` | `0.261688` | `5.6%` | `17.5%` | `31.2%` | `49.4%` | `11.9%` | `NONE (162), AO (82), HO (38)` |
| `asym_k1_A` | `0.114927` | `0.261688` | `5.6%` | `17.5%` | `49.4%` | `31.2%` | `11.9%` | `NONE (162), AO (82), HA (38)` |
| `asym_H_masked_R_full` | `0.173650` | `0.453977` | `11.9%` | `25.6%` | `55.0%` | `54.4%` | `34.4%` | `NONE (102), AO (64), AR (44)` |

*(Note on vertex-transitive tie-breaking: on `sym_k3`, the `H > A > O > R` gradient in single-node inclusion reflects the pre-registered lexicographic tie-breaker among equal-`Φ` pairs/triples, e.g., `HA` winning ties over `AR` and `OR`; all `Φ_4` and `Φ*` magnitudes are strictly permutation-invariant as verified by Control C2.)*

### 3.2 Exact Slice at `eps = 0.05` (`Φ_4 / Φ*` in bits)

| Architecture | `MAJ` | `OR` | `AND` | `XOR` | Rule Mean `Φ_4` |
|---|---|---|---|---|---:|
| `sym_k3` | `0.4764 / 0.7722` | `0.5187 / 0.6849` | `0.5187 / 0.6849` | `3.0169 / 3.0169` | `1.132706` |
| `sym_k2` | `0.1609 / 0.3613` | `0.1821 / 0.3264` | `0.1821 / 0.3264` | `0.1151 / 0.1151` | `0.160048` |
| `sym_k1` | `1.5085 / 1.5085` | `1.5085 / 1.5085` | `1.5085 / 1.5085` | `1.5085 / 1.5085` | `1.508465` |
| `asym_k2` | `0.1196 / 0.5975` | `0.1821 / 0.4118` | `0.1821 / 0.4118` | `0.1154 / 0.1154` | `0.149790` |
| `asym_k1_O` | `0.0000 / 0.4448` | `0.1026 / 0.2449` | `0.1026 / 0.2449` | `0.4167 / 0.6947` | `0.155465` |
| `asym_k1_A` | `0.0000 / 0.4448` | `0.1026 / 0.2449` | `0.1026 / 0.2449` | `0.4167 / 0.6947` | `0.155465` |
| `asym_H_masked_R_full` | `0.1191 / 0.5102` | `0.0471 / 0.4479` | `0.0471 / 0.4479` | `0.7542 / 1.1807` | `0.241904` |

---

## 4. Controls Verification (C1–C3)

- **C1 (TPM & Mask Exactness) — PASS:** `140/140` TPMs checked; `max_mask_diff = 0.0`; `0` out-of-bounds entries; `0` invalid deterministic entries.
- **C2 (Node-Relabeling Invariance, `H ↔ R` at `eps = 0.05`) — PASS:** `0 / 4,928` clamped asymmetries (`max |ΔΦ_clamped| = 1.33e-15`). However, raw unclamped `sia.phi` exhibited **`340 / 4,928`** relabeling asymmetries up to **`1.757669` bits** (e.g., `sym_k3, MAJ, eps = 0.05, state = (1,0,0,0)`: `0.0` vs `-0.183234`).
- **C3 (Bit-Flip Duality & Maximum-Entropy Null) — PASS:** `0 / 6,160` clamped `AND(x) ↔ OR(~x)` duality breaks (`max |ΔΦ_clamped| = 1.78e-15`), while raw `sia.phi` exhibited **`176 / 6,160`** duality breaks up to **`1.027672` bits**. Maximum-entropy `eps = 0.5` null network gave `max Φ_4 = 0.0` across all 16 states.

---

## 5. PyPhi 4.0 Upstream Defect Audit (Read-Only, `0/77` Files Modified)

All checks inspected `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` read-only (`77` `.py` files, **`0/77` modified**). Full machine-readable log is in `pyphi_audit.json`.

- **Environment Disclosure:** An unused `401`-byte stub exists at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. It is not imported or invoked by this study.

| ID | Defect | Status | Exact Evidence & Source Reference |
|---|---|---|---|
| **D1** | Negative raw `sia.phi` values | **Reproduced** | **`1,454`** negative raw `sia.phi` values across `24,640` calls; min **`-1.889158`** bits (`pyphi/new_big_phi/__init__.py:297`). |
| **D2** | Raw relabeling & `AND/OR` duality asymmetry | **Reproduced** | **`340 / 4,928`** raw `H ↔ R` asymmetries (max `1.757669` bits) and **`176 / 6,160`** raw `AND/OR` duality breaks (max `1.027672` bits) (`pyphi/new_big_phi/__init__.py:297`). |
| **D3** | Live `StateUnreachableError` + pickle doubling | **Reproduced** | **`3,112`** live `StateUnreachableError`s during the `eps = 0.0` sweep; `pickle.loads(pickle.dumps(err))` doubles message length (`58 → 104` chars) (`pyphi/exceptions.py:13`). |
| **D4** | `VALIDATE_SUBSYSTEM_STATES = False` bypass | **Reproduced** | Setting `VALIDATE_SUBSYSTEM_STATES = False` still raises `StateUnreachableError` via `_backward_tpm` (`pyphi/subsystem.py:34`, `pyphi/validate.py:132`). |
| **D5** | `_cut_matrices(4, symmetric=True)` asymmetry & `k_partitions(3, 4)` | **Reproduced** | **`32 / 63` (50.8%)** matrices returned by `_cut_matrices(4, symmetric=True)` are non-symmetric (`m != m.T`); `k_partitions(3, 4)` returns empty/error (`pyphi/partition.py:721`). |
| **D6** | `NullSystemIrreducibilityAnalysis.to_json()` crash & `jsonify` tie warnings | **Reproduced** | `NullSystemIrreducibilityAnalysis().to_json()` raises `KeyError: '_ties'` (`pyphi/new_big_phi/__init__.py:168`); `jsonify.dumps(sia)` emits **`7`** tie-dropping `PyPhiWarning`s. |
| **D7** | `copy.deepcopy(Subsystem)` strips `ExplicitTPM` | **Reproduced** | `exact_sia(copy.deepcopy(sub))` crashes with `AttributeError: 'numpy.ndarray' object has no attribute 'marginalize_out'` (`pyphi/tpm.py:157`). |
| **D8** | `1e-9` TPM perturbation ghost edges in `infer_cm` | **Not reproduced** (on `asym_k1_O, AND, eps=0.05`) | Both clean and `1e-9`-perturbed TPMs inferred `16/16` edges via `pyphi.Network(tpm)` (`pyphi/tpm.py:478`, `pyphi/network.py:98`). |
| **D9** | Dead-code `if partitions == "GENERAL":` branch | **Reproduced** | Present verbatim at `pyphi/new_big_phi/__init__.py:352`. |

---

## 6. Reproducibility

- Full study: `/workspace/obgs-venv/bin/python studies/asymmetric_observability_mask_n4/run_study.py --jobs 2`
- Fast CI check (`< 45 s`): `/workspace/obgs-venv/bin/python studies/asymmetric_observability_mask_n4/run_study.py --quick --jobs 2`
