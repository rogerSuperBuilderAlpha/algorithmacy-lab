# Competing vs Cooperating Algorithmic Mediators in n=4 & n=5 Organizations (IIT 4.0 2026)

This foundations study evaluates exact stationary micro/macro causal emergence (`pyphi.macro.complexes`, `IIT_4_0_2026`) across $\epsilon \in \{0.05, 0.10, 0.15\}$ and exact stationary full CES ($\mathbb{E}_\pi[\Phi]$, mean $|D|$) at $\epsilon=0.05$ for six multi-mediator organizational architectures using verified exact automorphism orbit deduplication:

- **$n = 4$ Dual-Mediator Organizations `(W, M1, M2, C)`** (16 states):
  1. `dual_mediators_independent`: `W'=MAJ(W,M1,M2)`, `M1'=W&C`, `M2'=W&C`, `C'=MAJ(C,M1,M2)` ($M_1 \not\leftrightarrow M_2$).
  2. `dual_mediators_cooperative_maj`: `W'=MAJ(W,M1,M2)`, `M1'=MAJ(W,C,M2)`, `M2'=MAJ(W,C,M1)`, `C'=MAJ(C,M1,M2)`.
  3. `dual_mediators_adversarial_xor`: `W'=MAJ(W,M1,M2)`, `M1'=W^M2`, `M2'=C^M1`, `C'=MAJ(C,M1,M2)`.
  4. `dual_mediators_asymmetric_and_xor`: `W'=MAJ(W,M1,M2)`, `M1'=W&C`, `M2'=W^C`, `C'=MAJ(C,M1,M2)`.
- **$n = 5$ Multi-Hop & Alternating Mediated Organizations** (32 states):
  5. `mediated_chain_n5`: `W - M1 - H - M2 - C` (`W'=M1`, `M1'=W^H`, `H'=MAJ(M1,H,M2)`, `M2'=H^C`, `C'=M2`).
  6. `alternating_triadic_ring_n5`: `W1 - M1 - W2 - M2 - W3` ring (humans `MAJ(left,self,right)`, mediators `XOR`).

## Key Takeaway
Inter-mediator coupling produces a **complete Pareto inversion** between organizational macro causal emergence ($\pi_{\text{TM}}, \mathbb{E}_\pi[\varphi_s^{\text{macro}}]$) and full-CES relational richness ($\mathbb{E}_\pi[\Phi], |D|$):
- Among $n=4$ dual mediators at $\epsilon=0.05$, **adversarial XOR coupling** amplifies stationary `TRUE_MACRO` mass to **83.9%** (14/16 states; $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]=0.36437$) yet yields the lowest full-CES $\mathbb{E}_\pi[\Phi]=25.80$ ($|D|=7.13$).
- **Cooperative MAJ coupling** explodes full-CES $\mathbb{E}_\pi[\Phi]=356.92$ ($|D|=11.48$) — **13.8x** adversarial XOR — yet collapses macro emergence to **4.8%** ($\epsilon=0.05$) and **0.0%** ($\epsilon=0.15$) due to monotone consensus locking.
- **Heterogeneous `AND+XOR`** sits in an intermediate Goldilocks regime (**18.6% -> 37.5% -> 16.8%** `TRUE_MACRO` mass; 23.7x–33.2x macro/micro lift; $\mathbb{E}_\pi[\Phi]=80.47$).
- At $n=5$, the open **2-hop mediated chain** sustains **60.9%** `TRUE_MACRO` mass ($\mathbb{E}_\pi[\Phi]=27.81$), while closing the loop into an **alternating triadic ring** drops `TRUE_MACRO` mass to **24.0%–30.0%** while triggering a **1,182x relational explosion** ($\mathbb{E}_\pi[\Phi]=32,857.65$, mean $|D|=15.40$).

## Layout
- `FINDINGS.md` — Complete empirical table and theoretical interpretation.
- `study.py` — Summary & verification loader for `results/summary.json`.
- `test_study.py` — Fast `pytest` verification suite.
- `results/summary.json` — Exact stationary census output (`pyphi` main `929093f0`, `IIT_4_0_2026`).
