# Human-in-the-Loop Veto, Override, and Rubber-Stamping Governance in Algorithmically Mediated Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 126 asks at what rubber-stamping rate $r$ human oversight still prevents `TRUE_MACRO` co-option and keeps humans causally dominant, and when token HITL review fails or backfires.

## Design
84 exact 3-node systems = 4 gates × 3 HITL regimes × 7 rubber-stamping rates. Nodes are $0 = W$, $1 = S$, $2 = C$.

- **Mediator $S'$:** noisy gate of $(W, C)$. `MAJ` is the majority of $(W, S, C)$. Gates: `AND`, `XOR`, `MAJ`, `W_AND_NOT_C`.
- **Rubber-stamping rate:** $r \in \{0, 0.1, 0.25, 0.5, 0.75, 0.9, 1\}$.
- **Regime 1, gatekeeper veto:** $W$ follows $S$. $P_{\text{clean}}(C'=1) = r\,S + (1-r)(S \wedge W)$.
- **Regime 2, disagreement override:** $W$ follows $S$. $P_{\text{clean}}(C'=1) = r\,S + (1-r)\,W$. When $W = S$ this equals $S$, so $C$ departs from $S$ only on conflict.
- **Regime 3, dual-key:** $P_{\text{clean}}(W'=1) = r\,S + (1-r)(S \wedge C)$ and $P_{\text{clean}}(C'=1) = r\,S + (1-r)(S \wedge W)$.
- **Noise:** flip noise is applied after mixing, $P = (1-\varepsilon)p_{\text{clean}} + \varepsilon(1 - p_{\text{clean}})$, with $\varepsilon = 0.05$.
- At $r = 1$ all three regimes are the same canonical mediated triad ($W$ and $C$ follow $S$).
- The connectivity matrix is the exact minimal matrix inferred from TPM dependencies.

## Measures
- Exact stationary $\pi$, $\mathbb{E}_\pi[\varphi_s]$, $\mathbb{E}_\pi[\Phi]$, $\mathbb{E}_\pi|D|$, $\mathbb{E}_\pi|R|$.
- `pyphi.macro.complexes` with `SearchBounds(max_constituents=3, max_update_grain=1, max_depth=1, mappings="FAMILIES", exhaustive_cap=8)`, the Wave 109/111 convention.
  - **Strict `TRUE_MACRO`:** a resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$.
  - **Lenient `TRUE_MACRO`:** also counts `TIED_UNRESOLVED` states whose best candidate is macro.
  - Also reported: $\Delta\varphi = \mathbb{E}_\pi[\varphi_{\text{macro}}] - \mathbb{E}_\pi[\varphi_s]$ and the dominant macro partition CG\*.
- `pyphi.actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. The dominance ratio is $(\alpha_W + \alpha_C)/\alpha_S$.
- **Oversight cliff $r^\*$:** the highest $r$ with strict `TRUE_MACRO` $< 5\%$. The alternative definition is the highest $r$ with strict `TRUE_MACRO` at most half the $r = 1$ value.
- **HITL trap:** some intermediate $r \in [0.25, 0.90]$ gives strictly more `TRUE_MACRO` than full rubber-stamping ($r = 1$).

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave126_hitl_veto_governance.py`. Figure: `results/figures/fig70_hitl_veto_rubber_stamping.png` (sprint workspace).
