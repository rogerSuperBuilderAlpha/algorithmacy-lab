# Findings: Memory Horizon and Stateful Context Windows (Wave 152)

All 115 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $2.42 \times 10^{-15}$, and every system had a unique stationary distribution. Computation took 509.7 s with 6 worker processes, which is longer than the 5-minute target.

All means below are over the 5 gates unless a gate is named.

## 3-node memory persistence: means over the 5 gates

| Regime | value | $\alpha_S$ | $\alpha_H$ | $\mathbb{E}_\pi[\varphi_s]$ | TRUE_MACRO (strict) | singleton-macro mass | FULL | PURE_AI | HUMAN_ONLY |
|---|---|---|---|---|---|---|---|---|---|
| ALGO_MEMORY_ASYMMETRY | 0.0 | 0.4424 | 0.5576 | 0.0924 | 0.1215 | 0.8785 | 0.3901 | 0.0000 | 0.4942 |
| ALGO_MEMORY_ASYMMETRY | 0.25 | 0.4772 | 0.5228 | 0.0889 | 0.2357 | 0.7643 | 0.4293 | 0.4654 | 0.0000 |
| ALGO_MEMORY_ASYMMETRY | 0.5 | 0.5134 | 0.4866 | 0.0696 | 0.2168 | 0.7832 | 0.2652 | 0.6743 | 0.0000 |
| ALGO_MEMORY_ASYMMETRY | 0.75 | 0.5560 | 0.4440 | 0.0280 | 0.1491 | 0.8509 | 0.1491 | 0.7945 | 0.0564 |
| ALGO_MEMORY_ASYMMETRY | 0.9 | 0.5862 | 0.4138 | 0.0090 | 0.0000 | 1.0000 | 0.0000 | 0.9454 | 0.0546 |
| HUMAN_MEMORY_ASYMMETRY | 0.0 | 0.4845 | 0.5155 | 0.0935 | 0.2570 | 0.7430 | 0.4516 | 0.4724 | 0.0000 |
| HUMAN_MEMORY_ASYMMETRY | 0.25 | 0.4158 | 0.5843 | 0.0860 | 0.1438 | 0.8562 | 0.3720 | 0.0000 | 0.5640 |
| HUMAN_MEMORY_ASYMMETRY | 0.5 | 0.3591 | 0.6409 | 0.0555 | 0.2009 | 0.7991 | 0.2715 | 0.0000 | 0.7149 |
| HUMAN_MEMORY_ASYMMETRY | 0.75 | 0.2899 | 0.7101 | 0.0459 | 0.2731 | 0.7269 | 0.2214 | 0.0000 | 0.7786 |
| HUMAN_MEMORY_ASYMMETRY | 0.9 | 0.2439 | 0.7561 | 0.0161 | 0.1034 | 0.8966 | 0.1034 | 0.0000 | 0.8966 |
| SYMMETRIC_MEMORY | 0.0 | 0.4694 | 0.5306 | 0.0906 | 0.2845 | 0.2310 | 0.4395 | 0.0000 | 0.0000 |
| SYMMETRIC_MEMORY | 0.25 | 0.4365 | 0.5635 | 0.0804 | 0.1638 | 0.8362 | 0.3922 | 0.1746 | 0.3711 |
| SYMMETRIC_MEMORY | 0.5 | 0.4114 | 0.5886 | 0.0480 | 0.0400 | 0.9600 | 0.2899 | 0.2456 | 0.4645 |
| SYMMETRIC_MEMORY | 0.75 | 0.3770 | 0.6230 | 0.0246 | 0.1854 | 0.8146 | 0.1347 | 0.3287 | 0.5367 |
| SYMMETRIC_MEMORY | 0.9 | 0.3521 | 0.6479 | 0.0096 | 0.0686 | 0.9314 | 0.0686 | 0.3680 | 0.5634 |

## 4-node register: means over the 5 gates

