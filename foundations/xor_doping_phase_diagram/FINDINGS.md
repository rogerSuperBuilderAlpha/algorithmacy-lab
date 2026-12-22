# FINDINGS — Complete `XOR` Doping Phase Diagram ($d = 0 \dots 5$) & Opposite Defect-Geometry Preference

## Verified Quantitative Laws (`results/summary.json`)
1. **Heterogeneity-Driven Macro Peak ($d=3, 4$) & Pure-`XOR` Cliff ($d=5$):**
   - `XOR_d0` ($D_5$ symmetric `MAJ`): `0.00% / 15.52% / 0.00%` stationary `TRUE_MACRO` mass.
   - `XOR_d1`: `31.59% / 36.05% / 35.06%`.
   - `XOR_d3_spl (1,2,4)`: `55.68% / 48.15% /` **`73.54%`** (`24/32` states at $\epsilon=0.15$ — all-time sprint record!).
   - `XOR_d4 (1,2,3,4)`: **`65.63%`** (`0.05`) / `21.88%` (`0.10`, $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]=0.45174$) / `59.38%` (`0.15`).
   - `XOR_d5` (pure `XOR` ring, $D_5$ restored): **`0.00% / 0.00% / 0.00%`** (`0/32` states; $\mathbb{E}_\pi[\varphi_s^{\text{micro}}] = \mathbb{E}_\pi[\varphi_s^{\text{macro}}] = 0.2942 / 0.5007 / 0.3397$).
2. **Opposite Spatial Geometry Laws at $d=2$:**
   - **`XOR` (separated wins):** `XOR_d2_sep (1,3)` (`23.98% / 30.00% / 21.37%`) beats `XOR_d2_adj (1,2)` (`23.16% / 24.99% / 10.35%`) at every noise level (up to `2.06x`).
   - **`AND` (adjacent wins):** `AND_d2_adj (1,2)` (`5.08% / 16.30% / 12.60%`) beats `AND_d2_sep (1,3)` (`4.16% / 3.13% / 4.41%`) at every noise level (up to **`5.21x`** at $\epsilon=0.10$).
