# Directed Feedback Reciprocity & One-Sided Algorithmic Broadcast ($n = 3$, $\epsilon = 0.05$, `IIT_4_0_2026`)

How does closing, weakening, or one-siding the feedback loop from an algorithmic mediator $S$ back to the humans $W$ and $C$ change triadic coordination? On the standard triad (`W'=S, S'=f(W,C), C'=S`), each human's feedback strength $\gamma$ interpolates between following $S$ ($\gamma = 1$) and an independent fair coin ($\gamma = 0$):

`P(W(t+1)=1 | S(t)) = gamma_W * (1 - eps if S==1 else eps) + (1 - gamma_W) * 0.5` (same for $C$).

- **Symmetric dial:** $\gamma \in \{0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0\}$ × `AND`, `OR`, `XOR`, `W_AND_NOT_C` (28 cells).
- **Asymmetric feedback:** $(\gamma_W, \gamma_C) \in \{(0,0), (1,0), (0,1), (1,0.5), (0.5,1), (1,1)\}$ × 4 gates (24 cells).
- **Actual causation:** `pyphi.actual.account` on `AND` and `XOR` at $(0,0)$, $(1,1)$, $(1,0)$, with stationary $\sum\alpha$ and $(W, S, C)$ shares.

Connectivity matrices are derived from functional dependence, so $\gamma = 0$ removes the $S \to W$ / $S \to C$ edges (pure feedforward).

Each cell records exact stationary $\pi$, $\mathbb{E}_\pi[\varphi_s^{\text{micro}}]$, $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$, `TRUE_MACRO` count and mass, the dominant emergent unit, full CES $\mathbb{E}_\pi[\Phi]$ and $\mathbb{E}_\pi[|D|]$. `TRUE_MACRO` follows the sprint convention (a selected `pyphi.macro.complexes` complex containing a multi-node unit with $\varphi > \varphi^{\text{micro}}$); states where `complexes` returns no complex but unresolved ties is also reported as `mass_TRUE_MACRO_incl_tied`.

## Layout
- `FINDINGS.md`: results.
- `study.py`: loads and summarizes `results/summary.json`.
- `test_study.py`: regression checks.
- `results/summary.json`: all cell-level and state-level results.
