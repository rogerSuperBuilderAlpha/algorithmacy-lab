# Temporal Coarse-Graining (T^k) in Algorithmic Triads: Multi-Step Horizon Memory

**Study:** Wave 131 (PR #54)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 `main` (`929093f0`, `IIT_4_0_2026`), `eps = 0.05`.

## Question

Does algorithmic co-option peak at an optimal organizational horizon `k* > 1` (temporal causal emergence), or does it decay monotonically as the triad is observed every `k` steps?

## Model

Eight canonical 3-node triads (`W` = 0, `S` = 1, `C` = 2), each with flip noise `eps = 0.05`:

- `ORACY`: `W' = C`, `S' = S`, `C' = W` (direct dyad).
- `LITERACY`: `W' = C∧S`, `S' = S`, `C' = W∧S`.
- Mediator triads `AND`, `OR`, `XOR`, `MAJ`, `W_AND_NOT_C`, `NAND`: `W' = S`, `C' = S`, `S' = f(W, C)` (`MAJ` uses `MAJ(W, S, C)`).

Horizons `k ∈ {1, 2, 3, 4, 5, 8}`: 8 × 6 = 48 exact systems.

## Construction

1. Build the 8×8 state-by-state matrix `T` from the 1-step state-by-node TPM (little-endian order).
2. Compute `T^k` by matrix power.
3. Project onto the exact marginal state-by-node TPM `M^(k)[x, i] = Σ_{y: y_i = 1} (T^k)[x, y]`. `convert.state_by_state2state_by_node` returns a multidimensional array whose memory order is Fortran; reshaping it in C order scrambles the rows of triads whose rules are not symmetric in the node order, so the script reshapes with `order="F"`. The check is that `M^(1)` reproduces the input TPM for all eight triads, and `D_CI(1) = 0`.
4. Infer the exact minimal `cm` from `M^(k)`.

## Measurements

- Stationary `π`: of `T^k` (compared with `π` of `T`) and of the factorized dynamics of `M^(k)` (used to weight the IIT expectations).
- `E_π[φ_s]`, `E_π[Φ]`, strict and lenient `TRUE_MACRO` mass, `E_π[Δφ_s]`, dominant macro partition `CG*`.
- `actual.account` shares `(α_W, α_S, α_C)`, each link's `α` split equally among its mechanism nodes and weighted by stationary transition probability of the factorized dynamics.
- `D_CI(k) = Σ_x π(x) JSD₂(T^k(x,·) ‖ T̃^(k)(x,·))`, where `T̃^(k)` is the conditionally independent reconstruction of `M^(k)`.
- Hoel effective information `EI(T^k)` and `EI(M^(k))`, in bits, under a uniform intervention distribution.
- `P_π(W = C)`.
- `Substrate(T^k)` passed the non-CI state-by-state matrix directly, with default settings and with `validate_conditional_independence=False`.

Run: 48 systems, 0 errors, 0 non-finite values, about 71 s.

## Files

- `FINDINGS.md`: full table and takeaways.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all systems, tests, non-CI substrate checks, and audit.
- Source script: `scripts/wave131_multi_step_horizon_memory.py` (sprint workspace); figure `fig75_multi_step_horizon_memory.png`.
