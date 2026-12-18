# Predictive Policing Feedback Locks Out the Community, and Oversight Reunites Everyone Only Under One Rule

*2026-12-18 · study: `org_frontier/studies/predictive_policing_feedback_loop_n4/`*

Predictive policing sends patrols where an algorithm predicts crime, and the arrests those patrols make feed back into the algorithm's next predictions. Critics argue this loop can run on its own record, with little input from the community being policed. We modeled a four-part system: the Community (`M`), a Patrol Officer (`O`), the Predictive Dispatch Algorithm (`P`), and the Arrest/Report Database (`D`). We used exact Integrated Information Theory (IIT 4.0) to ask which parts form the system's irreducible core. We swept how tightly the arrest loop is closed (`f_loop`) against how much independent community oversight and civilian reporting there is (`c_over`), under three dispatch/reporting rules (`AND`, `XOR`, `MAJ`), plus a noise sweep. That is 135 exact cells and 23,760 `sia` evaluations.

## What we found

- **A fully closed arrest loop leaves the community out.** At full feedback closure with no oversight (`f_loop = 1, c_over = 0`), the officer, algorithm, and database `{O, P, D}` form the core on **100%** of states under all three rules. The community is in the core **0%** of the time.
- **The point where the community drops out depends on the rule.** With weak oversight (`c_over = 0.25`), community inclusion reaches 0% at `f_loop = 0.75` under `AND` and `XOR`, and at `f_loop = 0.50` under `MAJ`. Under `XOR`, a little more feedback first *raises* community inclusion, from 25% to 50%.
- **Full oversight reunites all four parts only under `XOR`.** At full closure, raising oversight from 0 to 1 makes the full `{M, O, P, D}` system the core on **50%** of states under `XOR` (the other half have no irreducible core). Under `AND` and `MAJ`, the full system never becomes the core (0%).
- **Under `AND` and `MAJ`, oversight brings the community back, but in smaller groups.** At full oversight the community is in the core 50% (`AND`) and 75% (`MAJ`) of the time, mostly through community–officer `{M, O}` and community–database `{M, D}` pairs, while the officer–algorithm–database loop still wins some states.
- **Only `XOR` ever integrates all four.** The full four-part core wins in 6 of 75 main cells, all under `XOR` and all with both feedback and oversight at moderate-to-high levels.

## Why it matters

Closing the arrest-data loop pushes the community out of the causal core of dispatch. Opening community channels brings the community back in, but whether it rejoins one integrated system or forms separate community-centered pairs depends on how reports and dispatches are combined. In this model, oversight alone does not guarantee that community, officers, algorithm, and records act as one system.

All hypotheses were pre-registered before the runs. Controls passed. We also logged six PyPhi 4.0 issues found during the runs, including a case where an arbitrary choice between tied system cause states changes positive `Phi_4` from 0.107240 to 0.347647 bits under node relabeling.
