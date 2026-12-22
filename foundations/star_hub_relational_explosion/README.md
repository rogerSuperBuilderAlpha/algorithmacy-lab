# Star-Hub Combinatorial Relational Explosion ($n=3\dots 7$) & 4-Metric Bandwidth Ladder

This foundations study establishes the exact combinatorial scaling of full $\Phi$-structures on centralized star-hub architectures under PyPhi 2.0 (`IIT_4_0_2026`) and evaluates the complete 4-metric profile ($\mathbb{E}_\pi[\varphi_s]$, $\mathbb{E}_\pi[\Phi]$, $M_{\text{in}}$, $\mathbb{E}_\pi[\sum\alpha]$) across mixed-alphabet hub bandwidths $k_H \in \{2, 3, 4, 8\}$.

## Layout
- `FINDINGS.md` — Closed-form law, bandwidth-escape falsification, and 4-metric divergence.
- `study.py` — Verification and summary loader for the JSON artifacts.
- `results/star_hub_n3_to_n7_law.json` — Verified $|D|$, $|R|$, $|R|/|D|$, and $|\mathrm{Aut}| = (n-1)!$ from $n=3$ to $n=7$.
- `results/star_hub_4metric_bandwidth_ladder.json` — Exact 4-metric ladder across $k_H \in \{2, 3, 4, 8\}$ ($\epsilon=0.05$).
- `test_study.py` — Fast `pytest` verification gate.
