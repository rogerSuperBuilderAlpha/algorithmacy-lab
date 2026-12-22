# Exhaustive Taxonomy of All 16 Binary Algorithmic Mediators $f(W, C)$ on the Canonical $n = 3$ Triad (`IIT_4_0_2026`)

This foundations study evaluates all **16 two-input Boolean mediator functions** $f(W, C) \in \{0, 1\}^{\{0,1\}^2}$ on the canonical mediated triad (`W'=S, S'=f(W,C), C'=S`) across $\epsilon \in \{0.02, 0.05, 0.10\}$ (48 exact 8-state stationary censuses), plus full CES stationary $\mathbb{E}_\pi[\Phi]$, $|D|$, $|R|$ and exact `pyphi.actual.account` `(W%, S%, C%)` shares at $\epsilon = 0.05$.

## Complete 5-Tier Algebraic Hierarchy ($\epsilon = 0.05$)
1. **Asymmetric Veto / Implication (`W_AND_NOT_C`, `NOT_W_AND_C`, `W_IMP_C`, `C_IMP_W`):** `0.00000` micro $\varphi_s$, yet **`95.2%`** stationary `TRUE_MACRO` mass (`6/8` states, `E_macro=0.2284`, `>90%` across all $\epsilon \in \{0.02, 0.05, 0.10\}$).
2. **Parity (`XOR`, `XNOR`):** Highest micro $\varphi_s$ (`0.2009`) and **`90.5%`** (`0.05`) / **`96.1%`** (`0.02`) stationary `TRUE_MACRO` mass (`E_macro=0.3517`).
3. **Antitone Conjunctive (`NAND`, `NOR`):** `32.1%` stationary `TRUE_MACRO` mass (`2x` `AND/OR`), $\mathbb{E}_\pi[\Phi] \approx 3.40$.
4. **Monotone Conjunctive (`AND`, `OR`):** **Highest full $\mathbb{E}_\pi[\Phi]$ (`4.12 / 4.05`)** in the entire 16-gate universe, with persistent `16.4%` (`0.05`) / `18.0%` (`0.10`) `TRUE_MACRO` mass.
5. **Degenerate Dictators & Constants (`PROJ_W/C`, `NOT_W/C`, `CONST_0/1`):** `0.0%` `TRUE_MACRO` at $\epsilon = 0.05, 0.10$.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
