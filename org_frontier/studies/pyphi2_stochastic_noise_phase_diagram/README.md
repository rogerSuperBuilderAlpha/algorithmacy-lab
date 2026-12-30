# Stochastic Noise and Temperature Phase Diagram (PyPhi 2.0)

## Question

How do whole-system integrated information and normalized partition scores change as independent unit noise increases from deterministic transitions to independent coin flips? Does deliberative parity on the Möbius heterarchy retain more integration than conformist majority dynamics or parity on the other topologies?

Run with PyPhi 2.0 PR #187, commit `404a74b810f2932712740ac0c82c6d6b4fb93b7a`, under `IIT_4_0_2026`.

## Method

- Noise grid: `epsilon = 0, 0.001, 0.01, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50`. At 0 every unit is deterministic; at 0.5 every unit is an independent fair coin flip. Additional deterministic-limit probes use `epsilon = 0.000001`.
- `d = 0` is the all-1 state. `d = 1` flips the last unit, `n - 1`, to 0.
- `conformist_ising`: majority vote among parent units, followed by an independent flip with probability `epsilon`. An even vote tie retains the unit's current state.
- `deliberative_parity`: XOR of all parent units, followed by an independent flip with probability `epsilon`.
- `coercive_one_way`: controller 0 retains its own state before noise. Each subordinate `u > 0` reads the distinct units among `0, u - 1, u`. No subordinate influences an earlier unit.
- `flat_ring`: parents `(u, (u - 1) % n, (u + 1) % n)`.
- `mobius_heterarchy`: parents `(u, (u + 1) % n, (u + n // 2) % n)`.
- `complete_graph`: all-to-all with self-loops at `n = 5`. At `n = 16`, this label denotes a four-parent dense ring, `(u, (u - 1) % n, (u + 1) % n, (u + n // 2) % n)`, to keep fan-in tractable. It is not an all-to-all graph at `n = 16`.
- `n = 5` uses `EXACT`; `n = 16` uses `UPPER_BOUND`. The primary grid contains 352 evaluations.
- Two supplementary controls are stored separately: `IIT_4_0_2023` on the same primary systems for `epsilon < 0.10`, and a Glauber temperature control under `IIT_4_0_2026`. The Glauber probability is `sigmoid(log((1 - epsilon) / epsilon) / 3 * sum(2*x_p - 1))`. For a unanimous three-parent neighborhood, its flip probability equals `epsilon`; mixed neighborhoods are noisier. It uses the primary majority rule at the two endpoints.

`partition_score` is the normalized score before the IIT 4.0 (2026) intrinsic-information requirement. IIT minimizes this score. A null analysis has no partition score; the study records `partition_score = 0` and preserves the original value in `partition_score_raw`. When the current state is unreachable at `epsilon = 0`, PyPhi rejects the analysis. Those entries are `null` and marked `unreachable_state`.

## System Results

All primary `coercive_one_way` evaluations and all primary `conformist_ising` evaluations have `phi_s = 0` and `partition_score = 0` wherever the state is defined. Supplementary `IIT_4_0_2023` majority evaluations also have zero `phi_s`. The Möbius and flat-ring parity curves are identical at `d = 0` and `d = 1`. The `complete_graph` cases have zero or undefined integration at `d = 1`.

Three primary deterministic states are unreachable: `n = 5` complete-graph majority and parity, and `n = 16` dense-ring parity, all at `d = 1`.

### n = 5, d = 0

| epsilon | Möbius parity phi_s | Flat parity phi_s | Dense parity phi_s | Möbius parity score | Flat parity score | Dense parity score | Möbius Glauber phi_s | Möbius / flat parity | Möbius parity / Möbius Glauber |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.0 | 0.00000 | 0.00000 | 0.00000 | 0.214 | 0.167 | 0.0156 | 0.00000 | undefined | undefined |
| 0.001 | 0.00722 | 0.00722 | 0.00722 | 0.213 | 0.166 | 0.0156 | 0.00722 | 1.000 | 1.000 |
| 0.01 | 0.07250 | 0.07250 | 0.06250 | 0.201 | 0.156 | 0.0154 | 0.07250 | 1.000 | 1.000 |
| 0.02 | 0.14573 | 0.14573 | 0.06250 | 0.188 | 0.146 | 0.0152 | 0.14398 | 1.000 | 1.012 |
| 0.05 | 0.37000 | 0.37000 | 0.06250 | 0.154 | 0.119 | 0.0145 | 0.17897 | 1.000 | 2.067 |
| 0.1 | 0.76002 | 0.76002 | 0.06250 | 0.107 | 0.0835 | 0.0132 | 0.18504 | 1.000 | 4.107 |
| 0.15 | 1.01902 | 0.67934 | 0.06247 | 0.0728 | 0.0566 | 0.012 | 0.23890 | 1.500 | 4.265 |
| 0.2 | 0.66657 | 0.44438 | 0.06235 | 0.0476 | 0.037 | 0.0106 | 0.19113 | 1.500 | 3.487 |
| 0.3 | 0.24476 | 0.16317 | 0.00000 | 0.0175 | 0.0136 | 0 | 0.09753 | 1.500 | 2.510 |
| 0.4 | 0.06136 | 0.04091 | 0.00000 | 0.00438 | 0.00341 | 0 | 0.03068 | 1.500 | 2.000 |
| 0.5 | 0.00000 | 0.00000 | 0.00000 | 0 | 0 | 0 | 0.00000 | undefined | undefined |

