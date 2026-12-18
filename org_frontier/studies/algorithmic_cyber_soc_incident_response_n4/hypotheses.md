# Pre-Registered Hypotheses: Automated Cyber SOC & Autonomous Containment Triad (n = 4)

**Study path:** `org_frontier/studies/algorithmic_cyber_soc_incident_response_n4/`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-cyber-soc-n4`  
**PyPhi pin:** `b78d0e342` (exact IIT 4.0 `sia`; unused `graphillion` stub disclosed; `site-packages/pyphi` unmodified and SHA-256 verified before and after runs)

---

## 1. Research Question

When an organization deploys an autonomous SOAR/EDR engine to isolate compromised endpoints, when does the coordination loop collapse into a closed machine–executive dyad that excludes both the Tier-2 security analyst and the service owner—and does adding a human-in-the-loop veto restore a genuine four-party whole?

---

## 2. System Specification (`n = 4`)

Binary nodes in little-endian state-by-node (`sbn`) order `s = (O, H, A, C)`:

| Index | Label | Role | State `0` | State `1` |
|---|---|---|---|---|
| 0 | `O` | Endpoint / Service Owner | Normal operation | Active alert / containment impact |
| 1 | `H` | Tier-2 Security Analyst | Standing down / cleared | Escalating / holding containment |
| 2 | `A` | Autonomous SOAR / EDR Engine | Passive / no isolation | Autonomous containment active |
| 3 | `C` | CISO / Incident Commander | Normal posture | Incident containment authorized |

### Parameters
- **Automated containment delegation** `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`: degree to which `C` delegates incident authority from `H` to `A` and `A` executes containment directly on `O`.
- **Human-in-the-loop veto** `v ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`: degree to which Tier-2 Analyst `H` gates `A`'s containment and feeds back into `C` under automation.
- **Aggregation rule** `rule ∈ {AND, XOR, MAJ}`:
  - `combine2(AND, x, y, self) = float(x & y)`
  - `combine2(XOR, x, y, self) = float(x ^ y)`
  - `combine2(MAJ, x, y, self) = float((x + y + self) >= 2)`
- **Symmetric bit-flip noise** `eps`: `p_final = (1 - eps) * p_det + eps * (1 - p_det)`.

### Deterministic Pre-Noise Transition Probabilities
- `p_O = (1 - a) * combine2(rule, H, C, O) + a * combine2(rule, A, C, O)`
- `p_H = (1 - a) * combine2(rule, O, C, H) + a * combine2(rule, O, A, H)`
- `p_A = (1 - v) * float(C) + v * combine2(rule, C, H, A)`
- `p_C = (1 - a) * combine2(rule, O, H, C) + a * ((1 - v) * float(A) + v * combine2(rule, A, H, C))`

### Experimental Grid
1. **Main grid:** 5 × 5 `(a, v)` × 3 rules (`AND, XOR, MAJ`) at `eps = 0.05` = **75 cells**.
2. **Noise sweep:** 4 anchor regimes `(a, v) ∈ {(0.0, 0.0), (1.0, 0.0), (0.50, 0.50), (1.0, 1.0)}` × `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` × 3 rules = **60 cells** (48 beyond the main grid).
3. **Deterministic anchors:** 4 anchor regimes × 3 rules at `eps = 0.0` = **12 cells**.
4. **Total unique cells:** **135 cells** × 16 states × 11 multi-node candidate subsystems = **23,760 exact IIT-4.0 `sia()` calls** (plus controls and PyPhi audit probes).

---

## 3. Controls

- **C1 (TPM & Analytical CM Validity + Max-Noise Null):** Every TPM has shape `(16, 4)`, finite entries in `[0, 1]`, and exact analytical CM support matches numerical single-bit sensitivity (`> 0`). At `eps = 0.50` across all 12 anchor cells (192 states), `max |Φ| == 0.0`.
- **C2 (Node-Permutation Invariance):** Relabeling `(O, H, A, C) -> (C, A, H, O)` on anchor networks preserves clamped `Φ_4` and winning complex structure (any raw negative-`sia.phi` relabeling asymmetry is explicitly logged in `results/pyphi_audit.json`).
- **C3 (Boundary Structural Checks at `eps = 0.0`):** At `(a = 1.0, v = 0.0)`, `O` and `H` have zero outgoing edges into `{A, C}`, `Φ_4 == 0.0` on 16/16 states for all three rules, and `{A, C}` has `Φ > 0` on 16/16 states. At `(a = 0.0, v = 0.0)`, `A` has zero outgoing edges and `Φ_4 == 0.0` on 16/16 states.

---

## 4. Pre-Registered Falsifiable Hypotheses

- **H1 (Autonomous Containment Dyadic Capture):** At `(a = 1.0, v = 0.0, eps = 0.05)`, `{A, C}` is the unique winning complex on **100%** of positive-`Φ` states across all three rules (`AND`, `XOR`, `MAJ`), and both Service Owner `O` and Tier-2 Analyst `H` have **0.0%** any-winner inclusion.
- **H2 (Human-in-the-Loop Veto Recovery of Analyst `H`):** At `(a = 1.0, v = 1.0, eps = 0.05)`, enabling full human veto restores Tier-2 Security Analyst `H` to **> 50%** any-winner inclusion across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Full 4-Node Complex Restoration Under Veto):** At `(a = 1.0, v = 1.0, eps = 0.05)`, `XOR` achieves a unique 4-node `{O, H, A, C}` winning complex on **>= 50%** of positive-`Φ` states, while `MAJ` remains **< 50%** unique 4-node wins.
- **H4 (Rule Ordering of Whole-System Integration `Φ_4`):** Across the 75-cell main grid (`eps = 0.05`), mean clamped whole-system `Φ_4` strictly orders **`XOR > AND > MAJ`**.
- **H5 (Monotonic Noise Decay):** Across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` at both the hybrid `(a = 0.50, v = 0.50)` and full-veto `(a = 1.0, v = 1.0)` anchors, mean clamped `Φ_4` is monotonically non-increasing at every step and reaches `0.0` at `eps = 0.50` for all three rules (`AND`, `XOR`, `MAJ`).
- **H6 (PyPhi 4.0 Upstream Audit):** Executing exact IIT 4.0 computations on this study's Cyber SOC networks reproduces at least **6** concrete upstream PyPhi 4.0 (`b78d0e342`) issues—spanning negative raw `sia.phi`, `cm=None` dense-CM slowdown (`>= 5x`), `sbn2sbs -> sbs2sbn` round-trip drift injecting false edges into `infer_cm()`, `maximal_complex()` singleton returns and relabeling winner flips, `ExplicitTPM.conditionally_independent()` `ValueError`, and `NullPhiStructure` missing `.node_indices`—each recorded with exact `file:line` locations and minimal reproducers in `results/pyphi_audit.json`.
