# Pre-Registered Hypotheses: Centralized Broadcast vs. Peer-to-Peer Gossip Consensus (`n = 4`)

**Study ID:** `broadcast_vs_gossip_consensus_n4`  
**Branch:** `study/dec18-broadcast-gossip-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` (pinned PyPhi `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`)

## Research Question

Does centralized 1-to-3 algorithmic broadcasting (`A -> {H1, H2, O}` with tunable return feedback `r in [0, 1]`) destroy whole-system integrated information (`Phi_s`) relative to decentralized peer-to-peer gossip consensus topologies—even when both architectures achieve identical steady-state consensus accuracy—and what is the exact return-feedback threshold `r*` at which centralized broadcast recovers whole-system integration?

## System Specification (`n = 4`)

- **Nodes:** `0: A` (Algorithmic Broadcaster / Peer 0), `1: H1` (Human Peer 1), `2: H2` (Human Peer 2), `3: O` (Oversight / Outcome Peer).
- **Topologies (9 main + 5 fine-feedback scan points):**
  1. `broadcast_r0.00` (`r = 0.00`, pure 1-to-3 feedforward broadcast, 3 cross-edges)
  2. `broadcast_r0.25` (`r = 0.25`, weak return feedback, 6 cross-edges)
  3. `broadcast_r0.50` (`r = 0.50`, moderate return feedback, 6 cross-edges)
  4. `broadcast_r0.75` (`r = 0.75`, strong return feedback, 6 cross-edges)
  5. `broadcast_r1.00` (`r = 1.00`, full return feedback, 6 cross-edges)
  6. `gossip_ring` (bidirectional 4-cycle `0<->1<->2<->3<->0`, 8 cross-edges, fan-in 3 per node including self)
  7. `gossip_directed_ring` (directed 4-cycle `0->1->2->3->0`, 4 cross-edges, fan-in 2 per node including self)
  8. `gossip_asymmetric` (directed 4-cycle plus 2 reverse chords `1->0, 3->2`, 6 cross-edges — exact cross-edge match to `broadcast(r > 0)`)
  9. `gossip_pairwise` (uniformly random pairwise matching schedule across the 3 perfect matchings of `K_4`, active fan-in 2 per node per step)
  - **Fine feedback threshold scan (`eps = 0.05`, all 4 rules):** additional `r in {0.05, 0.10, 0.15, 0.20, 0.35}` for `broadcast(r)` (20 additional networks; 128 unique networks total).
- **Logic Rules (4):**
  - `MAJORITY`: `1` if `sum(inputs) > k/2`, `0` if `sum(inputs) < k/2`, `0.5` on exact ties (`sum(inputs) == k/2`).
  - `COPY_WEIGHTED`: linear stochastic voter/copy rule `P(x_i' = 1) = sum_j w_{ij} x_j` (for broadcast followers, `0.75 * x_A + 0.25 * x_i`; for broadcaster feedback, `(1/3) * (x_H1 + x_H2 + x_O)`; for gossip nodes, uniform average over active inputs).
  - `OR`: `1` if any active input is `1`, else `0`.
  - `XOR`: parity `sum(inputs) mod 2`.
- **Broadcast Feedback Blending:** For node `A` under `broadcast(r)`, `P(x_A' = 1 | x) = (1 - r) * x_A + r * f_rule(x_H1, x_H2, x_O)`, before applying independent bit-flip noise `eps`. Followers `i in {H1, H2, O}` apply `f_rule(x_A, x_i)` (with weights `0.75, 0.25` under `COPY_WEIGHTED`).
- **Noise Levels (3):** `eps in {0.0, 0.05, 0.15}`, applied per node as `p_noisy = (1 - eps) * p + eps * (1 - p)`.
- **Consensus Metrics:** Exact stationary consensus probability `P_consensus = pi(0000) + pi(1111)` (and at `eps = 0`, exact absorbing consensus probability from uniform initial states via `M^200`) plus exact stationary mean pairwise agreement.
- **IIT 4.0 Metrics:** Exact `pyphi.new_big_phi.sia()` across all 16 states and all 11 multi-node subsets (6 pairs, 4 triads, 1 full 4-node system), tracking both raw `sia.phi` and clamped `max(0.0, sia.phi)`, whole-system `Phi_4`, winning-complex `Phi_max`, full-system win rate, and per-node winning-complex inclusion rates.

## Falsifiable Pre-Registered Hypotheses (H1–H6)