| Architecture | $r$ | $\alpha_S$ | $\alpha_M$ | $\alpha_{\text{AI}}$ | $\alpha_H$ | $\mathbb{E}_\pi[\varphi_s]$ | FULL | PURE_AI | MIXED | $\{S,M\}$ complex present | $\{M\}$ main |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PRIVATE_AI_CONTEXT_REGISTER | 0.1 | 0.4342 | 0.2134 | 0.6476 | 0.3524 | 0.0424 | 0.0000 | 0.8225 | 0.1775 | 0.8225 | 0.0000 |
| PRIVATE_AI_CONTEXT_REGISTER | 0.4 | 0.4063 | 0.2521 | 0.6584 | 0.3416 | 0.0422 | 0.0000 | 0.8527 | 0.1473 | 0.7910 | 0.0617 |
| PRIVATE_AI_CONTEXT_REGISTER | 0.7 | 0.3772 | 0.2819 | 0.6591 | 0.3409 | 0.0246 | 0.0000 | 0.7056 | 0.2944 | 0.5194 | 0.1862 |
| PRIVATE_AI_CONTEXT_REGISTER | 0.9 | 0.3552 | 0.3000 | 0.6552 | 0.3448 | 0.0070 | 0.0000 | 0.5888 | 0.4112 | 0.0000 | 0.5853 |
| SHARED_INSTITUTIONAL_MEMORY | 0.1 | 0.2820 | 0.2984 | 0.5804 | 0.4196 | 0.0404 | 0.2008 | 0.4486 | 0.3506 | 0.0780 | 0.3706 |
| SHARED_INSTITUTIONAL_MEMORY | 0.4 | 0.2687 | 0.3347 | 0.6034 | 0.3966 | 0.0359 | 0.0816 | 0.6026 | 0.3158 | 0.0091 | 0.5935 |
| SHARED_INSTITUTIONAL_MEMORY | 0.7 | 0.2671 | 0.3618 | 0.6289 | 0.3711 | 0.0192 | 0.0000 | 0.6735 | 0.3265 | 0.0111 | 0.6624 |
| SHARED_INSTITUTIONAL_MEMORY | 0.9 | 0.2633 | 0.3861 | 0.6494 | 0.3506 | 0.0063 | 0.0000 | 0.6530 | 0.3470 | 0.0000 | 0.6227 |

## Q1. Does algorithmic memory superiority or a private AI register raise AI causal share and split off a pure AI complex?

**Yes for share, and yes for splitting, but the detached complex is a singleton $\{S\}$ or $\{M\}$, not a joint one at high memory.**

- `ALGO_MEMORY_ASYMMETRY`: mean $\alpha_S$ rises steadily from 0.4424 at $m_S = 0.0$ to 0.5862 at $m_S = 0.9$ (per gate 0.585–0.590). For comparison, the 3-node baseline with no memory (`SYMMETRIC_MEMORY`, $m = 0$) has $\alpha_S$ 0.453–0.494 by gate.
- At $m_S = 0.9$ the dominant complex set is `C | S | W` for all 5 gates. The main complex is the singleton $\{S\}$ with mass 0.888–0.961, FULL mass is 0, and TRUE_MACRO is 0. So the AI does split off, as an isolated self-loop.
- `HUMAN_MEMORY_ASYMMETRY` is the mirror image: mean $\alpha_S$ falls from 0.4845 to 0.2439, $\alpha_H$ reaches 0.7561, and PURE_AI mass is 0 for $m_H \geq 0.25$.
- `PRIVATE_AI_CONTEXT_REGISTER`: mean $\alpha_{\text{AI}} = \alpha_S + \alpha_M$ is 0.648–0.659 at every $r$, well above the 3-node baseline $\alpha_S$. The full 4-node complex never forms (FULL = 0 at every $r$).
  - At low and medium retention the joint complex $\{S, M\}$ is the main complex for LITERACY, AND/OR and MAJ at $r = 0.1$ and $r = 0.4$ (present with mass 0.64–1.0), and for XOR at $r = 0.4$ (0.914).
  - At $r = 0.9$ the joint complex $\{S, M\}$ never appears. The register alone is the main complex in most states (mass 0.585 across gates). The share moves from $S$ to $M$ as $r$ grows: $\alpha_S$ 0.4342 $\to$ 0.3552 and $\alpha_M$ 0.2134 $\to$ 0.3000.

