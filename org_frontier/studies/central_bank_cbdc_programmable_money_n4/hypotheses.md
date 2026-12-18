# central_bank_cbdc_programmable_money_n4 — Pre-Registered Hypotheses

**Registered before running any experiment.**

## Question

In a two-tier monetary system, households `H` hold deposits at commercial banks `B`, and banks settle with each other and with the central bank `C`. A retail CBDC with programmable payment rules puts a Programmable Payment Ledger `L` directly between the household and the central bank. Does direct central-bank programmability / retail disintermediation (`d`) push commercial banks `B` out of the system's maximal integrated complex, and if so does the surviving core collapse into `{L, C}` monetary control or into `{H, L}` payment rails? Does two-tier commercial-bank credit-intermediation coupling (`c`) keep the 4-node `{H, B, L, C}` system integrated, or does it only keep `B` inside smaller bank-centred complexes?

## Model (Fixed)

Four binary nodes `(H, B, L, C)` (indices `0, 1, 2, 3`):

- `H` (0): **Household** (retail money user)
- `B` (1): **Commercial Bank** (deposit-taking credit intermediary)
- `L` (2): **Programmable Payment Ledger** (CBDC / settlement ledger carrying programmable rules)
- `C` (3): **Central Bank** (monetary authority)

Two design parameters:

- `d` in `[0, 1]`: **direct central-bank programmability / retail disintermediation** — strength of the direct household–ledger–central-bank channel that bypasses the commercial bank.
- `c` in `[0, 1]`: **commercial-bank credit-intermediation coupling** — strength with which the commercial bank reads the household and writes into the ledger and the central bank.

For each update rule `rule in {AND, XOR, MAJ}`, `d`, `c`, and symmetric execution noise `eps`:

1. **Update rule `f(x, y, z)`** evaluated on a node's two inputs and the node itself:
   - `AND`: `x & y & z`
   - `XOR`: `x ^ y ^ z`
   - `MAJ`: `1 if (x + y + z) >= 2 else 0`
2. **Household `H`** (reads Commercial Bank `B` in the two-tier system; reads Ledger `L` and Central Bank `C` directly under retail CBDC):
   `p_raw(H' = 1) = (1 - d) * f(B, B, H) + d * f(L, C, H)`
3. **Commercial Bank `B`** (intermediates household deposits and ledger settlement when coupled; self-memory only when decoupled):
   `p_raw(B' = 1) = c * f(H, L, B) + (1 - c) * B`
4. **Programmable Payment Ledger `L`** (records bank settlement with the central bank in the two-tier system; executes household payments under central-bank rules under direct programmability):
   `p_raw(L' = 1) = (1 - d) * [c * f(B, C, L) + (1 - c) * f(C, C, L)] + d * f(H, C, L)`
5. **Central Bank `C`** (reads Commercial Bank `B` and Ledger `L` in the two-tier system; under direct programmability reads the ledger alone unless the bank remains coupled):
   `p_raw(C' = 1) = (1 - d) * f(B, L, C) + d * [c * f(B, L, C) + (1 - c) * L]`
6. **Symmetric execution noise `eps`** applied independently to every node `i`:
   `p(x_i' = 1) = (1 - eps) * p_raw_i + eps * (1 - p_raw_i)`

Exact connectivity matrix `cm` is inferred from the exact functional dependence of each node's TPM (`cm[i, j] = 1` iff node `j`'s conditional probability depends on node `i`, tolerance `1e-12`).

### Design Grid

- **Main grid**: `eps = 0.05`, `d in {0.0, 0.25, 0.5, 0.75, 1.0}` x `c in {0.0, 0.25, 0.5, 0.75, 1.0}` x `3 rules = 75 cells`.
- **Noise sweep**: `eps in {0.01, 0.15, 0.30, 0.50}` at `(d, c) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` x `3 rules = 60 cells`.
- **Deterministic anchor**: `eps = 0.0` at the same 5 `(d, c)` corners x `3 rules = 15 cells`.
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia` (PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed) on all 16 states and all 11 candidate subsystems of size `>= 2` per cell. For every reachable state, the maximal complex is the subsystem with the largest `max(0, sia.phi)`; ties within `1e-9` are tracked explicitly. Reported per cell: unique 4-node win rate, any 4-node win rate, inclusion rate of each node `H`, `B`, `L`, `C` in any maximal complex, share of positive states whose maximal complexes all lie inside `{H, L, C}` (exclude `B`), share whose unique winner is `{L, C}`, share whose unique winner is `{H, L}`, and mean `max(0, Phi_4)`. Rates are over reachable states unless stated.

### Controls

- **C1 (B-decoupled control)**: Set `B`'s TPM to constant `0.5` and marginalize `B` out of `H`'s, `L`'s and `C`'s inputs at `(d = 0.0, c = 1.0, eps = 0.05)` across all 3 rules. Must yield `0.0%` `B` inclusion and `Phi_4 = 0` on all states.
- **C2 (Node-relabeling invariance on untied positive states)**: Permute node indices `(H, B, L, C) -> (C, L, B, H)` at `(d = 0.5, c = 0.5, eps = 0.05)` across all 3 rules. All states with `sia.phi > 0` and no cause/effect `system_state` tie must match to `<= 1e-12`; discrepancies elsewhere are logged in the PyPhi audit.
- **C3 (High-noise collapse at eps = 0.50)**: At `eps = 0.50` and `(d, c) in {(0, 0), (1, 0), (0, 1), (1, 1)}` across all 3 rules, every TPM entry is `0.5`, so `Phi = 0` for every subsystem and the share of states with any positive maximal complex must be `0.0%`.

## Pre-Registered Falsifiable Hypotheses

- **H1 (Full direct programmability without bank coupling excludes the commercial bank and collapses into {L, C} control rather than {H, L} rails)**: At `(d = 1.0, c = 0.0), eps = 0.05`, for each rule, `B` inclusion is `0.0%`, and among unique-winner positive states the `{L, C}` unique win rate is strictly greater than the `{H, L}` unique win rate.
- **H2 (Threshold in d for commercial-bank expulsion at low coupling)**: At `c = 0.0, eps = 0.05`, for each rule, `B` inclusion is `> 0` at `d = 0.0` and falls monotonically (non-increasing) in `d`, reaching `0.0%` at `d = 1.0`.
- **H3 (Two-tier bank coupling sustains 4-node integration)**: At `c = 1.0, eps = 0.05`, for each rule, the unique 4-node `{H, B, L, C}` win rate is `> 0` at both `d = 0.0` and `d = 1.0`, and is strictly greater than at `c = 0.0` for the same `d`.
- **H4 (Rule ordering)**: Across the 25 main cells per rule (`eps = 0.05`), mean `max(0, Phi_4)` strictly orders `XOR > AND > MAJ`.
- **H5 (Noise monotonicity)**: For each rule and each corner `(d, c) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}`, mean `max(0, Phi_4)` is non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` (15 sequences).
- **H6 (PyPhi 4.0 upstream audit)**: Running the study and targeted probes surfaces at least 3 distinct, empirically reproducible PyPhi 4.0 upstream issues (e.g., negative `sia.phi` / relabeling non-invariance, `Network(tpm, cm=None)` all-ones slowdown, `maximal_complex()` tie-dropping or `NullPhiStructure`, `infer_edge` ghost-edge slowdown, `PRECISION` sensitivity), each documented with exact source file/line numbers and minimal reproducers in `results/pyphi_audit.json`.

Every number in `FINDINGS.md` and the Substack post will trace directly to `study.py` output. Refutations will be reported plainly.
