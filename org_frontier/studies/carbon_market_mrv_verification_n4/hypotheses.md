# carbon_market_mrv_verification_n4 — Pre-Registered Hypotheses

**Registered before running any experiment.**

## Question

In algorithmic carbon-offset MRV (Monitoring, Reporting, Verification), a Satellite/AI MRV Oracle `M` reports on a Project Developer `D`, and a Carbon Registry `R` issues credits from those reports to a Corporate Buyer `B`. When the registry increasingly trusts and rubber-stamps the automated oracle (`a`), do MRV registries collapse into `{M, R}` paper-credit loops that exclude physical project reality `D` and buyer accountability `B`? Does an independent buyer-developer ground-truth audit (`g`) restore a 4-node `{D, M, R, B}` complex, or does it split the system into a real-world pair `{D, B}` versus a paper pair `{M, R}`?

## Model (Fixed)

Four binary nodes `(D, M, R, B)` (indices `0, 1, 2, 3`):

- `D` (0): **Project Developer** (physical project reality)
- `M` (1): **Satellite/AI MRV Oracle**
- `R` (2): **Carbon Registry**
- `B` (3): **Corporate Buyer**

Two design parameters:

- `a` in `[0, 1]`: **automated oracle-trust / rubber-stamping** — strength with which the oracle reports the registry's booked credits instead of the project, and the registry books the oracle report without checking the project.
- `g` in `[0, 1]`: **independent buyer-developer ground-truth audit** — strength of the direct audit channel `D <-> B`.

For each update rule `rule in {AND, XOR, MAJ}`, `a`, `g`, and symmetric execution noise `eps`:

1. **Update rule `f(x, y, z)`**:
   - `AND`: `x & y & z`
   - `XOR`: `x ^ y ^ z`
   - `MAJ`: `1 if (x + y + z) >= 2 else 0`
2. **Project Developer `D`** (keeps its own state; responds to the buyer only through the audit):
   `p_raw(D' = 1) = (1 - g) * D + g * f(B, B, D)`
3. **MRV Oracle `M`** (monitors `D`; under rubber-stamping reports the registry `R`):
   `p_raw(M' = 1) = (1 - a) * f(D, D, M) + a * R`
4. **Carbon Registry `R`** (books the oracle `M`, checking `D` when not rubber-stamping):
   `p_raw(R' = 1) = (1 - a) * f(M, D, R) + a * f(M, M, R)`
5. **Corporate Buyer `B`** (reads the registry `R`; under audit also reads `D`):
   `p_raw(B' = 1) = (1 - g) * f(R, R, B) + g * f(D, R, B)`
6. **Symmetric execution noise `eps`** applied independently to every node `i`:
   `p(x_i' = 1) = (1 - eps) * p_raw_i + eps * (1 - p_raw_i)`

Exact connectivity matrix `cm` is inferred from the exact functional dependence of each node's TPM (`cm[i, j] = 1` iff node `j`'s conditional probability depends on node `i`, tolerance `1e-12`).

### Design Grid

- **Main grid**: `eps = 0.05`, `a in {0.0, 0.25, 0.5, 0.75, 1.0}` x `g in {0.0, 0.25, 0.5, 0.75, 1.0}` x `3 rules = 75 cells`.
- **Noise sweep**: `eps in {0.01, 0.15, 0.30, 0.50}` at `(a, g) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` x `3 rules = 60 cells` (`eps = 0.05` at the same corners comes from the main grid).
- **Deterministic anchor**: `eps = 0.0` at the same 5 corners x `3 rules = 15 cells`.
- **Control cells**: `C1` developer-decoupled (3 cells).

### Measurement

For each reachable state, every subsystem of size >= 2 (11 subsystems) is scored with exact IIT-4.0 `pyphi.new_big_phi.sia`, using `max(0, sia.phi)`. The maximal complex is the subsystem with the highest score; ties within `1e-9` are tracked. Rates are over reachable states unless stated otherwise. "Inclusion" of a node is the share of reachable states on which the node belongs to at least one maximal complex.

## Controls

- **C1 (Developer-decoupled)**: `D` is made independent of every node (its output is `0.5`) and every other node's dependence on `D` is marginalized out, at `(a = 0, g = 0.5, eps = 0.05)`: `D` inclusion is `0%` and `Phi_4 = 0` in all 3 rules.
- **C2 (Node-relabeling invariance)**: relabeling `(D, M, R, B) -> (B, R, M, D)` at `(a = 0.5, g = 0.5, eps = 0.05)` leaves `sia.phi` of the 4-node subsystem unchanged (tolerance `1e-12`) on every untied positive state.
- **C3 (High-noise collapse)**: at `eps = 0.50`, across the 4 corners `(a, g) in {(0, 0), (1, 0), (0, 1), (1, 1)}` x 3 rules (12 cells), no state has positive integration.

## Hypotheses

- **H1 (Paper-credit loop exclusion)**: At `a = 1.0, g = 0.0, eps = 0.05`, for each rule, `D` inclusion is `0.0%`, `B` inclusion is `0.0%`, and the unique winner is `{M, R}` on 100% of reachable states.
- **H2 (Sharp rubber-stamping threshold)**: At `g = 0.0, eps = 0.05`, for each rule, `D` inclusion is `> 0` at `a = 0.0` and falls to `0.0%` at some `a > 0`, staying `0.0%` thereafter.
- **H3 (Ground-truth audit restores 4-node integration rather than splitting into {D, B} vs {M, R})**: At `a = 1.0, eps = 0.05`, for each rule, `D` inclusion at `g = 1.0` is strictly greater than at `g = 0.0`, and the unique 4-node `{D, M, R, B}` win rate at `g = 1.0` is strictly greater than the combined unique `{D, B}` win rate there.
- **H4 (XOR integrates the four nodes more than AND/MAJ)**: Across the main grid (`eps = 0.05`), mean `max(0, Phi_4)` strictly orders `XOR > AND` and `XOR > MAJ`.
- **H5 (Noise monotonicity)**: For each rule and each of the 5 corners, mean `max(0, Phi_4)` is non-increasing along `eps = 0.01, 0.05, 0.15, 0.30, 0.50` (tolerance `1e-9`) and equals `0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 upstream audit)**: Running the study and targeted probes surfaces at least 3 distinct, empirically reproducible PyPhi 4.0 upstream issues, each documented with exact source file/line numbers and minimal reproducers in `results/pyphi_audit.json`.

Every number in `FINDINGS.md` and the Substack post will trace directly to `study.py` output. Refutations will be reported plainly.
