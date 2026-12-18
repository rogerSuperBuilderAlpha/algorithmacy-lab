# When does a human-in-the-loop stop being part of the system?

When an organization hands decisions to an AI and asks a human to "keep an eye on it," two knobs control what actually happens: **how much work the platform routes to the AI** (`d`, from `0` human-only to `1` full automation) and **how often the human actually checks and overrides the AI** (`v`, from `1` fully independent to `0` pure rubber-stamping).

We modeled a four-part service organization—**Human (`H`)**, **AI (`A`)**, **Platform (`P`)**, and **Client (`C`)**—across a 7 × 7 grid of `(d, v)` under three decision rules: a safety gate where everyone must agree (`AND`), a complementary division of labor where each party's input flips the outcome (`XOR`), and a majority vote (`MAJ`). Using exact Integrated Information Theory 4.0 (`PyPhi 4.0`, commit `b78d0e342`, stub `graphillion`, 5% noise), we computed `Φ_4` for the full organization and every smaller group across all 16 states—25,872 exact evaluations in total.

## 1. Rubber-stamping expels the human—even faster than expected

At full AI delegation (`d = 1.0`), lowering human vigilance `v` to `0` removes the human from the organization's main causal core on **100%** of states across all three rules.

What surprised us is how high vigilance has to be before the human even *re-enters* the core. At `d = 1.0`, the human stays completely outside the main complex (**0%** inclusion) for every vigilance level up to **50%** under both `AND` and `XOR`. A human who checks half of the AI's decisions is still, structurally, an outsider.

## 2. What replaces the human depends on the decision rule

Once the human drops out, we expected the three-part AI triad `{AI, Platform, Client}` to take over across the board. It did so **100% of the time under `XOR`** (all 16 states)—and across the high-delegation, low-vigilance region (`d ≥ 0.6, v ≤ 0.3`), `{A, P, C}` uniquely captured **61.1%** of states under `XOR`, versus only **19.1%** under `MAJ` and **16.8%** under `AND`.

Why the gap? Under `AND` and `MAJ`, whenever the AI is gated off or outvoted, the system's active core shrinks all the way down to the two-part **Platform–Client dyad `{P, C}`**. Under `XOR`, the AI's bit is never redundant, so human complacency locks the AI, platform, and client into a tight autonomous triad.

## 3. Splitting routing 50/50 creates a fragile trough

Does routing half the decisions to the human and half to the AI (`d = 0.5`) maximize four-way integration? No—the exact opposite. At full vigilance (`v = 1.0`), splitting routing evenly cuts peak four-node integration by **58% to 90%** compared to joint oversight at `d = 1.0` (`0.227 vs 0.754` for `AND`; `0.175 vs 0.417` for `XOR`; `0.158 vs 1.508` for `MAJ`). In every rule, smaller subgroups (`{H, P, C}` or `{P, C}`) outscore the whole organization on at least **85%** of states.

## 4. The "shadow AI" surprise at `d = 0, v = 0`

Look at the opposite corner: the platform officially routes 100% of decisions through the human (`d = 0`), but the human quietly rubber-stamps the AI (`v = 0`). Because the client feeds the AI, the AI feeds the human, and the human feeds the platform, the four parts lock into a **1.5085-bit** four-node loop—capturing **16 / 16 (100%)** states under `XOR` and **4 / 16** under `AND` and `MAJ`. Unacknowledged rubber-stamping integrates the AI *more* tightly into the human's loop than official full automation does.

## 5. Five PyPhi 4.0 bugs caught in the rubber-stamp limit

Probing tiny human override weights (`v = 1e-4, 1e-6, 0`) turned up five concrete issues in PyPhi 4.0 itself (logged in `results/pyphi_audit.json`):
- Leaving `cm=None` defaults to an all-ones connectivity matrix, slowing `v = 0` runs by **10.7×–24.2×** and returning **6 spurious negative `Φ` values** on disconnected networks.
- Lowering `PRECISION` from `13` to `6` at `v = 1e-6` causes **6 partition switches**, up to **0.379 bits** of error on `XOR`, and false-positive `Φ > 0` on `AND` and `MAJ`.
- Negative `sia.phi` values (appearing on **2,063 / 25,872** evaluations) break node-relabeling symmetry on **15 / 48** tested states (up to **0.633 bits**), while positive `Φ` values stay invariant to `10⁻¹⁶`.
- A `1e-6` ghost edge triggers a **76×–186×** slowdown because `infer_edge()` uses exact float inequality, and `backward_tpm()` adds `1.11e-16` drift when marginalizing a read-only human node.

---

*Full code, controls, and exact tables: [`org_frontier/studies/asymmetric_agency_automation_n4/`](../../org_frontier/studies/asymmetric_agency_automation_n4/FINDINGS.md).*
