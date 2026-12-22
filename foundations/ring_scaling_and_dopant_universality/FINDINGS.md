# FINDINGS — Ring-Size Scaling ($n = 4, 5, 6$) & Dopant-Gate Universality (`MAJ`, `AND`, `OR`, `XOR`, `COPY`)

## Finding 51 — Ring-Size Scaling ($n = 4, 5, 6$) (`results/summary.json`)
- **$n=4$ (16 states):** $d=0$ has `0/16 TRUE_MACRO` (`0.00%` mass) at both $\epsilon=0.05, 0.10$; `d=1` creates emergence (`6.03%` / `13.92%` mass).
- **$n=5$ (32 states):** $d=0$ (`0%` / `15.52%`) vs `d=1` (`11.20%` / `20.11%`).
- **$n=6$ (64 states, exact 8/40 orbits):** $d=0$ shifts downward (`9.04%` at `0.05` $\to$ `3.04%` at `0.10`), while `d=1` dominates both (`37/64`, `12.75%` at `0.05`; `31/64`, `19.25%` — `6.3x` $d=0$ — at `0.10`).

## Finding 52 — Dopant-Gate Universality & Mechanistic Separation (`results/summary.json`)
- **Exact De Morgan Duality (`AND` vs `OR`):** `macro_E_pi_max_err = 0.0`, `macro_mass_max_err = 0.0`, `matching_antisymmetry_max_err = 0.0` (`AND: +4.2730 / -2.1423` vs `OR: -4.2730 / +2.1423` at $p_0=0.15, \epsilon=0.05$).
- **All-Time Macro Record (`XOR`):** `31.59%` (`0.05`), **`36.05%`** (`0.10`), `35.06%` (`0.15`) stationary `TRUE_MACRO` mass ($\mathbb{E}_\pi[\varphi_s^{\text{macro}}]=0.22579$ at `0.15`), plus giant same-sign matching ($M_{\text{in}} = -3.7637$ at $\tau=1$, $-1.7085$ at $\tau=2$, $\mathbb{E}_\pi[\Phi_4]=42.53$).
- **Self-Dual Linear Control (`COPY`):** Unlocks macro emergence (`17.54% / 17.67% / 12.89%`, `max=0.7034`), yet remains nearly blind in perceptual matching (`-0.0193 / +0.1051`, $\mathbb{E}_\pi[\Phi_4]=12.59$) — proving macro emergence needs only translational defect breaking, whereas perceptual matching requires $\mathbb{Z}_2$ non-self-dual nonlinearity.
