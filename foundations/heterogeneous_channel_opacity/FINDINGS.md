# Findings: The Algorithmic Opacity Asymmetry Law

**Wave 94A** | PyPhi `2.0.0rc5.dev206+g929093f0` | Formalism `IIT_4_0_2026` | Exact stationary analysis across 66 $(epsilon_H, epsilon_A)$ cells.

## Core Result

Macro causal emergence is **strongly asymmetric** in $(epsilon_H, epsilon_A)$, and **the sign of the asymmetry flips by coordination logic and topology**:

| System | Opaque Algo $(0.01, 0.20)$ $mathbb{E}_pi[arphi_s^{	ext{mac}}]$ | Noisy Humans $(0.20, 0.01)$ $mathbb{E}_pi[arphi_s^{	ext{mac}}]$ | Ratio (Opaque / Noisy-H) | Opaque Algo $pi_{	ext{TM}}$ | Noisy Humans $pi_{	ext{TM}}$ | Ratio ($pi_{	ext{TM}}$) | Peak $mathbb{E}_pi[arphi_s^{	ext{mac}}]$ $(epsilon_H, epsilon_A)$ | Peak $pi_{	ext{TM}}$ $(epsilon_H, epsilon_A)$ |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `algorithmacy_mediator_and` ($n=3$) | 0.087538 | 0.109397 | **0.8002×** | 1.02% (2/8) | 28.18% (2/8) | **0.0361×** | $(0.20, 0.20) = 0.175042$ | $(0.35, 0.20) = 45.50%$ |
| `algorithmacy_mediator_xor` ($n=3$) | 0.416279 | 0.312207 | **1.3333×** | 98.02% (4/8) | 0.00% (0/8) | **$infty$** | $(0.01, 0.01)^dagger = 0.416279$ | $(0.01, 0.01)^dagger = 98.02%$ |
| `majority_ring_n5_xor_dopant` ($n=5$) | 0.038765 | 0.249617 | **0.1553×** | 4.62% (20/32) | 24.48% (10/32) | **0.1887×** | $(0.20, 0.01) = 0.249617$ | $(0.10, 0.05) = 41.11%$ |

$^dagger$ In `algorithmacy_mediator_xor`, the entire $epsilon_H = 0.01$ column ($epsilon_A in {0.01, 0.05, 0.10, 0.20, 0.35}$) ties exactly at $mathbb{E}_pi[arphi_s^{	ext{macro}}] = 0.416279$ and $pi_{	ext{TM}} = 98.02%$.

## Detailed System-by-System Findings

### 1. Monotone Consensus Triad (`algorithmacy_mediator_and`, $n=3$)
- **Direction:** Noisy humans + deterministic algorithm $(0.20, 0.01)$ produces **27.7× more `TRUE_MACRO` stationary mass** ($28.18%$ vs $1.02%$) and **1.25× higher $mathbb{E}_pi[arphi_s^{	ext{macro}}]$** ($0.1094$ vs $0.0875$) than an opaque algorithm with reliable humans $(0.01, 0.20)$, with a $62.86	imes$ macro/micro gain vs $1.08	imes$.
- **Full CES $mathbb{E}_pi[Phi]$:** Moves in the opposite direction at the micro level: $3.3057$ at $(0.01, 0.20)$ vs $2.7000$ at $(0.20, 0.01)$ (ratio $1.2243	imes$).
- **Triangle means:** Human-noisier ($epsilon_H > epsilon_A$) averages $mathbb{E}_pi[arphi_s^{	ext{mac}}] = 0.1025$, $pi_{	ext{TM}} = 28.28%$ vs algorithm-noisier ($epsilon_A > epsilon_H$) $0.0834$, $9.22%$.
- **Mechanism:** Reliable humans under `AND` mediation remain locked in consensus states $(0,0,0)$ and $(1,1,1)$; human-channel noise $epsilon_H$ is required to populate the asymmetric macro-emergent states `((0,1),)` and `((1,2),)`.

