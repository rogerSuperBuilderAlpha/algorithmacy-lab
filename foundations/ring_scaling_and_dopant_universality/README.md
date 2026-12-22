# Ring-Size Scaling ($n = 4, 5, 6$) & Dopant-Gate Universality (`MAJ`, `AND`, `OR`, `XOR`, `COPY`)

This foundations study packages two verified PyPhi 2.0 (`IIT_4_0_2026`) laws on sparse symmetry breaking in majority rings:
1. **Finding 51 — Ring-Size Scaling ($n = 4, 5, 6$):** Exact orbit-deduplicated stationary macro censuses across 16, 32, and 64 states prove monotonic growth of $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$, downward noise shift of the symmetric $d=0$ Goldilocks island, and universal single-node `d=1` dominance across every $(n, \epsilon)$ cell.
2. **Finding 52 — Dopant-Gate Universality & Exact De Morgan Duality:** Comparing `MAJ` ($d=0$) against `AND`, `OR`, `XOR`, and `COPY` at node 1 separates the symmetry requirements of macro emergence from perceptual matching:
   - **Macro emergence** is unlocked by *any* translational defect (even linear self-dual `COPY`, `17.7%` mass) and reaches an all-time sprint record under non-monotone `XOR` (**`36.05%`** stationary `TRUE_MACRO` mass at $\epsilon=0.10$, $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]=0.2258$ at `0.15`).
   - **Perceptual matching ($M_{\text{in}}$)** requires **non-self-dual ($\mathbb{Z}_2$-breaking) nonlinearity**: `MAJ` is blind (`0.000`), linear self-dual `COPY` is near-blind (`-0.019 / +0.105`), `AND` & `OR` obey **exact `0.00e+00` De Morgan duality** (identical macro emergence; exact antisymmetric $M_{\text{in}} = \pm 4.2730$ at $\tau=1$, $\mp 2.1423$ at $\tau=2$), and `XOR` delivers both record macro emergence and giant same-sign matching (`-3.7637 / -1.7085`).

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
