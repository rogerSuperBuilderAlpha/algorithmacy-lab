# Institutional Memory and Audit Logs alongside Algorithmic Mediation ($(W, S, C, M)$, $\epsilon = 0.05$, `IIT_4_0_2026`)

Wave 123 asks whether a human record kept beside an algorithmic mediator changes who dominates the organization, and whether the kind of record matters.

## Design
60 exact 4-node systems = 4 gates × 3 memory types × 5 consultation weights, each evaluated in all 16 states under the exact stationary distribution $\pi$.

- **Nodes:** $0 = W$, $1 = S$ (algorithmic mediator), $2 = C$, $3 = M$ (memory).
- **Mediator $S'$:** noisy gate of $(W, C)$. `MAJ` is the majority of $(W, C, S)$. Gates: `AND`, `XOR`, `MAJ`, `W_AND_NOT_C`.
- **Memory $M'$:**
  - `human_diary`: $M' = W$ (one human's own record).
  - `consensus_ledger`: $M' = W \wedge C$ (shared human ledger).
  - `algo_audit_log`: $M' = S$ (record of the algorithm's own prior output).
- **Humans $W'$ and $C'$:** $P(H'=1) = (1-\gamma)P_{\text{copy}}(S) + \gamma P_{\text{copy}}(M)$, with $P_{\text{copy}}(x) = 1-\epsilon$ if $x=1$, else $\epsilon$.
- $\gamma \in \{0, 0.25, 0.5, 0.75, 1\}$, $\epsilon = 0.05$. The connectivity matrix is the minimal one PyPhi infers from the TPM.

## Measures
- `Substrate.complexes` on every state: stationary mass by size of the largest complex ($n = 4, 3, 2, 1$, none), $P(M \in \text{MC})$ and $P(S \notin \text{MC})$, where MC is the complex with the largest $\varphi_s$.
  - When several complexes tie for the largest $\varphi_s$, membership is averaged over them.
  - When no complex exists, $M$ is counted as not in MC and $S$ as excluded. Because of this, $P(S \notin \text{MC})$ mixes "no complex" with "a complex that leaves $S$ out". `FINDINGS.md` therefore also reports $S$ exclusion restricted to states that have a complex.
- $\mathbb{E}_\pi[\varphi_s]$ of the largest complex, full-system `sia().phi`, and full-CES $\Phi$ (`pyphi.analyze(compute="full")`).
- `pyphi.actual.account` on all 16 states, each paired with its most likely successor. A link's $\alpha$ is split equally over its mechanism nodes. Shares are also computed for self-transitions and for the top-4 states by $\pi$.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave123_institutional_memory_audit_logs.py`. Figure: `results/wave123/fig68_institutional_memory_audit_logs.png` (also copied to `results/figures/`), both in the sprint workspace.
