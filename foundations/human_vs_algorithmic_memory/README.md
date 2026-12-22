# Who Holds the Memory? 2D Phase Diagram of Human Inertia ($m_H$) vs. Algorithmic Persistence ($m_S$) in Mediated Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 134 asks who should hold the memory in a mediated triad: stateful humans with a stateless AI ($m_H > 0$, $m_S = 0$), or ephemeral humans with a stateful AI ($m_H = 0$, $m_S > 0$). It maps the full 2D memory plane for four gates.

## Design
100 exact 3-node systems = 4 gates × 5 × 5 memory grid, $(m_H, m_S) \in \{0, 0.25, 0.5, 0.75, 0.9\}^2$. Nodes are $0 = W$, $1 = S$, $2 = C$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

Mixing happens first, then flip noise is applied: $P = (1-\varepsilon)p_{\text{clean}} + \varepsilon(1 - p_{\text{clean}})$, $\varepsilon = 0.05$.

- **Human $W'$:** $p_{\text{clean}} = m_H W + (1 - m_H) S$. With probability $m_H$, $W'$ copies its own previous state; otherwise it copies $S$.
- **Human $C'$:** $p_{\text{clean}} = m_H C + (1 - m_H) S$ (symmetric).
- **Algorithm $S'$:** $p_{\text{clean}} = m_S S + (1 - m_S)\, g$. With probability $m_S$, $S'$ copies its own previous state; otherwise it computes $g$.
  - `AND`: $g = W \wedge C$. `XOR`: $g = W \oplus C$. `MAJ`: $g = \mathrm{MAJ}(W, S, C)$.
  - `LITERACY`: $g = 0.5\,W + 0.5\,C$. $S'$ is ON with a probability equal to the mean of the two human states: it copies the agreed value when $W = C$ and is random (50/50) when $W \ne C$. This is the brief's definition. It differs from the canonical `literacy_moderator` of earlier waves, where $S$ copies itself and the humans use $C \wedge S$ and $W \wedge S$.
- The connectivity matrix is the exact minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and human alignment $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$, $\mathbb{E}_\pi[\Phi]$.
- `pyphi.macro.complexes` with `SearchBounds(max_constituents=3, max_update_grain=1, max_depth=1, mappings="FAMILIES", exhaustive_cap=8)`, the Wave 109/111 convention.
  - **Strict `TRUE_MACRO`:** a resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$.
  - **Lenient `TRUE_MACRO`:** also counts `TIED_UNRESOLVED` states whose best candidate is macro.
  - $\Delta\varphi_s = \mathbb{E}_\pi[\varphi_{\text{macro}}] - \mathbb{E}_\pi[\varphi_s]$, and the dominant macro partition CG\*.
- `pyphi.actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. The human-to-AI causal ratio is $(\alpha_W + \alpha_C)/\alpha_S$.
- **Triangles:** upper-left = $m_H > m_S$ (stateful humans, stateless AI), 10 points per gate. Lower-right = $m_S > m_H$ (stateful AI, ephemeral humans), 10 points per gate. The diagonal is excluded.
- **PyPhi audit:** `cm=ones((3,3))` vs minimal `cm` on the 36 boundary points with $m_H = 0$ or $m_S = 0$.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave134_human_vs_algorithmic_memory.py`. Figure: `results/figures/fig78_human_vs_algorithmic_memory.png` (sprint workspace).
