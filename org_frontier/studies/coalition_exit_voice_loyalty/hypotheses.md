# coalition_exit_voice_loyalty — Hypotheses

**Preregistered before writing study code or running any PyPhi computation.**

## Research Question

Can Albert O. Hirschman's *Exit, Voice, and Loyalty* (1970) be formalized as an exact 4-node triadic platform coordination family under IIT 4.0 (PyPhi), and how do Exit ($e$), Voice ($v$), and Loyalty ($l$) govern irreducible whole-system integration ($\Phi$) and maximal-complex membership (`top_ties`)?

## System Family: 4-Node Triadic Platform `EVL(e_W, e_C, v, l)`

Nodes (binary states $\{0, 1\}^4$):
- **Node 0 — Worker (`W`)**: $1$ = committed to platform protocol, $0$ = off-platform / outside option.
- **Node 1 — Customer (`C`)**: $1$ = committed to platform protocol, $0$ = off-platform / outside option.
- **Node 2 — Platform (`P`)**: $1$ = cooperative/standard policy, $0$ = alternative/directive policy.
- **Node 3 — Voice/Exit Channel (`V`)**: $1$ = active grievance/mismatch signal, $0$ = quiescent.

### Transition Equations (State-by-Node TPM)

For current state $s = (W, C, P, V) \in \{0, 1\}^4$ and parameters $(e_W, e_C, v, l) \in [0, 1]^4$:

1. **Worker (`W`) — Outside-option exit (primary family):**
   $$P(W_{t+1} = 1 \mid s) = l\,W_t + (1 - l)(1 - e_W)\,P_t$$
   *(With probability $l$, `W` keeps its prior state $W_t$ [Loyalty]; otherwise with probability $e_W$, `W` exits to off-platform state $0$ [Exit]; otherwise `W` coordinates via platform policy $P_t$.)*

2. **Customer (`C`) — Outside-option exit (primary family):**
   $$P(C_{t+1} = 1 \mid s) = l\,C_t + (1 - l)(1 - e_C)\,P_t$$

3. **Platform (`P`):**
   $$P(P_{t+1} = 1 \mid s) = (1 - v)\,P_t + v\,\operatorname{maj}(W_t, C_t, P_t \oplus V_t)$$
   *(With probability $1 - v$, `P` holds its directive policy $P_t$; with probability $v$, `P` responds to parties and voice by adopting the majority of $W_t, C_t,$ and $P_t \oplus V_t$.)*

4. **Voice/Exit Channel (`V`):**
   $$P(V_{t+1} = 1 \mid s) = \mathbb{I}[\neg(W_t = C_t = P_t)]$$
   *(Deterministic grievance detector: `V = 1` whenever `W, C, P` are not all aligned; `V = 0` when all three agree.)*

### Secondary Control Arm: Peer-to-Peer Bypass Exit (`EVL_bypass`)

To distinguish *outside-option exit* ($X \to 0$) from *direct peer-to-peer bypass* ($X$ routes around `P` directly to partner $Y$):
- $P(W_{t+1} = 1 \mid s) = l\,W_t + (1 - l)\big[(1 - e_W)\,P_t + e_W\,C_t\big]$
- $P(C_{t+1} = 1 \mid s) = l\,C_t + (1 - l)\big[(1 - e_C)\,P_t + e_C\,W_t\big]$
with the same `P` and `V` rules.

## Experimental Grid (164 unique cells, all 16 states × 11 subsets of size $\ge 2$)

1. **Primary symmetric 3D grid (125 cells):** $e_W = e_C = e \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times v \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times l \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$. Includes deterministic boundary controls:
   - Pure directive hub: $(e=0, v=0, l=0)$
   - Pure triad with voice: $(e=0, v=1, l=0)$
   - Pure exit: $(e=1, v=1, l=0)$ and $(e=1, v=0, l=0)$
   - Pure loyalty trap: $(e=0, v=0, l=1)$ and $(e=0, v=1, l=1)$
2. **Asymmetric exit sweep (24 new cells, 30 total with $e_C=0$):** $e_W = 0.0$, $e_C \in \{0.25, 0.50, 0.75, 1.0\} \times v \in \{0.0, 0.50, 1.0\} \times l \in \{0.0, 0.50\}$.
3. **Peer-to-peer bypass arm (15 cells):** $e \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times v \in \{0.0, 0.50, 1.0\} \times l = 0.0$.

## Instrument & Methods

