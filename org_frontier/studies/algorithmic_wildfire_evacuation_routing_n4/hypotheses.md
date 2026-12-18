# Pre-Registered Hypotheses: Algorithmic Wildfire Evacuation & Emergency Routing Triad (n = 4)

**Study ID:** `algorithmic_wildfire_evacuation_routing_n4`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-wildfire-routing-n4` (off `contrib`)  
**Instrument:** Exact IIT 4.0 via pinned PyPhi (`b78d0e342`), `pyphi.new_big_phi.sia()` across all 11 multi-node subsystems × 16 binary states per network.  
**PyPhi Baseline Integrity:** 77 `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi`, pre-run SHA-256 = `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`.

---

## 1. Domain Model & Causal Architecture

We model an `n = 4` wildfire evacuation and emergency routing system with four binary actors (`0` = hold / baseline / status quo, `1` = evacuate / reroute / escalate):

- **Node 0 — Resident (`R`):** Household / evacuee deciding whether to evacuate or follow a reroute.
- **Node 1 — Incident Commander (`I`):** On-scene wildfire commander observing local fire-line conditions and issuing tactical field directives.
- **Node 2 — Predictive Spread/Routing AI (`A`):** Algorithmic fire-spread and traffic-routing model generating automated evacuation zones and route assignments.
- **Node 3 — Municipal Dispatch (`D`):** Emergency operations center broadcasting alerts, road closures, and routing instructions.

### Governance Parameters
- **Automated routing weight** `a ∈ {0.0, 0.25, 0.5, 0.75, 1.0}`: degree to which automated AI–Dispatch routing displaces direct Resident–Incident Commander field coordination.
- **Commander local override** `v ∈ {0.0, 0.25, 0.5, 0.75, 1.0}`: degree to which Incident Commander `I` retains binding override feedback into automated routing and dispatch when `a > 0`.
- **Integration rules:** `AND`, `XOR`, `MAJ` (where 2-input `MAJ` breaks ties with the target node's own current state `x_self`).

### State-by-Node Transition Equations
For binary inputs `u, w ∈ {0, 1}` and target self-state `s ∈ {0, 1}`, define `g_rule(u, w; s)`:
- `AND`: `1.0` if `u == 1 and w == 1` else `0.0`
- `XOR`: `1.0` if `u != w` else `0.0`
- `MAJ`: `1.0` if `(u + w + s) >= 2` else `0.0`

Given current state `x = (R, I, A, D)`, the noiseless next-state probabilities `q_i(x)` are:
- `q_R(x) = (1 - a) * g_rule(R, I; R) + a * (1 - v) * D + a * v * g_rule(I, D; R)`
- `q_I(x) = (1 - a) * g_rule(I, R; I) + a * (1 - v) * 0.5 + a * v * g_rule(R, A; I)`
- `q_A(x) = (1 - a) * 0.5 + a * (1 - v) * g_rule(A, D; A) + a * v * g_rule(D, I; A)`
- `q_D(x) = (1 - a) * 0.5 + a * (1 - v) * g_rule(D, A; D) + a * v * g_rule(A, R; D)`

Channel noise `eps ∈ [0, 0.5]` is applied symmetrically to each node:
`P(X_i(t+1) = 1 | x) = (1 - eps) * q_i(x) + eps * (1 - q_i(x))`.

The explicit connectivity matrix `cm` is derived directly from non-zero causal dependence (`|ΔP| > 1e-12`).

### Experimental Grid (135 Unique Networks, 23,760 Exact Sweep `sia` Calls)
1. **Main Grid (75 cells):** `a ∈ {0.0, 0.25, 0.5, 0.75, 1.0} × v ∈ {0.0, 0.25, 0.5, 0.75, 1.0} × {AND, XOR, MAJ}` at `eps = 0.05`.
2. **Noise Sweep (48 additional unique cells; 60 total including 12 main-grid overlaps):** `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` across 4 anchor regimes `(0.0, 0.0)`, `(1.0, 0.0)`, `(1.0, 1.0)`, `(0.5, 0.5)` × 3 rules.
3. **Deterministic Corners (12 cells):** `eps = 0.0` at `(0.0, 0.0)`, `(1.0, 0.0)`, `(0.0, 1.0)`, `(1.0, 1.0)` × 3 rules.

---

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Algorithmic Enclosure & Field Expulsion at `a = 1.0, v = 0.0`):**  
  At full automated routing with no commander override `(a = 1.0, v = 0.0, eps = 0.05)`, the algorithmic-dispatch dyad `{A, D}` uniquely wins `100.0%` (`16/16` states) of the maximal-`Φ` complex across all three rules (`AND`, `XOR`, `MAJ`), expelling both Resident `R` and Incident Commander `I` to `0.0%` inclusion with `mean Φ_4 = 0.0`.

- **H2 (Commander Local Override Recovery at `a = 1.0, v = 1.0`):**  
  Restoring full commander local override `(a = 1.0, v = 1.0, eps = 0.05)` recovers both Resident `R` and Incident Commander `I` inclusion to `>= 50.0%` of positive-`Φ` states across all three rules (`AND`, `XOR`, `MAJ`), and achieves `>= 50.0%` unique 4-node `{R, I, A, D}` complex wins under `XOR`.

- **H3 (Pure Field Baseline at `a = 0.0`):**  
  Across all 15 cells with automated routing disabled (`a = 0.0`, all 5 `v` values × 3 rules at `eps = 0.05`), the field dyad `{R, I}` uniquely wins `100.0%` (`16/16` states) in every cell, while AI `A` and Dispatch `D` inclusion remain identically `0.0%`.

- **H4 (Rule-Family Integration Ordering):**  
  Across the 75-cell main grid (`eps = 0.05`), mean clamped 4-node integration `Φ_4 = mean(max(0, sia.phi))` strictly orders `XOR > AND > MAJ`.

- **H5 (Monotonic Noise Decay & High-Noise Collapse):**  
  Along all 12 noise-sweep trajectories (`4 anchors × 3 rules`, `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`), mean clamped `Φ_4` and mean winning-complex `Φ` are monotonically non-increasing (within `1e-12` tolerance) as `eps` increases, collapsing identically to `0.0` at `eps = 0.50`.

- **H6 (Standing PyPhi 4.0 Upstream Audit):**  
  Executing the exact `n = 4` sweep and targeted diagnostic probes on pinned PyPhi `b78d0e342` reproduces at least 6 concrete upstream PyPhi 4.0 defects (e.g., negative `sia.phi`, `sbn2sbs -> sbs2sbn` round-trip drift mutating `infer_cm()`, `cm=None` slowdown/drift, `1e-9` ghost-edge slowdown, `maximal_complex()` singleton/relabeling anomalies, `NullPhiStructure` missing `.node_indices`, `conditionally_independent()` `ValueError`, `StateUnreachableError` pickle message doubling), each logged in `results/pyphi_audit.json` with exact `file:line` references and minimal reproducers, while leaving all 77 PyPhi `.py` files untouched on disk (`sha256_before == sha256_after`).

---

## 3. Mandatory Controls (C1–C3)

- **C1 (Decoupled / Null Control):** All 4 nodes independent (`q_i(x) = 0.5`, `cm = 0`) must yield clamped `Φ == 0.0` across all `11 × 16 = 176` subsystem-state evaluations.
- **C2 (Node-Relabeling Invariance Control):** Reversing node labels `(0, 1, 2, 3) -> (3, 2, 1, 0)` on `(1.0, 1.0)` and `(0.5, 0.5)` across all 3 rules (`6 × 16 = 96` states) tests exact invariance of winning clamped `Φ` and mapped winning complex under relabeling (any raw `sia.phi` or tie-break discrepancy is explicitly reported and logged in the PyPhi audit).
- **C3 (`eps = 0.50` Maximum-Entropy Collapse Control):** All 4 noise-sweep anchors × 3 rules at `eps = 0.50` (`12 × 11 × 16 = 2,112` evaluations) must yield clamped `Φ == 0.0`.
