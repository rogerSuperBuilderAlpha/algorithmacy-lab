# When an Algorithm Picks Who Gets Audited, Appeals Bring the Taxpayer Back — But Not Always the Whole System

*Study:* [`org_frontier/studies/algorithmic_tax_audit_selection_n4/`](../../org_frontier/studies/algorithmic_tax_audit_selection_n4/)

When a revenue agency moves from human-selected tax audits to an automated risk-scoring engine, what actually happens to the causal structure of compliance? Does adding an independent appeals officer restore a genuinely integrated four-party institution — or does it split the system into competing pairs?

We tested this directly using exact Integrated Information Theory (IIT 4.0) across **135 four-node networks** (**23,760 exact `sia` calculations**) modeling four actors: Taxpayer (`T`), Revenue Auditor (`E`), Risk-Scoring Selection Engine (`A`), and Independent Appeals Officer (`O`). We swept automated selection weight `a` from `0.0` to `1.0` and appeals override weight `r` from `0.0` to `1.0` across three decision rules — conjunctive (`AND`), parity/synergistic (`XOR`), and threshold majority (`MAJ`) — at channel noise `eps = 0.05`, plus noise sweeps from `eps = 0.0` to `0.50`.

## 1. Full Automation Without Appeals Expels the Taxpayer Completely

Under traditional human examination (`a = 0, r = 0`), the Taxpayer and Revenue Auditor form the unique causal core `{T, E}` in **100%** of positive-`Phi` states across all three rules.

Flip automated selection to full weight without appeals override (`a = 1, r = 0`), and the center of gravity snaps completely to the Auditor–Engine loop `{E, A}`. Across `AND`, `XOR`, and `MAJ`, `{E, A}` uniquely wins **100%** of positive-`Phi` states, pushing Taxpayer `T` and Appeals Officer `O` to **0.0%** inclusion and 4-node integration `Phi_4` to **0.000000 bits**. Along the no-appeals slice (`r = 0`), taxpayer inclusion declines monotonically in every rule — gradually under `AND` (`100% -> 66.7% -> 66.7% -> 33.3% -> 0%`) and `MAJ` (`100% -> 71.4% -> 66.7% -> 42.9% -> 0%`), and as a sudden cliff between `a = 0.50` and `a = 0.75` under `XOR` (`100% -> 100% -> 100% -> 0% -> 0%`).

## 2. Independent Appeals Restore the Taxpayer — But Majority Voting Fractures the Institution

Adding full independent appeals override under full automation (`a = 1, r = 1`) brings Taxpayer `T` back into the winning complex in all three rules: **100%** under `AND` and `XOR`, and **57.14%** under `MAJ`.

Yet the four-party institution rarely acts as a single unified whole:
- Under **`XOR`** (synergistic governance where every actor's state changes the outcome), the full 4-node complex `{T, E, A, O}` achieves **0.436225 bits** of mean `Phi_4`, but uniquely wins only **50.0%** of states — splitting evenly with the bilateral appeals dyad `{T, O}` (50.0%).
- Under **`AND`**, mean `Phi_4` drops tenfold to **0.047140 bits** with **0.0%** unique 4-node wins (`{T, O}` uniquely wins 50.0%, with 50.0% ties).
- Under **`MAJ`**, 4-node integration vanishes completely (**0.000000 bits**). Instead of unifying oversight, majority voting splits the agency into two separate dyads fighting for dominance: the appeals loop `{T, O}` (**57.14%**) and the automated enforcement loop `{E, A}` (**42.86%**).

The same fragility shows up even without automation (`a = 0, r = 1`): `AND` and `XOR` form a **100%** unique `{T, E, O}` triad, while `MAJ` fractures into **0%** triad wins and a three-way dyadic split (`{E, O}`, `{T, E}`, `{T, O}` at 33.33% each). Across the entire 75-cell main grid, mean 4-node integration strictly orders **`XOR (0.041260) > AND (0.013050) > MAJ (0.000448)` bits**.

## 3. Noise Can Rescue a Frozen Majority Triad

We expected noise to monotonically erode integration from `eps = 0.0` to `0.50`. Every anchor did collapse to exactly **0.0 bits** at `eps = 0.50`, and 8 of 12 curves decayed monotonically. But on the `(0, 1) MAJ` appeals triad, moderate channel noise actually *increased* integration — rising from `0.000000` at `eps = 0.0` to `0.137861` at `0.01`, `0.144067` at `0.05`, and peaking at **0.147779 bits at `eps = 0.15`** before decaying to zero. At `(1, 1)`, deterministic `eps = 0.0` corners also had lower 16-state mean `Phi` than `eps = 0.01` because unreachable deterministic states carry zero `Phi`.

## 4. What We Found in PyPhi 4.0 Along the Way

Following our standing lab rule, we audited pinned PyPhi `b78d0e342` (all 77 files verified unmodified by pre/post SHA-256) during the run and logged **8 of 9** upstream defects plus a live node-relabeling bug in Control C2:
- **Relabeling invariance break:** Reversing node order on `(1, 1, MAJ, eps = 0.05)` changed clamped winning `Phi` by up to **0.869202 bits** on **6 of 16 states** (and caused 177 raw `sia.phi` asymmetries up to 0.959215 bits).
- **Negative `sia.phi`:** **4,020 of 23,760** exact `sia` calls returned negative values (down to **-4.153616 bits**).
- **Round-trip `infer_cm` corruption:** `sbn2sbs -> sbs2sbn` float drift (`<= 2.22e-16`) injected **166 false edges** across **60 of 75** networks.
- Plus `cm=None` **13.69x** slowdown, `NullPhiStructure` missing `.node_indices` on 16/16 zero-`Phi` states, `maximal_complex()` returning 74/96 singletons, `conditionally_independent()` raising `ValueError`, `StateUnreachableError` doubling its message when pickled across worker processes, and `_cut_matrices(4, symmetric=True)` returning 32/63 asymmetric matrices.

Every number above reproduces directly from `org_frontier/studies/algorithmic_tax_audit_selection_n4/run.py`.
