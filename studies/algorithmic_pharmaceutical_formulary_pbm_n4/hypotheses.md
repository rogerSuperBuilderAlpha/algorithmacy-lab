# Pre-Registered Hypotheses: Algorithmic Prior-Authorization & PBM Formulary Triad (n = 4)

- **Study path**: `studies/algorithmic_pharmaceutical_formulary_pbm_n4/`
- **Date**: 2026-12-18
- **Status**: Pre-registered prior to any PyPhi execution
- **PyPhi build**: pinned `b78d0e342` (pre-run SHA-256 of all 77 `pyphi/**/*.py` files: `452919a51cbba61310537ca451e77fc6ad8561589ba8340f784747f75d70bc20`). Note: `graphillion` is replaced by an unused minimal stub on this box; whole-system `sia` does not invoke `graphillion.setset`.

## System Definition (4 Binary Nodes)

| Index | Node | Role | State `0` | State `1` |
|---|---|---|---|---|
| 0 | `P` | Patient | Stable / standard formulary tier | Acute / non-formulary clinical need |
| 1 | `D` | Prescribing Physician | Accept formulary default / step therapy | Prescribe specialty therapy & press medical necessity |
| 2 | `A` | Automated Prior-Auth AI | Auto-deny / enforce step therapy | Auto-approve / flag exception |
| 3 | `M` | Insurer / PBM Medical Director | Uphold denial / formulary restriction | Authorize coverage exception |

### Control Parameters & Mechanisms

- **Automated prior-auth delegation** `a in {0.0, 0.25, 0.50, 0.75, 1.0}`
- **Peer-to-peer physician appeal** `r in {0.0, 0.25, 0.50, 0.75, 1.0}`
- **Decision rules**: `AND`, `XOR`, `MAJ` (for 2-input `MAJ`, ties `(0,1)` and `(1,0)` output `0.5`; for 3-input `MAJ`, output `1` iff `sum >= 2`).
- **Noise**: symmetric channel flip `eps` applied to each node's conditional probability `p -> (1 - eps) * p + eps * (1 - p)`.
  - Main grid: 5 x 5 `(a, r)` x 3 rules at `eps = 0.05` (75 cells).
  - Noise sweep: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at anchor regimes `(a=1.0, r=0.0)` (lock-in), `(a=1.0, r=1.0)` (peer-to-peer appeal), and `(a=0.5, r=0.5)` (hybrid) across all 3 rules.
  - Deterministic anchors: `eps = 0.0` at `(0.0, 0.0)`, `(1.0, 0.0)`, `(1.0, 1.0)`, and `(0.5, 0.5)` across all 3 rules.

Exact node update mixtures (before symmetric noise `eps`):
- `P(t+1)`: `f_rule(D, M)` (weight `1.0`).
- `D(t+1)`: `(1 - a*(1 - r)) * f_rule(P, M) + a*(1 - r) * f_rule(P, A)`.
- `A(t+1)`: `((1 - a) + 0.5*a*r) * f_rule(P, D) + a*(1 - 0.5*r) * f_rule(A, M)`.
- `M(t+1)`: `(1 - a) * f_rule(P, D, M) + a*(1 - r) * f_rule(A, M) + a*r * f_rule(D, A, M)`.

Connectivity matrices `CM` are derived strictly from nonzero structural weights (no ghost edges). For each cell and each of the 16 binary states, we compute exact IIT 4.0 whole-system `sia` across all 11 multi-node subsets (`|S| >= 2`) using `pyphi.Subsystem(network, state, subset).sia()`, clamping negative raw `sia.phi` to `0.0` for clamped `Phi` while recording raw values for the PyPhi 4.0 audit.

## Controls

- **C1 (Max-Entropy Null)**: At `eps = 0.50` across all noise-sweep anchors and rules, clamped `Phi = 0.0` on every state and subset (max `|Phi| < 1e-12`).
- **C2 (Node-Relabeling Invariance)**: Reversing node order `(P, D, A, M) -> (M, A, D, P)` and applying cyclic permutation `(D, A, M, P)` preserves exact clamped whole-system `Phi_4` across all 16 states on anchor regimes (max `|delta clamped Phi_4| < 1e-9`). Any raw negative `sia.phi` or `maximal_complex()` tie-breaking asymmetry is logged in `results/pyphi_audit.json`.
- **C3 (Disconnected Split-System Null)**: A 4-node network split into two non-interacting dyads `{P, D}` and `{A, M}` has clamped `Phi_4 = 0.0` on all 16 states across `AND`, `XOR`, and `MAJ`.

## Falsifiable Hypotheses (H1–H6)

1. **H1 (Automated Prior-Auth Lock-In & Clinical Exclusion)**: At full automated prior-auth delegation without peer-to-peer appeal (`a = 1.0, r = 0.0, eps = 0.05`), the insurer-AI dyad `{A, M}` is the unique winning complex on `>= 80%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`), and both patient `P` and prescribing physician `D` have `< 20%` strict-winner inclusion.
2. **H2 (Peer-to-Peer Appeal Restores Physician Inclusion)**: Turning on full peer-to-peer physician appeal (`a = 1.0, r = 1.0, eps = 0.05`) restores prescribing physician `D` any-winner inclusion to `>= 50%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`), relative to `(a = 1.0, r = 0.0)`.
3. **H3 (Rule-Dependent Whole-System 4-Node Recovery)**: Under full AI delegation with peer-to-peer appeal (`a = 1.0, r = 1.0, eps = 0.05`), `XOR` achieves a strictly higher fraction of unique 4-node `{P, D, A, M}` wins than both `AND` and `MAJ`, and achieves `>= 50%` unique 4-node wins among positive-`Phi` states.
4. **H4 (Rule Ordering of Mean Clamped `Phi_4`)**: Across the 75-cell main grid (`eps = 0.05`, 25 `(a, r)` cells per rule), mean clamped whole-system `Phi_4` strictly orders `XOR > AND > MAJ`.
5. **H5 (Monotonic Noise Decay to Zero)**: Across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` on both the lock-in (`a = 1.0, r = 0.0`) and appeal (`a = 1.0, r = 1.0`) anchors, mean clamped `Phi_4` is monotonically non-increasing with `eps` (within `1e-9` numerical tolerance) and reaches `0.0` at `eps = 0.50` for all three rules.
6. **H6 (PyPhi 4.0 Upstream Audit)**: Running the study and targeted diagnostic probes against pinned PyPhi `b78d0e342` without modifying `site-packages/pyphi/` (verified by pre/post SHA-256) reproduces at least 6 distinct upstream PyPhi 4.0 issues with exact `file:line` locations and minimal reproducers logged in `results/pyphi_audit.json`.
