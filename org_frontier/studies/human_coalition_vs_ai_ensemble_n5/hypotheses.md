# Pre-registered Hypotheses — Human Pair Coalition vs. Competing Dual-AI Ensemble (n = 5)

**Study slug:** `org_frontier/studies/human_coalition_vs_ai_ensemble_n5/`  
**Branch:** `study/dec18-human-coalition-ai-ensemble-n5`  
**Date:** 2026-12-18  
**Status:** Pre-registered BEFORE any PyPhi execution or data generation.

---

## 1. System Definition (n = 5)

We study a 5-node binary synchronous system with node ordering `(H1, H2, A1, A2, O)`:
- `H1, H2` (indices `0, 1`): two human peers with symmetric within-coalition coordination coupling `p_H in {0.0, 0.50, 1.0}`.
- `A1, A2` (indices `2, 3`): two AI agents with symmetric inter-AI ensemble coupling `p_A in {0.0, 0.50, 1.0}`.
- `O` (index `4`): shared institutional outcome aggregating all four agents and feeding back bidirectionally to both coalitions.

### Transition Dynamics

For state `s = (h1, h2, a1, a2, o) in {0, 1}^5`, logic gate `rule in {AND, XOR, MAJ}`, and symmetric bit-flip noise `eps in [0.0, 0.50]`:

- **3-input coalition gate** `g3(x, y, o)`:
  - `AND`: `1` iff `x + y + o == 3`
  - `XOR`: `(x + y + o) % 2`
  - `MAJ`: `1` iff `x + y + o >= 2` (exact 2-of-3 majority)
- **4-input outcome gate** `g4(h1, h2, a1, a2)`:
  - `AND`: `1` iff `h1 + h2 + a1 + a2 == 4`
  - `XOR`: `(h1 + h2 + a1 + a2) % 2`
  - `MAJ`: `1` iff `h1 + h2 + a1 + a2 >= 3` (strict majority of 4)
- **Noise-free activation probabilities:**
  - `q_H1(s) = (1 - p_H) * o + p_H * g3(h1, h2, o)`
  - `q_H2(s) = (1 - p_H) * o + p_H * g3(h2, h1, o)`
  - `q_A1(s) = (1 - p_A) * o + p_A * g3(a1, a2, o)`
  - `q_A2(s) = (1 - p_A) * o + p_A * g3(a2, a1, o)`
  - `q_O(s)  = g4(h1, h2, a1, a2)`
- **Noisy state-by-node TPM:** `P(X_i' = 1 | s) = (1 - 2 * eps) * q_i(s) + eps`.
- **Exact analytic connectivity matrix `CM[src, dst]`:**
  - `O -> H1, H2, A1, A2` always `1`; `H1, H2, A1, A2 -> O` always `1`; `O -> O = 0`.
  - If `p_H > 0`: `{H1, H2} -> {H1, H2}` all `1`; else `0`.
  - If `p_A > 0`: `{A1, A2} -> {A1, A2}` all `1`; else `0`.
  - No direct cross-coalition edges between `{H1, H2}` and `{A1, A2}` (all inter-coalition influence flows through `O`).

### Experimental Grid (87 unique n = 5 networks)

1. **Main grid (27 networks):** `p_H in {0.0, 0.50, 1.0} x p_A in {0.0, 0.50, 1.0} x rule in {AND, XOR, MAJ}` at `eps = 0.05`.
2. **Corner noise sweep (60 additional networks):** 4 corners `(p_H, p_A) in {(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)} x 3 rules x eps in {0.0, 0.01, 0.15, 0.30, 0.50}` (combined with `eps = 0.05` from the main grid -> 12 full 6-point noise curves).

For every network, we evaluate exact IIT 4.0 `pyphi.new_big_phi.sia()` over all `26` multi-node subsets (`C(5,2)+C(5,3)+C(5,4)+C(5,5) = 10+10+5+1`) and all `32` binary states (wrapping `pyphi.Subsystem` in `try/except StateUnreachableError` at `eps = 0.0` and logging every live occurrence). Clamped integration is `Phi_c = max(0.0, sia.phi)`, with winning complex(es) defined as the subset(s) maximizing `Phi_c > 0` in each state (ties within `1e-9` recorded explicitly).