### n = 16, d = 0

| epsilon | Möbius parity phi_s | Flat parity phi_s | Dense parity phi_s | Möbius parity score | Flat parity score | Dense parity score | Möbius Glauber phi_s | Möbius / flat parity | Möbius parity / Möbius Glauber |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.0 | 0.00000 | 0.00000 | 0.00000 | 0.0278 | 0.0159 | 0.00806 | 0.00000 | undefined | undefined |
| 0.001 | 0.02309 | 0.02309 | 0.02309 | 0.0273 | 0.0156 | 0.00805 | 0.00169 | 1.000 | 13.672 |
| 0.01 | 0.23199 | 0.23199 | 0.23199 | 0.0233 | 0.0133 | 0.0079 | 0.00496 | 1.000 | 46.740 |
| 0.02 | 0.46634 | 0.46634 | 0.46634 | 0.0195 | 0.0112 | 0.0073 | 0.00673 | 1.000 | 69.311 |
| 0.05 | 1.18401 | 0.81511 | 0.79670 | 0.0113 | 0.00647 | 0.00613 | 0.00886 | 1.453 | 133.577 |
| 0.1 | 0.62854 | 0.31427 | 0.46091 | 0.00436 | 0.00249 | 0.00372 | 0.00829 | 2.000 | 75.832 |
| 0.15 | 0.22737 | 0.11368 | 0.20326 | 0.00158 | 0.000902 | 0.00164 | 0.00604 | 2.000 | 37.672 |
| 0.2 | 0.07634 | 0.03817 | 0.07384 | 0.00053 | 0.000303 | 0.000596 | 0.00371 | 2.000 | 20.600 |
| 0.3 | 0.00645 | 0.00323 | 0.00644 | 4.48e-05 | 2.56e-05 | 5.2e-05 | 0.00084 | 2.000 | 7.697 |
| 0.4 | 0.00030 | 0.00015 | 0.00030 | 2.06e-06 | 1.18e-06 | 2.28e-06 | 0.00007 | 2.000 | 3.959 |
| 0.5 | 0.00000 | 0.00000 | 0.00000 | 0 | 0 | 0 | 0.00000 | undefined | undefined |

## Findings

- **Deterministic limit.** For the 29 of 32 primary configurations defined at both endpoints, changing `epsilon` from 0 to 0.001 changes `phi_s` by at most 0.02309467 and `partition_score` by at most 0.00137705. All defined primary systems have `phi_s = 0` at `epsilon = 0` under `IIT_4_0_2026`. Positive low-noise values follow `-n * log2(1 - epsilon)`, the 2026 intrinsic-differentiation bound, until another constraint becomes smaller. Under `IIT_4_0_2023`, deterministic Möbius parity at `d = 0` has `phi_s = 3.0` at `n = 5` and `4.0` at `n = 16`. The zero at the deterministic endpoint therefore depends on the formalism.
- **Rise and decay.** Möbius parity peaks on the grid at `epsilon = 0.15` for `n = 5` (`phi_s = 1.01900`) and at `epsilon = 0.05` for `n = 16` (`phi_s = 1.18401`). At `epsilon = 0.40`, it retains 6.02% and 0.025% of those peaks, respectively. Its normalized partition score decreases monotonically throughout the grid. The 2026 system measure rises initially because the intrinsic-information cap relaxes.
- **Möbius parity versus majority.** Möbius parity strictly exceeds majority under every topology at all 144 interior comparisons (9 noise values, 2 sizes, 2 states, 4 topologies). Ratios against the primary majority mechanism are undefined because its `phi_s` is always zero. Against the supplementary Glauber control on the Möbius topology at `n = 5`, `d = 0`, the two tie at `epsilon = 0.001` and `0.01`; Möbius parity is higher elsewhere in the interior grid. Across all supplementary Glauber comparisons, Möbius parity is never lower. These comparisons cover the sampled grid points.
- **Möbius versus flat parity.** Möbius parity never has lower `phi_s` than any other parity topology in the interior grid. At low noise both are limited by the same intrinsic-information cap, while the normalized partition score already favors Möbius by `9/7 = 1.2857` at `n = 5` and `1.75` at `n = 16`. At higher noise, Möbius parity has 1.5 times the flat-ring `phi_s` at `n = 5` and 2 times at `n = 16`.
- **Complete random noise.** At `epsilon = 0.5`, 32/32 primary evaluations have exactly `phi_s = 0.0` and `partition_score = 0.0`. All 16 supplementary Glauber endpoints are also exactly zero.
- **Nonunique system states.** The `n = 5` complete-graph parity system at `d = 0` falls from positive `phi_s` at `epsilon = 0.25` to zero at `epsilon = 0.26`. PyPhi records `NONUNIQUE_SYSTEM_STATE`: tied specified states give different structures. The underlying positive value is preserved in `pre_specificity_phi`.
- **Certification at n = 16.** PyPhi returns `specified_state_certified = None` for every primary `n = 16` evaluation, because this flag is recorded only for systems with more than `2^20` states. Of 176 evaluations, 119 compared specified states exhaustively, 56 returned null analyses, and 1 was unreachable. No evaluation returned `False`. The raw values are preserved. These flags concern specified states and do not certify that the upper-bound partition is optimal.

