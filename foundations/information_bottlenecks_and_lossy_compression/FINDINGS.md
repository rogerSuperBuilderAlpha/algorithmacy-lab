# Findings: Information Bottlenecks and Lossy Compression (Wave 170)

All 90 systems ran with 0 errors, 0 warnings and no non-finite values. The largest stationary residual was $9.06 \times 10^{-16}$, and every system had a unique stationary distribution. Computation took 95.4 s with 4 worker processes.

At $b = 0$ the three regimes are identical (the 50/50 hybrid baseline). All means below are over the 5 gates unless a gate is named. "$\{W, C\}$ main" means the main complex is exactly $\{W, C\}$.

## Means over the 5 gates

| regime | b | alpha_S | alpha_H | E_pi_phi_s | E_pi_Phi | TRUE_MACRO strict | TRUE_MACRO lenient | FULL | PURE_AI | HUMAN_ONLY | MIXED | EMPTY | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PROMPT_COMPRESSION_BOTTLENECK | 0.0 | 0.3457 | 0.6543 | 0.1183 | 9.5530 | 0.2140 | 0.2140 | 0.6394 | 0.0000 | 0.2813 | 0.0793 | 0.0000 | 0.7654 |
| PROMPT_COMPRESSION_BOTTLENECK | 0.2 | 0.3399 | 0.6601 | 0.1198 | 7.5684 | 0.6385 | 0.6385 | 0.2086 | 0.0503 | 0.6795 | 0.0616 | 0.0000 | 0.7176 |
| PROMPT_COMPRESSION_BOTTLENECK | 0.4 | 0.3316 | 0.6684 | 0.0941 | 5.7095 | 0.5795 | 0.5795 | 0.1905 | 0.0583 | 0.6742 | 0.0771 | 0.0000 | 0.6837 |
| PROMPT_COMPRESSION_BOTTLENECK | 0.6 | 0.3193 | 0.6807 | 0.0615 | 3.9660 | 0.5571 | 0.5571 | 0.1765 | 0.0000 | 0.8235 | 0.0000 | 0.0000 | 0.6590 |
| PROMPT_COMPRESSION_BOTTLENECK | 0.8 | 0.3016 | 0.6984 | 0.0275 | 2.1539 | 0.3593 | 0.3593 | 0.0598 | 0.0000 | 0.9402 | 0.0000 | 0.0000 | 0.6407 |
| PROMPT_COMPRESSION_BOTTLENECK | 1.0 | 0.2778 | 0.7222 | 0.0000 | 0.8266 | 0.3730 | 0.3730 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.6270 |
| OUTPUT_SUMMARIZATION_BOTTLENECK | 0.0 | 0.3457 | 0.6543 | 0.1183 | 9.5530 | 0.2140 | 0.2140 | 0.6394 | 0.0000 | 0.2813 | 0.0793 | 0.0000 | 0.7654 |
| OUTPUT_SUMMARIZATION_BOTTLENECK | 0.2 | 0.3364 | 0.6636 | 0.1177 | 7.1806 | 0.4580 | 0.4580 | 0.1884 | 0.0000 | 0.7925 | 0.0191 | 0.0000 | 0.6674 |
| OUTPUT_SUMMARIZATION_BOTTLENECK | 0.4 | 0.3257 | 0.6743 | 0.0853 | 5.4810 | 0.4038 | 0.4038 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5962 |
| OUTPUT_SUMMARIZATION_BOTTLENECK | 0.6 | 0.3130 | 0.6870 | 0.0541 | 4.1290 | 0.4130 | 0.4130 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5467 |
| OUTPUT_SUMMARIZATION_BOTTLENECK | 0.8 | 0.2982 | 0.7018 | 0.0231 | 2.7137 | 0.2358 | 0.2358 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5154 |
| OUTPUT_SUMMARIZATION_BOTTLENECK | 1.0 | 0.2809 | 0.7191 | 0.0000 | 1.6001 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5000 |
| SYMMETRIC_INTERFACE_BOTTLENECK | 0.0 | 0.3457 | 0.6543 | 0.1183 | 9.5530 | 0.2140 | 0.2140 | 0.6394 | 0.0000 | 0.2813 | 0.0793 | 0.0000 | 0.7654 |
| SYMMETRIC_INTERFACE_BOTTLENECK | 0.2 | 0.3280 | 0.6720 | 0.0968 | 5.7501 | 0.4102 | 0.4102 | 0.1766 | 0.0672 | 0.7214 | 0.0348 | 0.0000 | 0.6404 |
| SYMMETRIC_INTERFACE_BOTTLENECK | 0.4 | 0.2998 | 0.7002 | 0.0552 | 4.2152 | 0.4299 | 0.4299 | 0.0000 | 0.0836 | 0.9164 | 0.0000 | 0.0000 | 0.5701 |
| SYMMETRIC_INTERFACE_BOTTLENECK | 0.6 | 0.2529 | 0.7471 | 0.0291 | 2.8006 | 0.3753 | 0.3753 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5289 |
| SYMMETRIC_INTERFACE_BOTTLENECK | 0.8 | 0.1690 | 0.8310 | 0.0117 | 2.0916 | 0.1971 | 0.1971 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.5069 |

