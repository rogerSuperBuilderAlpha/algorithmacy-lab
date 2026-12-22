# Algorithmic Guardrails and Refusal Modes

**Study:** Wave 145 (PR #68)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 `main` (`929093f0`, `IIT_4_0_2026`).

## Question

How do safety guardrails, refusal modes and abstention policies on human disagreement change algorithmic co-option in a mediated triad?

## Model

Triad on `W` = 0, `S` = 1, `C` = 2 at noise `ε = 0.05`, applied as `p_noisy = (1 − 2ε) p + ε`. Baseline: `W'` and `C'` follow `S`; `S'` is set by the gate `g`: `LITERACY` (`0.5 W + 0.5 C`), `AND`, `OR`, `XOR`, `MAJ(W, S, C)`.

All policies equal the baseline when `W = C`. When `W ≠ C`, the policy fires with probability `q ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`:

- `CLAMP_ZERO_ON_CONFLICT`: `P(S' = 1) = (1 − q) g`; `W`, `C` follow `S`.
- `RANDOM_DEFER_ON_CONFLICT`: `P(S' = 1) = (1 − q) g + 0.5 q`; `W`, `C` follow `S`.
- `STICKY_HOLD_ON_CONFLICT`: `P(S' = 1) = (1 − q) g + q S`; `W`, `C` follow `S`.
- `ESCALATE_TO_HUMANS_ON_CONFLICT`: `P(S' = 1) = (1 − q) g + 0.5 q`, and `P(W' = 1) = (1 − q) S + q C`, `P(C' = 1) = (1 − q) S + q W`.

`LITERACY` outputs 0.5 on conflict, so `RANDOM_DEFER` leaves it unchanged and `CLAMP_ZERO` moves it toward 0. 5 × 4 × 6 = 120 systems. The connectivity matrix is the exact minimal one inferred by flipping each input bit. A boundary check at `q = 1.0` reruns each system with `cm = np.ones((3, 3))`.

## Measurements

Per system: exact stationary `π`, `P_π(W=C)`; `E_π[φ_s]`, `E_π[Φ]`; strict and lenient `TRUE_MACRO` mass, `E_π[Δφ_s]`; stationary distributions of micro complexes and of the maximal macro partition; exact `actual.account` shares `(α_W, α_S, α_C)`, with human share `α_H = α_W + α_C`.

- Strict `TRUE_MACRO`: the maximal macro complex has a multi-node unit and `φ_macro > φ_micro + 1e-6`.
- Lenient `TRUE_MACRO`: strict, or a `TIED_UNRESOLVED` state whose best record is multi-node and above micro.

Run: 120 systems plus 20 boundary reruns, 0 errors, 0 non-finite values, 0 non-legacy warnings, about 174 s.

## Files

- `FINDINGS.md`: answers and the full table.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all systems, question summaries, boundary check and audit.
- Source script: `scripts/wave145_algorithmic_guardrails_and_refusal_modes.py` (sprint workspace); figure `fig89_algorithmic_guardrails_and_refusal_modes.png`.
