# Giving the ombudsman full veto power can expel the applicant from the system

*Experiment post, 18 December 2026. Study: `org_frontier/studies/algorithmic_recourse_contestability_n4/`.*

When an automated platform makes high-stakes decisions about an applicant, policy debates usually treat two remedies as obviously better together: give the applicant actionable recourse (so they can respond to an appeal or explanation), and give an ombudsman binding authority to overturn the platform's decision. We built a four-node model of that exact setup—Platform (`P`), Applicant (`A`), Ombudsman (`O`), and Policy (`G`)—and swept ombudsman overturn authority (`alpha` from `0` to `1`) and applicant recourse (`r` from `0` to `1`) across three decision rules (`AND`, `XOR`, `MAJ`) using exact IIT 4.0 integrated information (`Phi`). We registered six predictions before running the 96-cell grid (`15,442` exact evaluations).

**What held.**

- **Binding appeals without applicant recourse leave the applicant outside (`H2` supported).** Whenever applicant recourse is zero (`r = 0`) and the ombudsman has overturn authority (`alpha > 0`), the applicant is included in `0.0%` of maximal complexes and four-node integration is `0.000000` under every rule. The ombudsman simply merges into the institutional core `{P, O, G}`, which captures `100.0%` of positive-`Phi` states.
- **All three controls passed.** Decoupling `O` (`C1`) or `A` (`C2`) dropped their inclusion to `0.0%` and `Phi_4` to `0`, and relabeling the nodes (`C3`) left positive `Phi` invariant to `5.55e-17`.

**What failed—and the surprise we found.**

Four of our five substantive predictions (`H1`, `H3`, `H4`, `H5`) were refuted by the same mechanism: **ombudsman capture**.

- Under `XOR`, an *advisory* ombudsman paired with full applicant recourse (`alpha = 0.0, r = 1.0`) integrated all four parties as the unique maximal complex on `50.0%` of states at `5%` noise (`mean Phi_4 = 0.436`, `max = 0.872`) and `100.0%` of reachable states with no noise (`mean Phi_4 = 1.000` bit).
- Turning ombudsman authority all the way up to `alpha = 1.0` (still with `r = 1.0`) dropped four-node complex wins to `0.0%` and **cut applicant inclusion to `0.0%`** at both noise levels, while ombudsman inclusion stayed at `100.0%`. Why? When the platform simply obeys the ombudsman (`P' = O`), it stops responding directly to the applicant. The three institutional nodes `{P, O, G}` form a tighter loop on their own and crowd the applicant out of the integrated unit.
- Under `MAJ`, giving the ombudsman `alpha >= 0.5` collapsed four-node `Phi` to `0.000000` across every recourse level, whereas advisory recourse (`alpha = 0.0, r = 1.0`) kept positive four-node integration (`0.040` at `5%` noise, `0.104` deterministic).
- Across the high-contestability region (`alpha >= 0.5, r >= 0.5`), applicant inclusion ordered `MAJ (36.1%) > AND (19.4%) > XOR (13.9%)`, inverting our prediction (`H4`).

**PyPhi 4.0 issues logged (`H6` supported).**

Following our standing audit rule, we logged six reproducible PyPhi 4.0 upstream issues in `results/pyphi_audit.json`: negative `sia.phi` on `9.91%` of calls that broke relabeling invariance on `36/36` negative states; a `27.1x` slowdown and `21` spurious negative states when `cm=None` bypasses `is_strong()`; `maximal_complex()` returning `NullPhiStructure` without `.node_indices` (`9.7%`) and silently dropping ties (`1.4%`); a `46.5x` slowdown on `1e-6` ghost edges from exact `!=` in `infer_edge()`; silent `system_state` ties on `7.0%` of calls; and `StateUnreachableError.__init__` double-wrapping its message when unpickled across worker processes.

**What it means.**

Real contestability is not just a matter of giving an appeals body absolute override power. If the applicant has no recourse channel (`r = 0`), binding appeals turn the ombudsman into part of the institution while leaving the applicant outside. And if the ombudsman's override completely replaces the platform's direct responsiveness to the applicant (`alpha = 1`), the institutional triad `{P, O, G}` can capture the system and expel the applicant even when recourse is turned all the way on.

**Limits.** Four binary nodes, one primary noise level (`eps = 0.05`) plus deterministic anchors, three symmetric decision rules, and a single linear mixing rule for `alpha` and `r`.
