# When the Judge Rubber-Stamps the Risk Score, the Defendant and Defense Counsel Still Hold the Core

Pretrial risk scores are supposed to inform a judge's detention decision. A common worry is that judges defer to the score so heavily that the hearing becomes a rubber stamp: the judge and the algorithm form a closed loop, and the defendant and defense counsel drop out of the decision.

We tested that picture with exact Integrated Information Theory (IIT 4.0), computed with PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, using the repo's stub `graphillion` module). We built a four-node pretrial system: Defendant (`D`), Defense Counsel (`C`), Judge (`J`), and Pretrial Risk Score (`R`). We varied two things:

- **Judicial deference** `δ` from 0 to 1: how much the judge copies the risk score instead of weighing what the defendant and counsel present.
- **Adversarial contestation / score auditability** `a` from 0 to 1: how much counsel can audit and challenge the score, and how much the defendant responds directly to the judge in a hearing.

We ran this for three adjudication rules (`AND`, `XOR`, `MAJ`) over **75 settings**, plus a noise sweep, for **20,064 exact calculations** in the grids. We pre-registered six predictions before running anything. **Four were wrong.**

## Surprise 1: Full Deference Does Not Put the Judge and the Score in Charge

We predicted that at full deference with no contestation (`δ = 1, a = 0`), the judge–score pair `{J, R}` would be the core of the system and the defendant and counsel would be excluded. The opposite happened.

In all three rules, the defendant–counsel pair `{D, C}` was the unique core on **16 of 16 states (100%)**. `{J, R}` won **0%**, the judge and the score were in the core **0%** of the time, and the defendant and counsel were in it **100%** of the time. The same held at every deference level as long as contestation stayed low (`a ≤ 0.25`): **480 of 480** positive states.

Why? Without contestation, the defendant and counsel respond only to each other, forming a tight closed loop. That loop is more integrated than the loop between a rubber-stamping judge and the score, even when the judge copies the score completely. Deference by itself never changed the core: at `a = 0`, defendant inclusion stayed at 100% for every `δ` from 0 to 1, so there was no critical deference threshold.

The judge–score core does exist, but only when the defendant and counsel are removed from the causal picture. In our control where `D` and `C` are causally isolated, `{J, R}` wins all 16 states.

## Surprise 2: Contestation Does Not "Rescue" the Defense — It Breaks Up the Defense Pair

We predicted that raising auditability would bring the defendant and counsel back in. They were never out. Instead, raising `a` from 0 to 1 at full deference **lowered** defendant inclusion from 100% to **40.0%** (`AND`), **75.0%** (`XOR`) and **57.1%** (`MAJ`), and counsel inclusion from 100% to **60.0%**, **50.0%** and **57.1%**.

What contestation does is dissolve the closed `{D, C}` loop and connect the defense to the court. At full contestation the core becomes a mix of cross pairs and triads: defendant–judge `{D, J}` (100 of 225 positive states), counsel–score `{C, R}` (55), counsel–judge–score `{C, J, R}` (40), and the full four-node system (30).

The judge–score pair appears only in a narrow band: full deference with partial contestation (`δ = 1, a = 0.5`). There `{J, R}` wins **50.0%** (`AND`), **43.75%** (`XOR`) and **56.25%** (`MAJ`) of states, while `{D, C}` still wins several. Across the whole grid, `{J, R}` is the unique core on only **31 of 1,185** positive states.

## Surprise 3: Only a Judge Who Decides on Disagreement Integrates All Four

The four parties form one integrated system mainly under the `XOR` rule, where the judge detains when defendant and counsel disagree. At the midpoint (`δ = 0.5, a = 0.5`), average four-node integration was **0.015621** bits under `XOR` and **0.000000** under `AND` and `MAJ`. Across the grid, `XOR` averaged **0.060884** bits, `MAJ` **0.016488**, and `AND` **0.003045**, and the full system was the unique core on **47** states under `XOR`, **15** under `MAJ`, and **3** under `AND`.

The defendant–counsel pattern held up under noise: at `(δ = 1, a = 0)`, `{D, C}` won all 16 states at every noise level from 0.01 to 0.30, and collapsed only when noise reached 0.50 and every node became a coin flip.

## Checks and PyPhi Issues

All three controls passed: the decoupled rubber-stamp control, relabeling invariance on untied positive states (only one such state at the pre-registered point), and collapse at noise 0.50.

The run also logged **6 PyPhi 4.0 issues** in `results/pyphi_audit.json`. The most notable: `maximal_complex()` returned the single node `J` on **75 of 1,185** positive states, all under `MAJ` (`pyphi/new_big_phi/__init__.py:565-569, 578-582`); **15.52%** of `sia` calls returned negative `Φ`, down to **−1.463465** bits, and negative values changed under relabeling by up to **0.388229** bits; and omitting the connectivity matrix slowed calculations by **8.63×–18.26×**.

*Full code, data, and reproduction check: `org_frontier/studies/algorithmic_bail_pretrial_judicial_n4/`.*
