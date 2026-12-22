# Findings: Who Holds the Memory? (Wave 134)

All 100 systems ran with 0 errors and 0 warnings. The largest stationary residual was $1.3 \times 10^{-15}$, and $\alpha_W = \alpha_C$ in every system.

## 1. Triangle means: upper-left ($m_H > m_S$) vs lower-right ($m_S > m_H$)

| Gate | Triangle | $P_\pi(W{=}C)$ | $\mathbb{E}_\pi[\varphi_s]$ | $\mathbb{E}_\pi[\Phi]$ | TRUE_MACRO strict | TRUE_MACRO lenient | $\Delta\varphi_s$ | $\alpha_S$ | ratio |
|---|---|---|---|---|---|---|---|---|---|
| AND | upper-left | 0.698215 | 0.016925 | 5.585540 | 0.169776 | 0.169776 | 0.139195 | 0.295627 | 2.541607 |
| AND | lower-right | 0.846747 | 0.029063 | 9.164607 | 0.111345 | 0.111345 | 0.114471 | 0.506843 | 1.006280 |
| XOR | upper-left | 0.613783 | 0.073052 | 5.582291 | 0.163001 | 0.163001 | 0.177223 | 0.335945 | 2.026001 |
| XOR | lower-right | 0.833872 | 0.068061 | 7.292664 | 0.289578 | 0.289578 | 0.156751 | 0.515314 | 0.974429 |
| MAJ | upper-left | 0.704229 | 0.007537 | 12.631766 | 0.141016 | 0.141016 | 0.116464 | 0.355960 | 1.848308 |
| MAJ | lower-right | 0.849187 | 0.012489 | 10.597494 | 0.059311 | 0.059311 | 0.098398 | 0.518933 | 0.958085 |
| LITERACY | upper-left | 0.683997 | 0.092252 | 7.249620 | 0.229524 | 0.229524 | 0.157363 | 0.302544 | 2.442767 |
| LITERACY | lower-right | 0.845638 | 0.035828 | 11.391504 | 0.009500 | 0.009500 | 0.083579 | 0.506453 | 1.007480 |
| **Pooled** | **upper-left (40)** | 0.6751 | 0.0474 | 7.7623 | 0.1758 | 0.1758 | 0.1476 | 0.3225 | **2.2147** |
| **Pooled** | **lower-right (40)** | 0.8439 | 0.0364 | 9.6116 | 0.1174 | 0.1174 | 0.1133 | 0.5119 | **0.9866** |

Humans are causally dominant ($(\alpha_W + \alpha_C) > \alpha_S$) at all 10 upper-left points for every gate (40/40). In the lower-right triangle they dominate at only 5/10 (AND), 4/10 (XOR), 4/10 (MAJ) and 5/10 (LITERACY), 18/40 in total.

Reading:
- **Causal share separates the triangles cleanly for every gate.** The human-to-AI ratio is about 1.85–2.54 in the upper-left and about 0.96–1.01 in the lower-right.
- **`TRUE_MACRO` does not separate them the same way for every gate.** It is higher in the upper-left for AND (0.170 vs 0.111), MAJ (0.141 vs 0.059) and LITERACY (0.230 vs 0.010), but higher in the lower-right for XOR (0.290 vs 0.163).
- **$\Phi$ is higher in the lower-right for AND, XOR and LITERACY**, and higher in the upper-left for MAJ.
- **Alignment $P_\pi(W = C)$ is higher in the lower-right for every gate** (about 0.83–0.85 vs 0.61–0.70). When humans carry inertia they stop tracking $S$, so the two humans drift apart. At $m_H = 0$, alignment is 0.905 for every $m_S$ and every gate.

## 2. Key boundary points