- Exact IIT 4.0 via `pyphi.new_big_phi.sia` on PyPhi commit `b78d0e342` (`/workspace/obgs-venv/bin/python`, one-file `graphillion` stub disclosed—`setset` is unused by `new_big_phi.sia`).
- For every cell and every state $s \in \{0, 1\}^4$: compute exact `whole_phi`, all 11 subset $\Phi$s (size $\ge 2$), tie-aware `top_ties` (within `1e-9`), MIP cut and normalized $\varphi$, and exact stationary distribution $\pi$ of the 16-state Markov chain.
- **Standing PyPhi Upstream Audit:** Log every negative $\Phi$, silent `maximal_complex()` tie-drop, `W <-> C` permutation-symmetry break, tied `system_state` spread, warning, or runtime bottleneck in `results/pyphi_audit.json`.

## Controls (Must Pass)

- **C1 (TPM validity & exact boundary semantics):** Every TPM entry is in $[0, 1]$, all 8 corners $(e, v, l) \in \{0, 1\}^3$ are exact deterministic $\{0, 1\}$, and all symmetric cells ($e_W = e_C$) satisfy exact `W <-> C` transition symmetry.
- **C2 (Zero-$\Phi$ exogenous boundaries):** At $v = 0$ (all 25 symmetric cells), `P` has zero incoming causal edges from `{W, C, V}`, so `whole_phi <= 0` on all $25 \times 16 = 400$ states. At $l = 1$ (all 25 symmetric cells), `W` and `C` have zero incoming edges from `{P, V}`, so `whole_phi <= 0` on all $25 \times 16 = 400$ states.
- **C3 (`W <-> C` relabeling symmetry audit):** On 10 representative symmetric cells spanning deterministic and stochastic interior points, swapping node indices `0 <-> 1` preserves `whole_phi` and symmetric subset $\Phi$s to `1e-9` (or any violation is logged as a PyPhi upstream bug).

## Falsifiable Hypotheses (H1–H6)

- **H1 (Voice creates irreducible 4-node integration):** At $e = 0, l = 0$, every $v \in \{0.25, 0.50, 0.75, 1.0\}$ yields `whole_phi > 0` on at least 8 of 16 states ($\ge 50\%$), and at the pure-voice corner $(e=0, v=1, l=0)$, the full 4-node system `WCPV` is in `top_ties` on at least 50% of positive-$\Phi$ states.
- **H2 (Symmetric exit collapses the 4-node complex and shifts maximal membership):** At $v = 1, l = 0$ across $e \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$:
  - Under outside-option exit, mean `whole_phi` decreases monotonically with $e$, reaches $0.0$ at $e = 1.0$, and `WCPV` ceases to be the unique maximal complex for $e \ge 0.50$.
  - Under peer-to-peer bypass exit, at $e = 1.0$, `whole_phi == 0.0` while the bypass dyad `WC` is the unique maximal complex (`top_ties == ["WC"]`) on 100% of positive-$\Phi$ states.
- **H3 (Asymmetric exit shifts the maximal complex onto the locked-in subsystem):** When `W` is locked in ($e_W = 0$) and `C` fully exits ($e_C = 1$) at $v \in \{0.50, 1.0\}, l = 0$, `whole_phi == 0` on all 16 states and `C` is absent from `top_ties` on 100% of positive-$\Phi$ states, with the locked-in subsystem (`WP` or `WPV`) forming the maximal complex.
- **H4 (Loyalty without Voice is a directive-capture trap):** Across all 25 symmetric cells with $v = 0$, `whole_phi <= 0` on all states and no subset containing `P` achieves positive $\Phi$ (0 positive states for any subset containing `P`).
- **H5 (Hirschman's thesis — moderate Loyalty with Voice boosts `whole_phi` under exit pressure):** Across the 12 interior exit-and-voice pairs $(e \in \{0.25, 0.50, 0.75\} \times v \in \{0.25, 0.50, 0.75, 1.0\})$, raising loyalty from $l = 0$ to moderate loyalty ($l = 0.25$ or $l = 0.50$) strictly increases mean `whole_phi` in at least 6 of 12 pairs ($\ge 50\%$), before $l = 1.0$ collapses `whole_phi` back to $0$.
- **H6 (Voice-driven integration concentrates on mismatch states):** At $(e=0, v=1, l=0)$, mean `whole_phi` across the 12 mismatch states ($\neg(W = C = P)$) is strictly greater than mean `whole_phi` across the 4 unanimous states ($W = C = P$).
