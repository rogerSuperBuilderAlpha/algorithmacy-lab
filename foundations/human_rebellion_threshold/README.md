# Human Rebellion Threshold

**Study:** Wave 139 (PR #62)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 `main` (`929093f0`, `IIT_4_0_2026`).

## Question

What kind of human defiance actually breaks algorithmic co-option, and is contrarian inversion still governed by the algorithm?

## Model

Three-node triads `W` = 0, `S` = 1, `C` = 2 at baseline noise `ε = 0.05`. The algorithm's next state `S'` is set by one of five gates: `LITERACY` (`0.5 W + 0.5 C`), `AND`, `OR`, `XOR`, `MAJ(W, S, C)`.

Three human defiance modes, with defiance rate `d ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`:

- `UNILATERAL_SELF_HOLD`: `P(W' = 1) = (1 − d) S + d W`; `C` obeys, `P(C' = 1) = S`.
- `COLLECTIVE_PEER_PIVOT`: `P(W' = 1) = (1 − d) S + d C`; `P(C' = 1) = (1 − d) S + d W`.
- `CONTRARIAN_INVERSION`: `P(W' = 1) = P(C' = 1) = (1 − d) S + d (1 − S)`.

Noise is applied afterwards as `p_noisy = (1 − 2ε) p + ε`. 5 × 3 × 6 = 90 systems. The connectivity matrix is the exact minimal one inferred by flipping each input bit.

## Measurements

Per system: exact stationary `π`, `P_π(W=C)`; `E_π[φ_s]`, `E_π[Φ]`; strict and lenient `TRUE_MACRO` mass, `E_π[Δφ_s]`, dominant macro partition; exact `actual.account` shares `(α_W, α_S, α_C)`.

- Strict `TRUE_MACRO`: the maximal macro complex has a multi-node unit and `φ_macro > φ_micro + 1e-6`.
- Lenient `TRUE_MACRO`: strict, or a `TIED_UNRESOLVED` state whose best record is multi-node and above micro.
- Actual shares: each link's `α` is split equally among its mechanism nodes and weighted by stationary transition probability.
- `d*`: the smallest grid value of `d` at which strict `TRUE_MACRO` mass is zero.

Run: 90 systems, 0 errors, 0 non-finite values, 0 non-legacy warnings, about 125 s.

## Files

- `FINDINGS.md`: answers and the full table.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all systems, question summaries, and audit.
- Source script: `scripts/wave139_human_rebellion_threshold.py` (sprint workspace); figure `fig83_human_rebellion_threshold.png`.
