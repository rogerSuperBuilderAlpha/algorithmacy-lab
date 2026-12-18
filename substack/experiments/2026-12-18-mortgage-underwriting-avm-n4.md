# When the Valuation Engine Takes Over: Mortgage Underwriting, Manual Exceptions, and Causal Expulsion in IIT 4.0

**Study:** [`org_frontier/studies/algorithmic_mortgage_underwriting_appraisal_n4/`](../../org_frontier/studies/algorithmic_mortgage_underwriting_appraisal_n4/)  
**Date:** 2026-12-18

---

When a mortgage lender replaces human appraisal and manual underwriting with an Automated Valuation Model (AVM) and an Automated Underwriting System (AUS) wired directly to secondary-market GSE rules, who is still inside the decision?

We modeled this four-party system — **Homebuyer (`B`)**, **Loan Officer (`L`)**, **AVM/AUS Engine (`A`)**, and **Secondary-Market GSE/Regulator (`G`)** — as an exact 4-node discrete-time network and evaluated every multi-node subsystem across all 16 states using exact IIT 4.0 `pyphi.new_big_phi.sia()` (`100` unique sweep cells, `21,667` exact `sia` calls).

## 1. Halfway Automation Already Expels Both Human Parties

We swept automation weight `a` from `0.0` (pure human origination) to `1.0` (full AVM/AUS gating) and manual underwriting exception authority `m` from `0.0` (no override) to `1.0` (full human exception feedback) across three coordination rules (`AND`, `XOR`, `MAJ`) at noise `eps = 0.05`.

Without manual exception authority (`m = 0.0`), the human pair `{B, L}` uniquely forms the maximal complex in `100.0%` of states at `a = 0.0` and `a = 0.25`. At `a = 0.50`, the system snaps abruptly: across all three rules (`AND`, `XOR`, `MAJ`), the automated-GSE loop `{A, G}` takes `16/16` (`100.0%`) of states, expelling both the homebuyer (`B = 0.0%`) and the loan officer (`L = 0.0%`) to passive downstream roles.

## 2. Why "Adding a Manual Exception Button" Is Not Enough

Our pre-registered hypothesis **H2** predicted that restoring full manual underwriting exception authority (`a = 1.0, m = 1.0`) would bring both `B` and `L` back above `50%` inclusion across all three rules. **H2 was refuted.**

- **`XOR` (sensitive, non-redundant feedback):** Full manual exception restores `B = 100.0%` and `L = 100.0%`, and forms a unique 4-node complex `{B, L, A, G}` in `100.0%` (`8/8`) of positive states (`mean Φ_4 = 0.625054` bits).
- **`MAJ` (redundant 3-input majority voting):** `B` and `L` both recover to `70.0%`, yet whole-system 4-node integration reaches only `10.0%` (`mean Φ_4 = 0.039702` bits) as coordination fragments into competing dyads (`{B, L}`, `{A, G}`) and triads (`{B, L, A}`).
- **`AND` (strict conjunctive gating):** `15/16` states collapse to zero `Φ`; the lone positive state splits into a tie that leaves Homebuyer `B` at just `33.33%` (`L = 66.67%`, `0.0%` unique 4-node wins, `mean Φ_4 = 0.094279` bits).

Across the full 75-cell main grid, mean clamped 4-node integration strictly ordered `XOR (0.066445) > AND (0.018037) > MAJ (0.005241)` bits, and all four noise-sweep curves decayed monotonically to exact `0.0` at `eps = 0.50`.

## 3. What Our Relabeling Control Caught Inside PyPhi 4.0

Alongside `8/8` reproduced PyPhi 4.0 diagnostics (`2,270` negative `sia.phi` calls down to `-1.541562` bits; `sbn2sbs -> sbs2sbn` mutating `75/75` networks with `399` false edges in `infer_cm()`; `cm=None` `20.99x` slowdown; `1e-9` ghost-edge `22.06x` slowdown; `NullPhiStructure` missing `.node_indices`; `19/96` `maximal_complex()` singletons; `conditionally_independent()` `ValueError`; `StateUnreachableError` pickle doubling; `32/63` asymmetric `_cut_matrices(4, symmetric=True)`), our node-relabeling control (**C2**) caught a sharp upstream defect on `MAJ (a = 1.0, m = 1.0)`:

Simply reversing node labels `(B, L, A, G) -> (G, A, L, B)` caused the exact same physical 2-node subsystem `{A, G}` on state `(1, 0, 1, 0)` to jump from `-0.023924` bits to `+0.436268` bits (`|ΔΦ| = 0.460192` bits), overturning the invariant 4-node complex `{B, L, A, G}` (`0.317614` bits). All 77 PyPhi `.py` files on disk remained untouched (`SHA-256 = 54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471`).
