# Algorithmic Pricing Collusion vs Regulated Competition (n = 6 Micro/Macro/AC + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`, `mip_search="UPPER_BOUND"`).

## Model
Three-tier algorithmic market:
- Tier 0 (Competing algorithmic pricers / firms): `[0, 1]` at `n = 6` (~1/3 at large `n`)
- Tier 1 (Platform ranking / price-feed routers): `[2, 3]` at `n = 6` (~1/3 at large `n`)
- Tier 2 (Consumers): `[4, 5]` at `n = 6` (~1/3 at large `n`)

Compares `competitive_independent`, `tacit_algo_collusion`, and `consumer_responsive_co_market`.

## Main Results (Pre-Registered Cartel Hypothesis Confirmed)
1. `tacit_algo_collusion`:
   - Whole-market micro `phi_s = 0.0000` at `n = 6, 16, 20` (both 2023 and 2026).
   - Forms a **firm-only cartel complex `[0, 1]`**: micro `maximal_complex = 0.0778 [0, 1]`; macro winner `[[0, 1]]` at `0.0881` (2026) and `0.7597` (2023).
   - Actual causation: drives consumer upward influence to `0.00` (`Firm -> Consumer = 6.13`, `Consumer -> Firm = 0.00`, `asym = +1.00`).
2. `competitive_independent`:
   - Independent vertical firm-router-consumer channels (zero firm-to-firm cartel lock) yield micro `maximal_complex = 0.2312 [1, 3, 5]` and macro cross-tier winner `[[0, 4], [2]]` (`0.2772` under 2026; `[[2, 4]]` `0.3686` under 2023).
   - Actual causation is balanced (`Firm -> Consumer = 4.28`, `Consumer -> Firm = 4.63`, `asym = -0.04`).
3. `consumer_responsive_co_market`:
   - Unifies the entire 6-unit market `[0, 1, 2, 3, 4, 5]` at `phi_s = 0.7750` (both 2023 and 2026), symmetric AC (`asym = 0.00`).
   - Scales to `n = 16` (`0.1130`, `d = 1` consumer boycott survives at `0.1142`) and `n = 20` (`0.0587`, `d = 1` survives at `0.0589`).
4. Deterministic parity: re-run verified `0.00e+00` max diff (0 mismatches) in `8.62 s`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