| Gate | Point $(m_H, m_S)$ | TRUE_MACRO strict | $\mathbb{E}_\pi[\Phi]$ | $\alpha_S$ | ratio | $P_\pi(W{=}C)$ | CG\* |
|---|---|---|---|---|---|---|---|
| AND | (0, 0) | 0.163750 | 4.123011 | 0.453088 | 1.207076 | 0.905 | W+S+C |
| AND | (0.9, 0) | 0.143060 | 2.911197 | 0.182561 | 4.477635 | 0.622053 | W+S+C |
| AND | (0, 0.9) | 0.000000 | 3.422401 | 0.627934 | 0.592525 | 0.905 | none |
| AND | (0.9, 0.9) | 0.171382 | 5.332637 | 0.349967 | 1.857411 | 0.585380 | W+S+C |
| XOR | (0, 0) | 0.905000 | 2.322744 | 0.494085 | 1.023941 | 0.905 | W+S+C |
| XOR | (0.9, 0) | 0.233488 | 3.616389 | 0.270715 | 2.693922 | 0.525416 | W+S+C |
| XOR | (0, 0.9) | 0.000000 | 1.272614 | 0.633050 | 0.579654 | 0.905 | none |
| XOR | (0.9, 0.9) | 0.000000 | 5.329595 | 0.351519 | 1.844796 | 0.558592 | none |
| MAJ | (0, 0) | 0.095000 | 13.601650 | 0.492500 | 1.030456 | 0.905 | S+C\|W |
| MAJ | (0.9, 0) | 0.000000 | 10.751729 | 0.296597 | 2.371583 | 0.623682 | none |
| MAJ | (0, 0.9) | 0.000000 | 2.953179 | 0.631988 | 0.582307 | 0.905 | none |
| MAJ | (0.9, 0.9) | 0.000000 | 5.494679 | 0.359550 | 1.781251 | 0.586918 | none |
| LITERACY | (0, 0) | 0.095000 | 4.388412 | 0.454326 | 1.201061 | 0.905 | S+C |
| LITERACY | (0.9, 0) | 0.000000 | 3.496898 | 0.193364 | 4.171580 | 0.615230 | none |
| LITERACY | (0, 0.9) | 0.000000 | 4.687294 | 0.627749 | 0.592994 | 0.905 | none |
| LITERACY | (0.9, 0.9) | 0.000000 | 5.488885 | 0.349622 | 1.860235 | 0.584704 | none |


Pooled over the four gates, the corners give:

| Corner | TRUE_MACRO | $\alpha_S$ | ratio | $\mathbb{E}_\pi[\Phi]$ |
|---|---|---|---|---|
| (0, 0) | 0.3147 | 0.4735 | 1.1156 | 6.1090 |
| (0.9, 0) stateful humans, stateless AI | 0.0941 | 0.2358 | 3.4287 | 5.1941 |
| (0, 0.9) ephemeral humans, stateful AI | 0.0000 | 0.6302 | 0.5869 | 3.0839 |
| (0.9, 0.9) | 0.0428 | 0.3527 | 1.8359 | 5.4114 |

## 3. Does stateless AI with stateful humans suppress `TRUE_MACRO`?

Along the stateless-AI edge $m_S = 0$, strict `TRUE_MACRO` as $m_H$ goes 0 → 0.25 → 0.5 → 0.75 → 0.9:

| Gate | 0 | 0.25 | 0.5 | 0.75 | 0.9 |
|---|---|---|---|---|---|
| AND | 0.163750 | 0.167122 | 0.211000 | 0.254465 | 0.143060 |
| XOR | 0.905000 | 0.051000 | 0.080000 | 0.000000 | 0.233488 |
| MAJ | 0.095000 | 0.152000 | 0.200000 | 0.281000 | 0.000000 |
| LITERACY | 0.095000 | 0.193000 | 0.242000 | 0.306000 | 0.000000 |

The answer depends on the gate:
- **XOR: yes.** The stateless XOR triad is almost fully macro (0.905). Any human inertia collapses it (0.051 at $m_H = 0.25$).
- **AND, MAJ, LITERACY: no.** Moderate human inertia *raises* `TRUE_MACRO`, peaking at $m_H = 0.75$ (0.254, 0.281, 0.306). At $m_H = 0.9$ it falls again, to 0.143 for AND and to 0 for MAJ and LITERACY.
- **Causal share: yes, for every gate.** The ratio rises monotonically with $m_H$ at $m_S = 0$, reaching 4.478 (AND), 2.694 (XOR), 2.372 (MAJ) and 4.172 (LITERACY) at $m_H = 0.9$. $\alpha_S$ falls to 0.183–0.297.
- **$\Phi$:** human inertia raises $\Phi$ at moderate $m_H$ and lowers it at $m_H = 0.9$ for AND, XOR, MAJ and LITERACY. For example, MAJ goes 13.602 → 20.388 → 10.752, and XOR goes 2.323 → 8.118 → 3.616.

So "stateless AI + stateful humans" reliably keeps humans causally dominant. It suppresses `TRUE_MACRO` only for XOR. For the other gates it increases `TRUE_MACRO` at moderate inertia.

## 4. Does stateful AI with ephemeral humans create an algorithmic dominance trap?

