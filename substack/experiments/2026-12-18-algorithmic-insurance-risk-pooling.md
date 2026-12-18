# Hyper-personalized insurance pushes high-risk members out fast, but the pool left behind is a low-risk pair, not an underwriter's pick

*Algorithmacy lab, experiment notes — December 18, 2026*

Insurance works by pooling risk: high-risk and low-risk members share one pool, so the low-risk members help carry the high-risk ones. Algorithmic underwriting can price each person individually. The worry is unraveling: once insurers can pick out the low-risk members, the high-risk members are priced out and the shared pool falls apart. Community rating, which requires everyone to be pooled on the same terms, is the usual policy answer.

We modeled a four-part insurance pool: a High-Risk Insured (`H`), a Low-Risk Insured (`L`), an Algorithmic Underwriter (`U`), and the Shared Risk Pool (`P`). We varied how far the underwriter segments risk (`sigma`, from `0` to `1`) and how strongly a community-rating mandate enforces joint pooling (`m`, from `0` to `1`), under three underwriting rules (`AND`, `XOR`, `MAJ`), and swept claim-shock noise. That is 147 settings and 19,488 exact IIT 4.0 calculations.

## What we found

- **High-risk members are pushed out, and it happens early.** With no mandate (`m = 0`), raising segmentation from `0` to just `0.25` removes most of the high-risk member's presence in the winning group: `68.75% -> 12.5%` (`AND`), `81.25% -> 31.25%` (`XOR`), `75.0% -> 12.5%` (`MAJ`). By `sigma = 0.75`, `H` is out entirely in all three rules (supporting H2).
- **But the pool unravels into a low-risk pair, not an underwriter-picked pair.** At full segmentation with no mandate, the high-risk member is gone (`0%` in all rules), yet the most common winning group is `{L, P}`, the low-risk member and the pool: `81.25%` (`AND`), `56.25%` (`XOR`), `86.67%` (`MAJ`) of states. The groups we predicted, `{L, U}` and `{U, P}`, reach only `12.5%`, `50.0%` and `6.67%` (refuting H1).
- **Community rating brings the high-risk member back, but not into one shared pool.** With a full mandate (`m = 1`), both insureds are in the winning group at least `68.75%` of the time. But they mostly sit in separate pairs such as `{H, P}` and `{L, P}`. Groups that hold both insureds together with the pool (`{H, L, P}` or all four) win only `6.25%` (`AND`), `12.5%` (`XOR`) and `0.0%` (`MAJ`) (refuting H3). A partial mandate does little: at full segmentation, `m = 0.75` lifts `H` only to `12.5%`, `31.25%` and `12.5%`.
- **Parity underwriting integrates the pool best.** When pooling is mutual, `XOR` has the highest average four-part integration (`0.085033` bits vs. `0.064387` for `AND` and `0.025476` for `MAJ`) and the most states where all four form the winning group (`12.5%` vs. `6.25%` and `0.0%`) (supporting H4).
- **More noise almost always lowers integration, with one exception.** 17 of 18 noise curves fall steadily to zero at `eps = 0.50`. The exception is `MAJ` at `sigma = m = 0.5`, where integration rises from `0.009019` to `0.011638` bits between `eps = 0.01` and `0.05` (refuting H5).
- **Seven PyPhi 4.0 issues logged, six reproduced.** These include a `38x–65x` slowdown from a `1e-6` ghost link, `PRECISION = 6` changing results by up to `0.108848` bits, `maximal_complex()` silently dropping tied groups and favoring `L` over the symmetric `H` on 15 states, and a spurious warning printed whenever `config.override` exits (supporting H6).

## A caution

This is a minimal four-part binary model, not a calibrated insurance market. Three of six pre-registered predictions were refuted. The main surprise is structural: segmentation excludes the high-risk member as expected, but what remains is a low-risk member tied to the pool, and even a full community-rating mandate restores the high-risk member mostly as a separate pair rather than a joint pool.

*Method details, code and every number:* [`org_frontier/studies/algorithmic_insurance_risk_pooling_n4/`](../../org_frontier/studies/algorithmic_insurance_risk_pooling_n4/).  
The calculation uses exact IIT 4.0 PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`); one unused helper library (`graphillion`) is replaced by a stub, disclosed in the study.
