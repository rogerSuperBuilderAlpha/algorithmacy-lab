# Pre-Registered Hypotheses: Algorithmic Maritime Port Customs Targeting & Physical Inspection Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_maritime_port_customs_inspection_n4/`  
**Branch:** `study/dec18-port-customs-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (pinned PyPhi commit `b78d0e342`, Python 3.13, `/workspace/obgs-venv/bin/python`).

---

## 1. System Architecture (n = 4)

We model a four-actor maritime port customs clearance and physical inspection system with binary states `s = (B, O, A, P) ∈ {0, 1}^4` (where `1` denotes flag/hold/inspection/escalation and `0` denotes routine clearance):

- **`B` (node 0) — Shipper / Customs Broker:** files container manifests and responds to customs holds and port gate status.
- **`O` (node 1) — Customs Officer:** frontline human inspector who examines manifests, executes physical container inspections, and exercises tactical override discretion.
- **`A` (node 2) — Risk-Targeting Scanner AI:** automated X-ray and risk-scoring engine that flags containers and updates from gate/inspection outcomes.
- **`P` (node 3) — Port Authority:** terminal gate and clearance authority that issues container release or detention orders.

Two continuous governance parameters control the institutional architecture:
- **Targeting automation `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`:** shifts gate targeting from manual broker–officer clearance toward automated scanner AI–port authority coupling.
- **Physical inspection discretion `d ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`:** restores human officer physical inspection authority and links the broker, officer, scanner AI, and port authority into a joint feedback loop.

Three multi-input integration rules `r ∈ {AND, XOR, MAJ}` govern how nodes combine multiple inputs:
- For 2 inputs `(x, y)`: `AND(x, y) = 1` iff `x + y = 2`; `XOR(x, y) = (x + y) mod 2`; `MAJ(x, y) = (x + y) / 2` (unbiased `0.5` tie-break).
- For 3 inputs `(x, y, z)`: `AND = 1` iff `x + y + z = 3`; `XOR = (x + y + z) mod 2`; `MAJ = 1` iff `x + y + z >= 2`.

Ideal next-step activation probabilities `q_i(s)` are convex combinations over the institutional weight simplex:
- `q_B = (1 - a)(1 - d) * O + d * rule2(O, P) + a(1 - d) * 0.5`
- `q_O = (1 - a)(1 - d) * B + (1 - a)d * rule2(B, P) + a * d * rule3(B, A, P) + a(1 - d) * 0.5`
- `q_A = (1 - a) * 0.5 + a(1 - d) * P + a * d * rule2(O, P)`
- `q_P = (1 - a)(1 - d) * 0.5 + (1 - a)d * rule2(B, O) + a(1 - d) * A + a * d * rule3(B, O, A)`

Symmetric bit-flip noise `eps ∈ [0.0, 0.50]` maps each ideal probability via `p_i(s) = (1 - 2 * eps) * q_i(s) + eps`.

---

## 2. Experimental Grid (135 Unique 4-Node Networks)

1. **Main grid (75 cells):** `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` × `d ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` × `r ∈ {AND, XOR, MAJ}` at `eps = 0.05`.
2. **Noise sweeps (48 additional cells, 60 total with main-grid overlap):** `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` at four anchor corners `(0.0, 0.0)`, `(1.0, 0.0)`, `(0.0, 1.0)`, `(1.0, 1.0)` × `{AND, XOR, MAJ}`.
3. **Deterministic corners (12 cells):** `eps = 0.0` at the same four anchor corners × `{AND, XOR, MAJ}`.

For every network and every reachable state `s ∈ {0, 1}^4`, we evaluate all 11 multi-node subsystems (`|S| >= 2`) with exact `pyphi.new_big_phi.sia()`. Clamped integration is `Phi_clamped = max(0.0, sia.phi)`, and the winning complex(es) in each state are the subsystem(s) achieving maximum positive clamped `Phi` (within `1e-9` tie tolerance).

---

## 3. Falsifiable Hypotheses (H1–H6)

- **H1 (Automation Expulsion of Broker and Officer):** At full targeting automation with zero physical inspection discretion `(a = 1.0, d = 0.0, eps = 0.05)`, the automated scanner–gate dyad `{A, P}` uniquely wins 100.0% of states (16/16) across all three rules `AND`, `XOR`, and `MAJ`, expelling both Shipper/Broker `B` and Customs Officer `O` to 0.0% inclusion with `mean Phi_4 = 0.000000` bits.
- **H2 (Physical Inspection Discretion Recovery):** Restoring full physical inspection discretion under full automation `(a = 1.0, d = 1.0, eps = 0.05)` recovers both `B` and `O` to `>= 50.0%` winning-complex inclusion across all three rules `AND`, `XOR`, and `MAJ` (computed over positive-`Phi` states).
- **H3 (Rule Separation on 4-Node Complex Formation):** At `(a = 1.0, d = 1.0, eps = 0.05)`, `XOR` achieves strictly higher unique 4-node `{B, O, A, P}` complex win rate (`>= 50.0%`) and higher `mean Phi_4` than both `AND` and `MAJ`, whereas `AND` and `MAJ` fracture into lower-order complexes (`< 50.0%` unique 4-node wins).
- **H4 (Main-Grid Rule Ordering & Manual Triad Baseline):** Across the 75-cell main grid (`eps = 0.05`), mean clamped 4-node integration `Phi_4` strictly orders `XOR > AND > MAJ`; and at the manual-plus-discretion corner `(a = 0.0, d = 1.0, eps = 0.05)`, `XOR` forms the unique 3-node triad `{B, O, P}` in 100.0% of states (16/16) with `A` excluded (0.0%).
- **H5 (Monotonic Noise Decay):** Across all 12 anchor noise curves (4 corners × 3 rules) over `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`, mean maximum clamped `Phi` decays monotonically (non-increasing within `1e-9`) to `0.000000` bits at `eps = 0.50`.
- **H6 (PyPhi 4.0 Upstream Audit):** Running the sweep and targeted probes against unmodified pinned PyPhi `b78d0e342` reproduces at least 6 distinct upstream PyPhi 4.0 defects—including negative raw `sia.phi` values, raw/clamped node-relabeling asymmetry, `sbn2sbs → sbs2sbn` `infer_cm()` mutation, `cm=None` performance/drift issues, `NullPhiStructure` missing attributes, `ExplicitTPM.conditionally_independent()` `ValueError`, `StateUnreachableError` pickle message doubling, and `_cut_matrices(4, symmetric=True)` asymmetry—logged with exact `file:line` references in `results/pyphi_audit.json`.

---

## 4. Controls (C1–C3)

- **C1 (Decoupled Null):** A 4-node system with `q_i = 0.5` for all `i` (`cm = 0`) yields `Phi_clamped = 0.000000` bits across all 11 multi-node subsystems and all 16 states (176/176 zero).
- **C2 (Node-Relabeling Invariance):** Reversing node order `(B, O, A, P) → (P, A, O, B)` on anchor networks `(0.0, 0.0)`, `(1.0, 0.0)`, `(0.0, 1.0)`, `(1.0, 1.0)` × `{AND, XOR, MAJ}` at `eps = 0.05` preserves TPM isomorphism exactly (`max |ΔTPM| = 0.0`) and tests both raw and clamped `sia.phi` invariance (tolerance `1e-9`; any violations are logged as upstream PyPhi defects under H6).
- **C3 (Maximum Noise Collapse):** At `eps = 0.50`, all 12 anchor networks collapse to `Phi_clamped = 0.000000` bits across all 11 subsystems and all 16 states.
