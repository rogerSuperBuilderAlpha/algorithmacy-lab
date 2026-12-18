# When a robotaxi fleet routes on its own plan, sharing city traffic signals does not bring the driver and the city back into one system

*Algorithmacy lab, experiment notes — December 18, 2026*

Robotaxi fleets route their own vehicles, while cities run the traffic signals. We asked a structural question: when a fleet's router follows its own proprietary plan, does traffic coordination split into a closed vehicle–router pair that leaves out the human driver and the city controller? And does shared vehicle-to-infrastructure (V2I) corridor feedback put all four back together?

We modeled four binary nodes — Human Driver (`H`), Autonomous Vehicle (`V`), Fleet Router (`R`) and Municipal Traffic Controller (`T`) — and swept fleet routing autonomy / proprietary override (`a`) against municipal V2I coupling (`m`), each from `0` to `1` in steps of `0.25`, under three coordination rules: `AND` (strict gate), `MAJ` (quorum) and `XOR` (conflict-sensitive parity). A separate sweep raised sensor/communication noise `eps` from `0.01` to `0.50`. That is 75 main-grid cells plus 60 noise cells, 13,536 exact IIT 4.0 `sia` evaluations, with all three controls passing.

## What we found

- **With no V2I, full proprietary routing leaves the driver and the city out.** At `a = 1, m = 0`, driver and controller inclusion are both **0.0%** under all three rules. Under `AND` and `MAJ` the vehicle–router pair `{V, R}` is the unique winner on **100%** of states with positive integration (4/4 and 16/16). Under `XOR`, though, no state keeps any positive integration at all, so there is no routing dyad either (H1 refuted).
- **The takeover starts early, but not in a steady way.** Without V2I, `{V, R}` capture reaches at least half of positive states by `a = 0.25` under `AND` and `MAJ`. Under `XOR` it reaches half only at `a = 0.75` and drops to zero at `a = 1`, where every complex collapses (H2 refuted).
- **Full V2I does not restore the four-part corridor under full proprietary routing.** At `a = 1`, raising `m` from `0` to `1` leaves the unique four-node win rate at **0%** in every rule. Under `XOR`, `{H, V, T}` wins all 16 states: the driver and the city are back in, but the router is left out. Under `MAJ`, `{V, R}` still wins 8 of 12 positive states. Four-node integration does appear with full V2I when the router is not proprietary (`a = 0, m = 1`, `XOR`: 8/16 states) (H3 refuted).
- **`XOR` produces the most four-node wins, but not the highest four-node integration.** Across the grid, `{H, V, R, T}` is the unique winner on 34 states under `XOR`, 2 under `AND`, and 0 under `MAJ`. In the middle of the grid, though, mean four-node integration is `0.058838` bits for `AND`, `0.051737` for `XOR`, and `0.013347` for `MAJ` (H4 refuted).
- **Noise steadily weakens integration.** At `(a, m) = (0.5, 0.5)`, mean four-node integration falls at every noise step and reaches zero at `eps = 0.50` under all three rules (H5 supported).

## PyPhi notes

Running these experiments surfaced eight reproducible issues in pinned PyPhi 4.0, logged with file and line references in `results/pyphi_audit.json`. Leaving out the connectivity matrix makes PyPhi assume every node is connected (`pyphi/network.py:94`), which ran **51.88x** slower at `MAJ (1, 0)` and returned negative `sia.phi` down to `-0.540581` on a disconnected system. A ghost V2I coupling of `1e-6` added six edges under `XOR` and slowed evaluation **127.09x** (`pyphi/tpm.py:473`). Negative `sia.phi` appeared on **32.65%** of calls and broke relabeling invariance on 61 of 71 negative pairs.

## A caution

This is a minimal four-node binary model, not data from real roads. Four of five substantive predictions were refuted: proprietary routing does exclude the driver and the city when there is no V2I, but adding shared city signals under full proprietary routing rearranges the corridor into other groupings rather than uniting all four.

*Method details, code and every number:* [`org_frontier/studies/autonomous_vehicle_traffic_coordination_n4/`](../../org_frontier/studies/autonomous_vehicle_traffic_coordination_n4/).  
The calculation uses exact IIT 4.0 PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`); one unused helper library (`graphillion`) is replaced by a stub, disclosed in the study.
