# Findings: Competing vs Cooperating Algorithmic Mediators (n=4 & n=5, IIT 4.0 2026)

- **PyPhi commit:** `929093f0d152741ae2c10ad6af809eaf34753a51` (`wmayner/pyphi` `main`)
- **Formalism:** `IIT_4_0_2026`
- **Method:** Exact stationary distribution $\pi$ over all $2^n$ states, exact verified automorphism orbit deduplication, `pyphi.macro.complexes` (`max_constituents=3, max_update_grain=1, max_depth=1, mappings="FAMILIES", exhaustive_cap=8`), and full CES `pyphi.analyze(..., compute="full", formalism="IIT_4_0_2026")` at $\epsilon=0.05$.

## Complete Stationary Census Table

| Architecture | $n$ | $\epsilon$ | Orbits | $\mathbb{E}_\pi[\varphi_s^{\text{micro}}]$ | $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ | Macro/Micro | `TRUE_MACRO` | $\pi_{\text{TM}}$ | Dominant Partition | $\mathbb{E}_\pi[\Phi]$ (0.05) | Mean $|D|$ (0.05) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `dual_mediators_independent` | 4 | 0.05 | 9/16 | 0.00000 | 0.01221 | inf | 6/16 | 1.37% | `(2,)` `[W+M1]` | 47.3588 | 9.72 |
| `dual_mediators_independent` | 4 | 0.10 | 9/16 | 0.00000 | 0.04275 | inf | 4/16 | 3.74% | `(2,)` `[W+M1]` | — | — |
| `dual_mediators_independent` | 4 | 0.15 | 9/16 | 0.00000 | 0.06826 | inf | 0/16 | 0.00% | `none` | — | — |
| `dual_mediators_cooperative_maj` | 4 | 0.05 | 9/16 | 0.00391 | 0.03350 | 8.56x | 4/16 | 4.82% | `(3,)` `[M1+M2+C]` | 356.9222 | 11.48 |
| `dual_mediators_cooperative_maj` | 4 | 0.10 | 9/16 | 0.03108 | 0.11468 | 3.69x | 4/16 | 8.95% | `(2, 1, 1)` `[M1+M2\|C\|W]` | — | — |
| `dual_mediators_cooperative_maj` | 4 | 0.15 | 9/16 | 0.07761 | 0.18475 | 2.38x | 0/16 | 0.00% | `none` | — | — |
| `dual_mediators_adversarial_xor` | 4 | 0.05 | 10/16 | 0.26826 | 0.36437 | 1.36x | 14/16 | 83.86% | `(3,)` `[M1+M2+C]` | 25.7982 | 7.13 |
| `dual_mediators_adversarial_xor` | 4 | 0.10 | 10/16 | 0.32027 | 0.39951 | 1.25x | 6/16 | 50.79% | `(3,)` `[M1+M2+C]` | — | — |
| `dual_mediators_adversarial_xor` | 4 | 0.15 | 10/16 | 0.31560 | 0.38429 | 1.22x | 2/16 | 18.60% | `(3,)` `[M1+M2+C]` | — | — |
| `dual_mediators_asymmetric_and_xor` | 4 | 0.05 | 12/16 | 0.00287 | 0.09531 | 33.20x | 8/16 | 18.63% | `(2,)` `[W+M1]` | 80.4730 | 9.33 |
| `dual_mediators_asymmetric_and_xor` | 4 | 0.10 | 12/16 | 0.00575 | 0.16521 | 28.75x | 9/16 | 37.54% | `(2,)` `[W+M1]` | — | — |
| `dual_mediators_asymmetric_and_xor` | 4 | 0.15 | 12/16 | 0.00641 | 0.15171 | 23.66x | 4/16 | 16.84% | `(2,)` `[M2+C]` | — | — |
| `mediated_chain_n5` | 5 | 0.05 | 20/32 | 0.01962 | 0.19647 | 10.01x | 19/32 | 60.95% | `(2,)` `[W+M1]` | 27.8066 | 7.64 |
| `mediated_chain_n5` | 5 | 0.10 | 20/32 | 0.02311 | 0.33437 | 14.47x | 11/32 | 38.43% | `(2,)` `[W+M1]` | — | — |
| `mediated_chain_n5` | 5 | 0.15 | 20/32 | 0.01875 | 0.32609 | 17.39x | 11/32 | 42.98% | `(2,)` `[W+M1]` | — | — |
| `alternating_triadic_ring_n5` | 5 | 0.05 | 20/32 | 0.00610 | 0.12497 | 20.47x | 19/32 | 23.97% | `(2,)` `[W1+W3\|M1\|M2\|W2]` | 32857.6538 | 15.40 |
| `alternating_triadic_ring_n5` | 5 | 0.10 | 20/32 | 0.00796 | 0.23896 | 30.03x | 15/32 | 30.00% | `(2,)` `[M2+W3]` | — | — |
| `alternating_triadic_ring_n5` | 5 | 0.15 | 20/32 | 0.00668 | 0.27235 | 40.77x | 9/32 | 21.37% | `(2,)` `[W1+W3]` | — | — |

