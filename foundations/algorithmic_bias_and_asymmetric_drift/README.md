# Algorithmic Bias & Asymmetric False-Positive / False-Negative Drift in Triadic Coordination ($n = 3$, `IIT_4_0_2026`)

This foundations study maps how asymmetric mediator bias (over-filtering $b < 0$ vs rubber-stamping $b > 0$) and decoupled false-positive / false-negative rates $(\epsilon_{\text{FP}}, \epsilon_{\text{FN}})$ reshape exact stationary macro-emergence and full CES $\mathbb{E}_\pi[\Phi]$ across 4 canonical $n = 3$ algorithmic mediators (`AND`, `OR`, `XOR`, `W_AND_NOT_C`; 76 exact 8-state stationary censuses).

## Key Takeaways
- **Bias-Induced Attractor Melt & $\Phi$-Resonance:** Moderate pro-approval bias ($b = +0.05..+0.10$) melts `AND`'s `000` freeze ($\pi_{000}: 0.475 \to 0.129$) and boosts full CES $\mathbb{E}_\pi[\Phi]$ by **`+31%`** (`4.123 -> 5.397`) and $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ by `+79%` (`0.0498 -> 0.0894`), with an exact mirror-image resonance for `OR` at $b = -0.10$ (`5.331`). On the $(\epsilon_{\text{FP}}, \epsilon_{\text{FN}})$ grid, asymmetric FP drift (`fp=0.30, fn=0.15`) **more than doubles** `AND`'s `TRUE_MACRO` mass (`16.4% -> 36.0%`, `E_macro = 0.1638`).
- **One-Sided Parity & Veto Robustness:** Both `XOR` (`90.5%`) and `W_AND_NOT_C` (`95.2%`) are **100% invariant to over-filtering ($b \in [-0.40, +0.10]$)** because both map human-agreement states `(0,0)/(1,1)` to `0`, but hit a sharp **rubber-stamping cliff at $b = +0.20$** (`XOR`: `90.5% -> 29.0%`; `W_AND_NOT_C`: `95.2% -> 69.4%`). On Axis B, `XOR` maintains `90.5%` across **14 of 16** `(fp, fn)` cells.
- **Exact De Morgan Mirror Audit (`AND(b)` vs `OR(-b)`):** `0.00e+00` max error on $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ and `TRUE_MACRO` mass across all 11 bias values; `0.0704` max $\mathbb{E}_\pi[\Phi]$ offset confirms PyPhi 2.0 Bug #22 across the entire biased channel family.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