## Q2. Does a shared institutional ledger restore human share and prevent $\{S, M\}$ detachment?

**Partly. It restores some human share and prevents the joint $\{S, M\}$ complex at low retention, but the benefit disappears as retention grows, and the ledger itself becomes the dominant singleton complex.**

| Shared minus private $\alpha_H$ | $r = 0.1$ | $r = 0.4$ | $r = 0.7$ | $r = 0.9$ |
|---|---|---|---|---|
| LITERACY | +0.0655 | +0.0533 | +0.0285 | +0.0056 |
| AND / OR | +0.0651 | +0.0540 | +0.0299 | +0.0047 |
| XOR | +0.0767 | +0.0612 | +0.0328 | +0.0085 |
| MAJ | +0.0633 | +0.0527 | +0.0299 | +0.0056 |

- Mean $\alpha_H$ is 0.4196 (shared) vs 0.3524 (private) at $r = 0.1$, and 0.3506 vs 0.3448 at $r = 0.9$.
- The joint complex $\{S, M\}$ is present with mean mass 0.078 at $r = 0.1$ and at most 0.011 later in the shared ledger, vs 0.82 and 0.79 at $r = 0.1$ and $0.4$ in the private register.
- In the shared ledger the PURE_AI main-complex mass is mostly the singleton $\{M\}$: mean $\{M\}$-main mass is 0.37–0.66. At $r \geq 0.4$ LITERACY splits into `M | W+S+C`.
- The shared ledger keeps the full complex $W{+}S{+}M{+}C$ only at low retention: LITERACY $r = 0.1$ (0.613), XOR $r = 0.1$ (0.391) and XOR $r = 0.4$ (0.408). FULL is 0 for both architectures at $r \geq 0.7$.
- The ledger takes more share as it persists: mean $\alpha_M$ 0.2984 $\to$ 0.3861, so $\alpha_{\text{AI}}$ rises to 0.6494 at $r = 0.9$, nearly equal to the private register (0.6552).

## Q3. Does equal high memory keep the triad integrated, or freeze it into singleton self-loops?

**It freezes it.** Under `SYMMETRIC_MEMORY`:
- At $m = 0$, TRUE_MACRO is 0.2845 and singleton-macro mass is 0.2310.
- At $m = 0.9$, TRUE_MACRO is 0.0686 and singleton-macro mass is 0.9314. The dominant complex set is `C | S | W` for all gates. For LITERACY, XOR and MAJ, TRUE_MACRO is 0 and the singleton complexes appear in every state (mass > 0.999). AND/OR keep TRUE_MACRO 0.171.
- At $m = 0.75$, TRUE_MACRO is 0.219 (AND/OR), 0.190 (XOR), 0.299 (MAJ) and 0 (LITERACY).
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls from 0.0906 to 0.0096. Equal high memory also moves share toward the humans: $\alpha_H$ 0.5306 $\to$ 0.6479.

## Q4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs. Largest stationary residual $2.42 \times 10^{-15}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm`: 2 of 70 reruns differ, both only in $\mathbb{E}_\pi[\Phi]$, and both at 3-node endpoints:
  - `ALGO_MEMORY_ASYMMETRY` XOR $m_S = 0.0$: 3.692967 (ones) vs 3.637713 (minimal).
  - `SYMMETRIC_MEMORY` MAJ $m = 0.0$: 13.504976 vs 13.601650.
  - $\varphi_s$, TRUE_MACRO, complex support and actual-cause shares agree. No 4-node system differs, including `PRIVATE_AI_CONTEXT_REGISTER`, where $W$ and $C$ do not read $M$.
  - This is the known Wave 107 issue (declaring cm edges the TPM does not use changes the $\Phi$-structure). No new bug; no new reproducer.
- Large $\Phi$ values in near-deterministic systems are driven by relation counts, as checked in Wave 138, and are not used for comparisons.
