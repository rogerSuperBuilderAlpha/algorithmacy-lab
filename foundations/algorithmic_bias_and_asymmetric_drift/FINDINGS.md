# FINDINGS — Algorithmic Bias & Asymmetric FP/FN Drift in Triadic Coordination ($n = 3$, `IIT_4_0_2026`)

## Main Quantitative Results (`results/summary.json`)
1. **Bias-Induced $\Phi$-Resonance & Macro Rescue on `AND` / `OR`:**
   - Symmetric `AND` ($b=0$): `E_macro=0.0498`, `TM=16.4%`, `Phi=4.123`, `pi_000=0.475`.
   - Moderate rubber-stamping ($b=+0.10$): `pi_000` drops to `0.129`, `E_macro` rises to `0.0894`, and `Phi` peaks at **`5.397` (`+30.9%`)**.
   - Asymmetric FP/FN (`fp=0.30, fn=0.15`): `AND` reaches **`TM = 36.0%`** (`2.2x` baseline) and `E_macro = 0.1638` (`3.3x` baseline).
   - Mirror-symmetrically, `OR` peaks at $b=-0.10$ (`Phi=5.331`).
2. **Asymmetric `XOR` & `W_AND_NOT_C` Drift:**
   - Because `XOR(0,0)=XOR(1,1)=0`, `XOR` is **not** mirror-symmetric under $b \mapsto -b$ (`max diff TM = 61.5 pp`): it holds `90.5%` `TRUE_MACRO` for all $b \in [-0.40, +0.10]$, then plunges to `29.0%` at $b=+0.20$ as micro $\varphi_s$ rises to `0.3748`.
   - `W_AND_NOT_C` holds `95.2%` across $b \in [-0.40, +0.10]$, dips to `69.4%` at $b=+0.20$ (with peak `E_macro=0.3211`), and returns to `95.2%` at $b=+0.30, +0.40$.
3. **De Morgan Mirror Audit (`AND(b)` vs `OR(-b)`):** Exact `0.0` max error on `E_pi_macro` and `mass_TRUE_MACRO`; `0.070385` max diff on `E_pi_Phi` (PyPhi 2.0 Bug #22).
