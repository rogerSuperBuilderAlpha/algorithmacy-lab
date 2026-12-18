# When Crackdowns on Shadow IT Expel the Workers

*Formal vs. Informal Channels — Shadow Work & Backchannel Coordination (n = 4)*

Every real organization runs on two layers at once: the **formal platform** (`P` — the ERP, ticketing system, or approved workflow) and the **informal backchannel** (`B` — Slack DMs, WhatsApp groups, shadow spreadsheets). When workers (`W1`, `W2`) split their attention between the two, what happens to the organization's real causal core?

Using **Integrated Information Theory (IIT 4.0)** and exact **PyPhi** calculations (`pyphi 1.2.1.dev1470+gb78d0e342`, stub `graphillion`), we modeled a 4-node organization `(W1, W2, P, B)` across **158 parameter cells × 16 states × 11 subsets = 27,808 exact `Φ_4` evaluations** ([full study](../../org_frontier/studies/shadow_work_informal_channels_n4/FINDINGS.md)). We swept worker reliance on the backchannel from `β = 0` (100% formal) to `β = 1` (100% shadow) across three regimes: **Aligned Backup** (same rule on both channels), **Override Workaround** (rigid `AND` platform vs. flexible `XOR` or `OR` backchannel), and **Formal Enforcement** (platform surveillance and crackdown on the backchannel).

Three findings stood out—two of which inverted our pre-registered expectations.

---

### 1. Aligned Backups Fuse at 50/50; Incompatible Workarounds Fragment

We expected that a redundant backup running the exact same rule as the formal platform would split integration at `β = 0.5`, while a complementary workaround would fuse all four nodes into a dual-channel hybrid.

The exact opposite happened:

- **Aligned Backup (`f_P = f_B`):** At `β = 0.5`, the 4-node dual-channel hybrid `{W1, W2, P, B}` spiked sharply. Under parity (`XOR`), the 4-node hybrid became the **unique maximal complex on 50.0% (4 / 8)** of positive states (`max Φ_4 = 0.5932` bits). Under `AND` and `OR`, peak 4-node `Φ_4` jumped **2.69×** from `0.4394` (`β = 0.45`) to **`1.1798` bits** (`β = 0.50`).
- **Override Workaround (`P = AND`, `B = XOR` or `OR`):** Clashing channel rules crushed 4-node integration. In `AND_vs_XOR`, peak 4-node `Φ_4` at `β = 0.5` fell to **`0.2163` bits** (**5.45× lower** than `Aligned_Backup(AND)`), and `{W1, W2, P, B}` won **0.0% (0 / 16)** of states across all 17 tested `β` values.

When formal and informal channels speak the same logic, balanced dual-channel use reinforces the whole organization. When the backchannel exists to route around an incompatible formal rule, workers cannot fuse both logics into a single irreducible core—the organization fragments into competing subcores.

---

### 2. Shadow Takeover Starts in Specific States Long Before the 50/50 Mean Crossover

Across all three aligned rules, mean positive `Φ_4` crossed over cleanly at **`β* = 0.50`**: `{W1, W2, P}` led for all `β < 0.5`, tied at `β = 0.5`, and ceded to `{W1, W2, B}` for all `β > 0.5`. Under `XOR`, the flip was razor-sharp: **100% (8 / 8)** formal triad wins for `β <= 0.45`, and **100% (8 / 8)** shadow triad wins for `β >= 0.55`.

Under `AND` and `OR`, however, the 3-node triad only won **16.7% (2 / 12)** of positive states even at `β = 0`—the other **83.3% (10 / 12)** were already captured by bilateral worker-platform dyads (`{W1, P}`, `{W2, P}`). And in `AND_vs_XOR`, even though mean `Φ_4` did not cross until `β* = 0.50`, the shadow triad `{W1, W2, B}` already won **21.4% (3 / 14)** of states uniquely at `β = 0.10` (ahead of `{W1, W2, P}`'s **14.3%**) because the flexible backchannel activates on the exact disagreement states where the rigid formal gate stalls.

---

### 3. Two-Way Enforcement Locks `{P, B}` Together and Expels the Workers

What happens when management tries to bring shadow IT under control by coupling the formal platform `P` to the backchannel `B` with enforcement strength `μ ∈ [0, 1]`?

- **One-way surveillance (`B -> P` only):** Produces **0.0% (0 / 144)** `{P, B}` governance-dyad capture. At low backchannel reliance (`β = 0.3, μ = 1.0` in `AND_vs_XOR`), letting `P` relay `B` actually integrates all four nodes on **100% (8 / 8)** of positive states; at `β >= 0.5, μ = 1.0`, it simply hands **100%** of states to the shadow triad `{W1, W2, B}`.
- **Two-way enforcement — whether crackdown (`TwoWay_Inhibit`) or co-optation (`TwoWay_Align`):** Once enforcement coupling reaches `μ = 0.50`, the platform and backchannel form a self-referential **`{P, B}` governance-only dyad** that captures **75%–100%** of positive states. By `μ >= 0.75`, `{P, B}` is the **unique maximal complex on 100.0% (192 / 192 states in `TwoWay_Inhibit`, and 192 / 192 in `TwoWay_Align`)**, driving 4-node integration to `0.0000` (in crackdown) and **completely expelling both workers `W1` and `W2` from the organization's causal core**.

In plain terms: when formal governance shifts from passive observation to active two-way policing of shadow channels, the formal tool and the informal tool end up talking mainly to each other—and the people doing the work drop outside the loop.

---

### Instrument Note (PyPhi 4.0 Audit)

Running exact IIT 4.0 on the `β = 0.5` channel-symmetry plane exposed four reproducible PyPhi 4.0 issues logged in [`results/pyphi_audit.json`](../../org_frontier/studies/shadow_work_informal_channels_n4/results/pyphi_audit.json):
1. `maximal_complex()` silently drops exact `{W1W2P, W1W2B}` ties on **4 / 4 (100%)** tied `β = 0.5` `XOR` states, and relabeling `P <-> B` flips the returned complex on **4 / 4 (100%)** states.
2. Negative `sia.phi` appeared in **146 / 158 (92.41%)** cells (**5,558** calls, worst `-1.034606` bits), breaking exact `W1 <-> W2` symmetry **2,842** times and `P <-> B` symmetry **28** times on `Φ <= 0` (0 breaks on `Φ > 0`).
3. `system_state` cause/effect ties occurred on **22.11%** of evaluations, with **8 / 16** states on `AB_AND_b0.50` yielding different `sia.phi` across tied states (up to `0.251673` bits).
4. `Network(tpm, cm=None)` at `β = 0` suffers an **18.87×** slowdown (`459.75 ms` vs `24.36 ms`) because it defaults to an all-ones connectivity matrix.

*Reproduce the full study or fast CI gate from [`org_frontier/studies/shadow_work_informal_channels_n4/`](../../org_frontier/studies/shadow_work_informal_channels_n4/).*
