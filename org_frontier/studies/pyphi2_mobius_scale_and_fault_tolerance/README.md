# Mobius Heterarchy Scale and Fault-Tolerance Curve (n = 6 to 28)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2026`, `mip_search="UPPER_BOUND"`, `specified_state_certified` logged on every run).

## Experimental Design

Three canonical organizational topologies are compared under deliberative noisy-parity cross-checking (`eps = 0.12`, 10 percent self-persistence, per-unit parent fan-in at most 5 in `FactoredTPM`):

1. `starks_mobius_heterarchy`: bidirectional ring plus Mobius half-twist chords and overlapping cross-tier triadic feedback loops.
2. `flat_peer_to_peer_ring`: bidirectional ring.
3. `bidirectional_hierarchy`: bidirectional binary tree.

Three stress tests are run:
- Part A (Scale Curve): `n = 6, 12, 16, 20, 24, 28` on unanimous `d = 0` and single-unit dissent `d = 1`.
- Part B (Multi-Unit Dissent): `d = 0, 1, 2, 3` distributed dissenters at `n = 12, 16, 20`.
- Part C (Node-Capture Shocks): `k_cap = 0, 1, 2, 3` distributed captured units at `n = 12, 16, 20`, measuring both hard-capture surviving subnetwork `phi_s` (captured units fixed as background conditions via `subset=`) and soft-capture whole-system `phi_s` (captured units 85 percent clamped to an external coercer).

## Main Results

### Part A: Scale Curve (n = 6 to 28)

| n | Mobius d=0 (d=1) | Flat Ring d=0 (d=1) | Bidir Hierarchy d=0 (d=1) | Certified (Mobius d=0 / d=1) |
|---:|---|---|---|---|
| 6 | 0.3721 (0.0000) | 0.3699 (0.0000) | 0.1357 (0.0000) | False / False |
| 12 | 0.5433 (0.3729) | 0.2277 (0.0000) | 0.0487 (0.0464) | False / False |
| 16 | 0.3448 (0.2058) | 0.1424 (0.0000) | 0.0149 (0.0139) | False / False |
| 20 | 0.3669 (0.1130) | 0.0848 (0.0000) | 0.0066 (0.0063) | False / False |
| 24 | 0.0942 (0.0395) | 0.0494 (0.0000) | 0.0019 (0.0018) | True / True |
| 28 | 0.1312 (0.0346) | 0.0285 (0.0000) | 0.0005 (0.0005) | True / True |

At `n = 28` (certified in 0.13 s), Stark's Mobius heterarchy reaches 0.1312 (4.6x the flat ring and 262x the bidirectional hierarchy) and preserves 0.0346 under single-unit dissent while the flat ring drops to 0.0000.

### Part B: Multi-Unit Dissent (d = 0, 1, 2, 3)

- `n = 12`: Mobius stays positive across all four levels (`0.5433 -> 0.3729 -> 0.3160 -> 0.3786`); flat ring collapses to 0.0000 at `d = 1, 2, 3`; bidirectional hierarchy collapses at `d = 2, 3`.
- `n = 16`: Mobius stays positive across all four levels (`0.3448 -> 0.2058 -> 0.1128 -> 0.2397`); flat ring collapses at `d = 1, 3`; bidirectional hierarchy collapses at `d = 2, 3`.
- `n = 20`: Mobius stays positive across all four levels (`0.3669 -> 0.1130 -> 0.1672 -> 0.1464`); flat ring collapses to 0.0000 at `d = 1, 2, 3`; bidirectional hierarchy collapses at `d = 2, 3`.

### Part C: Node-Capture Shocks (k_cap = 0, 1, 2, 3)

Hard capture creates a clean topological separation across every scale (`n = 12, 16, 20`):
- `bidirectional_hierarchy` collapses to 0.0000 at `k_cap = 1` because capturing the root disconnects the tree.
- `flat_peer_to_peer_ring` survives `k_cap = 1` as an open chain, then collapses to 0.0000 at `k_cap = 2, 3` because two distributed captures split the ring.
- `starks_mobius_heterarchy` is the only topology whose surviving uncaptured subnetwork stays strictly integrated through `k_cap = 3` at all three scales (`n = 12`: `0.0277 -> 0.0094 -> 0.0031`; `n = 16`: `0.0121 -> 0.0011 -> 0.0003`; `n = 20`: `0.0069 -> 0.0013 -> 0.0003`), and it also maintains the highest soft-capture whole-system `phi_s` at every `k_cap` and scale.

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
