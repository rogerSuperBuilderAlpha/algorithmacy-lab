# Pre-Registered Hypotheses: Algorithmic Child Welfare & Risk-Screening Triad (n = 4)

**Study directory**: `org_frontier/studies/algorithmic_child_welfare_screening_n4/`  
**Branch**: `study/dec18-child-welfare-n4`  
**Pre-registration timestamp**: 2026-12-18 (committed BEFORE running any PyPhi code)  
**Instrument**: Exact IIT 4.0 via unmodified pinned PyPhi (`b78d0e342`) on `/workspace/obgs-venv/bin/python`.

## 1. System Definition (n = 4)

We model a 4-node binary child welfare intake and risk-screening system with nodes:
- `0: F` — **Family** (`1` = engages with / contests the assessment, e.g. discloses, attends, appeals; `0` = withdraws / passive)
- `1: W` — **Caseworker** (`1` = opens / escalates the case for protective action; `0` = screens out / no action)
- `2: A` — **Risk-Scoring Algorithm** (`1` = flags the referral as high risk; `0` = scores low risk)
- `3: J` — **Family Court / Supervisor** (`1` = exercises review, override, or judicial supervision; `0` = passive / no review)

### Parameters
- **Automated screening weight** `a in {0.0, 0.25, 0.50, 0.75, 1.0}`: share of intake screening delegated from direct caseworker–family assessment (`W <-> F`) to the risk-scoring algorithm `A`.
- **Judicial / caseworker override authority** `o in {0.0, 0.25, 0.50, 0.75, 1.0}`: strength of court/supervisor review of family contestation and of the screening decision, and of override enforcement over `W` and `A`.
- **Combination rule** `rule in {AND, XOR, MAJ}`:
  - `AND(u, v) = 1 if (u == 1 and v == 1) else 0` (consensus / veto)
  - `XOR(u, v) = 1 if (u != v) else 0` (parity / synergistic mismatch)
  - `MAJ(u, v, s) = 1 if (u + v + s) >= 2 else 0` (3-input majority with own-state inertia `s` as tie-breaker)
- **Independent channel noise** `eps`: each node's pre-noise activation probability `q_i(state)` is transformed to `(1 - eps) * q_i + eps * (1 - q_i)`, so at `eps = 0.50` every transition probability is exactly `0.50`.

### Pre-Noise Activation Probabilities `q_i(F, W, A, J)`
For every state `(F, W, A, J) in {0, 1}^4`:
1. **Family `F`**:
   `q_F = (1 - a) * W + a * A`
2. **Caseworker `W`**:
   `q_W = (1 - a) * ((1 - o) * F + o * rule(F, J, W)) + a * ((1 - o) * A + o * rule(A, J, W))`
3. **Risk-Scoring Algorithm `A`**:
   `q_A = a * ((1 - o) * W + o * rule(W, J, A))`
   (When `a = 0.0`, `A` is inactive at baseline `0`.)
4. **Family Court / Supervisor `J`**:
   `q_J = o * ((1 - a) * rule(F, W, J) + a * rule(F, A, J))`
   (When `o = 0.0`, `J` is inactive at baseline `0`.)

