# When a Risk Score Takes Over Child Welfare Screening, Override Rights Alone Don't Bring Families Back

When a child welfare agency hands intake risk screening to an algorithm, what happens to the family being assessed and to the family court or supervisor who can review the decision? And if the agency later adds a full right of review and override, does that bring the family back into the decision loop?

We tested this with Integrated Information Theory (IIT 4.0) and PyPhi on a 4-party child welfare screening system: **Family (`F`)**, **Caseworker (`W`)**, **Risk-Scoring Algorithm (`A`)**, and **Family Court/Supervisor (`J`)**. Across **135 parameter regimes** and **22,185 exact IIT 4.0 `sia()` evaluations**, we swept the automated screening weight (`a` from `0` to `1`) against judicial/caseworker override strength (`o` from `0` to `1`) under three combination rules: consensus/veto (`AND`), mismatch/synergy (`XOR`), and majority with own-state inertia (`MAJ`).

One disclosure up front: the equations we pre-registered for this system have the same formal structure as our earlier transit surge-pricing study, with the parties relabeled. We checked after the run that the transition tables are identical (maximum difference `0.0`). So the numbers below are an exact computation of the pre-registered model, but they repeat that earlier study's numbers rather than adding independent numerical evidence.

## 1. The Screening Takeover Cliff

With no override (`o = 0.0`), the family's place in the system's winning causal core does not fade slowly. It drops off a cliff between `a = 0.50` and `a = 0.75`:
- At `a = 0.00` (direct caseworker assessment), the family and caseworker (`{F, W}`) form the unique winning core on **100% (16/16)** of positive states.
- At `a = 0.50`, family inclusion drops to **75%** under all three rules.
- At `a = 0.75` and `a = 1.00`, family inclusion is **0.0%**. The caseworker–algorithm dyad `{W, A}` uniquely wins **100% (16/16)** of positive states under `AND`, `XOR`, and `MAJ`. The family and the court/supervisor are both outside the core.

## 2. Why Override Rights Fail Under Veto and Majority Rules

Before running any code, we pre-registered the expectation (`H2`) that full override (`a = 1.0, o = 1.0`) would restore the family to more than half of positive states under all three rules. **The data refuted that prediction.**

- Under **`XOR`**, full override restores family inclusion to **100.0% (16/16)** and binds all four parties into a unique whole-system complex `{F, W, A, J}` on **100.0% (16/16)** of positive states (mean clamped `Phi_4 = 1.508465` bits).
- Under **`AND`**, full override lifts family inclusion to only **10.0% (1/10 positive states)**, with **0.0%** unique 4-node wins (mean clamped `Phi_4 = 0.094279` bits).
- Under **`MAJ`**, full override lifts family inclusion to only **22.22% (2/9 positive states)**, and whole-system `Phi_4` stays at **0.000000 bits** across the whole 5×5 grid.

Across the full 5×5 grid at `eps = 0.05`, mean whole-system integration orders **`XOR (0.110954) > AND (0.012965) > MAJ (0.000000)`** bits, and all 12 noise-sweep curves are monotonically non-increasing and reach `0.0` at `eps = 0.50` (9 of those curves are zero throughout).

The practical reading: **adding a review or override right is not enough if the decision rule works like a veto (`AND`) or an inertial majority (`MAJ`).** In this model, the family comes back into the core only when caseworker, algorithm, and court respond to mismatches between the family's position and the screening outcome.

## 3. What Our Instrument Audit Caught in PyPhi 4.0

Running this study against unmodified PyPhi (`b78d0e342`) reproduced **9 of 10** tested upstream software issues, including one caught by our node-relabeling control (`C2`, which failed on 2 of 96 checked states):
- Reversing the node order `(F, W, A, J) -> (J, A, W, F)` on `MAJ (a = 1.0, o = 1.0, eps = 0.05)` flipped `Subsystem.sia().phi` on `{A, J}` between **`-0.281769`** and **`+0.387447` bits** on two states with a 2-way cause tie. All 64 `AND`/`XOR` states and 30/32 `MAJ` states were exact.
- `2,759 / 22,185` calls (`12.44%`) returned negative `sia.phi` (minimum `-4.473492`), leaving out `cm` caused an **18.545×** slowdown and `0.394479`-bit drift, the `sbn2sbs -> sbs2sbn` round trip (drift up to `2.22e-16`) injected **337 false edges** across **75/75** networks in `infer_cm()`, and `maximal_complex()` returned **20/96** 1-node singletons. A single `1e-9` ghost edge was picked up by `infer_cm()` but caused no slowdown in this run (`1.003×`).

Full code, CSVs, and PyPhi audit reproducers: [`org_frontier/studies/algorithmic_child_welfare_screening_n4/`](../../org_frontier/studies/algorithmic_child_welfare_screening_n4/FINDINGS.md).
