# Findings: Stochastic Resonance and Noise-Induced Agency Recovery (Wave 173)

All 120 systems ran with 0 errors, 0 warnings and no non-finite values, including the near-deterministic $\varepsilon = 0.005$ systems. The largest stationary residual was $2.50 \times 10^{-15}$, and every system had a unique stationary distribution. Computation took 108.6 s with 4 worker processes.

At $\varepsilon = 0.02$ the three regimes are identical. All means below are over the 5 gates unless a gate is named.

## Means over the 5 gates

| regime | eps | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | TRUE_MACRO strict | TRUE_MACRO lenient | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI_TEMPERATURE_NOISE | 0.005 | 0.4101 | 0.5899 | 0.0636 | 9.0278 | 0.9692 | 0.9692 | 0.3783 | 0.0000 | 0.5949 | 0.0222 | 0.0046 | 0.9330 |
| AI_TEMPERATURE_NOISE | 0.02 | 0.4116 | 0.5884 | 0.0716 | 8.6439 | 0.9341 | 0.9341 | 0.4002 | 0.0000 | 0.5549 | 0.0296 | 0.0152 | 0.9182 |
| AI_TEMPERATURE_NOISE | 0.05 | 0.4138 | 0.5862 | 0.0889 | 7.9997 | 0.8805 | 0.8805 | 0.4332 | 0.0172 | 0.4774 | 0.0412 | 0.0310 | 0.8953 |
| AI_TEMPERATURE_NOISE | 0.1 | 0.4164 | 0.5836 | 0.1201 | 6.9555 | 0.8129 | 0.8129 | 0.4700 | 0.0225 | 0.3854 | 0.0744 | 0.0478 | 0.8691 |
| AI_TEMPERATURE_NOISE | 0.15 | 0.4181 | 0.5819 | 0.1350 | 5.9475 | 0.6260 | 0.6260 | 0.4945 | 0.0263 | 0.3355 | 0.0854 | 0.0582 | 0.8515 |
| AI_TEMPERATURE_NOISE | 0.2 | 0.4192 | 0.5808 | 0.1375 | 5.0387 | 0.5381 | 0.5381 | 0.5122 | 0.0293 | 0.2998 | 0.0935 | 0.0651 | 0.8389 |
| AI_TEMPERATURE_NOISE | 0.3 | 0.4200 | 0.5800 | 0.1109 | 3.1879 | 0.5030 | 0.5030 | 0.5363 | 0.0337 | 0.2520 | 0.1046 | 0.0735 | 0.8224 |
| AI_TEMPERATURE_NOISE | 0.4 | 0.4183 | 0.5817 | 0.0448 | 1.8108 | 0.5370 | 0.7684 | 0.2907 | 0.0366 | 0.2516 | 0.1117 | 0.3094 | 0.8124 |
| HUMAN_EXPLORATION_NOISE | 0.005 | 0.4105 | 0.5895 | 0.0489 | 9.2994 | 0.4313 | 0.4313 | 0.9428 | 0.0000 | 0.0248 | 0.0170 | 0.0154 | 0.9582 |
| HUMAN_EXPLORATION_NOISE | 0.02 | 0.4116 | 0.5884 | 0.0716 | 8.6439 | 0.9341 | 0.9341 | 0.4002 | 0.0000 | 0.5549 | 0.0296 | 0.0152 | 0.9182 |
| HUMAN_EXPLORATION_NOISE | 0.05 | 0.4135 | 0.5865 | 0.0930 | 7.7110 | 0.9229 | 0.9229 | 0.3654 | 0.0000 | 0.5209 | 0.0983 | 0.0153 | 0.8500 |
| HUMAN_EXPLORATION_NOISE | 0.1 | 0.4162 | 0.5838 | 0.1087 | 6.5328 | 0.8443 | 0.8443 | 0.3362 | 0.0000 | 0.4429 | 0.2042 | 0.0167 | 0.7591 |
| HUMAN_EXPLORATION_NOISE | 0.15 | 0.4187 | 0.5813 | 0.1091 | 5.6710 | 0.8409 | 0.8409 | 0.2942 | 0.0000 | 0.4366 | 0.2692 | 0.0000 | 0.6882 |
| HUMAN_EXPLORATION_NOISE | 0.2 | 0.4212 | 0.5788 | 0.0987 | 4.9313 | 0.8839 | 0.8839 | 0.2806 | 0.0000 | 0.3978 | 0.3216 | 0.0000 | 0.6324 |
| HUMAN_EXPLORATION_NOISE | 0.3 | 0.4278 | 0.5722 | 0.0854 | 3.6933 | 0.8571 | 0.8571 | 0.2669 | 0.0000 | 0.3372 | 0.3959 | 0.0000 | 0.5551 |
| HUMAN_EXPLORATION_NOISE | 0.4 | 0.4397 | 0.5603 | 0.0360 | 1.6888 | 0.8856 | 0.8856 | 0.2660 | 0.0000 | 0.2971 | 0.4370 | 0.0000 | 0.5132 |
| GLOBAL_THERMAL_NOISE | 0.005 | 0.4088 | 0.5912 | 0.0254 | 9.6955 | 0.4064 | 0.4064 | 0.9721 | 0.0000 | 0.0163 | 0.0072 | 0.0044 | 0.9765 |
| GLOBAL_THERMAL_NOISE | 0.02 | 0.4116 | 0.5884 | 0.0716 | 8.6439 | 0.9341 | 0.9341 | 0.4002 | 0.0000 | 0.5549 | 0.0296 | 0.0152 | 0.9182 |
| GLOBAL_THERMAL_NOISE | 0.05 | 0.4151 | 0.5849 | 0.1065 | 7.1532 | 0.8470 | 0.8470 | 0.3950 | 0.0288 | 0.4363 | 0.1102 | 0.0297 | 0.8342 |
| GLOBAL_THERMAL_NOISE | 0.1 | 0.4177 | 0.5823 | 0.1245 | 5.4151 | 0.7194 | 0.7194 | 0.3902 | 0.0484 | 0.3441 | 0.1755 | 0.0418 | 0.7400 |
| GLOBAL_THERMAL_NOISE | 0.15 | 0.4184 | 0.5816 | 0.1100 | 4.1882 | 0.8216 | 0.8216 | 0.3341 | 0.0630 | 0.3800 | 0.2229 | 0.0000 | 0.6736 |
| GLOBAL_THERMAL_NOISE | 0.2 | 0.4183 | 0.5817 | 0.0904 | 3.2464 | 0.8517 | 0.8517 | 0.2675 | 0.0741 | 0.3986 | 0.2598 | 0.0000 | 0.6230 |
| GLOBAL_THERMAL_NOISE | 0.3 | 0.4167 | 0.5833 | 0.0464 | 1.9385 | 0.7999 | 0.7999 | 0.2542 | 0.0893 | 0.3448 | 0.3118 | 0.0000 | 0.5524 |
| GLOBAL_THERMAL_NOISE | 0.4 | 0.4146 | 0.5854 | 0.0169 | 0.8582 | 0.7399 | 0.7399 | 0.2486 | 0.0974 | 0.3617 | 0.2923 | 0.0000 | 0.5129 |

