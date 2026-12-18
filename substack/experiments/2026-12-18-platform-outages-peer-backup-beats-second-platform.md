# Adding One Peer-to-Peer Link Beats Buying a Second Platform When an Outage Hits

When a central platform goes down, most organizations reach for the same instinct: add a second platform for redundancy. In an exact Integrated Information Theory (IIT 4.0) study of 588 four-node organizational networks, we tested that instinct head-to-head against a simpler alternative — letting the worker and customer talk directly to each other.

The peer-to-peer link won by a wide margin.

## What we tested

We modeled four-node coordination networks made of a **Primary Platform (P)**, a **Worker (W)**, a **Customer (C)**, and a **Backup or Second Node (B)** across four layouts:

1. **Mediated Star:** `P` sits in the middle; `W`, `C`, and `B` only talk through `P`.
2. **Peer Backup Ring:** the same star, plus one direct backup link between `W` and `C`.
3. **Dual Hub:** two identical platforms (`P` and `B`) both serving `W` and `C`, with no direct `W–C` link.
4. **Hierarchical Tree:** a three-tier chain `B ↔ P ↔ W ↔ C`, where `C` talks only to `W`, not directly to `P`.

For each layout, we tested three decision rules — **AND** (everyone must agree), **MAJ** (majority), and **XOR** (alternating/parity) — and hit one node at a time with an outage of strength `q` from `0` (healthy) to `1` (completely down) in two ways:
- **Freeze-to-0:** the failing node locks stuck at `0`.
- **Random noise:** the failing node outputs a 50/50 coin flip.

We computed exact IIT 4.0 integrated information (`Φ_4`) on all 16 states and all 11 multi-node subgroups for all **588 unique networks** using PyPhi 4.0 (commit `b78d0e342`, with a stub `graphillion` module; all `n = 4` partitions were evaluated exactly).

## Three clear results

### 1. One peer-to-peer link cuts platform-outage collapse by 83%
In the **Mediated Star**, losing the platform `P` (`q = 1`) wiped out coordination **6 out of 6 times (100% collapse)** — no subgroup survived.

Adding a single direct link between `W` and `C` (**Peer Backup Ring**) cut total collapse from **100% down to 16.7% (1 of 6)** — an **83.3% reduction** — and lifted average surviving integration from **0.000 to 0.921 bits**. Under `XOR`, the `{W, C}` pair retained **100% (2.000 bits)** of its peak integration even when `P` was completely dead.

### 2. A second platform without a peer link still fails half the time
We predicted that **Dual Hub** (two full platforms) would be the most resilient layout. It wasn't.

When `P` failed completely:
- **Hierarchical Tree** retained **77.9%** of its baseline integration (1 of 6 collapsed), because `C` was insulated behind `W`.
- **Peer Backup Ring** retained **58.5%** (1 of 6 collapsed), because `W` and `C` could bypass `P`.
- **Dual Hub** retained only **27.4%** and suffered total collapse on **3 of 6** rule-and-mode combinations — including *both* `XOR` outage modes.

Why? Even with a backup platform `B`, both `W` and `C` still depend on `P` and have no direct channel to each other. Once `P` fails, the remaining three nodes collapse into a fragile star where `W` and `C` mirror each other and lose independent leverage over `B`.

### 3. For strict "AND" organizations, a hard freeze is deadlier than random noise
We expected a clean freeze-to-0 outage to preserve surviving subgroups better than random noise. Across all 28 non-zero outage cases, **freeze-to-0 won 0 times, random noise won 10 times, and 18 were exact ties.**

For symmetric rules (`MAJ` and `XOR`), a frozen node and a noisy node leave surviving subgroups with the exact same integration (**18 of 18 ties**). For strict **AND** rules, however, a node frozen at `0` permanently jams every downstream `AND` gate (`0 AND x = 0`), killing the subgroup completely. A noisy node flips to `1` half the time, keeping alive states where the surviving subgroup can still coordinate. (During *partial* outages, `0 < q < 1`, noise does erode whole-system integration faster than freezing — so noise hurts earlier, while a hard freeze kills conjunctive subgroups completely at `q = 1`.)

## What we also found in PyPhi 4.0

Running exact outage sweeps surfaced **5 concrete upstream issues** in PyPhi 4.0 (logged in `results/pyphi_audit.json`):
- **False-positive irreducibility near freeze (`q = 0.9999`):** Default `PRECISION = 6` reported `Φ_4 = 2.25e-6` and `4.01e-6` on two reducible `AND` states whose exact `Φ_4` at `PRECISION = 9, 12` is `0.0`, while running up to **424.7× slower** than `q = 1.0`.
- **32.04× wasted compute on `cm=None`:** Leaving `cm=None` on a network with a dead node defeats `is_strong()` short-circuiting.
- **5,602 negative `sia.phi` calls** that broke exact node-swap symmetry on **42** symmetric cell pairs (up to `0.446` bits) while positive `max(0, Φ_4)` had zero breaks.
- **`VALIDATE_SUBSYSTEM_STATES = False` bypassed** by `_backward_tpm()`, plus **16,920** proper-subset `StateUnreachableError` exceptions on states that were reachable in the full 4-node network.
- **1,484** multi-way maximal-complex ties silently collapsed by `maximal_complex()`.

---

*Full code, preregistered hypotheses, exact CSV/JSON outputs, and PyPhi audit reproducers live in [`org_frontier/studies/shock_resilience_perturbation_n4/`](../../org_frontier/studies/shock_resilience_perturbation_n4/).*
