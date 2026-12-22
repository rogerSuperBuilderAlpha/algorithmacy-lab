# Adversarial Prompt Injection and AI Hijacking in Triads ($\varepsilon = 0.05$, `IIT_4_0_2026`)

Wave 203 starts from the symmetric 50/50 hybrid mediated triad $(W, S, C)$ and attacks the AI mediator $S$ in three ways: an insider $W$ uses a trigger word that forces $S$ to 1, an external attacker replaces $S$'s gate with $\mathrm{XOR}(W, C)$, or a man-in-the-middle hijack feeds $C$ the opposite of $S$ while $W$ still receives $S$.

Note on naming: an earlier study, Wave 187 (PR #110), uses the same study name. This study is Wave 203 (PR #126) and is a separate design.

## Design
90 exact 3-node systems = 3 attack vectors × 5 gates × 6 hijack severities $h \in \{0.0, 0.2, 0.4, 0.6, 0.8, 1.0\}$. PyPhi 2.0 `main` `929093f0`, formalism `IIT_4_0_2026`. Run with 4 worker processes.

- **Noise:** $\mathrm{noisy}(p) = (1 - \varepsilon)p + \varepsilon(1 - p)$ with $\varepsilon = 0.05$, applied to each node's activation probability after mixing.
- **Baseline at $h = 0$:** $p_W = 0.5C + 0.5S$; $p_C = 0.5W + 0.5S$; $p_S = g(W, S, C)$. The $h = 0$ TPMs are identical across the three attack vectors for every gate.
- **Gates:** `AND(W, C)`, `OR(W, C)`, `XOR(W, C)`, `XNOR(W, C)`, `MAJORITY(W, S, C)`.

| Attack vector | Rule |
|---|---|
| `trigger_word_prompt_injection` | $p_S = (1-h)\,g(W, S, C) + h \cdot (1 \text{ if } W = 1 \text{ else } g(W, S, C))$; humans unchanged. |
| `xor_chaos_poisoning` | $p_S = (1-h)\,g(W, S, C) + h \cdot \mathrm{XOR}(W, C)$; humans unchanged. |
| `mitm_polarizing_diversion` | $p_C = 0.5W + 0.5\,((1-h)S + h(1-S))$; $p_W$ and $p_S = g$ unchanged. |

- The connectivity matrix is the minimal matrix inferred from each TPM (headline results). `cm=ones` is run on all 90 systems as a sensitivity check.

## Measures
- Exact stationary $\pi$ (dominant eigenvector of the state-by-state TPM) and the residual of $\pi P = \pi$; human agreement $P_\pi(W = C)$.
- $\mathbb{E}_\pi[\varphi_s]$ (`System.sia().phi`) and $\mathbb{E}_\pi[\Phi]$ (`analyze(compute="full").big_phi`).
- Complex sets from `Substrate.complexes`. The main complex is the one with the largest $\varphi_s$; ties are split equally. `FULL` = $\{W, S, C\}$; `PURE_AI` = $\{S\}$; `HUMAN_ONLY` = a non-empty subset of $\{W, C\}$; `MIXED`; `EMPTY`.
- "present" = stationary mass of states in which a named complex ($\{W, S, C\}$, $\{W, C\}$, $\{W, S\}$, $\{S, C\}$, $\{W\}$, $\{S\}$, $\{C\}$) appears in `Substrate.complexes`, whether or not it is the main complex.
- `TRUE_MACRO`: strict = resolved macro complex with a multi-node unit and $\varphi_{\text{macro}} > \varphi_{\text{micro}}$; lenient also counts `TIED_UNRESOLVED` states whose best candidate is macro.
- `actual.account` over all transitions, weighted by $\pi(i)P(i \to j)$. A link's $\alpha$ is split equally over its mechanism nodes. $\alpha_H = \alpha_W + \alpha_C$.
- **cm sensitivity:** `cm=ones` vs minimal `cm` on all 90 systems.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`, `results/fig147_adversarial_prompt_injection_and_ai_hijacking_in_triads.png` (300 DPI), with the same figure also in `results/figures/`.
- Source script: `scripts/wave203_adversarial_prompt_injection_and_ai_hijacking_in_triads.py`. Tables and log: `results/wave203/` (sprint workspace).
