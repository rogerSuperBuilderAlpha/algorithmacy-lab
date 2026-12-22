# Asymmetric Algorithmic Cooption & Power-Imbalance Phase Diagram ($\alpha_W$ vs $\alpha_C$)

This foundations study maps the 25-cell asymmetric feedback phase diagram $(\alpha_W, \alpha_C) \in \{0.00, 0.25, 0.50, 0.75, 1.00\}^2$ for both `AND` and `XOR` mediators in the canonical $n=3$ `algorithmacy-lab` triad (`0=W, 1=S, 2=C`, $\epsilon = 0.05$, `IIT_4_0_2026`).

## Key Result
- **Unilateral feedback ($\alpha_W = 0, \alpha_C > 0$) never yields a triadic complex** ($\mathbb{E}_\pi[\varphi_s^{\mathrm{micro}}] = 0$, `M(WSC) = 0%`); instead it produces a **unilaterally captured 2-node complex `{S, C}` excluding `W`** (100% macro dyad `M(SC)` at `(0, 0.50)`, pure micro dyad `{S, C}` at `(0, 1.00)`).
- **Full triadic macro emergence `M(WSC)` strictly requires bilateral feedback ($\alpha_W > 0, \alpha_C > 0$)** and peaks **off-diagonal**: `98.4%` `TRUE_MACRO` mass (`85.3%` `M(WSC)`) for `AND` at `(0.75, 1.00)` vs `16.4%` at `(1, 1)`, and `100.0%` (8/8 states, `100.0%` `M(WSC)`) for `XOR` at `(0.50, 1.00)` vs `90.5%` at `(1, 1)`.
- **Actual causation** (`C% - W%`) shifts smoothly up to `±16.5 pp` (`33.5%` vs `17.1%`) at unilateral capture while intrinsic integration undergoes sharp topological phase transitions.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
