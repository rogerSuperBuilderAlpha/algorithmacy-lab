# When an Audit Log Expands — or Quietly Splits — Human–Algorithm Coordination

**Study:** [`org_frontier/studies/delayed_feedback_audit_memory_n4/`](../../org_frontier/studies/delayed_feedback_audit_memory_n4/)  
**Date:** December 18, 2026

Organizations rarely let humans and algorithms adjust to outcomes in real time. Instead, they insert a **1-step audit log or memory buffer**: a human decision-maker (`H`) and an algorithm (`A`) produce an immediate outcome (`O`), a log (`L`) records that outcome one step later, and future decisions read from the log rather than the live outcome.

We asked a simple structural question using Integrated Information Theory (IIT 4.0) and PyPhi: **does inserting a 1-step audit memory buffer `L` expand the system's integrated boundary from 3 nodes `{H, A, O}` to 4 nodes `{H, A, O, L}`, or does it fracture the system into a tight `{H, A}` dyad separated from the outcome–log chain?**

Across **105 unique 4-node networks** and **19,888 exact `pyphi.new_big_phi.sia()` evaluations** (all 3 controls passing), three sharp findings emerged.

---

### 1. A Fresh 1-Step Audit Loop Expands Integration Only Under `XOR` — and Fractures Under `AND` and `MAJ`

When feedback runs purely through a fresh 1-step audit buffer (`f = 1.0, s = 0.0, eps = 0.05`):
- Under **`XOR`** (difference-sensitive coordination), the 1-step delay loop `{H, A} -> O -> L -> {H, A}` binds all four nodes into a single irreducible **4-node complex `{H, A, O, L}` on 100% (8/8)** of positive-`Phi` states (`mean clamped Phi_4 = 0.436225` bits).
- Under **`AND`** (conjunctive gating), 4-node `{H, A, O, L}` wins **0% (0/14)** of states (`mean clamped Phi_4 = 0.124833` bits). Instead, the system fractures into the 2-node decision dyad `{H, A}` (8/14 = 57.1%) plus competing 3-node sub-triads `{A, O, L}` and `{H, O, L}` (2/14 each).
- Under **`MAJ`** (majority voting), `mean clamped Phi_4 = 0.000000` bits across the entire 15-cell main grid. At `(f = 1.0, s = 0.0)`, integration splits evenly across `{H, A}`, `{A, O, L}`, and `{H, O, L}` (4/12 states each).

### 2. Sticky Audit Logs Collapse 4-Node Integration Immediately

Real audit logs are rarely memoryless: they retain prior state with inertia `s`. Even under `XOR` at full lagged feedback (`f = 1.0`), adding just **50% self-retention (`s = 0.50`)** to the audit buffer collapses 4-node `{H, A, O, L}` wins from **100% (8/8) down to 0% (0/16)**, drops `mean clamped Phi_4` from `0.436225` to `0.068887` bits, and snaps the winning complex completely into the 2-node `{H, A}` dyad (`16/16`, `O = L = 0.0%`). Once the archive is frozen (`s = 1.0`), `{H, A}` wins **100%** of positive-`Phi` states across `AND` (`8/8`), `XOR` (`16/16`), and `MAJ` (`4/4`).

### 3. The Surprise: Even a Strictly Read-Only Audit Log Changes the System's Boundary

We pre-registered (`H1`) that when feedback ignores the audit log completely (`f = 0.0, s = 0.0`), `L` would be expelled and the 3-node triad `{H, A, O}` would win 100% of positive-`Phi` states. `L` was indeed expelled (`0.0%` inclusion, `Phi_4 = 0.0` bits) — **but `H1` was refuted.**

Under `XOR` at `(f = 0.0, s = 0.0)`, the 2-node dyad `{H, A}` uniquely won **16/16 (100%)** of states (`1.402154` bits vs `1.377551` bits for `{H, A, O}`). Why? Because an active read-only log `O -> L` acts as a **passive retrospective witness**. Fixing the current state of `L(t)` pins down the prior outcome `O(t-1)` with probability `0.95`, sharpening the cause repertoire of `{H, A}` enough to outcompete `{H, A, O}`. Severing `O -> L` (`s = 1.0`) erases that witness, drops `Phi({H, A})` to `0.000000` bits, and restores `{H, A, O}` to **8/8 (100%)** wins.

### 4. PyPhi 4.0 Upstream Audit

Running the study also reproduced **8/10** upstream PyPhi 4.0 software-engineering defects (pinned `b78d0e342`), including 1,398 negative raw `sia.phi` values (min `-2.002515` bits), 40/704 raw relabeling asymmetries (0 clamped), 1,168 live `StateUnreachableError` pickle-doubling events at `eps = 0.0` (which also caused the `eps = 0.0 -> 0.01` jump that refuted `H5`), `ExplicitTPM.conditionally_independent()` crashing with a broadcast `ValueError` on 2D state-by-node TPMs, `maximal_complex()` singleton/`NullPhiStructure`/relabeling-flip defects, `1e-9` ghost-edge sensitivity in `infer_cm()`, and 32/63 asymmetric matrices from `_cut_matrices(4, symmetric=True)`. All 77 `site-packages/pyphi` files remained untouched on disk.
