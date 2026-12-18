# Hypotheses — Regulatory Sandbox & Shadow-Mode Canary Rollout (n = 4)

**Study path:** `org_frontier/studies/regulatory_sandbox_shadow_mode_n4/`  
**Pre-registration date:** 2026-12-18  
**PyPhi version:** IIT 4.0 (`b78d0e342`, exact `pyphi.new_big_phi.sia()`, 77 `site-packages/pyphi/**/*.py` files, baseline SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`)

---

## 1. Domain & Distinct Causal Model

In algorithmic governance, organizations routinely deploy new models in **shadow mode** inside a regulatory sandbox: the algorithm observes live user and operator data and logs its predictions to a regulator/monitor, but has **zero direct actuation** on users or operators. Over time, the organization ramps a **canary rollout fraction** `p in [0, 1]` that shifts user actuation from the human operator to the algorithm, while a **regulator kill-switch** `k in [0, 1]` feeds back from the monitor to gate both the human operator and the algorithm.

We model this four-party system with binary nodes `(U, H, A, R)`:
- **`U` (node 0, User/Subject):** Routed probabilistically between Human Operator `H` (weight `1 - p`) and Canary Algorithm `A` (weight `p`):
  $$q_U(u, h, a, r) = (1 - p) h + p a$$
- **`H` (node 1, Human Operator):** Responds to `U`, and under regulator kill-switch strength `k` is gated by Regulator `R`:
  $$q_H(u, h, a, r) = (1 - k) u + k \, g_2^{\text{rule}}(u, r)$$
- **`A` (node 2, Shadow/Canary Algorithm):** Always observes `(U, H)` (both in shadow mode and live canary mode), and under regulator kill-switch strength `k` is additionally gated by Regulator `R`:
  $$q_A(u, h, a, r) = (1 - k) \, g_2^{\text{rule}}(u, h) + k \, g_3^{\text{rule}}(u, h, r)$$
- **`R` (node 3, Regulator/Monitor):** Continuously audits all three operational parties `(U, H, A)`:
  $$q_R(u, h, a, r) = g_3^{\text{rule}}(u, h, a)$$

where the three coordination rules `rule in {AND, XOR, MAJ}` are defined on 2-input and 3-input gates as:
- `AND`: `g_2(x, y) = x & y`, `g_3(x, y, z) = x & y & z`
- `XOR`: `g_2(x, y) = x ^ y`, `g_3(x, y, z) = x ^ y ^ z`
- `MAJ`: `g_2(x, y) = x | y` (2-input majority with tie to 1), `g_3(x, y, z) = 1 if (x + y + z) >= 2 else 0`

Every node passes through a symmetric binary noise channel with noise rate `eps in [0, 0.5]`:
$$P(X_i' = 1 \mid s) = (1 - 2\varepsilon)\, q_i(s) + \varepsilon$$

The explicit connectivity matrix `cm(p, k)` contains edge `i -> j` iff `q_j` has nonzero dependence on `x_i` at `(p, k)`:
- At `p = 0.0`: `cm[A, U] = 0` and `cm[A, H] = 0` (pure shadow mode: `A` has zero direct outgoing causal effect on `U` or `H`).
- At `p = 1.0`: `cm[H, U] = 0` and `cm[A, U] = 1` (full canary actuation: `A` completely replaces `H`'s direct actuation of `U`).
- At `k = 0.0`: `cm[R, H] = 0` and `cm[R, A] = 0` (passive regulatory logging: `R` is a pure sink).
- At `k > 0.0`: `cm[R, H] = 1` and `cm[R, A] = 1` (active kill-switch feedback: `R` closes a causal loop `A -> R -> H -> U -> A` and `A <-> R` even when `p = 0.0`).

---

## 2. Sweep Design

- **Main grid (45 cells):** `p in {0.0, 0.25, 0.50, 0.75, 1.0}` × `k in {0.0, 0.50, 1.0}` × `rule in {AND, XOR, MAJ}` at `eps = 0.05`.
- **Corner noise sweep (72 cells, 60 unique beyond main grid):** `(p, k) in {(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)}` × `rule in {AND, XOR, MAJ}` × `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`.
- **Exact IIT 4.0 evaluation:** For every cell, evaluate `pyphi.new_big_phi.sia()` across all 11 multi-node subsets (`|S| >= 2`) × all 16 binary states (176 exact `sia()` calls per network). Winning complex per state is the subset(s) maximizing clamped `phi = max(0.0, raw_phi)` within tolerance `1e-9` (states where `max_S phi <= 1e-9` have no positive-`Phi` complex). Party inclusion rate is the fraction of positive-`Phi` states in which a party belongs to the winning complex (fractional weight across exact ties).

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Pure shadow-mode exclusion at `p = 0.0, k = 0.0`):** At `(p = 0.0, k = 0.0, eps = 0.05)`, the human–user dyad `{U, H}` is the unique winning complex on 16/16 states across all three rules (`AND`, `XOR`, `MAJ`), with `A` inclusion = `0.0%` and `R` inclusion = `0.0%`.
- **H2 (Canary rollout threshold `p*` without kill-switch, `k = 0.0`):** At `(k = 0.0, eps = 0.05)`, `R` inclusion remains `0.0%` across all `p` and rules, while `A` inclusion crosses above `50.0%` at some canary threshold `p* <= 0.75` and reaches `>= 90.0%` at full rollout `p = 1.0` across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Shadow-mode regulatory capture at `p = 0.0, k = 1.0`):** Activating the regulator kill-switch (`k = 1.0, eps = 0.05`) pulls the shadow algorithm `A` into the winning complex (`A` inclusion `>= 50.0%` across positive-`Phi` states) even in pure shadow mode (`p = 0.0`, zero direct actuation of `U` or `H`), across all three rules (`AND`, `XOR`, `MAJ`).
- **H4 (Full 4-node sandbox integration & rule ordering):** At `(p = 1.0, k = 1.0, eps = 0.05)`, `XOR` achieves `>= 80.0%` unique 4-node `{U, H, A, R}` winning-complex rate on positive-`Phi` states and strictly higher mean clamped `Phi_4` than both `AND` and `MAJ`; across the full 45-cell main grid (`eps = 0.05`), mean clamped `Phi_4` strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic noise decay):** Across all 12 corner noise curves (`(p, k) in {(0, 0), (1, 0), (0, 1), (1, 1)}` × `rule in {AND, XOR, MAJ}`) over `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`, mean clamped `Phi_max` is monotonically non-increasing (within `1e-9`) with `eps` and equals `0.0` at `eps = 0.50` on 12/12 curves.
- **H6 (PyPhi 4.0 upstream software-engineering audit):** Running exact IIT 4.0 `sia()` and targeted PyPhi API probes on this study's networks reproduces `>= 6` distinct upstream PyPhi 4.0 (`b78d0e342`) defects—covering negative raw `sia.phi`, node-relabeling asymmetry, `infer_cm()` round-trip false edges, `cm=None` slowdown/drift, `1e-9` ghost-edge sensitivity, `maximal_complex()` singleton/relabeling/`NullPhiStructure` issues, `conditionally_independent()` behavior, `StateUnreachableError` pickle doubling across `ProcessPoolExecutor` on `eps = 0.0` unreachable states, and `_cut_matrices(4, symmetric=True)` asymmetry—with zero on-disk modifications to `site-packages/pyphi/`.

---

## 4. Controls (C1–C3)

- **C1 (TPM & CM structural validity):** Every TPM entry is in `[0, 1]`; at `eps = 0.50`, every TPM entry equals `0.5` and all `Phi = 0.0`; and every `cm[i, j] == 0` entry has exact zero causal dependence in the TPM (`max |delta P| == 0.0`).
- **C2 (Node-relabeling invariance audit):** Reversing node order `(U, H, A, R) -> (R, A, H, U)` across the 4 corners × 3 rules × 16 states × 11 subsets (`2,112` paired `sia()` calls at `eps = 0.05`) verifies clamped `Phi` invariance (flagging any clamped or raw PyPhi 4.0 relabeling asymmetries).
- **C3 (PyPhi installation integrity & determinism):** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files matches before and after the run, and repeated evaluation of a benchmark cell yields bit-identical `Phi` values (`max |delta Phi| == 0.0`).