## Q1. Is there a stochastic-resonance peak in integration at intermediate noise?

**Yes for $\mathbb{E}_\pi[\varphi_s]$: every regime has an interior peak. No for strict `TRUE_MACRO`, which has no clean interior peak.**

- Mean $\mathbb{E}_\pi[\varphi_s]$ by $\varepsilon$ (0.005, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40):
  - `AI_TEMPERATURE_NOISE`: 0.0636, 0.0716, 0.0889, 0.1201, 0.1350, **0.1375** at $\varepsilon = 0.20$, 0.1109, 0.0448.
  - `HUMAN_EXPLORATION_NOISE`: 0.0489, 0.0716, 0.0930, 0.1087, **0.1091** at $\varepsilon = 0.15$, 0.0987, 0.0854, 0.0360.
  - `GLOBAL_THERMAL_NOISE`: 0.0254, 0.0716, 0.1065, **0.1245** at $\varepsilon = 0.10$, 0.1100, 0.0904, 0.0464, 0.0169.
- Strongest resonance: `HUMAN_EXPLORATION_NOISE` XOR. Its $\mathbb{E}_\pi[\varphi_s]$ is 0.071 at $\varepsilon = 0.005$, peaks at **0.285** at $\varepsilon = 0.15$, and falls to 0.056 at $\varepsilon = 0.40$. `GLOBAL_THERMAL_NOISE` XOR peaks at 0.268 at $\varepsilon = 0.10$, and `AI_TEMPERATURE_NOISE` XOR peaks at 0.240 at $\varepsilon = 0.20$.
- Not every gate resonates. `HUMAN_EXPLORATION_NOISE` AND/OR peaks only at 0.050 at $\varepsilon = 0.02$. `AI_TEMPERATURE_NOISE` AND/OR rises to 0.123 at $\varepsilon = 0.30$ before falling to 0.069 at $\varepsilon = 0.40$.
- Mean strict `TRUE_MACRO`:
  - `AI_TEMPERATURE_NOISE` falls from 0.9692 to 0.5030, then 0.5370.
  - `HUMAN_EXPLORATION_NOISE` and `GLOBAL_THERMAL_NOISE` start low at $\varepsilon = 0.005$ (0.4313 and 0.4064), jump to 0.9341 at $\varepsilon = 0.02$, and then stay high and uneven. At $\varepsilon = 0.005$, AND/OR and MAJ are mostly `FULL` (FULL mass 0.92–0.98) with strict TRUE_MACRO of 0.02–0.11.

