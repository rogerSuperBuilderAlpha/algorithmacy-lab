# FINDINGS — Perceptual-Order Hierarchy & Symmetry-Breaking Pareto Rescue ($n=5$)

## Question
Why do high-$\Phi$ symmetric architectures (`ring_xor_n5`, `majority_ring_n5`) exhibit zero 1st-order perceptual matching ($M_{\text{in}} \equiv 0$), can single-node symmetry breaking shatter the Integration–Matching Pareto Frontier, and how do higher-order multi-sensor worlds ($|S|=2, 3$) and multi-step sequences ($k=1\dots 4$) separate perceptual classes?

## Results
1. **Two Mechanisms of Perceptual Blindness & Single-Node Pareto Breakthrough (`results/n5_pareto_and_symmetry_rescue.json`):**
   - `ring_xor_n5` ($\mathbb{E}_\pi[\Phi]=2,005.66$) exhibits **Parity Blindness** ($W = N = 0$), whereas `majority_ring_n5` ($\mathbb{E}_\pi[\Phi]=33,008.28$, `100.0% R`) exhibits **Spin-Flip Cancellation Blindness** ($W = N = 16.424 > 0$).
   - Injecting **one AND dopant (`d=1`)** into `majority_ring_n5` retains $\mathbb{E}_\pi[\Phi]=3,046.61$ (`99.7% R`) while unlocking $M_{\text{in}} = +2.1423$ ($p_0=0.85, \tau=2$) and **$+4.2730$ ($p_0=0.15, \tau=1$)** — **`16.7x` higher** than `small_world_and_n5` (`+0.2556`) and **`176x` stronger** than doping parity-blind `ring_xor_n5` (`+0.0122`).
   - **Ballistic Dopant-Arrival Law:** The negative-matching trough hits at exact lag $\tau = \mathrm{dist}(S_0, \mathrm{dopant})$ across $\epsilon \in [0.02, 0.15]$.
   - **Exact Linear Polarity Law:** $M_{\text{in}}(p_0;\tau) = (p_0 - 0.5)[D(0;\tau) - D(1;\tau)]$ fits all lags with exact $R^2 = 1.00000000$ and zero antisymmetry error.
2. **Complete 1st / 2nd / 3rd-Order Perceptual-Order Hierarchy & $k \ge 2$ Anti-Matching (`results/perceptual_order_hierarchy_and_k_seq.json`):**
   - **Affine $\mathbb{F}_2$ All-Order Blind (`ring_xor_n5`):** `0 / 0 / 0` across orders 1, 2, 3.
   - **$\mathbb{Z}_2$ Pure Even-Order Matcher (`d=0 majority_ring_n5`):** `0 / +1.6003 / 0` (cancels all odd orders 1 & 3; same even-order wakeup seen on mixed-alphabet `kH=3_triage` at `+0.1318`).
   - **Universal Matchers (`d=1 maj`, `small_world_and_n5`):** Non-zero at all three orders.
   - **Multi-Step Sequence Anti-Matching ($k=1\dots 4$):** IID biased streams trigger an even-symmetric negative redundancy penalty (`d=0 maj`: `0 -> -4.02 -> -6.04 -> -6.53`; `d=1 maj` crosses zero at $k=3$).
   - **Exact Symmetry Collapse:** $|\mathrm{Aut}(d=0)| = 10$ ($D_5$) $\to$ $|\mathrm{Aut}(d=1)| = 2$ ($\mathbb{Z}_2$), with bit-accurate JSON/msgpack round-trips on `1,267,541` relations.
