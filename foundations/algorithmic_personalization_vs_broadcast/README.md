# Algorithmic Personalization vs Broadcast

**Study:** Wave 149 (PR #72)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 `main` (`929093f0`, `IIT_4_0_2026`).

## Question

Does algorithmic personalization shatter a shared human-algorithm complex into separate human-AI dyads, and does any form of personalization free the humans?

## Model

Four nodes `(W, S_W, S_C, C)` = (0, 1, 2, 3) at noise `ε = 0.05`, applied as `p_noisy = (1 − 2ε) p + ε`. `W` follows its feed (`P(W' = 1) = S_W`) and `C` follows its feed (`P(C' = 1) = S_C`).

Base gates `g`: `LITERACY` (`0.5 W + 0.5 C`), `AND`, `OR`, `XOR`, and `MAJ`, where `MAJ` uses `majority(W, S_W, C)` for `S_W` and `majority(W, S_C, C)` for `S_C`.

Personalization strength `γ ∈ {0.0, 0.33, 0.67, 1.0}`; `γ = 0` is synchronized shared broadcast, `γ = 1` full personalization.

- `ECHO_PERSONALIZATION`: `P(S_W' = 1) = (1 − γ) g + γ W`; `P(S_C' = 1) = (1 − γ) g + γ C`.
- `CROSS_SURVEILLANCE`: `P(S_W' = 1) = (1 − γ) g + γ C`; `P(S_C' = 1) = (1 − γ) g + γ W`.
- `SHARED_BACKBONE_WRAPPER`: `P(S_W' = 1) = (1 − γ) g + γ · 0.5 (W + S_C)`; `P(S_C' = 1) = (1 − γ) g + γ · 0.5 (C + S_W)`.

5 × 3 × 4 = 60 systems. The connectivity matrix is the exact minimal one inferred by flipping each input bit. A check at `γ = 1.0` reruns each system with `cm = np.ones((4, 4))`.

## Measurements

Per system: exact stationary `π`; `P_π(W=C)`; feed divergence `P_π(S_W ≠ S_C)`; `E_π[φ_s]` and `E_π[Φ]` of the 4-node system (`analyze(compute="full")`); the stationary distribution of `Substrate.complexes`; exact `actual.account` shares `(α_W, α_S_W, α_S_C, α_C)` and the stack share `α_(S_W+S_C)`.

Complex categories, by priority: full 4-node complex; triad; both echo dyads `{W, S_W}` and `{C, S_C}`; one echo dyad; human dyad `{W, C}`; other dyad; singletons only; no complex. `{W, C}` is also counted directly wherever it appears as a complex.

Run: 60 systems plus 15 boundary reruns, about 706 s.

## Files

- `FINDINGS.md`: answers and the full table.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all systems, question summaries, `cm` check and audit.
- Source script: `scripts/wave149_algorithmic_personalization_vs_broadcast.py` (sprint workspace); figure `fig93_algorithmic_personalization_vs_broadcast.png`.
