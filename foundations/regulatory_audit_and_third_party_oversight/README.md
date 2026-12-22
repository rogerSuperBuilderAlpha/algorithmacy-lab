# Regulatory Audit and Third-Party Oversight ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 166 adds an external auditor/regulator `A` as a fourth node over the mediated triad $(W, S, C)$, and asks whether auditing the AI, alerting the humans, or regulatory co-signing changes who holds causal share and which complexes form.

## Design
60 exact 4-node systems on $(W, S, C, A)$ = 3 regimes × 5 gates × 4 audit strengths $a \in \{0.0, 0.33, 0.67, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`.

- **Noise:** $p_{\text{noisy}} = (1 - \varepsilon)p + \varepsilon(1 - p)$, with $\varepsilon = 0.05$, applied after mixing.
- **Canonical mediated triad:** $W' = S$, $C' = S$, $S' = g(W, C)$. `LITERACY` $g = 0.5W + 0.5C$; `AND`; `OR`; `XOR`; `MAJ` $g = \mathrm{MAJ}(W, S, C)$.

| Regime | $A'$ | $S'$ | $W', C'$ |
|---|---|---|---|
| `COMPLIANCE_LOOP_ON_AI` | $\mathrm{MAJ}(W, S, C)$ | $(1-a)g + aA$ | $S$ |
| `HUMAN_FACING_AUDIT_ALERTS` | $0$ if $W = S = C$, else $1$ | $g$ | $A = 1$: $(1-a)S + a \cdot$ (other human); $A = 0$: $S$ |
| `REGULATORY_CO_SIGNING` | $0.5W + 0.5C$ | $g$ | $S = A$: $S$; $S \neq A$: $aA + (1-a)S$ |

At $a = 0$ the auditor does not influence the triad, but it is still part of the 4-node system, so the $a = 0$ baselines differ between regimes because `A` is updated differently.

- The connectivity matrix is the minimal matrix inferred from each TPM.

## Measures
- Exact stationary $\pi$ and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`) of the full 4-node system.
- Main-complex support from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = all 4 nodes; `PURE_AI` = a non-empty subset of $\{S, A\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- Mass of states where the joint complex $\{S, A\}$ appears, and where the joint complex $\{W, C\}$ appears.
- `TRUE_MACRO` on the 4-node system: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$; $\alpha_{\text{AI}} = \alpha_S + \alpha_A$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 60 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave166_regulatory_audit_and_third_party_oversight.py`. Figure: `results/figures/fig110_regulatory_audit_and_third_party_oversight.png`. Tables: `results/wave166/summary.md`, `results/wave166/table_compact.md` (sprint workspace).
