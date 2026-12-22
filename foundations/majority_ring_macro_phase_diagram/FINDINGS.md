# FINDINGS — Closed Goldilocks Macro Island ($d=0$) & Universal $d^*=1$ Sparse-Doping Optimum ($n=5$)

## Verified Results (`results/majority_ring_2d_doping_noise_macro_phase_diagram.json`)
1. **Exact Closed Goldilocks Island ($d=0$):**
   - Lower boundary: $\epsilon_c^{\text{lower}} \in (0.0635, 0.0638)$ (`0.09465 MICRO [[0]] -> 0.25836 TRUE_MACRO [[0,1]]`).
   - Upper boundary: $\epsilon_c^{\text{upper}} \in (0.1040, 0.1048)$ (`0.22434 TRUE_MACRO [[0,1]] -> 0.22596 MICRO [[0],[1]]`).
   - Island width: $\Delta\epsilon \approx 0.0408$, supporting `10/32 TRUE_MACRO` states (`11.3% -> 15.5%` stationary mass).
2. **Universal $d^*=1$ Optimum Across Noise:**
   - $\epsilon=0.05$: $d=1$ peaks at $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]=0.05112$ (`20/32`, `11.20%` mass) vs $d=0$ (`0.02161`, `0%`) and $d=5$ (`0.00081`, `63.1x` lower).
   - $\epsilon=0.10$: $d=1$ peaks at $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]=0.11595$ (`14/32`, record **`20.11%`** mass) vs $d=2$ (`3.13%`) and $d=5$ (`0.00710`).
   - $\epsilon=0.15$: $d=1$ peaks at $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]=0.17263$ (`7/32`, `9.96%` mass) vs $d=5$ (`0.02091`, `12.55%` mass).
