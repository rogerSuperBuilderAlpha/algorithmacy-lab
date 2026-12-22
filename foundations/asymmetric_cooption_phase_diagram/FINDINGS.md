# Findings: Asymmetric Algorithmic Cooption & Power-Imbalance Phase Diagram ($\alpha_W$ vs $\alpha_C$)

## Setup & Closed-Form Parameterization
We study the canonical $n=3$ `algorithmacy-lab` triad `(0=W, 1=S, 2=C)` at symmetric channel noise $\epsilon = 0.05$ under `IIT_4_0_2026` (`wmayner/pyphi` `main` `929093f0`). Both human parties read the algorithmic mediator ($d_W = S$, $d_C = S$), while `S`'s feedback rule smoothly interpolates via exact bilinear weighting over $(\alpha_W, \alpha_C) \in \{0.00, 0.25, 0.50, 0.75, 1.00\}^2$:

$$d_S(W, S, C; \alpha_W, \alpha_C) = (1-\alpha_W)(1-\alpha_C)\,S + \alpha_W(1-\alpha_C)\,W + (1-\alpha_W)\alpha_C\,C + \alpha_W\alpha_C\,g(W, C)$$

with $g(W, C) = W \land C$ (`AND`) or $g(W, C) = W \oplus C$ (`XOR`), and $P(X'=1 \mid W, S, C) = (1-\epsilon)\,d_X + \epsilon\,(1-d_X)$.

- **(0, 0):** Unilateral broadcast moderator ($S' = S$, zero feedback from $W$ or $C$).
- **(1, 0):** Worker-captured algorithm ($S' = W$, closed $W \leftrightarrow S$ loop, $C$ is a passive downstream sink).
- **(0, 1):** Employer-captured algorithm ($S' = C$, closed $S \leftrightarrow C$ loop, $W$ is a passive downstream sink).
- **(1, 1):** Canonical reciprocal algorithmacy mediator (100% identical to `algorithmacy_mediator_and` / `algorithmacy_mediator_xor` at $\epsilon = 0.05$).

All 50 cells (25 per gate: 400 micro CES evaluations, 400 macro complex searches, and 3,200 exact `pyphi.actual.account` transition evaluations) verified exact $W \leftrightarrow C$ mirror symmetry (`max_mirror_symmetry_error = 0.000000`).

## Corner Points, Symmetric Diagonal & Off-Diagonal Peaks

| Gate | $(\alpha_W, \alpha_C)$ | Role | $\mathbb{E}_\pi[\varphi_s^{\mathrm{micro}}]$ | $\mathbb{E}_\pi[\varphi_s^{\mathrm{macro}}]$ | $\mathbb{E}_\pi[\Phi]$ | `TM` (#/8) | $\pi_{\mathrm{TM}}$ | `M(WSC)` Mass | Dominant Complex | Actual `W/S/C %` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| AND / XOR | (0.00, 0.00) | Unilateral moderator | 0.0000 | 0.0740 | 1.117 | 0/8 | 0.0% | 0.0% | `micro_monad_S` `{S}` | 17.3 / 65.5 / 17.3% |
| AND / XOR | (0.00, 0.50) | Mid employer capture | 0.0000 | 0.3886 | 2.565 | 8/8 | 100.0% | 0.0% | `macro_dyad_SC` `M(SC)` | 16.3 / 56.5 / 27.1% |
| AND / XOR | (0.00, 1.00) | Full employer capture | 0.0000 | 0.1480 | 2.995 | 0/8 | 0.0% | 0.0% | `micro_dyad_SC` `{S,C}` | 17.1 / 49.4 / 33.5% |
| AND / XOR | (1.00, 0.00) | Full worker capture | 0.0000 | 0.1480 | 2.995 | 0/8 | 0.0% | 0.0% | `micro_dyad_WS` `{W,S}` | 33.5 / 49.4 / 17.1% |
| AND | (0.25, 0.25) | Symmetric diagonal | 0.0747 | 0.1501 | **16.032** | 0/8 | 0.0% | 0.0% | `micro_monad_S` | 22.4 / 55.1 / 22.4% |
| AND | (0.50, 0.50) | Symmetric diagonal | **0.1178** | 0.1569 | 10.313 | 2/8 | 5.4% | 0.0% | `micro_monad_S` | 25.3 / 49.4 / 25.3% |
| AND | (0.75, 0.75) | Symmetric diagonal | 0.0855 | 0.1176 | 5.504 | 2/8 | 6.0% | 0.0% | `micro_triad_WSC` | 26.8 / 46.3 / 26.8% |
| AND | (0.75, 1.00) | **Off-diag AND peak** | 0.0221 | 0.2591 | 3.527 | 7/8 | **98.4%** | **85.3%** | `macro_triad_WSC` | 25.0 / 46.2 / 28.8% |
| AND | (1.00, 1.00) | Canonical AND triad | 0.0148 | 0.0498 | 4.123 | 5/8 | 16.4% | 16.4% | `none` (5/8 `M(WSC)`) | 27.3 / 45.3 / 27.3% |
| XOR | (0.25, 0.25) | Symmetric diagonal | 0.0708 | 0.1827 | **13.319** | 0/8 | 0.0% | 0.0% | `micro_triad_WSC` | 22.2 / 55.5 / 22.2% |
| XOR | (0.50, 0.50) | Symmetric diagonal | 0.1260 | 0.2005 | 8.805 | 2/8 | 7.1% | 0.0% | `micro_triad_WSC` | 24.7 / 50.5 / 24.7% |
| XOR | (0.75, 0.75) | Symmetric diagonal | 0.1858 | 0.2296 | 4.242 | 5/8 | 21.7% | 0.0% | `micro_triad_WSC` | 25.7 / 48.6 / 25.7% |
| XOR | (0.50, 1.00) | **Off-diag XOR peak** | 0.1345 | **0.3692** | 2.235 | **8/8** | **100.0%** | **100.0%** | `macro_triad_WSC` | 20.8 / 49.4 / 29.8% |
| XOR | (0.75, 1.00) | Peak micro $\varphi_s$ | **0.2194** | 0.2743 | 2.638 | 7/8 | 35.9% | 30.8% | `micro_triad_WSC` | 23.0 / 49.4 / 27.6% |
| XOR | (1.00, 1.00) | Canonical XOR triad | 0.2009 | 0.3517 | 2.323 | 4/8 | 90.5% | 90.5% | `macro_triad_WSC` | 25.3 / 49.4 / 25.3% |

## Core Theoretical Takeaways

1. **Answer to the Asymmetric Cooption Question:** When an algorithmic mediator learns from *only one* party ($\alpha_W = 0, \alpha_C > 0$), it **never** creates a triadic complex (`macro_triad_WSC_mass = 0.000` and $\mathbb{E}_\pi[\varphi_s^{\mathrm{micro}}] = 0.0000$ along the entire unilateral axis). Instead, it creates a **unilaterally captured 2-node complex `{S, C}` that excludes `W`**: at intermediate capture $(0.00, 0.50)$, `S+C` forms a **100.0% stationary-mass captured macro dyad `M(SC)`** ($\mathbb{E}_\pi[\varphi_s^{\mathrm{macro}}] = 0.3886$), which collapses to a **pure micro dyad `{S, C}`** ($\varphi_s = 0.1480$, $\pi_{\mathrm{TM}} = 0\%$) at deterministic capture $(0.00, 1.00)$. Full triadic macro emergence `M(WSC)` strictly requires **bilateral feedback** ($\alpha_W > 0, \alpha_C > 0$).
2. **Symmetric-Diagonal Suppression & Asymmetry-Enhanced Triadic Macro Emergence:** The symmetric diagonal ($\alpha_W = \alpha_C$) forms a **micro-integration ridge** (CES $\Phi$ peaks at `16.032` for `AND` and `13.319` for `XOR` at `(0.25, 0.25)`; `AND` micro $\varphi_s$ peaks at `0.1178` at `(0.50, 0.50)`) that **suppresses** macro emergence. Breaking symmetry bilaterally dramatically amplifies full triadic macro emergence: `AND` jumps **6×** from `16.4%` at `(1,1)` to **`98.4%`** at `(0.75, 1.00)` (`85.3%` `M(WSC)`), and `XOR` reaches **`100.0%` (8/8 states, `100.0%` `M(WSC)`)** at `(0.50, 1.00)` vs `90.5%` at `(1,1)`.
3. **Gate Asymmetry (AND Capture vs XOR Inclusion):** In the bilateral interior, `AND` allows the stronger party to coopt the macro complex into a captured dyad (`M(SC)` / `M(WS)` at `81%–97%` mass across `(0.25, 0.50..1.00)` and `(0.50, 0.75..1.00)`), only transitioning to triadic `M(WSC)` near `(0.75, 1.00)`. Non-monotone `XOR` parity resists dyadic capture and pulls the weaker party into a full triadic macro complex `M(WSC)` already at `(0.25, 1.00)` (`70.9%`), `(0.50, 0.75)` (`75.6%`), and `(0.50, 1.00)` (`100.0%`).
4. **Actual Causation Gradient vs Intrinsic Phase Transitions:** Exact stationary `pyphi.actual` power shift (`C% - W%`) varies smoothly and monotonically from `0.0 pp` along the diagonal to `±16.5 pp` at the unilateral capture corners (`33.5%` vs `17.1%`), whereas intrinsic complex topology undergoes sharp phase transitions between `{S}`, `M(SC)`/`{S,C}`, `{W,S,C}`, and `M(WSC)`.