## Q2. Does raising AI temperature restore $\{W, C\}$ and lower $\alpha_S$? Does raising human exploration noise deepen co-option?

**No. Raising AI temperature does not restore $\{W, C\}$, and $\alpha_S$ barely moves in any regime.**

- `AI_TEMPERATURE_NOISE`: mean $\alpha_S$ is 0.4101 at $\varepsilon = 0.005$ and 0.4183 at $\varepsilon = 0.40$. It stays between 0.410 and 0.420 throughout.
- Mass where $\{W, C\}$ is a complex falls as `S` gets noisier:
  - AND/OR: 0.960 at $\varepsilon = 0.005$ to 0.331 at $\varepsilon = 0.40$. At $\varepsilon = 0.40$ the dominant complex set becomes `W+S+C`.
  - MAJ: 0.986 to 0.627.
  - LITERACY: 0 throughout.
- Mean `HUMAN_ONLY` falls from 0.5949 to 0.2516. At $\varepsilon = 0.40$, mean `EMPTY` is 0.3094 (LITERACY 0.388, XOR 0.396, MAJ 0.373, AND/OR 0.195).
- `HUMAN_EXPLORATION_NOISE`: mean $\alpha_S$ rises from 0.4105 to 0.4397. MAJ rises from 0.443 to 0.522 and XOR from 0.429 to 0.465, so co-option deepens modestly for those gates.
- Mean `HUMAN_ONLY` under human noise is 0.0248 at $\varepsilon = 0.005$, 0.5549 at $\varepsilon = 0.02$, then falls to 0.2971 at $\varepsilon = 0.40$, while `MIXED` rises to 0.4370.
- Mean $\mathbb{E}_\pi[\varphi_s]$ under human noise falls to 0.0360 at $\varepsilon = 0.40$, so integration collapses at high human noise.
- Near-deterministic human updates ($\varepsilon = 0.005$) favour the full complex: AND/OR and MAJ have `FULL` mass above 0.92.

## Q3. Under global thermal noise, at what $\varepsilon_c$ do complexes melt into empty complexes?

**They do not melt on this grid. `EMPTY` stays at or below 0.104 for every gate at every $\varepsilon$, and is 0 for every gate at $\varepsilon \geq 0.15$. There is no $\varepsilon_c \leq 0.40$.**

- Mean `EMPTY`: 0.0044, 0.0152, 0.0297, 0.0418, then 0 from $\varepsilon = 0.15$ to $0.40$.
- What changes instead is the mix of complexes:
  - At $\varepsilon = 0.005$, mean `FULL` is 0.9721.
  - `MIXED` rises to 0.2923 at $\varepsilon = 0.40$.
  - MAJ gains a `{S}` complex beside $\{W, C\}$: `PURE_AI` mass 0.487 at $\varepsilon = 0.40$, and its dominant complex set is `S | W+C` at $\varepsilon = 0.30$ and $0.40$.
- Integration does fade: mean $\mathbb{E}_\pi[\varphi_s]$ falls from 0.1245 at $\varepsilon = 0.10$ to 0.0169 at $\varepsilon = 0.40$, and mean $\mathbb{E}_\pi[\Phi]$ from 5.4151 to 0.8582. The complexes persist but carry less integration.
- Partial emptying appears only in `AI_TEMPERATURE_NOISE` at $\varepsilon = 0.40$ (mean `EMPTY` 0.3094).

## Q4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs, including at $\varepsilon = 0.005$. Largest stationary residual $2.50 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 120 systems: 0 differ. The minimal cm is not full in all 120 systems, because no node depends on its own previous state in these models. Declaring the unused edges did not change any recorded measure here. No new bug; no new reproducer.
