# Reporting Alone Leaves the Regulator Outside, and Bilateral Rulemaking Captures the Room

*Study: [`org_frontier/studies/regulatory_sandbox_compliance_trap_n4/`](../../org_frontier/studies/regulatory_sandbox_compliance_trap_n4/)*

When a government tries to oversee an algorithmic platform, it usually picks one of three designs: require the platform to file reports after the fact, sit down with the platform to write binding rules together, or open a direct line so workers and customers can report problems to the regulator themselves.

We built an exact four-node model of that setup—Regulator (`R`), Platform (`P`), Worker (`W`), and Customer (`C`)—and measured which group actually forms an irreducible coordination system under Integrated Information Theory (IIT 4.0, via PyPhi 4.0) across 208 networks and 36,608 exact subset evaluations.

Four concrete results came out.

### 1. After-the-fact transparency keeps the regulator outside 100% of the time—yet still changes the market

In our `ExPost_Transparency` architecture, the platform sends compliance reports to the regulator (`P -> R`), but the regulator has no binding sanction back on the platform.

As expected, the regulator was excluded from the winning coordination core on **0.0%** of states across all 27 rule and reporting-weight combinations. Reporting without sanction is compliance theater: the regulator never joins the system.

What we did *not* expect is that the reporting weight still changed the market's own integration score—by up to **+0.7134 bits** under `XOR` (`0.6888` at `r = 0` to `1.4022` at `r = 1.0`), shifting the winning group from 100% `{P, W, C}` to 100% `{W, C}`. Why? Even a passive audit log records what the platform did one step ago. When IIT evaluates the worker–customer pair `{W, C}` against fixed background states, the regulator's log pins down the platform's past move and sharpens `{W, C}`'s cause repertoire from `0.0000` to `1.4022` bits. The regulator stays outside the room, yet the paper trail changes how workers and customers read the past.

### 2. Bilateral rulemaking without whistleblowers locks into `{R, P}` regulatory capture

When we gave the regulator binding power over the platform (`Bilateral_Rulemaking`, `R <-> P`) without a direct worker or customer channel to the regulator, increasing enforcement weight `r` pulled the platform's attention away from workers and customers and toward the regulator.

At moderate enforcement (`r = 0.75`), `MAJ` already split **50.0%** into a worker- and customer-excluding `{R, P}` dyad, while `AND` and `XOR` stayed market-led. At full binding enforcement (`r = 1.0`), bilateral rulemaking collapsed into `{R, P}` capture on **100.0%** of `XOR` states, **62.5%** of `MAJ` states, and **50.0%** of `AND` states (**70.8%** pooled), with whole-system four-node integration dropping to **0.0000 bits**. Strong rules negotiated solely between regulator and platform do not govern the market; they seal the regulator and platform into their own two-party bubble.

### 3. Whistleblowers flip full enforcement from 100% capture to 100% four-node accountability

Adding a direct worker and customer grievance channel to the regulator (`Whistleblower_Oversight`, `W, C -> R`) closed the four-node accountability loop `W, C -> R -> P -> W, C`.

At `r >= 0.75`, whistleblower oversight beat bilateral rulemaking on whole-system integration in **9 / 9 (100%)** tested cells—by **12.05×** in `XOR` at `r = 0.75` (`0.3775` vs `0.0313` bits), **4.26×** in `AND`, and **2.92×** in `MAJ`. At full enforcement (`r = 1.0`) under `XOR`, the flip was total: bilateral rulemaking yielded **100.0% `{R, P}` capture** (`0.0000` whole bits), whereas whistleblower oversight yielded **100.0% four-node `{R, P, W, C}` accountability** (`1.5085` bits, 100% regulator and worker–customer inclusion).

### 4. Revolving-door capture undoes whistleblower oversight—and locks all three rules at `k = 1`

Finally, we let the platform capture the regulator's decision rule with weight `k in [0, 1]` (`Revolving_Door_Capture`). At `r = 1.0` under `XOR`, four-node `{R, P, W, C}` accountability fell cleanly from **100.0%** (`k = 0`) to **50.0%** (`k = 0.25`) to **0.0%** (`k >= 0.50`). At full capture (`k = 1.0`, `r = 1.0`), every rule—`AND`, `MAJ`, and `XOR`—locked **100.0%** into the captured `{R, P}` dyad, shutting workers and customers out completely.

One surprise at `r = 0.75`: small lobbying (`k = 0.25`) under `XOR` briefly lifted four-node `{R, P, W, C}` wins from `0.0%` to `37.5%` (`0.3775 -> 0.4170` bits) before collapsing to `0.0%` at `k >= 0.50`. And across all 12 architecture-and-rule pairs, adding channel noise (`eps: 0.02 -> 0.35`) reduced integration strictly monotonically (**12 / 12** series, drops of **69.3%–98.1%**).

### What we also caught in PyPhi 4.0

Running 36,608 exact `sia()` calls also turned up five concrete PyPhi 4.0 behaviors logged in `results/pyphi_audit.json`: **5,454 (14.90%)** negative `sia.phi` returns (worst `-2.208091` bits), **80** `W <-> C` symmetry breaks on `Phi <= 0` (`0` on `Phi > 0`), **3,895 (10.64%)** `system_state` ties (4/110 audited subsystems diverged up to `0.451025` bits), **3 / 3 (100%)** silent tie drops and relabeling flips in `maximal_complex()`, and a **1.60×–2.40×** slowdown when omitting explicit `cm` on `ExPost_Transparency` sink graphs.