## Theoretical Synthesis

1. **Answer to the Multi-Mediator Competition Question ($n=4$):**
   When two algorithmic mediators mediate the same human dyad `(W, C)`, **inter-mediator coupling does not uniformly help or hurt — its sign/monotone character determines a sharp Pareto trade-off**:
   - **Independent monotone mediators (`AND+AND`)** yield near-zero macro emergence (**1.4% -> 3.7% -> 0.0%**) and zero micro integration ($\mathbb{E}_\pi[\varphi_s^{\text{micro}}]=0$).
   - **Cooperative monotone mediators (`MAJ+MAJ`)** barely rescue macro emergence (**4.8% -> 9.0% -> 0.0%**), because majority consensus traps stationary probability mass on locked all-0/all-1 attractors. Yet they **amplify full-CES relational $\Phi$ by 7.5x** over independent mediators (**356.92** vs **47.36**, mean $|D|=11.48$).
   - **Adversarial parity mediators (`XOR+XOR`)** **dramatically amplify** both micro integration ($0.26826$, **68.6x** cooperative MAJ) and macro causal emergence (**83.9%** `TRUE_MACRO` mass at $\epsilon=0.05$, remaining **50.8%** at 0.10 and **18.6%** at 0.15), organizing into triadic coarse-grained macro units `[M1+M2+C]` / `[W+M1+M2]`. Conversely, their full-CES $\mathbb{E}_\pi[\Phi]=25.80$ ($|D|=7.13$) is the **lowest** of all four dual-mediator designs.
   - **Heterogeneous mediators (`AND+XOR`)** produce an intermediate Goldilocks noise peak (**18.6% -> 37.5% -> 16.8%**), combining a **23.7x–33.2x** macro-over-micro amplification ratio with intermediate relational $\Phi=80.47$ ($|D|=9.33$).

2. **Multi-Hop Chains vs Closed Alternating Rings ($n=5$):**
   The exact same macro-emergence vs relational-$\Phi$ trade-off reproduces at $n=5$:
   - The open two-hop chain `mediated_chain_n5` (`W-M1-H-M2-C`) sustains **60.9%** `TRUE_MACRO` mass at $\epsilon=0.05$ (**38.4%–43.0%** at $\epsilon=0.10$–$0.15$) with modest $\mathbb{E}_\pi[\Phi]=27.81$ ($|D|=7.64$).
   - Closing the organization into the `alternating_triadic_ring_n5` (`W1-M1-W2-M2-W3`) lowers `TRUE_MACRO` mass to **24.0%–30.0%** (while raising macro/micro ratio to **20.5x–40.8x**), and triggers a **1,182x relational explosion** in full-CES $\mathbb{E}_\pi[\Phi]=32,857.65$ (mean $|D|=15.40$ distinctions).
