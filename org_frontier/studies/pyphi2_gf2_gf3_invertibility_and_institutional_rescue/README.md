# GF(2) & GF(3) Invertibility Law and Institutional Symmetry-Breaking Rescue

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81` (`pyphi.iit4_2026`, `FactoredTPM`, `EXACT` for `n <= 12`, `UPPER_BOUND` for `n >= 13`).

## Main Discovery — Exact Nullity-Coverage & Rank-1 Rescue Law
For cyclic triadic (`k = 3`) parity/modular rings with local update matrix `A` over `GF(q)` and nullity `nu = n - rank_GF(q)(A)`:
1. **Binary `GF(2)` (`n = 11..20`, `noisy_xor`, `eps = 0.15`):**
   - Every `n % 3 != 0` (`11, 13, 14, 16, 17, 19, 20`) has `nu = 0` (full rank) and achieves **24/24 (100%)** random-state positive `phi_s` coverage and **8/8 (100%)** `d = 1` dissent survival (**H1 confirmed**).
   - Every `n % 3 == 0` (`12, 15, 18`) has `nu = 2` (2D kernel) and drops to `5..7/24` (~25% = `1/2^2`) random-state coverage and **0/8 (0%)** `d = 1` survival (**H2 confirmed**).
2. **Institutional Rescue (Rank-1 Update Theorem):**
   - Modifying 1 unit's rule can increase `rank(A)` by at most 1. On binary `n = 12, 15, 18` (`nu = 2`), a 1-unit tie-breaker (dyadic `u0` or cross-ring bridge `u0`) reduces `nu: 2 -> 1` (partial rescue: `d1 = 3..4/8`, `rand = 9..11/24`), whereas a **2-unit** tie-breaker (`u0 + u1`, dyadic or bridge) restores **full rank (`nu = 0`)** and **100% survival (`d1 = 8/8`, `rand = 24/24`)** across all three sizes (**H3 confirmed**).
3. **Ternary `GF(3)` (`n = 11..15`, `noisy_mod3`, `eps = 0.15`):**
   - Standard rings have `nu = 1` when `n % 3 != 0` (`1+1+1 = 0 mod 3`) and `nu = 2` when `n % 3 == 0` (**H4 confirmed**), with `d1 = 0/6` everywhere.
   - Restoring full `GF(3)` rank (`nu = 0`) via **1 unit** at `n = 14` (`nu = 1`) or **2 units** at `n = 12, 15` (`nu = 2`) jumps **`d1: 0/6 -> 6/6 (100%)`** and **`rand: 0..5/16 -> 16/16 (100%)`** (up to 23x `mean_phi` gain).

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
