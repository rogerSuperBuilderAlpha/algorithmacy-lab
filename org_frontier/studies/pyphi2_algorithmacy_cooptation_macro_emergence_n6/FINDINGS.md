# Study 74 Findings: Micro (n=6) vs Macro (n=3 Coarse-Grain & Blackbox) Causal Emergence Across Cooptation Modes

- **Evaluations:** 32 micro + 32 coarse-grain + 32 blackbox = 96 SIA calls
- **Parity (main vs PR #185):** maxDiff = `8.327e-17`
- **Performance:** PR #185 `1.234s / 12.495 MB` vs main `2.628s / 28.612 MB` (**2.13x faster**, **2.29x lower peak memory**)

## Micro vs Macro Emergence (PR #185)
- threat T=0.9: micro=0.000000 | coarse_grain=0.000000 (no) | blackbox=0.000000 (no)
- threat T=1.3: micro=0.000000 | coarse_grain=0.000000 (no) | blackbox=0.000000 (no)
- blackmail T=0.9: micro=0.000000 | coarse_grain=0.000000 (no) | blackbox=0.000000 (no)
- blackmail T=1.3: micro=0.000000 | coarse_grain=0.000000 (no) | blackbox=0.000000 (no)
- inspiration T=0.9: micro=0.010719 | coarse_grain=0.026435 (EMERGENCE) | blackbox=0.060903 (EMERGENCE)
- inspiration T=1.3: micro=0.006832 | coarse_grain=0.015697 (EMERGENCE) | blackbox=0.041476 (EMERGENCE)
- reason T=0.9: micro=0.015958 | coarse_grain=0.043287 (EMERGENCE) | blackbox=0.071901 (EMERGENCE)
- reason T=1.3: micro=0.010650 | coarse_grain=0.025096 (EMERGENCE) | blackbox=0.049055 (EMERGENCE)
