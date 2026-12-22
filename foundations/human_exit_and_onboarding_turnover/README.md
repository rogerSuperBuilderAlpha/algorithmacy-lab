# Human Exit and Onboarding Turnover

**Study:** Wave 142 (PR #65)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 `main` (`929093f0`, `IIT_4_0_2026`).

## Question

How do organizational turnover, institutional memory and algorithmic continuity change algorithmic co-option in a human-algorithm-human triad?

## Model

Base triad on `W` = 0, `S` = 1, `C` = 2 at noise `ε = 0.05`: `W'` and `C'` follow `S`, and `S'` is set by the gate. Gates: `LITERACY` (`S' = 0.5 W + 0.5 C`), `AND`, `OR`, `XOR`, `MAJ(W, S, C)`.

Turnover / reset rate `r ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0}`, three modes:

- `HUMAN_TURNOVER`: `P(W' = 1) = P(C' = 1) = (1 − r) S + 0.5 r`; `S` runs continuously.
- `ASYMMETRIC_TURNOVER`: `P(W' = 1) = (1 − r) S + 0.5 r`; `C` is tenured (`P(C' = 1) = S`); `S` runs continuously.
- `ALGO_REBOOT`: `W` and `C` follow `S`; `S' = (1 − r) gate + 0.5 r`.

Noise is applied afterwards as `p_noisy = (1 − 2ε) p + ε`. 5 × 3 × 7 = 105 systems. The connectivity matrix is the exact minimal one inferred by flipping each input bit. A boundary check at `r = 1.0` reruns each system with `cm = np.ones((3, 3))`.

## Measurements

Per system: exact stationary `π`, `P_π(W=C)`; `E_π[φ_s]`, `E_π[Φ]`; strict and lenient `TRUE_MACRO` mass, `E_π[Δφ_s]`; stationary distributions of the micro complexes (`sub.complexes`) and of the maximal macro partition; exact `actual.account` shares `(α_W, α_S, α_C)`.

- Strict `TRUE_MACRO`: the maximal macro complex has a multi-node unit and `φ_macro > φ_micro + 1e-6`.
- Lenient `TRUE_MACRO`: strict, or a `TIED_UNRESOLVED` state whose best record is multi-node and above micro.
- `r*`: smallest grid `r` at which strict `TRUE_MACRO` mass is zero.

Run: 105 systems plus 30 boundary reruns, 0 errors, 0 non-finite values, 0 non-legacy warnings, about 116 s.

## Files

- `FINDINGS.md`: answers and the full table.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all systems, question summaries, boundary check and audit.
- Source script: `scripts/wave142_human_exit_and_onboarding_turnover.py` (sprint workspace); figure `fig86_human_exit_and_onboarding_turnover.png`.
