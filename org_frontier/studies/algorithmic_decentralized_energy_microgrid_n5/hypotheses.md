# Pre-Registered Hypotheses: Peer-to-Peer Community Microgrid Trading Consortium (n = 5)

**Study slug**: `algorithmic_decentralized_energy_microgrid_n5`  
**Branch**: `study/dec18-microgrid-peer-n5`  
**Date**: 2026-12-18  
**Pre-registration status**: Committed and pushed before running any PyPhi experiments.

## 1. Domain & Exact n = 5 Model

We model a 5-node peer-to-peer (P2P) community microgrid trading consortium with exact mirror symmetry between two prosumers (`P1 <-> P2`):

| Index | Node | Role |
|---:|---|---|
| 0 | `P1` | Prosumer 1 (rooftop solar + local load/bidder) |
| 1 | `P2` | Prosumer 2 (mirror-symmetric peer to `P1`) |
| 2 | `M` | Local Market-Clearing Algorithm (automated dispatch & price-clearing engine) |
| 3 | `S` | Shared Community Storage (community battery bank & inverter controller) |
| 4 | `U` | Distribution Utility Regulator (grid-code compliance & feeder-voltage oversight) |

### Logic Rules
For a non-empty tuple of binary inputs `xs`:
- `AND(xs)` = `1` iff all inputs are `1`, else `0`.
- `XOR(xs)` = `sum(xs) mod 2`.
- `MAJ(xs)` = `1` iff `2 * sum(xs) >= len(xs)` (inclusive majority: `>=1/2`, `>=2/3`, `>=2/4`), else `0`.

For any deterministic target `y in {0, 1}` and base noise `eps`, let `noisy(y, eps) = (1 - eps) if y == 1 else eps`.

### Update Equations (exact state-by-node TPM, 32 x 5, PyPhi little-endian state indexing)
Given state `x = (p1, p2, m_s, s_s, u) in {0, 1}^5`, market-clearing opacity `m in {0.0, 0.5, 1.0}`, and bilateral peer-to-peer trading `b in {0.0, 0.5, 1.0}`:

- `P(P1' = 1 | x) = (1 - b) * noisy(rule(m_s, s_s), eps) + b * noisy(p2, eps)`
- `P(P2' = 1 | x) = (1 - b) * noisy(rule(m_s, s_s), eps) + b * noisy(p1, eps)`
- `P(M'  = 1 | x) = (1 - m) * noisy(rule(p1, p2, s_s, u), eps) + m * noisy(s_s, eps)`
- `P(S'  = 1 | x) = (1 - m) * noisy(rule(p1, p2, m_s), eps) + m * noisy(m_s, eps)`
- `P(U'  = 1 | x) = (1 - m) * noisy(rule(m_s, s_s), eps) + m * noisy(u, eps)`