*(In `AND` and `XOR`, `rule(u, v, s)` depends only on `(u, v)`; in `MAJ`, `rule(u, v, s)` uses the node's own state `s` as the third majority input.)*

### Connectivity and Evaluation
- Connectivity matrix `cm` is the exact structural matrix: `cm[src, dst] = 1` iff flipping `src` changes `P(dst' = 1)` by more than `1e-12` in some context.
- For each cell, all 16 states and all 11 non-singleton subsets (6 dyads, 4 triads, 1 tetrad) are evaluated with exact IIT 4.0 `pyphi` `Subsystem.sia()`.
- **Clamped** `Phi` = `max(0.0, sia.phi)`. The **winner(s)** of a state are the subset(s) attaining the maximum clamped `Phi`, with ties within `1e-9`. States where the maximum clamped `Phi` is `<= 1e-9` are not positive-`Phi` states and are excluded from inclusion denominators.
- **Unique win rate** of a subset = fraction of positive-`Phi` states in which it is the sole winner.
- **Any-winner inclusion** of a node = fraction of positive-`Phi` states in which the node belongs to at least one winning subset.
- **Mean clamped `Phi_4`** of a cell = mean over reachable states of clamped `Phi` of the full 4-node system.

### Experimental Grid
- **Main grid**: 5 x 5 `(a, o)` grid x 3 rules (`AND`, `XOR`, `MAJ`) at `eps = 0.05` = **75 cells**.
- **Noise sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` across 4 anchor regimes — baseline casework `(0.0, 0.0)`, full automated screening lock-in `(1.0, 0.0)`, full automated screening with full override `(1.0, 1.0)`, and hybrid `(0.50, 0.50)` — x 3 rules = **60 cells** (12 overlapping with main grid; 48 unique additional cells).
- **Deterministic anchors**: `eps = 0.0` on the 4 anchor regimes x 3 rules = **12 cells**.
- **Total unique cells**: **135 cells**.

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Automated Screening Lock-In & Family/Court Exclusion)**: At full automated screening with no override (`a = 1.0, o = 0.0, eps = 0.05`), the caseworker–algorithm dyad `{W, A}` uniquely wins 100% of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`), while Family `F` and Court/Supervisor `J` both have `0.0%` any-winner inclusion.
- **H2 (Override Restores Family Inclusion)**: Turning on full judicial/caseworker override (`a = 1.0, o = 1.0, eps = 0.05`) restores Family `F` any-winner inclusion to strictly greater than `50.0%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Rule-Dependent Whole-System 4-Node Integration)**: At full automated screening with full override (`a = 1.0, o = 1.0, eps = 0.05`), synergistic `XOR` achieves a strictly higher unique 4-node `{F, W, A, J}` complex win rate AND strictly higher mean clamped `Phi_4` than both `AND` and `MAJ`, while `MAJ` produces a unique 4-node complex on fewer than `50.0%` of positive-`Phi` states.
- **H4 (Global Rule Ordering on the 5x5 Main Grid)**: Across all 25 `(a, o)` cells of the main grid (`eps = 0.05`, 400 cell-states per rule), mean clamped 4-node `Phi_4` strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay & Finite-Noise Collapse)**: Across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` on all 4 anchor regimes x 3 rules (12 curves), mean clamped `Phi_4` is monotonically non-increasing with `eps` (within `1e-9` numerical tolerance) on every curve and equals `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 Upstream Software-Engineering Audit)**: Running this exact `n = 4` IIT 4.0 study against unmodified pinned PyPhi (`b78d0e342`) reproduces at least 6 distinct upstream PyPhi 4.0 issues — documented with exact `file:line` references, quantitative counts, and minimal reproducers in `results/pyphi_audit.json` — drawn from: negative `sia.phi` values, `cm=None` / `1e-9` ghost-edge slowdowns (`> 2x`) and `Phi` drift, `sbn2sbs -> sbs2sbn` round-trip drift injecting false edges into `infer_cm()`, `maximal_complex()` singletons or relabeling tie-break flips, `ExplicitTPM.conditionally_independent()` `ValueError`, `NullPhiStructure` missing `.node_indices`, `StateUnreachableError` pickle message doubling, and lossy `jsonify` warnings.

## 3. Pre-Registered Controls (C1–C3)

- **C1 (Decoupled Node Control)**: At `(a = 0.0, o = 0.0, eps = 0.05)`, `A` and `J` have zero incoming and zero outgoing edges in `cm`, achieve `0.0%` any-winner inclusion across all 16 states and all 3 rules, and `{F, W}` uniquely wins `100.0%` of positive-`Phi` states (16/16 positive states).
- **C2 (Node Relabeling Invariance Control)**: Reversing the node order `(F, W, A, J) -> (J, A, W, F)` at `(a = 0.50, o = 0.50, eps = 0.05)` and `(a = 1.0, o = 1.0, eps = 0.05)` across all 3 rules (96 states x 11 subsets) preserves exact maximum clamped `Phi` (`max |Delta Phi_max| < 1e-6`) and the exact set of tied winning subsets (mapped back under the permutation).
- **C3 (Noise Collapse Control)**: At `eps = 0.50` across all 4 anchor regimes and all 3 rules (12 cells, 192 cell-states), every state has clamped `Phi_4 == 0.0` and maximum complex clamped `Phi == 0.0`.

Verdicts will be reported exactly as computed against these criteria; refutations will be reported as refutations, and hypotheses will not be revised after results are observed.
