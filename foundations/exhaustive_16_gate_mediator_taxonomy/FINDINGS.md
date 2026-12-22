# FINDINGS — Exhaustive 16-Gate Binary Algorithmic Mediator Taxonomy ($n = 3$, `IIT_4_0_2026`)

## Complete Algebraic Classification (`results/summary.json`)
1. **Exact Symmetry Invariance:** Across all 48 runs, both **De Morgan duality** ($f \mapsto \neg f(\neg W, \neg C)$) and **agent swap** ($W \leftrightarrow C$) hold to **`0.00e+00`** on $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ and stationary `TRUE_MACRO` mass (and `0.00e+00` for swap on $\mathbb{E}_\pi[\Phi]$; small `0.036–0.113` De Morgan $\mathbb{E}_\pi[\Phi]$ difference comes from deterministic `0`-vs-`1` tie-breaking in degenerate purview states).
2. **Asymmetric Veto/Implication Gates Are Pure Macro-Resurrection Engines:** `W_AND_NOT_C`, `NOT_W_AND_C`, `W_IMP_C`, `C_IMP_W` have `E_micro = 0.00000` yet sustain **`95.2%` (`0.05`) / `>90%` (`0.02..0.10`)** stationary `TRUE_MACRO` mass.
3. **Micro Integration vs Full $\Phi$-Structure vs Macro Emergence Trade-Off:**
   - Peak micro $\varphi_s$ & peak $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$: **`XOR/XNOR`** (`0.2009 / 0.3517`).
   - Peak full $\mathbb{E}_\pi[\Phi]$: **`AND/OR`** (`4.123 / 4.053`, `D=3.15, R=4.81`).
   - Peak broadband `TRUE_MACRO` mass: **Asymmetric veto/implication** (`95.2%` at `0.05`, `>90%` at `0.10`).