## Full Phi-Structure at n = 5, d = 0

Relation counts are analytical combinatorial counts from `relation_computation = ANALYTICAL`.

| epsilon | topology / mechanism | phi_s | big_phi | distinctions | relations |
| ---: | --- | ---: | ---: | ---: | ---: |
| 0.0 | flat_ring / conformist_ising | 0.00000 | 110,333.3625 | 30 | 1,267,551 |
| 0.01 | flat_ring / conformist_ising | 0.00000 | 105,882.8884 | 30 | 1,267,541 |
| 0.05 | flat_ring / conformist_ising | 0.00000 | 89,219.4718 | 30 | 1,267,541 |
| 0.15 | flat_ring / conformist_ising | 0.00000 | 54,958.3370 | 30 | 1,267,541 |
| 0.3 | flat_ring / conformist_ising | 0.00000 | 20,782.4962 | 30 | 1,267,541 |
| 0.5 | flat_ring / conformist_ising | 0.00000 | 0.0000 | 0 | 0 |
| 0.0 | flat_ring / deliberative_parity | 0.00000 | 566.2500 | 11 | 2,047 |
| 0.01 | flat_ring / deliberative_parity | 0.07250 | 540.7391 | 11 | 2,047 |
| 0.05 | flat_ring / deliberative_parity | 0.37000 | 446.5571 | 11 | 2,047 |
| 0.15 | flat_ring / deliberative_parity | 0.67934 | 260.9173 | 11 | 2,047 |
| 0.3 | flat_ring / deliberative_parity | 0.16317 | 90.5751 | 11 | 2,047 |
| 0.5 | flat_ring / deliberative_parity | 0.00000 | 0.0000 | 0 | 0 |
| 0.0 | mobius_heterarchy / conformist_ising | 0.00000 | 8,393,651.1519 | 30 | 89,227,243 |
| 0.01 | mobius_heterarchy / conformist_ising | 0.00000 | 1,166,887.4680 | 30 | 12,199,915 |
| 0.05 | mobius_heterarchy / conformist_ising | 0.00000 | 1,048,997.3223 | 30 | 12,199,915 |
| 0.15 | mobius_heterarchy / conformist_ising | 0.00000 | 753,891.3797 | 30 | 12,199,915 |
| 0.3 | mobius_heterarchy / conformist_ising | 0.00000 | 297,482.4062 | 30 | 11,243,859 |
| 0.5 | mobius_heterarchy / conformist_ising | 0.00000 | 0.0000 | 0 | 0 |
| 0.0 | mobius_heterarchy / deliberative_parity | 0.00000 | 566.2500 | 11 | 2,047 |
| 0.01 | mobius_heterarchy / deliberative_parity | 0.07250 | 540.7391 | 11 | 2,047 |
| 0.05 | mobius_heterarchy / deliberative_parity | 0.37000 | 446.5571 | 11 | 2,047 |
| 0.15 | mobius_heterarchy / deliberative_parity | 1.01902 | 260.9173 | 11 | 2,047 |
| 0.3 | mobius_heterarchy / deliberative_parity | 0.24476 | 90.5751 | 11 | 2,047 |
| 0.5 | mobius_heterarchy / deliberative_parity | 0.00000 | 0.0000 | 0 | 0 |

Parity big_phi declines monotonically with noise and is identical for the flat and Möbius rings. At `n = 5`, the Möbius transition is a cyclic shift of the flat-ring transition output.

The raw majority big_phi values are large while the whole system has `phi_s = 0`, so they do not describe an integrated whole system. The output stores both raw values and `big_phi_gated_on_positive_phi_s`. Möbius majority big_phi drops from 8,393,651.15 at `epsilon = 0` to 1,196,191.16 at `epsilon = 0.000001`. Both retain 30 distinctions, but 15 distinctions change their effect purviews, and the relation count falls from 89,227,243 to 12,199,915. The same discrepancy occurs under `IIT_4_0_2023`. Flat-ring majority also changes 15 effect purviews, with only a small change in big_phi. The underlying reason for the change in purview selection was not established.

The primary sweep produced no warnings, negative values, or nonfinite values.

## Reproduction

    python org_frontier/studies/pyphi2_stochastic_noise_phase_diagram/study.py
    python ci/run_pyphi2_campaign.py --pattern pyphi2_stochastic_noise_phase_diagram
