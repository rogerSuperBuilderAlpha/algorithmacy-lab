# Hypotheses — Heterogeneous Channel Noise: Human Fatigue vs. Algorithmic Determinism (n = 4)

**Study path:** `org_frontier/studies/asymmetric_noise_channel_triad_n4/`  
**Branch:** `study/dec18-asymmetric-noise-channel-n4` (off `contrib`)  
**Pre-registration date:** 2026-12-18  
**PyPhi version:** IIT 4.0 (`b78d0e342`, exact `pyphi.new_big_phi.sia()`, 77 `site-packages/pyphi/**/*.py` files, baseline SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`)

Committed before any script for this study exists and before any PyPhi computation for it.

---

## 1. Domain & Distinct Causal Model

Prior lab noise studies either apply one uniform noise `eps` to every node or vary party noise inside a 3-node triad (`asymmetric_party_noise`, `asymmetric_noise_gates`, `competency_unequal_noise`). This study asks a different question on a **fixed four-node strongly connected feedback graph**: when the two human channels are noisy (human fatigue) while the algorithmic channel stays near-deterministic (algorithmic determinism) — or the reverse — who stays inside the winning complex?

Nodes `(H1, H2, A, O)` = (node 0, node 1, node 2, node 3):
- **`H1` (Human 1):** reads the other human, the algorithm and the outcome: `q_H1 = g_3^rule(H2, A, O)`
- **`H2` (Human 2):** reads the other human, the algorithm and the outcome: `q_H2 = g_3^rule(H1, A, O)`
- **`A` (Algorithm):** reads both humans and the outcome: `q_A = g_3^rule(H1, H2, O)`
- **`O` (Outcome / shared work object):** reads both humans and the algorithm: `q_O = g_3^rule(H1, H2, A)`

The connectivity matrix is fixed: `cm[i, j] = 1` iff `i != j` (12 edges, no self-loops; strongly connected). `H1` and `H2` are structural twins.

Rules `rule in {AND, XOR, MAJ}`:
- `AND`: `g_3(x, y, z) = x & y & z`
- `XOR`: `g_3(x, y, z) = x ^ y ^ z`
- `MAJ`: `g_3(x, y, z) = 1 if (x + y + z) >= 2 else 0`

**Heterogeneous channel noise.** Each node passes through its own symmetric binary noise channel:
$$P(X_j' = 1 \mid s) = (1 - 2\varepsilon_j)\, q_j(s) + \varepsilon_j$$
with `eps_H1 = eps_H2 = eps_H` (human fatigue), `eps_A` (algorithmic noise), and outcome baseline `eps_O = 0.05` in every cell.

---

## 2. Sweep Design

- **Main grid (75 networks):** `eps_H in {0.01, 0.05, 0.15, 0.30, 0.50}` × `eps_A in {0.01, 0.05, 0.15, 0.30, 0.50}` × `rule in {AND, XOR, MAJ}`.
- **Deterministic corner probes (33 networks):** `eps_H = 0` with `eps_A in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`, and `eps_A = 0` with `eps_H in {0.01, 0.05, 0.15, 0.30, 0.50}`, × 3 rules.
- **Total:** 108 unique networks.
- **Exact IIT 4.0 evaluation:** every network is evaluated with `pyphi.new_big_phi.sia()` across all 11 multi-node subsets (`|S| >= 2`) × all 16 binary states (176 exact `sia()` calls per network, fewer only where a state is unreachable). The winning complex per state is the subset(s) maximizing clamped `phi = max(0.0, raw_phi)` within `1e-9`; states with `max_S phi <= 1e-9` have no positive-`Phi` complex; unreachable states are recorded as `Phi = 0`. `mean Phi_4` = mean clamped `sia` `Phi` of `{H1, H2, A, O}` over all 16 states; `mean Phi_max` = mean over 16 states of the largest clamped `Phi` over the 11 subsets. Party inclusion = fraction of positive-`Phi` states in which the party belongs to the winning complex (fractional across exact ties). `eps_H = 0.50` makes both humans coin flips, so it is a human-null column.

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Ultra-reliable AI expels fatigued humans):** At `(eps_H = 0.30, eps_A = 0.01)`, the algorithm–outcome dyad `{A, O}` is the unique winning complex on `>= 50%` of positive-`Phi` states, and both `H1` and `H2` inclusion are `< 50%`, for each of `AND`, `XOR`, `MAJ`.
- **H2 (Matched noise maximizes 4-node integration):** For each rule, the main-grid cell with the largest `mean Phi_4` lies on the matched diagonal `eps_H = eps_A`.
- **H3 (Low total noise maximizes 4-node integration):** For each rule, the main-grid cell with the largest `mean Phi_4` is the lowest-noise cell `(eps_H, eps_A) = (0.01, 0.01)`.
- **H4 (Noisy AI restores the human triad):** At `(eps_H = 0.01, eps_A = 0.50)`, the human triad `{H1, H2, O}` is the unique winning complex on `>= 50%` of positive-`Phi` states and `A` inclusion is `< 50%`, for each of `AND`, `XOR`, `MAJ`.
- **H5 (Rule ordering):** Over the 25 main-grid cells per rule, grand mean `mean Phi_4` strictly orders `XOR > AND > MAJ`.
- **H6 (PyPhi 4.0 upstream audit):** Running exact IIT 4.0 `sia()` and targeted PyPhi API probes on this study's networks reproduces `>= 6` distinct upstream PyPhi 4.0 (`b78d0e342`) defects, drawn from: negative raw `sia.phi`; node-relabeling asymmetry of raw `sia.phi`; `ExplicitTPM.infer_cm()` round-trip errors; `Network(tpm, cm=None)` slowdown/drift; `1e-9` ghost-edge sensitivity in `infer_cm()`; `maximal_complex()` singleton / relabeling / `NullPhiStructure` issues; `ExplicitTPM.conditionally_independent()` behavior on 2D state-by-node TPMs; `StateUnreachableError` pickle message doubling across `ProcessPoolExecutor`; `_cut_matrices(4, symmetric=True)` asymmetry — with zero on-disk modifications to `site-packages/pyphi/`.

---

## 4. Controls (C1–C3)

- **C1 (TPM/CM validity & `(0.50, 0.50)` null):** Every TPM entry is in `[0, 1]`; every `cm[i, j] == 0` entry (diagonal) has exact zero causal dependence in the TPM; at `(eps_H, eps_A) = (0.50, 0.50)` the TPM of `H1, H2, A` is exactly `0.5` and the run records whether all `Phi = 0` (with `eps_O = 0.05`, `O` is not a coin flip, so the null status of this cell is reported as measured).
- **C2 (Node-relabeling invariance):** Two relabelings — the human twin swap `H1 <-> H2` (perm `(1, 0, 2, 3)`) and full reversal `(H1, H2, A, O) -> (O, A, H2, H1)` (perm `(3, 2, 1, 0)`) — each across all 25 main-grid cells × 3 rules × 16 states × 11 subsets (up to `2 × 13,200` paired `sia()` calls); clamped `Phi` must be invariant, and raw `sia.phi` asymmetries are logged.
- **C3 (PyPhi installation integrity & determinism):** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files matches before and after the run, and a repeated evaluation of a benchmark cell yields bit-identical `Phi` values.