Along the ephemeral-human edge $m_H = 0$:
- $\alpha_S$ rises monotonically with $m_S$ for every gate. At $(m_H, m_S) = (0, 0.9)$ it reaches its maximum over the whole grid for every gate: 0.627934 (AND), 0.633050 (XOR), 0.631988 (MAJ), 0.627749 (LITERACY). The ratio falls to 0.580–0.593.
- `TRUE_MACRO` at $(0, 0.9)$ is **0 for every gate**. It is also 0 at every point with $m_S = 0.9$ and $m_H \le 0.75$. The resolved macro complexes there contain no multi-node unit, so the dominant partition is "none".

So the trap is a **causal** dominance trap, not a macro trap. A highly persistent AI holds the largest share of actual causation, but the triad is not a `TRUE_MACRO` system. The macro regimes sit elsewhere: XOR at low $m_H$ and low-to-moderate $m_S$ (0.905 at (0, 0); 0.817 at (0, 0.25); 0.822 at (0, 0.5); 0.629 at (0.25, 0.5); 0.576 at (0.5, 0.75)), and LITERACY at high human inertia with moderate AI persistence (0.540 at (0.9, 0.25); 0.522 at (0.9, 0.5); 0.493 at (0.9, 0.75)).

## 5. 2D phase boundaries

**Causal boundary ($(\alpha_W + \alpha_C) = \alpha_S$).** The algorithm dominates only when humans have little inertia:
- **AND and LITERACY:** the AI dominates at $(0, 0.5)$, $(0, 0.75)$, $(0, 0.9)$, $(0.25, 0.75)$, $(0.25, 0.9)$. At $(0, 0.25)$ humans still lead (1.010 AND, 1.023 LITERACY).
- **XOR and MAJ:** the same five points plus $(0, 0.25)$ (0.905 XOR, 0.903 MAJ).
- Every point with $m_H \ge 0.5$ is human-dominant for every gate and every $m_S$. The closest call is AND at $(0.25, 0.75)$, ratio 0.979.
- The boundary therefore lies between $m_H = 0.25$ and $m_H = 0.5$ once $m_S$ is high, and it is close to the diagonal at low memory.

**Macro boundary (strict `TRUE_MACRO` > 0).** This is not a single smooth line:
- **$m_S = 0.9$ column:** `TRUE_MACRO` = 0 everywhere except AND $(0.9, 0.9)$ = 0.171. High AI persistence removes macro structure unless both sides are highly stateful and the gate is AND.
- **MAJ:** `TRUE_MACRO` = 0 across the whole $m_H = 0.9$ row and at $m_S = 0.9$. It is positive at every point with $m_H \le 0.75$ and $m_S \le 0.75$, except $(0.25, 0.75)$ = 0.
- **LITERACY:** `TRUE_MACRO` is positive only in the upper-left strip ($m_S = 0$, $0 \le m_H \le 0.75$; $(0.25, 0.25)$) and in the high-inertia row $m_H = 0.9$, $0.25 \le m_S \le 0.75$. It is 0 in most of the interior.
- **XOR:** `TRUE_MACRO` is concentrated at low $m_H$ with $m_S \le 0.5$, plus scattered points.
- **AND:** `TRUE_MACRO` is scattered, between 0.06 and 0.38 where positive, and never reaches 0.5.

## 6. PyPhi 2.0 audit
- 0 exceptions, 0 warnings, 0 NaNs across the 100 minimal-cm systems and the 36 `ones`-cm boundary reruns.
- `cm=ones((3,3))` vs minimal `cm` on the 36 boundary points ($m_H = 0$ or $m_S = 0$): **5 differ**, all only in $\mathbb{E}_\pi[\Phi]$ and per-state $(|D|, |R|)$. $\varphi_s$, `TRUE_MACRO` and the actual shares agree.
  - XOR $(0.25, 0)$: $\Phi$ 5.472791 (ones) vs 5.387605 (minimal)
  - XOR $(0.5, 0)$: 8.203623 vs 8.118161
  - XOR $(0.75, 0)$: 4.790994 vs 4.746217
  - XOR $(0.9, 0)$: 3.629545 vs 3.616389
  - MAJ $(0, 0)$: 13.504976 vs 13.601650
- This is the known connectivity-overspecification issue from Wave 107 (`repros/repro_wave107_cm_overspecification_changes_phi.py`), which Wave 126 also reproduced. It is taken to be the "Bug #28" named in the brief; that label was not found in the sprint log. No new bug appeared, so no new reproducer was written.
- All reported results use the minimal `cm`.
