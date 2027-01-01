# Organizational Topology Gallery: Stark's Mobius Heterarchy vs Hierarchy, Flat Ring, and Hub-and-Spoke

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Experimental Design

Five canonical organizational topologies are compared at n = 6 (exact) and n = 16, 20 (`UPPER_BOUND`), holding noise and coupling strength fixed across all five graphs within each of two dynamics panels:

1. `strict_top_down_hierarchy`: unidirectional binary tree from root to leaves.
2. `bidirectional_hierarchy`: bidirectional binary tree with upward feedback along every tree edge.
3. `hub_and_spoke_star`: central platform hub connected bidirectionally to all peripheral workers (exact single-hub star at n = 6; 2-level clustered hub-and-spoke at n = 16, 20 so per-unit parent fan-in stays at most 5).
4. `flat_peer_to_peer_ring`: bidirectional ring.
5. `starks_mobius_heterarchy`: ring plus Mobius half-twist chords and overlapping cross-tier triadic feedback loops uniting insiders and outsiders.

Panel 1 tests conformist ferromagnetic Ising alignment (`J_self = 0.5`, normalized incoming weight `J_total = 2.0 / deg`, `T = 1.0`). Panel 2 tests deliberative noisy-parity cross-checking (`eps = 0.12`, 10 percent self-persistence). Both `IIT_4_0_2023` and `IIT_4_0_2026` agree to six decimal places on all n = 6 measurements.

## Main Results

### Panel 1: Conformist Ferromagnetic Ising (n = 6)

| Topology | phi_s (all-1) | d=1 mean (pos/6) | maximal_complex | macro winner | AC half asym |
|---|---:|---:|---|---|---:|
| `strict_top_down_hierarchy` | 0.0000 | 0.0000 (0/6) | 0.1967 `[0]` | 0.1967 `[[0]]` | +1.00 |
| `bidirectional_hierarchy` | 0.0204 | 0.0000 (0/6) | 0.1800 `[2, 5]` | 0.4185 `[[0, 1], [2, 5]]` | +0.42 |
| `hub_and_spoke_star` | 0.0039 | 0.0012 (1/6) | 0.0792 `[0]` | 0.0792 `[[0]]` | +0.59 |
| `flat_peer_to_peer_ring` | 0.2064 | 0.0000 (0/6) | 0.2064 `[0, 1, 2, 3, 4, 5]` | 0.2064 `[[0]..[5]]` | +0.00 |
| `starks_mobius_heterarchy` | 0.0244 | 0.0000 (0/6) | 0.0792 `[4]` | 0.0792 `[[0]]` | +0.10 |

Under fixed incoming coupling budget `J_total / deg` with conformist Ising alignment, the degree-2 flat ring ranks first at n = 6 (0.2064), n = 16 (0.0141), and n = 20 (0.0048) because spreading a fixed ferromagnetic budget across 4 Mobius neighbors dilutes each individual edge weight.

### Panel 2: Deliberative Noisy-Parity Cross-Check (n = 6)

| Topology | phi_s (all-1) | d=1 mean (pos/6) | maximal_complex | macro winner | AC half asym |
|---|---:|---:|---|---|---:|
| `strict_top_down_hierarchy` | 0.0000 | 0.0000 (0/6) | 0.1844 `[0]` | 0.1844 `[[0]]` | +1.00 |
| `bidirectional_hierarchy` | 0.1357 | 0.0438 (2/6) | 0.3066 `[0, 2, 5]` | 0.3261 `[[0, 2, 5]]` | +1.00 |
| `hub_and_spoke_star` | 0.0452 | 0.0083 (1/6) | 0.0452 `[0, 1, 2, 3, 4, 5]` | 0.0452 `[[0]..[5]]` | +1.00 |
| `flat_peer_to_peer_ring` | 0.3699 | 0.0000 (0/6) | 0.3699 `[0, 1, 2, 3, 4, 5]` | 0.3699 `[[0]..[5]]` | +0.00 |
| `starks_mobius_heterarchy` | 0.3721 | 0.1805 (3/6) | 0.3721 `[0, 1, 2, 3, 4, 5]` | 0.3721 `[[0]..[5]]` | +0.00 |

Under deliberative parity cross-checking at fixed noise `eps = 0.12`, the ranking reverses and Stark's Mobius heterarchy leads on every metric. It achieves the highest unanimous integration (0.3721), the highest single-unit dissent resilience (mean 0.1805 across all 6 flips, 3/6 positive, compared with 0.0000 and 0/6 for the flat ring), a full 6-unit maximal complex, and exact 0.00 actual-causation asymmetry.

### Large-n Scaling (n = 16, 20, UPPER_BOUND, IIT_4_0_2026)

Under deliberative parity, Stark's Mobius heterarchy sustains high integration and single-worker dissent resilience as the organization grows:

- n = 16: Mobius `0.3448` (`d = 1`: `0.2058`), flat ring `0.1424` (`d = 1`: `0.0000`), bidirectional hierarchy `0.0149` (`d = 1`: `0.0139`), hub-and-spoke `0.0021` (`d = 1`: `0.0000`), strict hierarchy `0.0000`.
- n = 20: Mobius `0.3669` (`d = 1`: `0.1130`, 4.3x the flat ring and 55.6x bidirectional hierarchy), flat ring `0.0848` (`d = 1`: `0.0000`), bidirectional hierarchy `0.0066` (`d = 1`: `0.0063`), hub-and-spoke `0.0002` (`d = 1`: `0.0000`), strict hierarchy `0.0000`.

All `specified_state_certified` flags are recorded in `results/summary.json`.

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
