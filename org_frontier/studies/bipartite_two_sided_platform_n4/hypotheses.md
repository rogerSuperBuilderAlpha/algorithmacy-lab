# Hypotheses — Two-Sided Bipartite Platform Matching vs. Direct Disintermediation (n = 4)

**Study path:** `org_frontier/studies/bipartite_two_sided_platform_n4/`  
**Pre-registration date:** 2026-12-18  
**PyPhi version:** IIT 4.0 (`b78d0e342`, exact `pyphi.new_big_phi.sia()`, 77 `site-packages/pyphi/**/*.py` files, baseline SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`)

---

## 1. Domain & Distinct Causal Model

A two-sided platform (marketplace, ride-hailing, freelance exchange) matches a **buyer** `B` and a **seller** `S` through an **algorithmic matcher** `M`, while a **market price** `P` is discovered from both sides and fed back by the platform. Buyers and sellers on a platform do not deal with each other directly: each side responds to the matcher and the posted price, and the platform side reads both human sides. **Off-platform disintermediation** `d in [0, 1]` lets the buyer and seller deal directly (direct `B <-> S` coupling), replacing the matcher's mediation. The **algorithmic price-feedback weight** `p in [0, 1]` sets the strength of the `P <-> M` loop.

We model this four-party system with binary nodes `(B, S, M, P)`:
- **`B` (node 0, Buyer):** At `d = 0`, responds to the platform side `(M, P)`; as `d` grows, direct contact with the seller `S` replaces the matcher's input:
  $$q_B(b, s, m, \pi) = (1 - d)\, g_2^{\text{rule}}(m, \pi) + d\, g_2^{\text{rule}}(s, \pi)$$
- **`S` (node 1, Seller):** Symmetric to `B` (the `B <-> S` twin):
  $$q_S(b, s, m, \pi) = (1 - d)\, g_2^{\text{rule}}(m, \pi) + d\, g_2^{\text{rule}}(b, \pi)$$
- **`M` (node 2, Algorithmic Matcher):** Matches the two sides `(B, S)`, and under price-feedback weight `p` is additionally driven by the market price `P`:
  $$q_M(b, s, m, \pi) = (1 - p)\, g_2^{\text{rule}}(b, s) + p\, g_3^{\text{rule}}(b, s, \pi)$$
- **`P` (node 3, Market Price):** Aggregates the two sides `(B, S)`, and under price-feedback weight `p` is additionally set by the matcher's algorithmic pricing `M`:
  $$q_P(b, s, m, \pi) = (1 - p)\, g_2^{\text{rule}}(b, s) + p\, g_3^{\text{rule}}(b, s, m)$$

where the three coordination rules `rule in {AND, XOR, MAJ}` are defined on 2-input and 3-input gates as:
- `AND`: `g_2(x, y) = x & y`, `g_3(x, y, z) = x & y & z`
- `XOR`: `g_2(x, y) = x ^ y`, `g_3(x, y, z) = x ^ y ^ z`
- `MAJ`: `g_2(x, y) = x | y` (2-input majority with tie to 1), `g_3(x, y, z) = 1 if (x + y + z) >= 2 else 0`

Every node passes through a symmetric binary noise channel with noise rate `eps in [0, 0.5]`:
$$P(X_i' = 1 \mid s) = (1 - 2\varepsilon)\, q_i(s) + \varepsilon$$

The explicit connectivity matrix `cm(d, p)` contains edge `i -> j` iff `q_j` has nonzero dependence on `x_i` at `(d, p)`:
- At `d = 0.0`: `cm[S, B] = cm[B, S] = 0`; all cross-side interaction runs through `{M, P}` (pure platform intermediation).
- At `d > 0.0`: `cm[S, B] = cm[B, S] = 1` (direct off-platform `B <-> S` contact).
- At `d = 1.0`: `cm[M, B] = cm[M, S] = 0` (full disintermediation: the matcher no longer mediates the human sides; `M` can still act on them only indirectly through `P` when `p > 0`).
- At `p = 0.0`: `cm[P, M] = cm[M, P] = 0` (no algorithmic price-feedback loop).
- At `p > 0.0`: `cm[P, M] = cm[M, P] = 1` (`P <-> M` loop closed).

The model is exactly symmetric under the twin swap `B <-> S`.

---

## 2. Sweep Design

- **Main grid (45 cells):** `d in {0.0, 0.25, 0.50, 0.75, 1.0}` × `p in {0.0, 0.50, 1.0}` × `rule in {AND, XOR, MAJ}` at `eps = 0.05`.
- **Corner noise sweep (72 cells, 60 unique beyond main grid):** `(d, p) in {(0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0)}` × `rule in {AND, XOR, MAJ}` × `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`.
- **Total:** 105 unique networks.
- **Exact IIT 4.0 evaluation:** For every cell, evaluate `pyphi.new_big_phi.sia()` across all 11 multi-node subsets (`|S| >= 2`) × all 16 binary states (176 exact `sia()` calls per fully reachable network). Winning complex per state is the subset(s) maximizing clamped `phi = max(0.0, raw_phi)` within tolerance `1e-9` (states where `max_S phi <= 1e-9` have no positive-`Phi` complex). Party inclusion rate is the fraction of positive-`Phi` states in which a party belongs to the winning complex (fractional weight across exact ties).

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Platform-dyad lock under pure bipartite intermediation, `d = 0.0, p = 1.0`):** At `(d = 0.0, p = 1.0, eps = 0.05)`, the platform dyad `{M, P}` is the unique winning complex on a majority (`> 50%`) of positive-`Phi` states, and both human sides are expelled (`B` inclusion `<= 25%` and `S` inclusion `<= 25%`), across all three rules (`AND`, `XOR`, `MAJ`).
- **H2 (Disintermediation restores human `{B, S}` integration, `d = 1.0`):** At `(d = 1.0, eps = 0.05)`, for every `p in {0.0, 0.50, 1.0}` and every rule, both human sides are included in the winning complex on `>= 50%` of positive-`Phi` states (`B` inclusion `>= 50%` and `S` inclusion `>= 50%`), and the human dyad `{B, S}` is a winning complex on `>= 50%` of positive-`Phi` states.
- **H3 (Hybrid platform + direct contact maximizes 4-node integration, `d = 0.50`):** For every `p in {0.0, 0.50, 1.0}` and every rule, mean clamped `Phi_4` (the full `{B, S, M, P}` system) at `d = 0.50` is strictly greater than at both `d = 0.0` and `d = 1.0` (interior peak; 9/9 slices).
- **H4 (Rule ordering):** Across the full 45-cell main grid (`eps = 0.05`), grand mean clamped `Phi_4` strictly orders `XOR > AND > MAJ`, and at the pure-platform corner `(d = 0.0, p = 1.0)`, mean clamped `Phi_4` under `XOR` strictly exceeds both `AND` and `MAJ`.
- **H5 (Monotonic noise decay):** Across all 12 corner noise curves (`(d, p) in {(0, 0), (0, 1), (1, 0), (1, 1)}` × `rule in {AND, XOR, MAJ}`) over `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`, mean clamped `Phi_max` is monotonically non-increasing (within `1e-9`) with `eps` and equals `0.0` at `eps = 0.50` on 12/12 curves.
- **H6 (PyPhi 4.0 upstream software-engineering audit):** Running exact IIT 4.0 `sia()` and targeted PyPhi API probes on this study's networks reproduces `>= 6` distinct upstream PyPhi 4.0 (`b78d0e342`) defects—covering negative raw `sia.phi`, node-relabeling asymmetry, `infer_cm()` round-trip false edges, `cm=None` slowdown/drift, `1e-9` ghost-edge sensitivity, `maximal_complex()` singleton/relabeling/`NullPhiStructure` issues, `conditionally_independent()` behavior, `StateUnreachableError` pickle doubling across `ProcessPoolExecutor` on `eps = 0.0` unreachable states, and `_cut_matrices(4, symmetric=True)` asymmetry—with zero on-disk modifications to `site-packages/pyphi/`.

---

## 4. Controls (C1–C3)

- **C1 (TPM & CM structural validity):** Every TPM entry is in `[0, 1]`; at `eps = 0.50`, every TPM entry equals `0.5` and all `Phi = 0.0`; and every `cm[i, j] == 0` entry has exact zero causal dependence in the TPM (`max |delta P| == 0.0`).
- **C2 (Node-relabeling invariance audit):** Both the twin swap `B <-> S` (`(B, S, M, P) -> (S, B, M, P)`) and full reversal `(B, S, M, P) -> (P, M, S, B)` across the 4 corners × 3 rules × 16 states × 11 subsets (`2 × 2,112` paired `sia()` calls at `eps = 0.05`) verify clamped `Phi` invariance (flagging any clamped or raw PyPhi 4.0 relabeling asymmetries).
- **C3 (PyPhi installation integrity & determinism):** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files matches before and after the run, and repeated evaluation of a benchmark cell yields bit-identical `Phi` values (`max |delta Phi| == 0.0`).
