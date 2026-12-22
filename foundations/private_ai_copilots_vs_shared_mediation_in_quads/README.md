# Private AI Copilots vs Shared Mediation in Quads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 188 studies a 4-node organization $(W, S_W, S_C, C)$ in which each human has a personal AI copilot: $W$ works with $S_W$, and $C$ works with $S_C$. Starting from a shared baseline in which both copilots read the shared human context, it asks what happens when the copilots are personalized to their owners, when the copilots talk directly to each other, and when the humans bypass their copilots and couple directly.

## Design
60 exact 4-node systems = 3 regimes × 4 gates × 5 coupling values $k \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`. Run with 4 worker processes.

- **Noise:** $\mathrm{noisy}(p) = (1 - \varepsilon)p + \varepsilon(1 - p)$ with $\varepsilon = 0.05$, applied to every node's activation probability after mixing.
- **Shared baseline at $k = 0$:** $p_W = 0.5C + 0.5S_W$; $p_C = 0.5W + 0.5S_C$; $p_{S_W} = g_W(W, S_W, C)$; $p_{S_C} = g_C(W, S_C, C)$. The $k = 0$ TPMs are identical across the three regimes for every gate.
- **Gates:** `AND(W, C)`, `OR(W, C)`, `XOR(W, C)` for both copilots. `MAJORITY` is a 3-input majority so that it is deterministic and has no ties: $S_W$ uses $\mathrm{MAJ}(W, S_W, C)$ and $S_C$ uses $\mathrm{MAJ}(W, S_C, C)$, each with its own copilot state.

| Regime | Rule |
|---|---|
| `private_silo_personalization` | $p_{S_W} = (1-k)g_W + kW$; $p_{S_C} = (1-k)g_C + kC$; humans unchanged. At $k = 1$ each copilot echoes only its own owner. |
| `agent_to_agent_sync` | $p_{S_W} = (1-k)g_W + kS_C$; $p_{S_C} = (1-k)g_C + kS_W$; humans unchanged. At $k = 1$ the copilots copy each other. |
| `human_direct_bypass` | Copilots stay at $g$; $p_W = (0.5 + 0.5k)C + (0.5 - 0.5k)S_W$; $p_C = (0.5 + 0.5k)W + (0.5 - 0.5k)S_C$. |

- The connectivity matrix is the minimal matrix inferred from each TPM (headline results). `cm=ones` is run on all 60 systems as a sensitivity check.

## Measures
- Exact stationary $\pi$ (dominant eigenvector of the state-by-state TPM) and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Complex sets from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S_W, S_C, C\}$; `PURE_AI` = a non-empty subset of $\{S_W, S_C\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- "present" = stationary mass of states in which a named complex ($\{W, C\}$, $\{S_W, S_C\}$, $\{W, S_W\}$, $\{S_C, C\}$, ...) appears in `Substrate.complexes`, whether or not it is the main complex.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro. Macro search bounds: `max_constituents=3, max_update_grain=1, max_depth=1, mappings="FAMILIES", exhaustive_cap=8`.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$; $\alpha_{AI} = \alpha_{S_W} + \alpha_{S_C}$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 60 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/figures/fig131_private_ai_copilots_vs_shared_mediation_in_quads.png` (300 DPI).
- Source script: `scripts/wave188_private_ai_copilots_vs_shared_mediation_in_quads.py`. Tables and log: `results/wave188/` (sprint workspace).
