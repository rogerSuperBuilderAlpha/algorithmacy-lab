# FINDINGS — Star-Hub Relational Explosion ($n=3\dots 7$) & 4-Metric Bandwidth Divergence

## Question
How does the distinction/relation structure of centralized star-hub architectures scale with system size $n$, can expanding hub bandwidth $k_H$ escape relational dominance at $n \ge 4$, and how do intrinsic integration ($\varphi_s, \Phi$), perceptual matching ($M_{\text{in}}$), and actual causation ($\sum\alpha$) diverge as hub bandwidth increases?

## Results
1. **Exact Star-Hub Combinatorial Law ($n=3\dots 7$, `results/star_hub_n3_to_n7_law.json`):**
   - Verified 5/5 through $n=7$: $|D| = 2^{n-1}$, $|R| = 2^{2^{n-1}-1}$, $|R|/|D| = 2^{2^{n-1}-n}$, and $|\mathrm{Aut}| = (n-1)!$.
   - At $n=7$, $|D|=64$, $|R| = 2^{63} = 9,223,372,036,854,775,808$ (one past signed `int64` max), $\Phi = 2.1426 \times 10^{17}$, and $|\mathrm{Aut}| = 720 = 6!$.
2. **Bandwidth-Escape Falsified & 4-Metric Divergence (`results/star_hub_4metric_bandwidth_ladder.json`):**
   - Expanding $k_H = 2 \to 3 \to 4 \to 8$ on `star_hub_n4` ($\epsilon=0.05$) explodes $\mathbb{E}_\pi[\Phi]$ by **`25.63x`** (`1.9127 -> 49.0257`) and $\mathbb{E}_\pi[\varphi_s]$ by **`24.22x`** (`0.01222 -> 0.29600`), yet lossless `kH=8` returns to **`83.82% R`** (permanent topological relational dominance) and collapses to total perceptual blindness ($M_{\text{in}} = 0.0000$).
   - Perceptual matching peaks at asymmetric `kH=4` ($M_{\text{in}} = +0.32748$, `10.1x` `kH=2`), while stationary actual causation $\mathbb{E}_\pi[\sum\alpha]$ rises only **`2.40x`** (`7.5321 -> 18.0549`).
3. **Centralization Macro-Emergence Obstruction & Bipartite Parity:** Centralized star hubs yield **`0%` macro emergence** across $\epsilon \in [0.05, 0.20]$ and update grains $g \in \{1, 2, 3\}$, and obey universal bipartite even-lag decoupling `[+, 0, +, 0]` with `3.07x` odd-lag resonance on `kH=8` at $\tau=3$.
