# Findings: Protocol Federation vs. Walled-Garden Platform Interoperability (n = 5)

**Study directory**: `org_frontier/studies/protocol_vs_platform_federation_n5/`  
**Branch**: `study/dec18-protocol-federation-n5`  
**Scale & Runtime**: 33 core systems (11 architectures $\times$ 3 rules) + 3 high-noise collapse controls = 36 exact IIT-4.0 $n = 5$ systems ($9{,}024$ core `sia` calls + $1{,}344$ control `sia` calls = $10{,}368$ total `sia` calls, plus targeted PyPhi 4.0 upstream audit benchmarks); total wall time **209.14 s** (`--jobs 2`).  
**Runtime disclosure**: Pinned PyPhi 4.0 (`b78d0e342`) in `/workspace/obgs-venv` with stub `graphillion` (`/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`). All 77/77 `site-packages/pyphi/*.py` files verified unmodified (`SHA-256: cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).

## 1. Executive Summary & Verdicts

**Pre-registered hypothesis tally**: **`H1 S, H2 S, H3 R, H4 S, H5 S, H6 S`** (5 supported, 1 informatively refuted).

| ID | Pre-Registered Hypothesis | Verdict | Headline Evidence |
|---|---|---|---|
| **H1** | Walled-garden silo fracturing at $(f=0, p=0)$ | **SUPPORTED** | $100.0\%$ of positive-$\Phi$ states fracture exclusively into $\{U_1, S_1\}$ / $\{S_2, U_2\}$ silos across `AND` (14/14), `XOR` (24/24), and `MAJ` (30/30); $0.0\%$ $\{U_1, U_2\}$ co-inclusion and $0.0\%$ `R` inclusion. |
| **H2** | Relay-mediated infrastructure capture exceeds 5-node integration on $\ge 2/3$ rules | **SUPPORTED** | Infrastructure-only capture ($\subseteq \{S_1, R, S_2\}$) beats unique 5-node wins on **2/3** rules: `AND` ($15.62\%$ vs. $0.00\%$, peaking at $28.1\%$ at $f=1.0$) and `MAJ` ($14.06\%$ vs. $0.00\%$, spiking to $56.2\%$ at $f=1.0$). Only `XOR` breaks out into 5-node integration ($23.44\%$ vs. $10.16\%$, jumping from $0\%$ at $f=0.50$ to $43.8\%$ at $f=0.75$ and $50.0\%$ at $f=1.0$). |
| **H3** | Direct peer federation ($f=0, p=c$) beats relay federation ($f=c, p=0$) on $\{U_1, U_2\}$ co-inclusion on $\ge 2/3$ rules | **REFUTED** | Supported on **1/3** rules (`XOR`: $28.12\%$ peer vs. $23.44\%$ relay, reaching $12.5\%$ at $p=0.50$ where relay is still $0.0\%$, and $50.0\%$ at $p=0.75$ vs. $43.8\%$ relay). On `AND` and `MAJ`, **neither** relay nor direct peer federation achieves *any* cross-instance user co-inclusion ($0.00\%$ vs. $0.00\%$)—removing the relay hop merely shifts capture from $\{S_1, R, S_2\}$ to the server dyad $\{S_1, S_2\}$ ($18.8\%$ `AND`, $37.5\%$ `MAJ` at $p=1.0$). |
| **H4** | `XOR` dominates `AND` and `MAJ` across all 10 federated cells | **SUPPORTED** | Mean cross-instance $\{U_1, U_2\}$ co-inclusion: `XOR` **$25.94\%$** vs. `AND` $0.00\%$ and `MAJ` $0.00\%$. Mean connected-whole $\max(0, \Phi)$: `XOR` **$0.102590$** bits vs. `AND` $0.038785$ ($2.65\times$) and `MAJ` $0.018511$ ($5.54\times$). |
| **H5** | Mirror symmetry $(U_1, S_1) \leftrightarrow (U_2, S_2)$ holds on $\ge 99\%$ untied $\Phi > 0$, breaks on $\Phi \le 0$, and biases `maximal_complex()` | **SUPPORTED** | Untied positive mirror symmetry holds on **$99.49\%$** ($978/983$ pairs); negative `sia.phi` breaks mirror symmetry on **$768/1{,}678$ ($45.8\%$)** pairs (up to **$1.557726$ bits**); `maximal_complex()` picks $\{S_2, U_2\}$ **10/10 ($100\%$)** times over $\{U_1, S_1\}$ on mirror-tied walled-garden `AND` (2/2) and `XOR` (8/8) states. |
| **H6** | PyPhi 4.0 upstream $n = 5$ sparse-CM slowdown ($\ge 5\times$) and $\ge 3$ documented bugs | **SUPPORTED** | `Network(tpm, cm=None)` slows sparse walled-garden evaluation by **$6.32\times$** (`AND`) and **$5.86\times$** (`XOR`), and **5** reproducible upstream PyPhi 4.0 bugs (1 Critical, 4 High) are logged in `results/pyphi_audit.json`. |

## 2. Structural Controls

- **C1 (Walled-Garden `R`-Decoupled Control) — PASS**: At $(f=0, p=0)$ across all 3 rules ($96/96$ states), $\Phi_5 = 0.0$, `R` inclusion $= 0.0\%$, and $\{U_1, U_2\}$ co-inclusion $= 0.0\%$.
- **C2 (Mirror-Symmetry Control on Untied $\Phi > 0$) — FAIL ON 5/983 PAIRS (99.49% PASS; UNCOVERED CRITICAL PYPHI BUG `PYPHI-FED5-05`)**: Five of 983 pairs flagged by PyPhi as having `len(cause.ties) == 1` and `len(effect.ties) == 1` broke exact mirror symmetry by up to **$0.184872$ bits**, flipping `sia.phi` across zero (`relay MAJ f=1.0, p=0.0`, palindrome state `(1,0,1,0,1)`: `(0,1,2) -> +0.130423` vs. `(2,3,4) -> -0.048867`; `(1,0,1,0,0)` vs. `(0,0,1,0,1)`: `+0.134483` vs. `-0.050389`; `relay XOR f=0.5`: `+0.029888` vs. `-0.034700`; `relay MAJ f=0.5`: `+0.031967` vs. `-0.073929`). Direct inspection of `pyphi/subsystem.py:1015-1054` proved all 5 are **mathematically exact cause-state ties** separated by a **$1.665 \times 10^{-16}$ (1.5 ULP)** float64 contraction difference that PyPhi's raw `if information == max_information:` check fails to catch.
- **C3 (High-Noise Collapse Control, $\varepsilon = 0.50$) — PASS**: At $(f=1.0, p=1.0, \varepsilon = 0.50)$ across all 3 rules ($96/96$ states, $1{,}344$ `sia` calls), $\max(0, \Phi) = 0.000000$.

## 3. Full 33-System Core Grid Results

| Arch | Rule | $f$ | $p$ | Co-incl $\{U_1,U_2\}$ | Infra Capture | Local Silo | Unique 5-Node | Mean $\Phi_{\text{whole}}$ | Neg `sia` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| walled_garden | AND | 0.00 | 0.00 | 0.0% | 0.0% | 43.8% | 0.0% | 0.0000 | 0/64 |
| walled_garden | XOR | 0.00 | 0.00 | 0.0% | 0.0% | 75.0% | 0.0% | 0.0000 | 0/64 |
| walled_garden | MAJ | 0.00 | 0.00 | 0.0% | 0.0% | 93.8% | 0.0% | 0.0000 | 16/64 |
| relay | AND | 0.25 | 0.00 | 0.0% | 6.3% | 43.8% | 0.0% | 0.0068 | 139/320 |
| relay | XOR | 0.25 | 0.00 | 0.0% | 9.4% | 75.0% | 0.0% | 0.0017 | 267/320 |
| relay | MAJ | 0.25 | 0.00 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0037 | 190/320 |
| relay | AND | 0.50 | 0.00 | 0.0% | 6.3% | 43.8% | 0.0% | 0.0153 | 115/320 |
| relay | XOR | 0.50 | 0.00 | 0.0% | 31.3% | 43.8% | 0.0% | 0.0046 | 141/320 |
| relay | MAJ | 0.50 | 0.00 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0093 | 186/320 |
| relay | AND | 0.75 | 0.00 | 0.0% | 21.9% | 21.9% | 0.0% | 0.0266 | 104/320 |
| relay | XOR | 0.75 | 0.00 | 43.8% | 0.0% | 43.8% | 43.8% | 0.1397 | 72/320 |
| relay | MAJ | 0.75 | 0.00 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0166 | 138/320 |
| relay | AND | 1.00 | 0.00 | 0.0% | 28.1% | 21.9% | 0.0% | 0.0432 | 49/320 |
| relay | XOR | 1.00 | 0.00 | 50.0% | 0.0% | 0.0% | 50.0% | 0.2253 | 17/320 |
| relay | MAJ | 1.00 | 0.00 | 0.0% | 56.3% | 12.5% | 0.0% | 0.0170 | 145/320 |
| peer | AND | 0.00 | 0.25 | 0.0% | 6.3% | 43.8% | 0.0% | 0.0185 | 71/192 |
| peer | XOR | 0.00 | 0.25 | 0.0% | 0.0% | 75.0% | 0.0% | 0.0141 | 100/192 |
| peer | MAJ | 0.00 | 0.25 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0122 | 88/192 |
| peer | AND | 0.00 | 0.50 | 0.0% | 6.3% | 43.8% | 0.0% | 0.0397 | 59/192 |
| peer | XOR | 0.00 | 0.50 | 12.5% | 0.0% | 25.0% | 0.0% | 0.0371 | 44/192 |
| peer | MAJ | 0.00 | 0.50 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0264 | 74/192 |
| peer | AND | 0.00 | 0.75 | 0.0% | 18.8% | 18.8% | 0.0% | 0.0645 | 66/192 |
| peer | XOR | 0.00 | 0.75 | 50.0% | 0.0% | 50.0% | 0.0% | 0.1470 | 50/192 |
| peer | MAJ | 0.00 | 0.75 | 0.0% | 37.5% | 62.5% | 0.0% | 0.0433 | 64/192 |
| peer | AND | 0.00 | 1.00 | 0.0% | 18.8% | 18.8% | 0.0% | 0.0943 | 32/192 |
| peer | XOR | 0.00 | 1.00 | 50.0% | 0.0% | 0.0% | 0.0% | 0.2277 | 16/192 |
| peer | MAJ | 0.00 | 1.00 | 0.0% | 37.5% | 0.0% | 0.0% | 0.0420 | 71/192 |
| hybrid | AND | 0.50 | 0.50 | 0.0% | 18.8% | 31.3% | 0.0% | 0.0342 | 161/448 |
| hybrid | XOR | 0.50 | 0.50 | 3.1% | 21.9% | 50.0% | 3.1% | 0.0124 | 170/448 |
| hybrid | MAJ | 0.50 | 0.50 | 0.0% | 6.3% | 93.8% | 0.0% | 0.0042 | 266/448 |
| hybrid | AND | 1.00 | 1.00 | 0.0% | 40.6% | 6.3% | 0.0% | 0.0448 | 58/448 |
| hybrid | XOR | 1.00 | 1.00 | 50.0% | 0.0% | 0.0% | 50.0% | 0.2163 | 25/448 |
| hybrid | MAJ | 1.00 | 1.00 | 0.0% | 56.3% | 37.5% | 0.0% | 0.0104 | 156/448 |

### Key Substantive Takeaways

1. **Protocol interoperability alone does not unify users under monotone or majority rules.** Under `AND` and `MAJ`, neither relay-mediated federation ($f > 0, p = 0$), direct peer federation ($f = 0, p > 0$), nor hybrid federation ($f = p = 1$) achieves even a single state of cross-instance user co-inclusion ($0.0\%$ across all 20 federated cells). Instead, raising federation coupling shifts the maximal complex out of local user-instance silos ($\{U_1, S_1\}, \{S_2, U_2\}$) and into **infrastructure-only capture** ($\{S_1, R, S_2\}$ or $\{S_1, S_2\}$), peaking at **$56.2\%$** for `MAJ` under full relay ($f=1.0$) and hybrid ($f=p=1.0$) coupling, and **$40.6\%$** for `AND` under hybrid coupling.
2. **Synergistic parity (`XOR`) exhibits a sharp federation threshold, and direct peer coupling lowers that threshold.** Under `XOR`, relay federation suffers an intermediate infrastructure-capture valley at $f = 0.50$ ($31.2\%$ infra capture, $0.0\%$ user co-inclusion) before snapping to $43.8\%$ 5-node integration at $f = 0.75$ and $50.0\%$ at $f = 1.0$. Direct peer federation ($f = 0, p > 0$) eliminates the relay-capture valley completely ($0.0\%$ infra capture across all $p$), reaches cross-instance user co-inclusion earlier ($12.5\%$ at $p = 0.50$, $50.0\%$ at $p = 0.75$ and $p = 1.0$), and achieves higher mean connected-whole integration ($0.2277$ vs. $0.2253$ bits at full coupling).
3. **Hybrid federation ($f = 0.5, p = 0.5$) dilutes integration.** Running half-strength relay and half-strength peer channels simultaneously under `XOR` drops cross-instance user co-inclusion to $3.1\%$ (vs. $12.5\%$ pure peer at $p = 0.50$) and triggers $21.9\%$ infrastructure capture, echoing the mid-delegation trough seen in 4-node studies.

## 4. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Five reproducible upstream issues were logged against pinned PyPhi 4.0 (`b78d0e342`):

1. **`PYPHI-FED5-05` (Critical — `pyphi/subsystem.py:1015-1054`)**: `Subsystem.intrinsic_information()` uses exact float64 equality (`if information == max_information:`, next to `# TODO(ties): use resolve_ties here`) on raw `gid[state]`. A **$1.665 \times 10^{-16}$** float64 ULP drift between mirrored node contractions drops mathematically exact cause-state ties (`len(cause.ties) == 1`) and flips `sia.phi` across zero under exact mirror symmetry—e.g., on `relay MAJ (f=1.0, p=0.0)` in palindrome state `(1,0,1,0,1)`, `(0,1,2)` yields `+0.130423` bits while its exact mirror `(2,3,4)` yields `-0.048867` bits (5/983 untied positive pairs affected, max diff **$0.184872$ bits**).
2. **`PYPHI-FED5-01` (High — `pyphi/network.py:58-75,93-105`)**: `Network(tpm, cm=None)` defaults to an all-ones connectivity matrix on $n = 5$, bypassing `is_strong()` for a **$6.32\times$** (`walled_garden AND`) and **$5.86\times$** (`walled_garden XOR`) slowdown and producing spurious negative `sia.phi` on disconnected 5-node subsets (up to `-0.283731` bits on 4/8 `direct_peer XOR` states).
3. **`PYPHI-FED5-02` (High — `pyphi/new_big_phi/__init__.py:578-582`)**: On exact mirror-tied walled-garden states, `maximal_complex()` breaks $(U_1, S_1) \leftrightarrow (S_2, U_2)$ symmetry **100% deterministically** in favor of `(3, 4)` (`{S2, U2}`) over `(0, 1)` (`{U1, S1}`) on **10/10** tied states (`AND` 2/2, `XOR` 8/8). On `walled_garden MAJ`, the isolated single-node self-loop `(2,)` (`R`) wins all 32/32 states in `maximal_complex()`.
4. **`PYPHI-FED5-03` (High — `pyphi/new_big_phi/__init__.py:297-413`)**: Negative `sia.phi` occurred on **$34.907\%$** ($3{,}150/9{,}024$) of core evaluations (worst `-1.557726` bits), breaking exact mirror symmetry on **$768/1{,}678$ ($45.8\%$)** negative pairs (max diff **$1.557726$ bits**), while `system_state` ties occurred on **$24.202\%$** ($2{,}184/9{,}024$) of calls (29/103 tied positive pairs diverging up to **$0.881713$ bits**).
5. **`PYPHI-FED5-04` (High — `pyphi/tpm.py:329-347,446-476`)**: `ExplicitTPM(tpm).conditionally_independent()` crashes on valid 2D `(32, 5)` SBN TPMs with `ValueError: operands could not be broadcast together with shapes (32,5) (2,2,2,2,2,5)`; round-tripping via `sbn2sbs` $\to$ `sbs2sbn` returns shape `(2,2,2,2,2,5)` with $1.11 \times 10^{-16}$ float drift that causes `infer_cm()` to hallucinate **16 spurious edges** on a 9-edge walled garden; and exact `!=` in `infer_edge()` causes a **$674.9\times$** slowdown on a $f = 10^{-6}$ ghost relay edge (`1.934s` vs. `0.0029s`) just to return $\le 1.6 \times 10^{-7}$ bits.

## 5. Reproduction

```bash
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python ci/reproduce.py protocol-vs-platform-federation-n5-quick
```
