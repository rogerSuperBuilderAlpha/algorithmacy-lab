# Where You Put the Memory Changes Who Holds the Core

*Study:* [`org_frontier/studies/stateful_mediator_memory_sweep/`](../../org_frontier/studies/stateful_mediator_memory_sweep/) · *Engine:* exact IIT-4.0 PyPhi (`b78d0e342`) · *Systems:* 492 deterministic forms (3,636 reachable states) · *Verdict:* 2 supported, 5 refuted (`C1`, `C2` both pass)

---

In earlier threads (`memory` and `position_of_memory`), adding a self-loop to a mediator raised its Shapley credit share while adding one to a party did nothing. That left a bigger architectural question open: what happens when memory is not just a self-loop, but an **explicit 1-bit state register**—a user profile, a worker's private log, or a shared institutional ledger—in a 2-party + 1-platform coordination arrangement (`n = 4`)?

We tested five explicit-memory architectures against the exact complete census of memoryless 3-node strict stars (`B0`, 64 systems) using exact IIT-4.0 PyPhi across all reachable states:

1. **Platform-side memory (`{W, S, M, C}`)**: internal platform history (`P_plat_SM`, `M' = g(S, M)`) and user-profile memory (`P_plat_WCM`, `M' = g(W, C, M)`).
2. **Party-side memory (`{W, M_W, S, C}`)**: party diary (`P_party_WM`, `M_W' = g(W, M_W)`) and signal log (`P_party_WSM`, `M_W' = g(W, S, M_W)`).
3. **Shared institutional ledger (`{W, S, L, C}`)**: a record `L` read and written by both parties and the platform (`P_ledger`).

## Three Clean Findings

**1. Platform memory shrinks integration if it only watches itself, and expands it if it profiles the parties.**
In the memoryless `n = 3` census (`B0`), **37.5%** (24/64) of forms are whole-system irreducible (`whole_phi_max > 0`). Giving the platform an internal scratchpad (`P_plat_SM`) *cuts* that rate more than in half to **16.7%** (10/60): the extra register hangs off the hub as a cuttable side-branch. Giving the platform a user profile that reads both parties (`P_plat_WCM`) *expands* whole-system irreducibility to **50.0%** (30/60, `+12.5 pp`, supporting **H1**), because the profile creates a second causal bridge across the star.

**2. Party-side memory self-captures far more often than platform-side memory.**
We expected platform-side memory `{S, M}` to capture the maximal complex away from the parties, mirroring the coupled-mediator capture seen in Wave 2 O03. Instead, **H2 was refuted**: `{S, M}` enters the global maximal complex in only **20.0%** (12/60) of `P_plat_SM` systems (strictly in **6.7%**, 4/60) and **0.0%** in `P_plat_WCM`, because both parties still connect directly to `S`. By contrast, peripheral party memory `{W, M_W}` enters the global maximal complex in **68.3%** (41/60) of `P_party_WM` systems (and **65.0%** in `P_party_WSM`)—a **+48.3 percentage point** asymmetry strongly supporting **H4a**. Rather than integrating the organization, private party memory splits it into two competing 2-node cores (`{W, M_W}` and `{C, S}`) tied at `Φ = 2.0`.

**3. A shared ledger makes the whole organization irreducible—without making it the peak complex.**
`P_ledger` achieved by far the highest whole-system irreducibility rate at **78.3%** (47/60, mean `whole_phi_max = 0.6047`), beating `P_plat_SM` by **+61.7 pp** and `P_party_WM` by **+65.0 pp**. Yet **H5 was refuted** on its second clause: the full 4-node ledger wins the global maximal complex in only **1.7%** (1/60) of random deterministic forms, because deterministic 2-node loops saturate at `Φ = 2.0` and outscore the 4-node whole. In our 72-system paired canonical sweep, simple 1-step `DELAY` memory beat both `PARITY_XOR` and `STICKY_OR` on all three placements (refuting **H6** on `P_ledger`), and `MODULATED_XOR` readout coupling made `12/12` canonical `P_ledger` systems irreducible (mean `1.7013`).

## Controls & PyPhi 4.0 Upstream Audit

Both explicit controls passed 100%: **C1** (16 inert-memory registers) gave `0.0` whole-system Φ and reproduced `16/16` `B0` cores to machine precision; **C2** (20 mirrored `W ↔ C` party-memory pairs) matched `20/20` tie-aware cores to `0.0` error. Meanwhile, our mandatory PyPhi audit logged three concrete upstream bugs live on these `n = 4` runs: `partition_scheme="GENERAL"` silently zeroing `P_plat_SM_r013` (`0.678072 → 0.0`, `new_big_phi/__init__.py:350-360`), `maximal_complex()` returning `NullPhiStructure()` and raising `AttributeError` on **606** states across **251/492** systems (`new_big_phi/__init__.py:578-582, 178-191`), and silent tie-dropping breaking exact `W ↔ C` symmetry on **37** reachable states across the 20 `C2` pairs.
