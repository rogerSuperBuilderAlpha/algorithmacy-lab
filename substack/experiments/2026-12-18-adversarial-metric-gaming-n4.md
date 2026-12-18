# When the Metric Becomes the Target, Ground Truth Leaves the System

*Study:* [`org_frontier/studies/adversarial_metric_gaming_n4/`](../../org_frontier/studies/adversarial_metric_gaming_n4/)

Goodhart's Law is one of the most quoted aphorisms in organizational life: *when a measure becomes a target, it ceases to be a good measure.* Usually we talk about it as a measurement error or a bad incentive. Here we asked a sharper structural question using Integrated Information Theory (IIT 4.0) and PyPhi: **what happens to the causal boundary of a four-party system when an agent starts gaming a proxy metric—and can a direct audit put reality back inside the loop?**

## The Four-Node Setup

We built a four-node system `(U, P, A, T)`:
- **`U`** — the Strategic Agent choosing actions in response to the score and proxy.
- **`P`** — the Proxy Metric meant to track reality.
- **`A`** — the Scoring Algorithm rewarding or penalizing based on the proxy.
- **`T`** — the True Outcome in the real world.

We varied two knobs across three coordination rules (`AND`, `XOR`, and `MAJ`):
1. **Gaming intensity `g`** from `0.0` (proxy `P` faithfully tracks `T`) to `1.0` (agent `U` manipulates `P` directly, severing `P` from `T`).
2. **Auditor recalibration `r`** from `0.0` (algorithm `A` scores only off `P`) to `1.0` (`A` re-anchors directly to `T`).

In total we ran **105 unique sweep networks** plus **12 node-reversal control networks**—**20,592 exact `pyphi.new_big_phi.sia()` calls** across all 11 multi-node subsets and 16 states.

## Finding 1: Metric Gaming Creates a Self-Referential Bubble That Expels Ground Truth

When the proxy is aligned (`g = 0.0, r = 0.0, eps = 0.05`), True Outcome `T` sits inside the winning complex on **100%** of positive-$\Phi$ states across all three rules (`AND`, `XOR`, `MAJ`).

When gaming reaches `g = 1.0` with no auditor (`r = 0.0`), **True Outcome `T` drops to 0.00% inclusion across every rule**, and 4-node integration collapses to `0.000000` bits. Every single positive-$\Phi$ state is won strictly inside `{U, P, A}`:
- Under `XOR`, the three-node Goodhart bubble `{U, P, A}` uniquely wins **100% (8/8)** of positive-$\Phi$ states (`0.438635` bits). In fact, under `XOR`, ground truth `T` is already completely expelled at mid-level gaming `g = 0.50`.
- Under `AND`, the system shrinks to the two-node metric-scoring dyad `{P, A}` (`2/2`, `0.208929` bits).
- Under `MAJ`, it splits between `{P, A}` (`6/8`) and `{U, P}` (`2/8`) (`0.357364` bits).

Goodhart's Law is not just noisy measurement: in exact IIT 4.0, it is a **boundary collapse** in which agent, metric, and algorithm form a closed self-referential loop while reality becomes a causally severed downstream sink.

## Finding 2: Direct Auditing Only Re-Integrates the Whole System Under Difference-Sensitive (`XOR`) Coordination

We pre-registered the hypothesis (H2) that turning on full auditor recalibration (`g = 1.0, r = 1.0`) would bring True Outcome `T` back above 50% with positive 4-node $\Phi_4$ across all three rules. **The data refuted it:**
- **`XOR`** fully re-integrates all four nodes: `T` returns to **100%**, unique 4-node `{U, P, A, T}` hits **100% (8/8)**, and mean $\Phi_4 = 0.416703$ bits.
- **`AND`** restores `T` to **100%**, but **only by shedding `U` and `P`** into an isolated 2-node audit dyad `{A, T}` (`1/1`, `0.104464` bits, $\Phi_4 = 0.000000$).
- **`MAJ`** fails to restore `T` even to 50%: `T` reaches only **42.86%** (`AT: 3`, `PA: 2`, `UP: 2`, $\Phi_4 = 0.000000$), because the gamed sub-bubbles `{P, A}` and `{U, P}` still win a majority (57.14%) of positive-$\Phi$ states.

Adding a direct audit does not automatically heal a gamed organization. Under majority voting, the gamed proxy loop can still out-integrate the audit channel; under strict conjunctive (`AND`) rules, the auditor and ground truth simply split off into their own dyad.

## Finding 3: Two Other Surprises (Rule Ordering and Noise Unlocking)

Two more pre-registered predictions were refuted by the exact numbers:
1. **`MAJ` beat `AND` across the 45-cell main grid** (`XOR 0.287579 > MAJ 0.057013 > AND 0.017408` bits), because 3-input `AND` fires on only one of eight input states while `MAJ` stays active across half the state space.
2. **A tiny amount of noise unlocks deterministic `AND` and `MAJ` systems:** 7 of 12 corner noise curves jumped upward from `eps = 0.0` to `eps = 0.01` (for example, aligned `MAJ` jumped from `0.086466` to `0.578862` bits) because deterministic dynamics left 1,265 states unreachable at zero noise. From `eps = 0.01` to `0.50`, every curve decayed smoothly to `0.0`.

## What the Run Exposed in PyPhi 4.0

Running 20,592 exact `sia()` calls also served as an empirical stress test of PyPhi 4.0 (pinned `b78d0e342`, verified untouched across all 77 files). We reproduced **9 of 10** upstream defects live, including **1,539 negative raw `sia.phi` calls** (down to `-4.519405` bits), **14 clamped node-relabeling asymmetries** (up to `0.878901` bits when reversing node order), a **`31.65×` slowdown** from `cm=None`, a **`38.91×` slowdown** from a `1e-9` ghost edge, `19/48` 1-node singletons and `13/48` `NullPhiStructure` returns from `maximal_complex()`, `1,265` `StateUnreachableError` pickle message doublings, a `ValueError` crash in `ExplicitTPM.conditionally_independent()` on 2D state-by-node TPMs, `32/63` asymmetric matrices from `_cut_matrices(4, symmetric=True)`, and `7` tie-dropping warnings in `jsonify.dumps(sia)`. Every defect is logged with exact `file:line` references in `results/pyphi_audit.json`.