Explicit connectivity matrices `cm` (5 x 5 binary) encode the exact non-zero causal dependencies for each `(m, b)` cell (i.e., `cm[i, j] = 1` iff node `j`'s conditional probability depends on node `i` at that `(m, b)` parameter point).

### Experimental Grid (39 exact n = 5 systems)
- **Main sweep (27 systems)**: `m in {0.0, 0.5, 1.0}` x `b in {0.0, 0.5, 1.0}` x `rule in {AND, XOR, MAJ}` at `eps = 0.05`.
- **C1 (U-decoupled control, 6 systems)**: `(m, b) in {(0.0, 0.0), (0.5, 0.5)}` x `{AND, XOR, MAJ}` at `eps = 0.05`, where `U` is causally decoupled (`M` reads `rule(p1, p2, s_s)` without `u`, and `U' = noisy(u, eps)` independent of `P1, P2, M, S`).
- **C3 (eps = 0.50 collapse control, 6 systems)**: `(m, b) in {(0.0, 0.0), (0.5, 0.5)}` x `{AND, XOR, MAJ}` at `eps = 0.50`.

### Exact IIT-4.0 Instrument
- Python environment: `/workspace/obgs-venv/bin/python`, PyPhi pinned at `b78d0e342` (`pyphi 1.2.1.dev1470+gb78d0e342`).
- `site-packages/pyphi/` is never modified (verified by SHA-256 over all 77 `pyphi/**/*.py` files before and after).
- Unused `graphillion` stub in site-packages is disclosed (whole-system `sia` does not call `graphillion`).
- For every system and every state `s in {0, ..., 31}`, we compute exact whole-system `sia` (`Phi_5`, clamped at `max(0.0, sia.phi)` for reported clamped `Phi`, while retaining raw signed `sia.phi` for symmetry and audit diagnostics) and exact winning complex(es) across all candidate multi-node subsets (`|S| >= 2`, recording exact ties within `1e-9`).

## 2. Controls

- **C1 (U-decoupled control)**: Across all 6 `U`-decoupled systems (192 states), clamped whole-system `Phi_5 == 0.0` on `100%` of states, and `U` has `0.0%` inclusion in any multi-node winning complex.
- **C2 (Exact P1 <-> P2 mirror-symmetry invariance check)**: Every main network's TPM and `cm` are strictly invariant under swapping `P1 <-> P2` (`max |TPM(x) - TPM(swap(x))| == 0.0` and `cm == swap(cm)`). All exact `sia.phi` symmetry deviations (both positive and negative `sia.phi`) and `maximal_complex()` tie-break asymmetries across mirror-image states are explicitly logged.
- **C3 (eps = 0.50 collapse control)**: Across all 6 `eps = 0.50` systems (192 states), maximum `Phi` across the 5-node system and all candidate multi-node subsets is `0.0` (`0` positive states).

## 3. Pre-Registered Falsifiable Hypotheses (H1–H6)

- **H1 (Opaque Market-Storage Capture)**: At full market-clearing opacity with no bilateral P2P trading `(m = 1.0, b = 0.0)`, the algorithmic-storage core `{M, S}` is the unique winning complex on `100%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`), while `P1`, `P2`, and `U` each have `0.0%` winning-complex inclusion.
- **H2 (Bilateral Peer-to-Peer Bypass Dyad under Opacity)**: At full market opacity `(m = 1.0)`, enabling full bilateral P2P trading `(b = 1.0)` yields `0.0%` unique 5-node winning complexes across all three rules, restores prosumer inclusion (`> 0%` for both `P1` and `P2` across all three rules) via a `{P1, P2}` bypass dyad that wins or ties for the winning complex on `>= 50%` of positive-`Phi` states across all three rules, and leaves `U` at `0.0%` inclusion.
- **H3 (Intermediate P2P Split vs. Consortium Re-integration)**: At intermediate market opacity `(m = 0.5)`, raising bilateral P2P trading from `b = 0.0` to `b = 1.0` strictly decreases mean clamped whole-system `Phi_5` across all three rules (`AND`, `XOR`, `MAJ`) and produces `0.0%` unique 5-node winning complexes at `(m = 0.5, b = 1.0)` across all three rules.
- **H4 (Logic-Rule Ordering of Whole-System Integration)**: Across the 27 main cells (`eps = 0.05`), mean clamped whole-system `Phi_5` strictly orders `XOR > AND > MAJ`.
- **H5 (Utility Regulator Exclusion under Opacity)**: Utility regulator `U` winning-complex inclusion is strictly positive (`> 0%`) at the transparent baseline `(m = 0.0, b = 0.0)` under at least two of the three rules, and drops to `0.0%` at `m = 1.0` for every `b in {0.0, 0.5, 1.0}` and every rule.
- **H6 (PyPhi 4.0 Upstream Audit)**: Running the PyPhi 4.0 audit suite against this study's `n = 5` microgrid networks reproduces at least 4 distinct, empirically grounded upstream PyPhi 4.0 issues—documented with exact `file:line`, minimal reproducers, and measured numerical/runtime impact in `results/pyphi_audit.json`—covering mirror-symmetry / tie-breaking behavior, `cm=None` vs explicit `cm` behavior, `PRECISION = 6` vs `13` stability, `sbn2sbs -> sbs2sbn` round-trip `infer_cm()` sensitivity, and `maximal_complex()` singleton / relabeling behavior.