### 2. Non-Monotone Parity Triad (`algorithmacy_mediator_xor`, $n=3$)
- **Direction (Flipped):** Opaque algorithm + reliable humans $(0.01, 0.20)$ achieves $pi_{	ext{TM}} = 98.02%$ ($4/8$ states, $mathbb{E}_pi[arphi_s^{	ext{mac}}] = 0.4163$), whereas deterministic algorithm + noisy humans $(0.20, 0.01)$ collapses completely to **pure micro** ($pi_{	ext{TM}} = 0.00%$, $0/8$ states, $mathbb{E}_pi[arphi_s^{	ext{mac}}] = mathbb{E}_pi[arphi_s^{	ext{mic}}] = 0.3122$).
- **Exact $epsilon_A$-Invariance Discovery:** At $epsilon_H = 0.01$ (and $epsilon_H = 0.05$), both $mathbb{E}_pi[arphi_s^{	ext{macro}}]$ ($0.416279$ and $0.351748$) and $pi_{	ext{TM}}$ ($98.02%$ and $90.50%$) are **exactly invariant to algorithmic opacity $epsilon_A in [0.01, 0.35]$**, even as full micro CES $mathbb{E}_pi[Phi]$ drops monotonically by $4.65	imes$ (from $2.8505$ at $epsilon_A=0.01$ to $0.6133$ at $epsilon_A=0.35$).
- **Mechanism:** The winning macro complex is the whole-triad coarse-graining `((0, 1, 2),)`, whose macro dynamics depend solely on human synchronization $W' = C'$ — governed purely by $epsilon_H$ via $P(W'=C' mid S) = (1-epsilon_H)^2 + epsilon_H^2$, independent of $S$ and $epsilon_A$. Thus algorithmic opacity erodes micro-level $Phi$ while leaving the emergent macro triad untouched, whereas human noise breaks $W=C$ synchronization and destroys macro emergence.

### 3. Five-Node Majority Ring with Single XOR Dopant (`majority_ring_n5_xor_dopant`, $n=5$)
- **Direction:** Pure macro-only regime ($mathbb{E}_pi[arphi_s^{	ext{micro}}] = 0.0$ across all 16 cells). Noisy humans + deterministic algorithm $(0.20, 0.01)$ achieves **6.44× higher $mathbb{E}_pi[arphi_s^{	ext{macro}}]$** ($0.249617$ vs $0.038765$) and **5.30× higher $pi_{	ext{TM}}$** ($24.48%$ vs $4.62%$) than opaque algorithm + reliable humans $(0.01, 0.20)$.
- **Triangle means:** Human-noisier ($epsilon_H > epsilon_A$) averages $mathbb{E}_pi[arphi_s^{	ext{mac}}] = 0.2083$, $pi_{	ext{TM}} = 31.00%$ vs algorithm-noisier ($epsilon_A > epsilon_H$) $0.0988$, $19.64%$.
- **Mechanism:** Reliable majority nodes ($epsilon_H = 0.01$) freeze stationary mass onto homogeneous consensus attractors, starving the domain-wall states where macro complexes form. Raising $epsilon_H$ melts the consensus freeze while keeping the XOR dopant deterministic ($epsilon_A = 0.01$) maximizes its causal leverage on those domain walls.

## Theoretical Takeaway

**Heterogeneous channel opacity reveals a fundamental bifurcation in algorithmacy:**
- In **consensus-dominated architectures** (`AND` triad, `MAJ` ring with `XOR` dopant), **human variability melts attractor freeze** while a **sharp algorithm** maximizes macro causal leverage; an opaque algorithm with rigid humans starves macro emergence.
- In **pure parity-mediated triads** (`XOR` triad), **human reliability sustains whole-triad macro emergence** with **exact invariance to algorithmic opacity $epsilon_A$**, decoupling macro causal emergence ($arphi_s^{	ext{macro}}$ flat) from micro-level experiential structure ($Phi$ decaying) — a formal IIT 4.0 signature of *opaque algorithmic co-option*.
