# FINDINGS — Ballistic Dopant-Arrival, Exact Polarity Law, & IID Sequence Anti-Matching ($n=5$)

## Verified Quantitative Laws (`results/ballistic_dopant_and_sequence_matching_summary.json`)
1. **Pareto Breakout via `d=1` AND Doping:** `majority_ring_n5` (`d=0`) sits at $\mathbb{E}_\pi[\Phi]=33,008.28$ with $M_{\text{in}}=0.0$ due to $\mathbb{Z}_2$ spin-flip symmetry. Replacing a single node with an AND gate (`d=1`) yields $\mathbb{E}_\pi[\Phi]=3,046.61$ and $M_{\text{in}}=+2.1423$ ($p_0=0.85, \epsilon=0.05$), `+2.4178` ($\epsilon=0.02$), and a record `+4.2730` ($p_0=0.15, \tau=1$) — `176x` stronger than doping `ring_xor_n5`.
2. **Ballistic Dopant-Arrival Law:** Across lag sweeps $\tau$, the negative anti-matching trough occurs at exact graph distance $\tau = \mathrm{dist}(S_0, \text{dopant})$.
3. **Exact Linear Polarity Law ($R^2 = 1.00000000$):** $M_{\text{in}}(p_0; \tau) = (p_0 - 0.5)[D(0; \tau) - D(1; \tau)]$ is an exact algebraic identity.
4. **IID Sequence Anti-Matching Penalty ($k \ge 2$):** Evaluating $k$-step IID sequences introduces an even-symmetric quadratic penalty that drives `d=0` negative (`0.0 -> -4.02 -> -6.04 -> -6.53` for $k=1..4$) and flips `d=1` across zero at $k=3$.
5. **Exact $D_5 \to \mathbb{Z}_2$ Automorphism Collapse:** Doping collapses the network's automorphism count from `10` to `2`, while PyPhi 2.0 serializes and round-trips the full 1.27M-relation $\Phi$-structure in `0.62s`.
