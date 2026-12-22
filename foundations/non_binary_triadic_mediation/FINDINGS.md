# Findings: Beyond Binary — Ternary (q=3) Algorithmic Mediation & Alphabet Scaling (IIT 4.0 2026)

- **PyPhi commit:** `929093f0d152741ae2c10ad6af809eaf34753a51` (`wmayner/pyphi` `main`)
- **Formalism:** `IIT_4_0_2026`
- **Native $q=3$ API:** `pyphi.Substrate(marginals=[m_w, m_s, m_c], cm=cm, alphabet=3, node_labels=("W", "S", "C"))` with exact stationary $\pi$ over all $q^3$ states and exact $W \leftrightarrow C$ orbit deduplication (18/27 orbits for symmetric triads, 27/27 for unidirectional moderator).

## Exact Stationary Census: Ternary ($q=3$) & Binary ($q=2$) Reference Triads

| Architecture | $q$ | $\epsilon$ | Orbits | $H(\pi)$ (bits) | $\mathbb{E}_\pi[\varphi_s]$ | $\max \varphi_s$ | Pos. States | $\pi(\varphi_s>0)$ | $\mathbb{E}_\pi[\Phi]$ | Mean $|D|$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ternary_literacy_moderator` | 3 | 0.05 | 27/27 | 2.92 | 0.00000 | 0.00000 | 0/27 | 0.0% | 4.0645 | 1.90 |
| `ternary_literacy_moderator` | 3 | 0.10 | 27/27 | 3.62 | 0.00000 | 0.00000 | 0/27 | 0.0% | 3.4515 | 1.81 |
| `ternary_literacy_moderator` | 3 | 0.15 | 27/27 | 4.05 | 0.00000 | 0.00000 | 0/27 | 0.0% | 2.9089 | 1.73 |
| `ternary_consensus_min` | 3 | 0.05 | 18/27 | 3.34 | 0.03186 | 0.24001 | 4/27 | 16.4% | 6.2434 | 3.29 |
| `ternary_consensus_min` | 3 | 0.10 | 18/27 | 3.74 | 0.04260 | 0.30808 | 4/27 | 16.5% | 5.3296 | 3.18 |
| `ternary_consensus_min` | 3 | 0.15 | 18/27 | 4.04 | 0.04419 | 0.30656 | 4/27 | 16.5% | 4.5224 | 3.08 |
| `ternary_median_compromise` | 3 | 0.05 | 18/27 | 3.48 | 0.15977 | 0.24001 | 9/27 | 90.4% | 5.6723 | 3.71 |
| `ternary_median_compromise` | 3 | 0.10 | 18/27 | 3.85 | 0.16438 | 0.31376 | 9/27 | 81.5% | 4.6791 | 3.45 |
| `ternary_median_compromise` | 3 | 0.15 | 18/27 | 4.11 | 0.14470 | 0.31838 | 9/27 | 73.4% | 3.8352 | 3.20 |
| `ternary_modular_parity` | 3 | 0.05 | 18/27 | 3.72 | 0.20063 | 0.22200 | 9/27 | 90.4% | 2.4740 | 1.90 |
| `ternary_modular_parity` | 3 | 0.10 | 18/27 | 4.05 | 0.34821 | 0.42725 | 9/27 | 81.5% | 2.0701 | 1.81 |
| `ternary_modular_parity` | 3 | 0.15 | 18/27 | 4.27 | 0.27646 | 0.37673 | 9/27 | 73.4% | 1.7183 | 1.73 |
| `binary_literacy_moderator` | 2 | 0.05 | 8/8 | 2.07 | 0.00000 | 0.00000 | 0/8 | 0.0% | 2.4928 | 1.90 |
| `binary_literacy_moderator` | 2 | 0.10 | 8/8 | 2.53 | 0.00000 | 0.00000 | 0/8 | 0.0% | 2.0492 | 1.82 |
| `binary_literacy_moderator` | 2 | 0.15 | 8/8 | 2.76 | 0.00000 | 0.00000 | 0/8 | 0.0% | 1.6617 | 1.74 |
| `binary_consensus_and` | 2 | 0.05 | 6/8 | 2.17 | 0.01482 | 0.21436 | 1/8 | 6.9% | 4.1230 | 3.16 |
| `binary_consensus_and` | 2 | 0.10 | 6/8 | 2.47 | 0.03246 | 0.43197 | 1/8 | 7.5% | 3.4556 | 3.07 |
| `binary_consensus_and` | 2 | 0.15 | 6/8 | 2.67 | 0.05340 | 0.65963 | 1/8 | 8.1% | 2.8563 | 2.99 |
| `binary_modular_xor` | 2 | 0.05 | 6/8 | 1.64 | 0.20091 | 0.22200 | 4/8 | 90.5% | 2.3227 | 1.91 |
| `binary_modular_xor` | 2 | 0.10 | 6/8 | 2.33 | 0.30909 | 0.37673 | 4/8 | 82.0% | 1.7962 | 1.82 |
| `binary_modular_xor` | 2 | 0.15 | 6/8 | 2.68 | 0.23507 | 0.31569 | 4/8 | 74.5% | 1.3847 | 1.75 |

## PyPhi 2.0 Non-Binary Support & Validation-Order Finding
- `pyphi.Substrate(marginals=..., alphabet=3)`, `pyphi.analyze(..., compute="sia"|"full", formalism="IIT_4_0_2026")`, and `pyphi.actual.account(...)` all run natively and accurately on $q=3$ substrates.
- `pyphi.macro.complexes` does **not** yet support non-binary substrates, and exhibits a validation-order inconsistency: `_normalized_history` (`pyphi/macro/tpm.py:1077`) rejects valid $q=3$ states containing `2` with a misleading binary-history error (`each history entry must be a binary universe state of length 3; got (0, 1, 2)`) before checking substrate alphabet sizes, while binary-looking states like `(0, 0, 1)` on the same $q=3$ substrate slip past `_normalized_history` and fail later inside `_validate_units` (`pyphi/macro/tpm.py:979`) with `the substrate must be binary; got alphabet sizes (3, 3, 3)`.
