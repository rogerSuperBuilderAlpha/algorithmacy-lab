# When an Appraisal Waiver Cuts Out the Local Appraiser—and When a Formal Appeal Can't Put Them Back

*Study: `org_frontier/studies/algorithmic_zoning_housing_appraisal_n4/` (120 systems, 21,120 exact IIT 4.0 `sia` evaluations)*

Automated Valuation Models (AVMs) and appraisal waivers are now routine in mortgage underwriting. When a lender delegates property valuation to an AVM, the human appraiser is bypassed—and federal regulators have pointed to formal **Reconsideration of Value (ROV)** channels as the safeguard that lets homeowners bring a local human appraiser back into the loop.

Does an appeal channel actually re-integrate the homeowner and local appraiser into the underwriting system, or does the automated pricing–underwriting loop stay in charge?

We modeled this four-party coordination system—**Buyer (`B`)**, **Local Human Appraiser (`L`)**, **AVM (`A`)**, and **Mortgage Lender (`M`)**—using exact Integrated Information Theory (IIT 4.0) via PyPhi. We swept AVM delegation `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` against formal ROV appeal strength `r ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` across three institutional decision rules: conjunctive sign-off (`AND`), disagreement-sensitive parity (`XOR`), and majority voting (`MAJ`).

## What Happened

1. **Appraisal waivers expel both the homeowner and the local appraiser cleanly—and early.**
   At full AVM delegation with no ROV channel (`a = 1.0, r = 0.0`), the automated dyad `{A, M}` captures **100% (16/16)** of positive-`Φ` states under every rule, leaving both `B` and `L` at **0.0%** inclusion (`H1` supported). Along `r = 0.0`, the local appraiser's inclusion drops monotonically as delegation rises (`H4` supported)—hitting **0.0%** by `a = 0.50` under `MAJ` and by `a = 0.75` under `AND` and `XOR`.

2. **A formal ROV appeal only re-integrates the whole four-party system under `XOR`.**
   Turning on full formal ROV appeals (`a = 1.0, r = 1.0`) produced a stark split across institutional rules—and **refuted our pre-registered `H2`**:
   - Under **`XOR`**, full ROV restores a unified 4-node complex `{B, L, A, M}` on **100% (8/8)** of positive states (`mean Φ_4 = 0.416703` bits).
   - Under **`MAJ`**, unique 4-node wins stay at **0.0%**; the system fractures into rotating 2- and 3-node coalitions (`{B,A,M}`, `{B,L}`, `{B,L,A}`, `{L,A}`), with `B` and `L` each included in `75.0%` of positive states.
   - Under **`AND`** (every party must sign off), unique 4-node wins are also **0.0%**, and the Local Appraiser `L` recovers to only **44.4% (4/9)** of positive states—failing our `>50%` threshold—while the automated `{A, M}` dyad remains tied as the most frequent unique winner (`22.2%`).

3. **Across the 75-cell main grid, integration orders `XOR > AND > MAJ`.**
   Mean clamped whole-system `Φ_4` ordered **`XOR` (0.050453) > `AND` (0.022822) > `MAJ` (0.009895)** bits (`H3` supported).

4. **Hybrid `XOR` coordination showed a finite-noise bump.**
   Our noise-decay hypothesis (`H5`) was informatively refuted on one of six curves: at hybrid delegation and appeal (`a = 0.50, r = 0.50`), `XOR` `Φ_4` rose at moderate noise `eps = 0.15` (`0.031544` bits) above both `eps = 0.01` (`0.021745`) and `eps = 0.05` (`0.019476`) before collapsing to `0.0` at `eps = 0.50`.

## The Takeaway for Algorithmic Governance

Adding a formal appeal button (`r = 1.0`) onto an automated underwriting pipeline does not automatically restore four-party human–algorithmic integration. Under strict conjunctive sign-off (`AND`), the local appraiser still sits outside the winning causal complex more than half the time (`55.6%`), and under majority rule (`MAJ`), the system splits into partial coalitions rather than unifying. Re-integration depends not just on whether an appeal channel exists, but on the decision rule that reconciles conflicting human and algorithmic valuations.

## PyPhi 4.0 Upstream Audit Note

Following our standing rule to audit PyPhi 4.0 (`b78d0e342`) on every run, we reproduced **8/8** upstream issues in `results/pyphi_audit.json`, including `sbn2sbs → sbs2sbn` round-trip drift (`2.22e-16`) injecting **322 false edges** across all 75 main-grid networks in `infer_cm()`, `3,667` negative `sia.phi` values, a `19.19×` slowdown and `0.230340`-bit drift from `cm=None`, `maximal_complex()` selecting 12 single-node complexes and flipping 11 tied winners under node relabeling, and `maximal_complex()` returning an incompatible `NullPhiStructure` lacking `.node_indices` on 17 zero-`Φ` states.
