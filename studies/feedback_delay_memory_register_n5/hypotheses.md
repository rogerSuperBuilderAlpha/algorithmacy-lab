# Pre-Registered Hypotheses: Two-Step Delayed Governance Pipeline (`feedback_delay_memory_register_n5`)

- **Study:** `feedback_delay_memory_register_n5`
- **Branch:** `study/dec18-feedback-delay-n5`
- **Date:** 2026-12-18
- **Status:** Pre-registered BEFORE running any PyPhi computation.
- **Instrument:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` (pinned PyPhi commit `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, max 2 worker processes).

## 1. Research Question

How does multi-step audit latency between an algorithmic intermediary (`A`) and a human governor (`H`) reshape integrated information (`Φ`) and causal-core membership in a 5-node governance pipeline `{H, A, M1, M2, O}`? Specifically, when 1-step (`M1`) and 2-step (`M2`) state-holding memory registers (audit log / delayed feedback buffer) sit between `A` and `H`, does audit latency shrink or expand integrated information across the 5-node system, and do the memory registers trap the winning complex at the expense of human oversight?

## 2. Formal Model Specification (`n = 5`)

- **Nodes:** `0: H` (Human governor), `1: A` (AI intermediary), `2: M1` (1-step memory register), `3: M2` (2-step memory register), `4: O` (Organization / operational outcome).
- **Governance Core Edges (present in all regimes):** `H -> A`, `O -> A`, `A -> O`, `H -> O`, `O -> H`, plus self-state inputs for `H, A, O` so all three update rules share the exact same 3-input neighborhoods.
- **Feedback Delay Regimes (4):**
  1. `delay_0` (0-step instantaneous feedback): `A -> H` directly (`fb = s_A`); `M1` and `M2` are decoupled self-holding registers.
  2. `delay_1` (1-step delayed feedback): `A -> M1 -> H` (`fb = s_M1`); `M2` is decoupled.
  3. `delay_2` (2-step delayed feedback): `A -> M1 -> M2 -> H` (`fb = s_M2`); clean registers (`eps_reg = eps`).
  4. `delay_2_leaky` (2-step leaky/noisy registers): `A -> M1 -> M2 -> H` (`fb = s_M2`); corrupted registers (`eps_reg = 0.20`) while `H, A, O` remain at base noise `eps`.
- **Update Rules (3) on 3-input neighborhoods `(u, v, w)`:**
  - `AND`: `1` iff `u + v + w == 3`, else `0`.
  - `XOR`: `(u + v + w) % 2`.
  - `MAJ`: `1` iff `u + v + w >= 2`, else `0`.
- **Transition Probabilities (exact state-by-node TPM in PyPhi LOLI order):**
  - Governance nodes `i in {H, A, O}` with `y_H = f_r(fb, s_O, s_H)`, `y_A = f_r(s_H, s_O, s_A)`, `y_O = f_r(s_A, s_H, s_O)`:
    `P(s_i' = 1 | s) = (1 - 2*eps) * [c * y_i + (1 - c) * s_i] + eps`.
  - Decoupled register `k`: `P(s_k' = 1 | s) = (1 - 2*eps) * s_k + eps`.
  - Active register `M1` (input `s_A`) or `M2` (input `s_M1`):
    `P(s_k' = 1 | s) = (1 - 2*eps_k) * [c * u + (1 - c) * s_k] + eps_k`, where `eps_k = eps` in `delay_1, delay_2` and `eps_k = 0.20` in `delay_2_leaky`.
- **Parameter Grid (60 unique `n = 5` networks):**
  - Coupling sweep at `eps = 0.05`: `4 regimes x 3 rules x 3 couplings (c in {0.4, 0.7, 1.0}) = 36 networks`.
  - Noise sweep at `c = 1.0`: `4 regimes x 3 rules x 2 additional noises (eps in {0.0, 0.15}) = 24 networks`.
  - Every network is evaluated across all `32` full states and all `26` candidate subsets of size `>= 2` (up to `49,920` exact `sia()` calls, minus unreachable states at `eps = 0.0`). Both raw `sia.phi` and clamped `max(0.0, sia.phi)` are recorded.

## 3. Falsifiable Pre-Registered Hypotheses (H1–H6)

