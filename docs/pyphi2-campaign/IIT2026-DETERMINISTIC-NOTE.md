# IIT 4.0 (2026) Deterministic Collapse and Low-Noise Scaling Note for algorithmacy-lab

**Date:** 2026-12-29
**PyPhi targets tested:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`), compared against `IIT_4_0_2023`
**Experiment script and data:** `/tmp/pyphi-campaign-scratch/exp_109_iit2026_deterministic.py`, `exp_109_pr185.json`, `exp_109_main.json`

## 1. Summary

Under `IIT_4_0_2026` (the default formalism in PyPhi 2.0), every strictly deterministic system has `phi_s = 0`. This is an intentional consequence of the intrinsic-differentiation requirement introduced in Mayner, Marshall, and Tononi (2026), and it is explicitly documented in PR #185 (`docs/theory/intrinsic-information.md`, section "Deterministic networks"). Behavior matches the documentation; there is no upstream bug or documentation contradiction.

For `algorithmacy-lab`, this characterization establishes three operational rules for experimental design:

1. **Strict determinism (`eps = 0`) always yields `phi_s = 0` under `IIT_4_0_2026`.** Across 176 reachable strictly deterministic systems (binary `n = 2..4` canonical gates, random deterministic TPMs, bijections, ternary `n = 2` including `ternary_swap`, and a background-conditioned `n = 4 -> 3` deterministic subsystem), 0 of 176 had `phi_s > 0` under `IIT_4_0_2026` (while 84 of 176 had `phi_s > 0` under `IIT_4_0_2023`). Distinctions, relations, and `big_phi` remain nonzero because the differentiation cap applies only to `phi_s`.
2. **Partial determinism preserves `phi_s > 0` if and only if both cause and effect differentiation are positive at the evaluated state.**
   - Effect differentiation `i_diff^e(s) = -log2 p(s_e* | s)` requires at least one unit in the system to have a non-deterministic outgoing transition from the current state `s`.
   - Cause differentiation `i_diff^c(s) = -log2 p(s_c* | s)` requires the current state `s` not to have a single deterministic predecessor with posterior probability 1.
   - Example: a 3-unit XOR ring with noise `eps = 0.05` on only one unit gives `phi_s = 0.074001 = -log2(0.95)`. A 3-unit XOR ring with noise only on the current state `(0,0,0)` gives `phi_s = 0.222002 = -3 log2(0.95)` because `(0,0,0)` has two predecessors (`i_diff^c = 0.89327`). By contrast, a bijective 3-unit copy ring with noise only on `(0,0,0)` gives `phi_s = 0` because `(0,0,0)` is its own unique predecessor (`i_diff^c = 0`, even though `i_diff^e = 0.22200`).
3. **`phi_s(eps)` is continuous as `eps -> 0`, with an architecture-dependent power law `O(eps^d)` and an inverted-U peak at moderate noise.**
   - There is no jump discontinuity in `phi_s(eps)` at `eps = 0`: `lim_{eps -> 0+} phi_s(eps) = 0 = phi_s(0)`.
   - **Linear `O(eps)` class:** When every unit's single-bit flip from a distinct predecessor can reach `s` (or `i_diff^e` binds), `phi_s(eps) ~ (n / ln 2) * eps`. Observed on `xor_ring_n3`, `copy_ring_n3`, `ats_triad_mediator`, `irreducible_control`, and `parity_ring_n4`, all remaining positive down to `eps = 1e-13` (ratio `phi_s / (-n log2(1 - eps)) = 1.0000`).
   - **Higher-order `O(eps^d)` class (conjunctive suppression):** When the evaluated state `s` is a unanimity or conjunctive state whose nearest non-predecessor output lies at Hamming distance `d >= 2`, cause differentiation scales as `i_diff^c(s) = O(eps^d)`. On `and_ring_n3` at `(1, 1, 1)` (`d = 2`), `i_diff^c(eps) ~ (3 / ln 2) * eps^2`, so `phi_s` snaps to `0.0` under `config.numerics.precision` for `eps <= 1e-8` and is suppressed by 12,730x relative to `IIT_4_0_2023` at `eps = 0.01` (`0.0004475` vs `5.6964`).
   - **Inverted-U noise optimum:** Because differentiation rises with `eps` while partition integration falls with `eps`, `phi_s(eps)` peaks at an architecture-specific noise level `eps*`:

| Model (`n`, state) | Scaling as `eps -> 0+` | First `phi_s > 0` on grid | Peak `phi_s` (2026) | Peak `eps*` | `phi_s` (2023) at `eps = 0` |
|---|---|---|---|---|---|
| `xor_ring_n3` (3, `(0,0,0)`) | `O(eps)` | `1e-13` | `0.737715` | `0.20` | `1.500000` |
| `copy_ring_n3` (3, `(1,0,0)`) | `O(eps)` | `1e-13` | `0.703396` | `0.15` | `2.000000` |
| `and_ring_n3` (3, `(1,1,1)`) | `O(eps^2)` | `1e-6` | `0.720347` | `0.30` | `6.000000` |
| `ats_triad_mediator` (3, `(1,1,1)`) | `O(eps)` | `1e-13` | `0.657220` | `0.15` | `2.000000` |
| `irreducible_control` (3, `(1,1,0)`) | `O(eps)` | `1e-13` | `0.456009` | `0.10` | `0.830075` |
| `parity_ring_n4` (4, `(1,0,1,0)`) | `O(eps)` | `1e-13` | `1.110953` | `0.20` | `4.000000` |

## 2. Two Secondary Observations Relevant to the Lab

1. **`big_phi` can have a tie-breaking jump at `eps = 0` (independent of 2023 vs 2026).** On `irreducible_control` at `(1, 1, 0)`, `big_phi = 1.452631` at `eps = 0` and `1.245112` at `eps = 1e-11` on both formalisms and both PyPhi versions. At `eps = 0`, mechanism `(0, 1)` has an exact purview tie between `(2,)` and `(0, 2)` (`phi = 0.415037`); any positive `eps` breaks the tie in favor of `(2,)`, reducing relation overlap.
2. **Partition tie-breaking improvement in PR #185.** On `irreducible_control` and `parity_ring_n4`, `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree on `normalized_phi` to machine precision, but when a 2-cut partition and a 4-cut partition tie on `normalized_phi`, PR #185 selects the larger unnormalized `phi_s` (for example `0.830075` vs `0.415037` on `irreducible_control` under 2023, and `1.110953` vs `0.555477` on `parity_ring_n4` at `eps = 0.2`).

## 3. Recommendations for algorithmacy-lab

- Keep archived deterministic reproductions pinned to legacy `feature/iit-4.0` (`b78d0e342`) or explicitly pass `formalism="IIT_4_0_2023"`.
- For new `IIT_4_0_2026` experiments, choose stochasticity `eps` intentionally (typically `0.05 <= eps <= 0.25`) and report whether `differentiation` or `partition` binds at the chosen `eps`.
- When comparing conjunctive (unanimity/AND) vs parity/XOR or cooptation architectures at low noise, test across a noise grid rather than a single small `eps`, because conjunctive architectures experience `O(eps^2)` cause-differentiation suppression that reverses rankings between low and moderate noise.
