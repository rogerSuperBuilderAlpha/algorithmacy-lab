# Reader subscriptions bring the reader back under majority and unanimity ad rules, but not under parity

*Algorithmacy lab, experiment notes - December 18, 2026*

Online publishers earn money in two very different ways. One is programmatic advertising: an ad exchange (`X`) sits between the publisher (`B`) and advertisers (`A`), tracks readers, and decides what ads appear. The other is direct reader patronage: readers (`U`) pay the publisher through subscriptions or memberships. We asked a structural question: when the ad exchange mediates more, does the reader stay part of the core of the system, and can direct patronage bring the reader back?

We modeled the four-node ecosystem `(U, B, A, X)` across 75 settings: five levels of ad-exchange mediation (`x_ad` from 0 to 1), five levels of direct reader patronage (`s_pat` from 0 to 1), and three monetization rules (`AND`, `XOR`, `MAJ`). As `x_ad` rises, the publisher responds more to the exchange and less to readers. As `s_pat` rises, the publisher responds more to readers directly. We also swept channel noise. In total we ran 8,160 exact IIT 4.0 `sia` evaluations, plus a reader-decoupled control, node-relabeling checks, and a high-noise check (all three controls passed).

## What we found

- **Full ad-exchange mediation pushes the reader out of the core.** At `x_ad = 1` with no patronage, reader inclusion in the winning complex is **0%** in all three rules. Under `XOR`, the advertiser-exchange pair `{A, X}` wins all 16 states. Under `MAJ`, though, the leftover splits three ways: `{B, X}`, `{A, X}`, and `{B, A, X}` win 4 states each, so the advertiser-side lock we predicted (at least 75%) only reached 66.7% (refuting H1).
- **The reader drops out at the same point in every rule.** With no patronage, reader inclusion first falls to 50% or below at `x_ad = 0.75` for `AND` (43.75%), `XOR` (0%), and `MAJ` (31.25%), and it never rises as mediation grows (supporting H2).
- **Patronage brings the reader back, but only for some rules.** At full mediation, raising patronage from 0 to 1 lifts reader-publisher `{U, B}` wins from 0% to **87.5%** under `AND` and **62.5%** under `MAJ`. Under `XOR`, `{U, B}` stays at **0%** and `{A, X}` still wins 100% of states, even at full patronage (refuting H3). Where patronage works, it restores the reader-publisher pair, not the whole four-part ecosystem: the full `{U, B, A, X}` complex never wins a single state anywhere in the grid.
- **Parity gives the highest four-node integration score but never a four-node core.** Across settings with some mediation, mean positive `Phi` of the full system is highest for `XOR` (0.024993 bits), then `MAJ` (0.012614) and `AND` (0.005167). But no rule ever makes `{U, B, A, X}` the winning complex (refuting H4).
- **Noise steadily weakens integration.** In all six noise curves, integration falls at every step and reaches zero at noise 0.50 (supporting H5).
- **Six upstream PyPhi 4.0 issues documented.** These include 34.01% negative `sia.phi` results (worst -4.350728 bits), which break relabeling invariance on 91 of 109 negative pairs; a 26x-65x slowdown from tiny ghost edges at `x_ad = 1e-6`; and `PRECISION = 6` changing `Phi_4` by up to 1.024799 bits near full mediation (supporting H6). All are logged with file and line references in `results/pyphi_audit.json`.

## A caution

This is a minimal four-node binary model with symmetric channel noise, not a calibrated ad-tech simulator. Three of our six pre-registered predictions were refuted. The main surprise is that direct reader patronage is not a rule-independent fix: under a parity-style exchange rule, even full patronage leaves the advertiser-exchange pair in charge.

*Method details, code and every number:* [`org_frontier/studies/algorithmic_ad_auction_publisher_n4/`](../../org_frontier/studies/algorithmic_ad_auction_publisher_n4/).  
The calculation uses exact IIT 4.0 PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`); one unused helper library (`graphillion`) is replaced by a stub, disclosed in the study.
