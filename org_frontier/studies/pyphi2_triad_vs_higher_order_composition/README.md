# Triadic vs Dyadic vs Higher-Order (n >= 4) Integration & Relation Structure

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2026`, exact full `pyphi.analyze()`).

## Main Results
- **Minimal 3-unit triads:** Ternary `GF(3)` triad achieves highest `phi_s` per unit (`0.7034 = 0.2345/u`), ahead of binary XOR triad (`0.4701 = 0.1567/u`), majority triad (`0.1566 = 0.0522/u`, `big_phi = 41.18`), and singular cyclic dyadic triad (`0.0000`).
- **`phi_s` vs `big_phi` inversion across interaction order `k` (`n = 4, 5`):**
  - **Majority:** Increasing `k` monotonically **lowers `phi_s`** (`0.2737 → 0.0876` at `n=4`; `0.2152 → 0.0448` at `n=5`) while **exploding `big_phi`** (`157.9 → 8,195.4` at `n=4`; `1,887 → 457.3M` at `n=5`), with **96%–100%** carried by `>= 4`-relations.
  - **XOR:** `phi_s` **peaks at `k = n - 1`** (`0.9379 = 0.2345/u` at `n=4, k=3`; `1.1632 = 0.2326/u` at `n=5, k=4`) before collapsing at all-to-all `k = n` (`0.1247 / 0.0625`), while `big_phi` shrinks (`1,665 → 261 → 40 → 0.48` at `n=5`) and shifts relation share from `>= 4`-relations (`95%`) to balanced 2/3/4+-relations (`22%/30%/33%`).

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