- **H1 (Latency Shrinks Winning Integration):** Across the pooled 60-network grid (15 networks per regime), inserting delay steps between `A` and `H` monotonically shrinks mean winning-complex integration:
  `mean Φ_win(delay_0) > mean Φ_win(delay_1) > mean Φ_win(delay_2)`.
- **H2 (2-Step Pipeline Unlocks Full 5-Node Integration, But Weakly):** `Φ_5 == 0.0` identically for `delay_0` and `delay_1`; connecting the full 2-step pipeline (`delay_2`) yields strictly positive `mean Φ_5 > 0.01` bits at `(c = 1.0, eps = 0.05)` pooled across rules, while full 5-node winning complexes remain rare (`< 25%` of states across `delay_2`).
- **H3 (Memory Registers Enter the Core and Displace Human Oversight in `delay_2`):** In `delay_2` (pooled across all 15 networks), at least one memory register (`M1` or `M2`) belongs to the winning complex in `> 30%` of positive-`Φ` states, AND human inclusion `P(H in W)` drops by at least `10.0` percentage points relative to `delay_0`.
- **H4 (Leaky/Noisy Registers Degrade Integration and Repel the Core):** Adding register noise (`delay_2_leaky`, `eps_reg = 0.20`) reduces pooled `mean Φ_5` by at least `50%` relative to clean `delay_2`, reduces pooled `mean Φ_win` relative to clean `delay_2`, and lowers register inclusion `P(M1 or M2 in W)`.
- **H5 (Rule Ordering Under 2-Step Delay):** Across `delay_2` (pooled over all 5 `(c, eps)` conditions), rule-level `mean Φ_5` obeys `XOR > AND > MAJ`, with `XOR` achieving at least `2.0x` the `mean Φ_5` of `AND`.
- **H6 (Coupling Monotonicity):** At `eps = 0.05`, increasing coupling strength `c` from `0.4` to `0.7` to `1.0` monotonically increases pooled `mean Φ_win` within every regime (`delay_0`, `delay_1`, `delay_2`, `delay_2_leaky`).

## 4. Controls (C1–C3)

- **C1 (Decoupled-Register Zero-`Φ_5` & Exclusion Control):** Across all `delay_0` networks, `max Φ_5 <= 1e-12` and `P(M1 in W) = P(M2 in W) = 0.0%`. Across all `delay_1` networks, `max Φ_5 <= 1e-12` and `P(M2 in W) = 0.0%`.
- **C2 (Node-Relabeling Invariance Control):** Applying permutation `(0, 1, 2, 3, 4) -> (2, 4, 0, 3, 1)` to representative networks across all 4 regimes and all 3 rules at `(c = 1.0, eps = 0.05)` (12 networks x 32 states = 384 paired full-system evaluations) must preserve clamped `Φ_5` within `1e-9`. Any raw `sia.phi` relabeling asymmetry is logged separately for the PyPhi upstream audit.
- **C3 (Independent Noise Null Baseline):** For `c = 0.0, eps = 0.5` (uniform independent 5-node TPM), all `32 x 26 = 832` subset evaluations must yield `max Φ <= 1e-12`.

## 5. PyPhi 4.0 Upstream Defect Audit Plan

Inspect `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` read-only (zero modifications on disk; verify SHA-256 hashes before and after; disclose the unused `graphillion.py` stub in `FINDINGS.md`) and test:
1. Negative raw `sia.phi` values across the 60-network sweep.
2. Raw `sia.phi` node-relabeling asymmetries under C2.
3. Live `StateUnreachableError` occurrences at `eps = 0.0` (`validate.py:121-132`, `subsystem.py:110-113`) and pickle/unpickle message doubling (`exceptions.py:13-19`).
4. `_cut_matrices(5, symmetric=True)` asymmetry (`partition.py:721-745`).
5. `VALIDATE_SUBSYSTEM_STATES = False` bypass via `_backward_tpm` (`subsystem.py:110-113`, `tpm.py:699`).
6. Dead-code `GENERAL` partition branch (`new_big_phi/__init__.py:350-352`).
7. `NullSystemIrreducibilityAnalysis.to_json()` `KeyError: '_ties'` (`new_big_phi/__init__.py:159-165`).
8. `copy.deepcopy(Subsystem)` stripping `ExplicitTPM` subclass.
9. `1e-9` floating-point TPM perturbation injecting ghost edges in connectivity inference.
10. Any additional shift-register / delay-pipeline edge cases discovered during execution.
