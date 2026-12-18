# Full port automation pushes the dockworkers out, and a direct floor radio splits the terminal in two

Container ports sit at the boundary between physical labor and automated dispatch. Four actors have to stay in sync every minute: the **Vessel (`V`)**, the **Crane and Dockworker Crew (`C`)**, the **Terminal Operating System AI (`T`)**, and the **Drayage / Trucking Dispatcher (`D`)**.

We modeled this 4-node terminal using exact Integrated Information Theory (IIT 4.0) in PyPhi (`26,400` exact `sia` calls across `150` parameter cells, all three validation controls passing). We swept two operational levers:
- **TOS automation (`a`)** from `0.0` (manual operations) to `1.0` (the AI mediates berth and gate scheduling and treats the crane crew as a downstream actuator).
- **Direct crew–dispatcher floor radio (`f`)** from `0.0` (no side channel) to `1.0` (crane crew and trucking dispatcher coordinate directly by voice, bypassing the AI).

We tested all combinations across three coordination rules (`AND`, `XOR`, and `MAJ`) plus a full noise sweep and deterministic anchors.

## What happened

1. **Full automation expels the dockworkers—and does not even hold the automated triad together.**  
   At full TOS automation with no floor radio (`a = 1.0, f = 0.0`), crane crew inclusion in the winning complex drops to **`0.0%`** under every rule. We predicted that the remaining three nodes—Vessel, TOS AI, and Drayage `{V, T, D}`—would capture at least `75%` of states. That hypothesis was **refuted**: `{V, T, D}` won only `14.3%` of positive states under `AND`, `12.5%` under `MAJ`, and **`0.0%`** under `XOR`. Instead, the automated terminal fractured into pairs—under `XOR`, Vessel and Drayage `{V, D}` locked together on `16/16` states, leaving out both the crew and the AI.

2. **A full floor-radio backchannel rescues the crew by islanding them from the rest of the port.**  
   Turning the direct crew–dispatcher radio all the way up under full automation (`a = 1.0, f = 1.0`) brought crew inclusion back to **`100%`** across all three rules—just as predicted—but produced **`0.0%`** unique 4-node wins. In every single state (`16/16` across `AND`, `XOR`, and `MAJ`), the winning complex was the human floor dyad `{C, D}`, completely cutting off the Vessel and the TOS AI (`0.0%` inclusion).

3. **Whole-terminal integration only exists in the hybrid middle.**  
   All four extreme designs—manual without radio `(0,0)`, manual with radio `(0,1)`, full TOS without radio `(1,0)`, and full TOS with full radio `(1,1)`—had **`0.000000`** mean 4-node integration ($\Phi_4$). Every logic rule peaked strictly in the interior (`0 < a < 1, 0 < f < 1`):
   - `AND` peaked at `(a = 0.50, f = 0.25)` (`0.057461` bits; highest overall average across the grid at `0.016298` bits, beating `XOR` at `0.015559` and `MAJ` at `0.010340`).
   - `XOR` peaked at `(a = 0.75, f = 0.50)` (`0.036044` bits).
   - `MAJ` peaked at `(a = 0.75, f = 0.50)` (`0.033512` bits).

4. **Noise erodes integration smoothly.**  
   Across all 12 corner-and-rule trajectories, increasing execution noise from `0.01` to `0.50` reduced $\Phi_4$ monotonically to `0.0`.

## What we caught in PyPhi 4.0 along the way

Following our standing rule to audit PyPhi during every experiment, we logged **6 empirically reproduced upstream PyPhi 4.0 issues** in `results/pyphi_audit.json` (with all `77` files in `site-packages/pyphi/` verified byte-for-byte unmodified):
- `maximal_complex()` tie-breaking flips winners under node relabeling (`{T, D}` ↔ `{V, T}` on tied states at `(1, 0, AND)`).
- `sia()` returned `2,555` negative $\Phi$ values across the main grid (down to `-0.875536` bits), and negative $\Phi$ was asymmetric under relabeling on `62` pairs (up to `0.435238` bits).
- Round-tripping a 2D TPM through `state_by_node2state_by_state` → `state_by_state2state_by_node` adds `2.22e-16` drift and causes `infer_cm()` to inject `306` false edges across `74/75` main networks.
- Omitting `cm` (`cm=None`) or passing a dense `cm` caused a `24.43×`–`25.45×` slowdown on a sparse 7-edge port network.
- `ExplicitTPM.conditionally_independent()` crashed with a `ValueError` on valid 2D `(16, 4)` TPMs, and `pyphi.jsonify.dumps()/loads()` silently dropped tie metadata.

**Full study, code, and data**: [`org_frontier/studies/algorithmic_maritime_port_dispatch_n4/`](../../org_frontier/studies/algorithmic_maritime_port_dispatch_n4/)