## Q1. Is AI co-option $\alpha_S$ and $\{W, C\}$ survival more sensitive to input lossiness or output lossiness?

**$\{W, C\}$ survival is more sensitive to output lossiness. Mean $\alpha_S$ falls by about the same amount in both regimes, but the gates differ.**

- Mean `HUMAN_ONLY` main-complex mass:
  - Prompt compression: 0.2813, 0.6795, 0.6742, 0.8235, 0.9402, 1.0000.
  - Output summarization: 0.2813, 0.7925, 1.0000, 1.0000, 1.0000, 1.0000.
  - Under output summarization, $\{W, C\}$ is the main complex in every state of every gate from $b = 0.4$. Under prompt compression this holds only at $b = 1$.
- Mean $\alpha_S$ at $b = 1$: 0.2778 (prompt) vs 0.2809 (output). Mean $\alpha_H$ at $b = 1$: 0.7222 vs 0.7191.
- Per gate, $\alpha_S$ at $b = 1$ under output summarization: LITERACY 0.2433, AND/OR 0.2396, XOR 0.3091, MAJ 0.3732. Under prompt compression every gate ends at 0.2778, because $S'$ no longer depends on the gate.
- Output summarization lowers $\alpha_S$ more than prompt compression for LITERACY, AND and OR, and less for XOR and MAJ. MAJ barely moves under output loss (0.3912 to 0.3732).

## Q2. Under prompt compression, does a coin-flip `S` still damage $\{W, C\}$, or does $\{W, C\}$ fully recover?

**$\{W, C\}$ recovers as the complex: at $b = 1$ it is the main complex in every state of every gate. It does not recover causal share: `S` still holds $\alpha_S = 0.2778$.**

- At $b = 1$, $S' = 0.5$ in every state, but `S` still drives `W` and `C` through the crisp output channel ($\varepsilon = 0.05$). So a random `S` keeps injecting its value into both humans.
- $\alpha_S$ at $b = 1$ is 0.2778 for every gate, and $\alpha_H = 0.7222$.
- `HUMAN_ONLY` main-complex mass at $b = 1$ is 1.0 for every gate. Mean `HUMAN_ONLY` is not monotone before that (for example AND/OR: 0.826 at $b = 0.2$, 0.770 at $b = 0.4$).
- Mean $\mathbb{E}_\pi[\varphi_s]$ falls to 0 at $b = 1$. Mean strict TRUE_MACRO is 0.2140 at $b = 0$, peaks at 0.6385 at $b = 0.2$, and is 0.3730 at $b = 1$.

## Q3. Under the symmetric bottleneck, at what $b^*$ does $\{W, C\}$ become the sole dominant complex across all 5 gates and $\alpha_H$ exceed 0.80?

**On the tested grid, $b^* = 1.0$.**

- $\{W, C\}$ is the main complex in more than half the stationary mass for every gate from $b = 0.2$ on. It is the main complex in every state of every gate from $b = 0.6$ on (MAJ `HUMAN_ONLY` is 0.582 at $b = 0.4$).
- $\alpha_H > 0.80$ for every gate only at $b = 1.0$, where $\alpha_H = 1.0$ and $\alpha_S = 0$. At $b = 0.8$, $\alpha_H$ is 0.8495 (LITERACY), 0.8446 (AND/OR), 0.8205 (XOR) and 0.7958 (MAJ). MAJ is just below 0.80, so the crossing for all gates lies between 0.8 and 1.0; the grid does not resolve it further.
- Mean $\alpha_H$: 0.6543, 0.6720, 0.7002, 0.7471, 0.8310, 1.0000.
- At $b = 1$ both AI channels are coin flips, so `S` is disconnected from the humans and the humans copy each other.

## Q4. PyPhi 2.0 audit

- 0 errors, 0 warnings, no NaNs. Largest stationary residual $9.06 \times 10^{-16}$; no non-unique stationary distributions.
- `cm=ones` vs minimal `cm` on all 90 systems: 0 differ. The minimal cm is not full in all 90 systems, because no node depends on its own previous state in these models (and at high $b$ some channels drop out). Declaring the unused edges did not change any recorded measure here. No new bug; no new reproducer.
