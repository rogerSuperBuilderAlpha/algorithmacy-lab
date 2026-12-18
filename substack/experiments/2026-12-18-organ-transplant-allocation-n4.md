# When an allocation algorithm decides who gets the organ, a clinical exception brings the patient and surgeon back—but often by going around the algorithm

**Study:** [`org_frontier/studies/algorithmic_organ_transplant_allocation_n4/`](../../org_frontier/studies/algorithmic_organ_transplant_allocation_n4/)  
**Date:** 2026-12-18

Organ transplant programs increasingly let an allocation algorithm rank candidates and match them to donated organs held in a procurement registry. The usual safeguard is a clinical exception: the surgeon or transplant committee can appeal the algorithmic ranking on behalf of a patient whose condition the score does not capture.

We modeled this four-party system—Transplant Patient (`P`), Surgeon/Committee (`S`), Allocation Algorithm (`A`), and Organ Procurement Registry (`R`)—with exact Integrated Information Theory 4.0 (`pyphi.new_big_phi.sia()`) across `148` unique networks and `24,914` exact `sia` evaluations. We swept allocation automation `a` from `0` to `1`, clinical exception override `e` from `0` to `1`, and three decision rules: strict conjunction (`AND`), discrepancy-sensitive (`XOR`), and averaged majority (`MAJ`).

## What happened

1. **Full automation cuts out the patient and surgeon all at once.** With no clinical exception (`e = 0`), the clinical pair `{P, S}` wins the main complex in `100.0%` (`16/16` states) at `a = 0.0` and `a = 0.25`. At `a = 0.50`, the winner switches completely to the algorithm–registry pair `{A, R}` (`16/16`), and both `P` and `S` drop to `0.0%` under all three rules.

2. **A clinical exception brings the patient and surgeon back, depending on the rule.** Under full automation plus full exception (`a = 1.0, e = 1.0, eps = 0.05`), `P` and `S` are each included above `50%` under every rule: `100.0%` under `XOR`, `75.0%` under `AND` (over `10` positive-`Phi` states), and `62.5%` under `MAJ`.

3. **Only the discrepancy-sensitive rule ties all four parties together.** Under `XOR`, the four-party complex `{P, S, A, R}` uniquely wins `16/16` (`100.0%`) states, with mean `Phi_4 = 1.508465` bits. Under `AND` (`0.067970` bits) and `MAJ` (`0.020984` bits), it wins **`0/16` (`0.0%`)**. Instead, the exception forms a patient–committee–registry loop `{P, S, R}` (`7/16` under `AND`, `10/16` under `MAJ`) that leaves the algorithm `A` out, competing with `{A, R}` (`2/16` under `AND`, `6/16` under `MAJ`).

4. **Rule ordering, noise, and controls behave as predicted.** Across the 75-cell main grid, mean whole-system `Phi_4` orders `XOR (0.105181) > AND (0.012314) > MAJ (0.007490)` bits. All `12/12` noise curves fall steadily to `0.0` at `eps = 0.50`, and all three controls (null network, node relabeling, `eps = 0.50` collapse) pass. All six pre-registered hypotheses were supported.

## Why it matters

Adding a clinical exception does not by itself join clinicians and the algorithm into one accountable decision. When exceptions are handled by all-must-agree checks (`AND`) or averaged majorities (`MAJ`), the exception tends to open a separate clinical channel (`{P, S, R}`) that goes around the algorithm. Binding patient, committee, algorithm, and registry into one unit happened only under the rule that responds to disagreement between clinical judgment and the algorithmic ranking.

**Scope note:** The model equations are the same form, with relabeled nodes, as the lab's clinical-trial matching study, and all `75` main-grid cells match that study exactly after relabeling. Read this as a check that the pattern carries over to transplant allocation, not as a new dynamical structure.

## Upstream PyPhi 4.0 audit

Running this study reproduced `9/10` read-only upstream PyPhi 4.0 issues (logged in `results/pyphi_audit.json` with exact `file:line` references; all `77` PyPhi files verified untouched on disk), including `2,601` negative raw `sia.phi` calls (min `-1.808289` bits), `sbn2sbs -> sbs2sbn` drift mutating `75/75` networks in `infer_cm()` (`571` false edges), a `6.03x` `cm=None` slowdown, `42/2,112` raw relabeling asymmetries up to `0.433332` bits, `NullPhiStructure` missing `.node_indices`, and `_cut_matrices(4, symmetric=True)` returning `32/63` asymmetric matrices.
