# When AI Takes Over 911 Triage, Field Override Saves the Dispatcher—Not Always the Caller

**Study:** [`org_frontier/studies/algorithmic_emergency_911_dispatch_triage_n4/`](../../org_frontier/studies/algorithmic_emergency_911_dispatch_triage_n4/)

Emergency 911 centers are adding AI voice and priority triage systems between the person calling for help and the crew sent into the field. The usual pitch is simple: keep a human in the loop, give responders an override, and the system stays accountable.

We tested that claim with exact Integrated Information Theory (IIT 4.0) using PyPhi across 135 four-node networks modeling a Caller (`C`), a Human Dispatcher (`D`), an AI Voice/Priority Triage engine (`A`), and a First Responder Unit (`R`) — 22,549 exact whole-system `sia()` evaluations in all.

## What happens when AI runs triage alone

Without a live responder field-override loop (`o = 0.0, eps = 0.05`), cranking up AI triage automation (`a`) triggers a sharp handoff:
- From `a = 0.0` to `0.25`, the traditional Caller–Dispatcher pair `{C, D}` holds `100%` of states.
- At `a = 0.50`, `{C, D}` and the automated AI–Responder loop `{A, R}` tie across all 16 states (`0.563526` bits each).
- By `a = 0.75` and `a = 1.0`, `{A, R}` takes over `100%` of states (`1.671429` bits at `a = 1.0`), completely expelling both the Caller and the Human Dispatcher to `0.0%` inclusion and driving 4-node integration to `0.000000` bits.

## The surprise: field override rescues the dispatcher, not necessarily the caller

We pre-registered the expectation (H2) that turning on a full responder field-override loop (`a = 1.0, o = 1.0, eps = 0.05`) would bring both the Caller and the Human Dispatcher back into the dominant causal core (`>= 50%` of positive-`Φ` states) across every decision rule.

The data **refuted H2**:
- Under **`XOR`** (difference-sensitive integration), field override works completely: both Caller `C` and Dispatcher `D` recover to `100.00%`, and the full four-node system `{C, D, A, R}` uniquely wins `8/8` positive-`Φ` states (`mean Φ_4 = 0.654337` bits).
- Under **`AND`** (unanimous escalation), the Dispatcher recovers to `66.67%`, but the Caller stalls at `44.44%`, with `0.00%` unique four-node wins (`mean Φ_4 = 0.182093` bits).
- Under **`MAJ`** (majority vote), the Dispatcher recovers to `71.43%`, while the Caller drops to `28.57%`, again with `0.00%` unique four-node wins (`mean Φ_4 = 0.000000` bits), fracturing mostly into the internal `{D, A}` pair (`6/14` states).

Across the full 75-cell main grid, mean four-node integration strictly ordered `XOR (0.054388 bits) > AND (0.021892 bits) > MAJ (0.003302 bits)`, and all 12 noise curves decayed smoothly to `0.000000` bits at `eps = 0.50`.

## Why this matters for 911 design

Adding an override button for field crews is not enough on its own. If the dispatcher, AI engine, and responder combine signals by unanimous agreement (`AND`) or majority vote (`MAJ`), the override loop reconnects the *staff* while still leaving the *caller* outside the system's causal core more than half the time. Only when the decision rule stays sensitive to disagreements between caller, dispatcher, AI, and field crew (`XOR`) does the entire four-party emergency response hold together as one integrated system.

## Upstream PyPhi 4.0 findings

Alongside the study, our standing PyPhi 4.0 audit (`results/pyphi_audit.json`) reproduced 8/10 tracked upstream defects on unmodified PyPhi `b78d0e342`, including `2,227` negative raw `sia.phi` calls (down to `-4.118731` bits), `45` raw node-relabeling asymmetries (up to `0.966000` bits, with `0` clamped asymmetries), `72/75` `ExplicitTPM.infer_cm()` round-trip mutations adding `377` false edges, an `8.76×` `cm=None` slowdown, `NullPhiStructure` missing `.node_indices`, `StateUnreachableError` pickle message doubling (`58 -> 104` chars), and `32/63` asymmetric matrices from `_cut_matrices(4, symmetric=True)`.
