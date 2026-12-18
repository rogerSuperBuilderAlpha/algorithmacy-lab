# Pre-Registered Hypotheses — Algorithmic Content Moderation & Independent Oversight Board Triad (n = 4)

- **Study directory:** `org_frontier/studies/algorithmic_social_content_moderation_appeals_n4/`
- **Branch:** `study/dec18-content-moderation-n4` (off `contrib`)
- **Pre-registration date:** 2026-12-18 (committed alone prior to any PyPhi execution)
- **Instrument:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` in `/workspace/obgs-venv/bin/python` (pinned PyPhi commit `b78d0e342`; 77 `pyphi/**/*.py` files hashed before and after runs, zero on-disk modifications).

## System Architecture (n = 4)

Four binary actors indexed `0..3`:
- `0` (`C`): **Creator** — produces content, responds to community moderation and automated takedowns, and files appeals to the oversight board.
- `1` (`M`): **Community / Human Moderator** — coordinates directly with creators, escalates borderline cases, and executes oversight board reversal directives.
- `2` (`A`): **Automated Classifier** — executes automated takedowns with weight `a`, exchanges enforcement/policy telemetry with the oversight board, and receives human moderator recalibration under oversight reversal `r`.
- `3` (`B`): **Independent Oversight Board** — audits automated takedown logs, adjudicates creator appeals, and issues binding reversal directives with weight `r`.

### Transition Probability Matrix (State-by-Node)

For local multi-input rule `rule in {AND, XOR, MAJ}` on two binary inputs `(u, v)`:
- `AND(u, v) = 1.0 if (u == 1 and v == 1) else 0.0`
- `XOR(u, v) = 1.0 if (u != v) else 0.0`
- `MAJ(u, v) = 0.5 * (u + v)` (symmetric vote-average majority on two binary inputs)

For automated takedown weight `a in {0.0, 0.25, 0.5, 0.75, 1.0}` and oversight reversal weight `r in {0.0, 0.25, 0.5, 0.75, 1.0}`, the noiseless next-state activation probabilities are:
- `p_C(x) = (1 - a) * M + a * ((1 - r) * A + r * rule(A, M))`
- `p_M(x) = (1 - a) * ((1 - r) * C + r * rule(C, B)) + a * ((1 - r) * 0.5 + r * rule(A, B))`
- `p_A(x) = (1 - a) * 0.5 + a * ((1 - r) * B + r * rule(B, M))`
- `p_B(x) = (1 - a) * ((1 - r) * 0.5 + r * rule(C, M)) + a * ((1 - r) * A + r * rule(A, C))`

With symmetric bit-flip noise `eps`, the state-by-node TPM is:
`P(x_i' = 1 | x) = (1 - 2 * eps) * p_i(x) + eps`.

Exact connectivity matrix `cm` is derived analytically from non-constant dependence of `P(x_i' = 1 | x)` on each input `x_j`, and passed explicitly to `pyphi.Network(tpm, cm=cm, node_labels=('C', 'M', 'A', 'B'))`.

## Experimental Grid

1. **Main grid (75 cells):** `a in {0.0, 0.25, 0.5, 0.75, 1.0}` x `r in {0.0, 0.25, 0.5, 0.75, 1.0}` x `rule in {AND, XOR, MAJ}` at `eps = 0.05`.
2. **Noise sweep (24 additional cells; 30 total with `eps = 0.05` overlap):** `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at two anchor points `(a = 1.0, r = 1.0)` and `(a = 0.5, r = 0.5)` across all 3 rules.
3. **Deterministic corners (12 additional cells):** `eps = 0.0` at the four corners `(0.0, 0.0)`, `(0.0, 1.0)`, `(1.0, 0.0)`, `(1.0, 1.0)` across all 3 rules.

In every cell, exact `pyphi.new_big_phi.sia()` is evaluated across all **11 multi-node subsystems** (6 pairs, 4 triads, 1 full 4-node system) x **16 binary states** = **176 exact `sia` calls per cell**. For each state, the winning complex is the multi-node subsystem(s) achieving maximal clamped `Phi = max(0, sia.phi)` within `1e-9` (states with max `Phi <= 1e-12` have no positive complex). Actor inclusion rates and unique winning-complex rates are computed over all positive-complex states (and reported alongside all-16-state counts).

## Pre-Registered Hypotheses (H1–H6)

- **H1 (Automated Takedown Expulsion without Oversight Reversal):** At `(a = 1.0, r = 0.0)` (`eps = 0.05`), the automated classifier–board dyad `{A, B}` uniquely wins `100.0%` (`16/16`) of states across all three rules (`AND`, `XOR`, `MAJ`), expelling both Creator `C` (`0.0%` inclusion) and Human Moderator `M` (`0.0%` inclusion), with `mean Phi_4 = 0.0` bits.
- **H2 (Oversight Reversal Recovery & 4-Node Integration):** At `(a = 1.0, r = 1.0)` (`eps = 0.05`), full oversight reversal restores both Creator `C` and Human Moderator `M` to `>= 50.0%` inclusion across all three rules (`AND`, `XOR`, `MAJ`), and achieves positive unique 4-node `{C, M, A, B}` wins (`> 0%`) under both `XOR` and `AND`.
- **H3 (Zero-Automation Baseline & Human–Oversight Triad):** At `(a = 0.0, r = 0.0)` (`eps = 0.05`), `{C, M}` uniquely wins `100.0%` (`16/16`) of states across all three rules (`A = B = 0.0%`). At `(a = 0.0, r = 1.0)` (`eps = 0.05`), Automated Classifier `A` remains at `0.0%` inclusion across all three rules while `{C, M, B}` achieves `>= 50.0%` unique 3-node complex wins under `XOR` and `AND`.
- **H4 (Rule Ordering of 4-Node Integration):** Across the 75-cell main grid (`eps = 0.05`), mean clamped 4-node integrated information `Phi_4` strictly orders `XOR > AND > MAJ`, and `XOR` achieves the highest single-cell `mean Phi_4`.
- **H5 (Monotonic Noise Decay & Zero-Oversight Expulsion Transect):** Along `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at both `(1.0, 1.0)` and `(0.5, 0.5)`, mean clamped `Phi_4` is monotonically non-increasing and reaches `0.0` at `eps = 0.50` in all 6 curves; and along `r = 0.0` (`eps = 0.05`), Creator `C` inclusion is monotonically non-increasing in `a` across all 3 rules.
- **H6 (Standing PyPhi 4.0 Upstream Audit):** Running exact IIT 4.0 on this study reproduces at least 6 concrete upstream PyPhi 4.0 (`b78d0e342`) issues with exact `file:line` references and minimal reproducers logged to `results/pyphi_audit.json`, probing: negative raw `sia.phi`, `sbn2sbs -> sbs2sbn` round-trip drift mutating `infer_cm()`, `cm=None` slowdown/drift, `1e-9` ghost-edge slowdown, `NullPhiStructure` missing `.node_indices`, `maximal_complex()` singletons and relabeling tie-flips, `conditionally_independent()` `ValueError`, and `StateUnreachableError` pickle message doubling.

## Controls (C1–C3)

- **C1 (Decoupled Null Network):** All-0.5 TPM yields `sia.phi == 0.0` across all `11 x 16 = 176` subsystem-state evaluations.
- **C2 (Node-Relabeling Invariance):** Reversing node order `(C, M, A, B) -> (B, A, M, C)` on anchor cells `(0.5, 0.5)` and `(1.0, 1.0)` across all 3 rules (`eps = 0.05`, `96` full-system states) preserves clamped `Phi_4` within `1e-9` (any raw `sia.phi` or winner-set asymmetry is logged as a PyPhi upstream audit finding).
- **C3 (Noise-Floor Collapse at `eps = 0.50`):** At `eps = 0.50` on `(1.0, 1.0)` and `(0.5, 0.5)` across all 3 rules, `Phi == 0.0` across all `6 x 11 x 16 = 1,056` evaluations.
