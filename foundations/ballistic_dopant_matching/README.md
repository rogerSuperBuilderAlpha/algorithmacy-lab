# Ballistic Dopant-Arrival Law, Exact Polarity Law, & IID Sequence Anti-Matching Penalty ($n=5$)

This foundations study packages our PyPhi 2.0 (`IIT_4_0_2026`) discoveries on symmetry-broken perceptual matching ($M_{\text{in}}$) in $n=5$ majority rings:
1. **Single-Node AND Doping Pareto Breakout:** Doping one node (`d=1`) in `majority_ring_n5` collapses $\mathbb{Z}_2$ spin-flip blindness, lifting $M_{\text{in}}$ from `0.0` to `+2.1423` ($epsilon=0.05, p_0=0.85$), `+2.4178` ($epsilon=0.02$), and `+4.2730` ($p_0=0.15, \tau=1$) while retaining $\mathbb{E}_\pi[\Phi] = 3,046.61$ (`176x` stronger than doping `ring_xor_n5`).
2. **Ballistic Dopant-Arrival Law:** The negative $M_{\text{in}}$ trough arrives at exact graph distance $\tau = \mathrm{dist}(S_0, \text{dopant})$.
3. **Exact Linear Polarity Law:** $M_{\text{in}}(p_0; \tau) = (p_0 - 0.5)[D(0; \tau) - D(1; \tau)]$ holds identically ($R^2 = 1.00000000$).
4. **IID Sequence Anti-Matching Penalty ($k \ge 2$):** Multi-step IID sequence matching introduces an even-symmetric quadratic anti-matching penalty (`d=0`: `0 -> -4.02 -> -6.04 -> -6.53`; `d=1` crosses zero at $k=3$).
5. **Exact $D_5 \to \mathbb{Z}_2$ Automorphism Collapse:** Single-node doping reduces the causal automorphism group from `10` to `2`, with verified 1.27M-relation JSON/msgpack round-trip in `0.62s`.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/ballistic_dopant_and_sequence_matching_summary.json`.