- **H1 (Pure Broadcast Destroys Whole-System Integration Despite Consensus):** At `r = 0.0` (`broadcast_r0.00`), whole-system 4-node integrated information `Phi_4` is identically `0.000000` across all 4 rules and all 3 noise levels, even though `broadcast_r0.00` achieves `>= 99.0%` absorbing consensus accuracy at `eps = 0.0` under `MAJORITY` and `COPY_WEIGHTED` (matching peer-to-peer gossip consensus accuracy).
- **H2 (Peer-to-Peer Gossip Out-Integrates Matched-Fan-In Broadcast):** Pooled across all 4 rules and 3 noise levels, peer-to-peer gossip topologies (`gossip_ring`, `gossip_directed_ring`, `gossip_asymmetric`, `gossip_pairwise`) achieve strictly higher mean whole-system `Phi_4` than centralized broadcast with feedback (`broadcast_r0.25`..`broadcast_r1.00`), and exact-cross-edge-matched `gossip_asymmetric` (6 cross-edges) exceeds `broadcast_r1.00` (6 cross-edges) in pooled mean `Phi_4`.
- **H3 (Delayed & Monotonic Feedback Recovery Threshold `r*`):** In the fine feedback scan at `eps = 0.05` (`r in {0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.35, 0.50, 0.75, 1.0}`), centralized broadcast requires `r >= 0.25` to reach `>= 50%` of its `r = 1.0` whole-system `Phi_4` across all 4 rules, and `Phi_4(r)` increases monotonically with `r` for every rule.
- **H4 (Broadcaster Dominance Under Broadcast vs. Symmetric Inclusion Under Gossip):** Across winning complexes (`C*`), centralized broadcast with feedback (`r in {0.25, 0.50, 0.75, 1.0}`) exhibits broadcaster inclusion skew `P(A in C*) - mean(P(H1 in C*), P(H2 in C*)) >= +15.0 pp`, whereas symmetric gossip (`gossip_ring`, `gossip_pairwise`) exhibits `|skew| <= 1.0 pp`.
- **H5 (Rule Ordering Across Connected Topologies):** Across all connected topologies (all 4 gossip topologies plus `broadcast` with `r > 0`), pooled mean whole-system `Phi_4` follows the strict ordering `XOR > OR > MAJORITY > COPY_WEIGHTED`.
- **H6 (Random Pairwise Gossip Outperforms Static Ring Under High Noise):** At `eps = 0.15`, `gossip_pairwise` achieves strictly higher mean `Phi_4` (pooled across the 4 rules) than static `gossip_ring`.

## Pre-Registered Controls (C1–C3)

- **C1 (Feedforward & Disconnected Zero Control):** Pure feedforward broadcast (`broadcast_r0.00`) and an independent 4-node self-loop control (0 cross-edges) must both yield `Phi_4 = 0.000000` across all 16 states and all 4 rules (`max |Phi_4| <= 1e-12`).
- **C2 (Node-Relabeling Invariance on Clamped `Phi`):** Under non-trivial node permutations `pi in S_4` applied to `(TPM, CM, state)` on a stratified sample of broadcast and gossip networks, clamped `max(0.0, sia.phi)` must be invariant (`max |Delta Phi_clamped| <= 1e-9`). Any raw `sia.phi` relabeling asymmetries are recorded in the PyPhi upstream defect audit.
- **C3 (Stochasticity & Absorbing Consensus Conservation):** Every `16 x 4` TPM has entries in `[0, 1]`, expands to a row-stochastic `16 x 16` Markov matrix (`max |row_sum - 1| <= 1e-12`), and every `eps = 0.0` `MAJORITY` and `COPY_WEIGHTED` network preserves `0000` and `1111` as exact absorbing consensus states (`M[0, 0] = M[15, 15] = 1.0`).

## PyPhi 4.0 Upstream Defect Audit Plan (Read-Only)

Without modifying any file in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (verified via SHA-256 across all 77 `.py` files before and after execution), inspect and log exact `file:line` references and minimal reproducers for:
1. Negative raw `sia.phi` values returned by `pyphi.new_big_phi.sia()`.
2. Raw `sia.phi` node-relabeling asymmetries observed during C2.
3. Subset `StateUnreachableError` occurrences and pickle round-trip argument doubling.
4. `_cut_matrices(4, symmetric=True)` asymmetric matrix generation.
5. `VALIDATE_SUBSYSTEM_STATES = False` bypass during `_backward_tpm` / `Subsystem` validation.
6. `NullSystemIrreducibilityAnalysis.to_json()` `KeyError`.
7. `jsonify.dumps(sia)` tie-dropping warnings.
8. Dead-code `partitions == "GENERAL"` branch in `new_big_phi/__init__.py`.
9. `copy.deepcopy(Subsystem)` stripping `ExplicitTPM` subclassing.
10. Disclosure of the unused `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` stub.