---

## 2. Pre-registered Hypotheses (H1–H6)

- **H1 (Human peer solidarity beats uncoupled AI ensemble):** At `(p_H = 1.0, p_A = 0.0, eps = 0.05)`, strong human peer coordination causes the human-centered complex `{H1, H2, O}` (or human coalition containing `{H1, H2}`) to strictly dominate AI inclusion across all three rules: human pair mean inclusion `>= 80%` and strictly greater than AI pair mean inclusion, with `{H1, H2, O}` outscoring `{A1, A2, O}` in mean clamped `Phi` across all 32 states under every rule. (By exact coalition-swap symmetry, the mirror holds at `(p_H = 0.0, p_A = 1.0)`.)
- **H2 (Symmetrical dual-coalition coupling merges vs. splits):** At `(p_H = 1.0, p_A = 1.0, eps = 0.05)`, symmetrical strong coupling in both coalitions merges into the full 5-node complex `{H1, H2, A1, A2, O}` as the unique winning complex in `>= 50%` of states under `XOR`, while fracturing into competing 2- or 3-node sub-coalition blocs (`Phi_5` win rate `< 50%`) under `AND` and `MAJ`.
- **H3 (Uncoupled baseline vs. coalition amplification):** At the uncoupled baseline `(p_H = 0.0, p_A = 0.0, eps = 0.05)`, the full 5-node complex `{H1, H2, A1, A2, O}` achieves `mean Phi_5 < 0.05` bits across all three rules, and turning on full dual-coalition coupling `(1.0, 1.0)` increases `mean Phi_5` under `XOR` by at least `2x` relative to `(0.0, 0.0)`.
- **H4 (Rule ordering across the main grid):** Across the 27-cell main grid (`eps = 0.05`), grand mean full-system `Phi_5` strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic noise decay):** Across all 12 corner-rule curves `eps in [0.0, 0.01, 0.05, 0.15, 0.30, 0.50]`, mean winning clamped `Phi` decays monotonically (non-increasing within `1e-9` tolerance) from `eps = 0.0` to `0.000000` at `eps = 0.50`.
- **H6 (PyPhi 4.0 upstream defects at n = 5):** Running this exact `n = 5` study reproduces at least 7 distinct empirically verifiable PyPhi 4.0 defects (documented with exact `file:line` references in `results/pyphi_audit.json`), including negative raw `sia.phi`, raw node-relabeling asymmetries, `Network(tpm, cm=None)` slowdown/drift, `infer_cm()` `1e-9` ghost-edge slowdown, `_cut_matrices(5, symmetric=True)` emitting `992/1,023` asymmetric matrices, `StateUnreachableError` pickle message doubling, `NullPhiStructure` `AttributeError`, `ExplicitTPM.conditionally_independent()` broadcast `ValueError`, and `backward_tpm` ignoring `VALIDATE_SUBSYSTEM_STATES = False`.

---

## 3. Pre-registered Controls (C1–C3)

- **C1 (Null noise control):** At `eps = 0.50` across all 4 corners x 3 rules (12 networks, 26 subsets x 32 states each), `max clamped Phi == 0.0` (within `1e-12`).
- **C2 (Node-relabeling invariance):** Under both node reversal `(O, A2, A1, H2, H1)` and coalition swap `(A1, A2, H1, H2, O)` (mapping `(p_H, p_A) -> (p_A, p_H)`), clamped `Phi` is checked across all 26 subsets x 32 states on symmetric and asymmetric corner networks; any raw or clamped discrepancy `> 1e-9` is logged as an upstream PyPhi defect.
- **C3 (Analytic CM exactness & PyPhi immutability):** Analytic `CM` matches exact causal dependence on every non-null network (`eps != 0.50`), and SHA-256 digests of all 77 `site-packages/pyphi/**/*.py` files are identical before and after the entire run (`0/77` files modified).
