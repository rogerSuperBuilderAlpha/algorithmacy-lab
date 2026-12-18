# Findings: `asymmetric_clock_timescale_n4`

- **Study ID:** `asymmetric_clock_timescale_n4`
- **Date:** 2026-12-18
- **System:** `n = 4`, nodes `(H, A, R, O) = (0, 1, 2, 3)` on a symmetric bidirectional 4-ring with closed-neighborhood connectivity `{(i-1) mod 4, i, (i+1) mod 4}`
- **Engine:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` (pinned PyPhi `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`)
- **Scale:** `135` unique networks (`75` main `5 x 5` timescale grid at `eps = 0.05` + `60` additional corner noise points across `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), `26,064` exact `sia()` calls (`23,760` sweep + `2,304` C2 relabeling), runtime `197.40 s`.
- **Pre-registration:** `hypotheses.md` committed alone as Commit 1 (`50898f45`) before any PyPhi code ran.

---

## 1. Executive Verdict Summary

- **Controls:**
  - **C1 (`eps = 0.50` null):** **PASS** — `12` corner-rule configs (`2,112` `sia()` calls), max clamped `Φ = 0.000000`.
  - **C2 (Relabeling invariance, 2,208 checks across all 24 permutations x 6 configs x 16 states):** **raw FAIL / clamped PASS** — `754/2,208` raw `sia.phi` asymmetries (`max = 0.513107` bits, caused by PyPhi's partition-order short-circuit on `phi <= 0`), `0/2,208` clamped asymmetries (`max = 0.000000` bits).
  - **C3 (PyPhi source integrity):** **PASS** — `0/77` PyPhi `.py` files modified (verified against `RECORD` sha256 digests).
  - **Environment disclosure:** A minimal unused `graphillion.py` stub exists at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` because the C++ `graphillion` wheel is not built on this Linux box; whole-system `sia()` never imports or calls `setset`. The CI install from `requirements.txt` builds that wheel, so the stub file is absent and the quick integrity line reports `graphillion_stub=False`. The 0/77 unmodified result is unchanged.

- **Hypotheses (4 Supported, 2 Refuted):**
  - **H1 (Synchronous `(1.0, 1.0)` maximizes `Φ_4` for all 3 rules):** **REFUTED** — `AND` (`0.182093`) and `MAJ` (`0.364185`) peak at `(1.0, 1.0)`, but `XOR` peaks off-diagonal at `(1.0, 0.75)` and `(0.75, 1.0)` (`0.122868` bits vs `0.115111` at `(1.0, 1.0)`, a `+6.7%` interior clock-asymmetry boost because partial persistence couples the otherwise bipartite 4-ring parity sublattices).
  - **H2 (Fast-AI / slow-human `(0.1, 1.0)` expels `{H, O}` in favor of `{A, R}`):** **SUPPORTED** — `{H, O}` inclusion drops below `50%` for `3/3` rules (`XOR = 0.0%`, `MAJ = 12.5%`, `AND = 18.75%`), `{A, R}` wins `23` states vs `1` for `{H, O}` (`23:1`), and the full 4-node whole `{H, A, R, O}` wins `0/48` states.
  - **H3 (Exact clock-swap symmetry `(u_H, u_A) <-> (u_A, u_H)`):** **SUPPORTED** — `30/30` off-diagonal pairs match on clamped `Φ_4` (`max_diff = 5.55e-17`) and `30/30` match on swapped `{A, R} <-> {H, O}` pair-win counts.
  - **H4 (Rule ordering `XOR > MAJ > AND` across grid):** **REFUTED** — `XOR` beats both at `0/25` grid points, and `MAJ` beats `AND` at `8/25` grid points (only in the fast quadrant `u_H >= 0.5, u_A >= 0.5`, while `MAJ` collapses to exact `0.000000` whenever `min(u_H, u_A) <= 0.25`).
  - **H5 (Noise monotonicity on 4 corners x 3 rules):** **SUPPORTED** — `12/12` trajectories are monotonically non-increasing over `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` and `12/12` reach `0.000000` at `eps = 0.50`.
  - **H6 (PyPhi 4.0 upstream defects reproduced):** **SUPPORTED** — `5/7` targeted upstream PyPhi 4.0 defects reproduced empirically with exact `file:line` citations in `results/pyphi_audit.json`, with `0/77` PyPhi files modified.

---

## 2. Main Timescale Grid (`eps = 0.05`, mean clamped `Φ_4`)

### `AND` (neighbors `x_{i-1} & x_{i+1}`)

| `u_H \ u_A` | `0.10` | `0.25` | `0.50` | `0.75` | `1.00` |
|---|---:|---:|---:|---:|---:|
| `0.10` | 0.008697 | 0.005238 | 0.005082 | 0.005681 | 0.007128 |
| `0.25` | 0.005238 | 0.019826 | 0.012750 | 0.014514 | 0.018514 |
| `0.50` | 0.005082 | 0.012750 | 0.045489 | 0.032123 | 0.039702 |
| `0.75` | 0.005681 | 0.014514 | 0.032123 | 0.101345 | 0.064470 |
| `1.00` | 0.007128 | 0.018514 | 0.039702 | 0.064470 | **0.182093** |

Notice the **diagonal matching ridge**: at `u_H = 0.50`, matched clocks `(0.50, 0.50)` yield `0.045489` bits, beating both `(0.50, 0.75) = 0.032123` and `(0.50, 1.00) = 0.039702`. Speeding up AI alone while leaving human oversight slow reduces whole-system integration.

### `XOR` (neighbors `x_{i-1} ^ x_{i+1}`)

| `u_H \ u_A` | `0.10` | `0.25` | `0.50` | `0.75` | `1.00` |
|---|---:|---:|---:|---:|---:|
| `0.10` | 0.005691 | 0.005145 | 0.004828 | 0.005077 | 0.006100 |
| `0.25` | 0.005145 | 0.012229 | 0.011408 | 0.011570 | 0.012803 |
| `0.50` | 0.004828 | 0.011408 | 0.021929 | 0.027021 | 0.020112 |
| `0.75` | 0.005077 | 0.011570 | 0.027021 | 0.098014 | **0.122868** |
| `1.00` | 0.006100 | 0.012803 | 0.020112 | **0.122868** | 0.115111 |

At `(1.0, 1.0)`, `XOR` on a 4-ring splits into two disjoint bipartite parity pairs (`{H, R}` and `{A, O}`), capping `Φ_4` at `0.115111`. Slowing one clock pair to `0.75` introduces state persistence that couples the two parity sublattices and raises `Φ_4` to `0.122868` (`+6.7%`), refuting H1.

### `MAJ` (closed ring neighborhood `(x_{i-1} + x_i + x_{i+1}) >= 2`)

| `u_H \ u_A` | `0.10` | `0.25` | `0.50` | `0.75` | `1.00` |
|---|---:|---:|---:|---:|---:|
| `0.10` | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `0.25` | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `0.50` | 0.000000 | 0.000000 | 0.012668 | 0.055029 | 0.096172 |
| `0.75` | 0.000000 | 0.000000 | 0.055029 | 0.119402 | 0.208559 |
| `1.00` | 0.000000 | 0.000000 | 0.096172 | 0.208559 | **0.364185** |

`MAJ` exhibits a **hard clock-speed cliff**: whenever `min(u_H, u_A) <= 0.25`, whole-system `Φ_4` collapses to exact `0.000000` across all 16 states. Above that cliff (`u_H, u_A >= 0.50`), `MAJ` scales steeply to `0.364185` bits—twice `AND` and more than triple `XOR`.

---

## 3. Winning-Complex Expulsion at Fast-AI / Slow-Human Corner `(u_H = 0.1, u_A = 1.0, eps = 0.05)`

| Rule | `{H, O}` inclusion | `{A, R}` inclusion | `{A, R}` pair wins | `{H, O}` pair wins | Full `{H, A, R, O}` wins | `NONE` (fragmented) |
|---|---:|---:|---:|---:|---:|---:|
| `AND` | 18.75% (3/16) | 37.50% (6/16) | 4 | 1 | 0 | 9 |
| `XOR` | **0.00% (0/16)** | **100.00% (16/16)** | **16** | 0 | 0 | 0 |
| `MAJ` | 12.50% (2/16) | 31.25% (5/16) | 3 | 0 | 0 | 11 |
| **Total** | **10.42% (5/48)** | **56.25% (27/48)** | **23** | **1** | **0** | **20** |

---

## 4. Corner Noise Sweep (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

All `12/12` corner-rule trajectories are strictly or weakly monotonically non-increasing and hit exact `0.000000` at `eps = 0.50`:
- `AND (1.0, 1.0)`: `0.250000 -> 0.234978 -> 0.182093 -> 0.090504 -> 0.024231 -> 0.000000`
- `AND (0.1, 1.0)` & `(1.0, 0.1)`: `0.009250 -> 0.008794 -> 0.007128 -> 0.003958 -> 0.001255 -> 0.000000`
- `AND (0.1, 0.1)`: `0.010490 -> 0.010126 -> 0.008697 -> 0.005447 -> 0.001897 -> 0.000000`
- `XOR (1.0, 1.0)`: `0.125000 -> 0.123162 -> 0.115111 -> 0.089999 -> 0.043308 -> 0.000000`
- `XOR (0.1, 1.0)` & `(1.0, 0.1)`: `0.007645 -> 0.007320 -> 0.006100 -> 0.003597 -> 0.001216 -> 0.000000`
- `XOR (0.1, 0.1)`: `0.006882 -> 0.006640 -> 0.005691 -> 0.003531 -> 0.001226 -> 0.000000`
- `MAJ (1.0, 1.0)`: `0.500000 -> 0.469955 -> 0.364185 -> 0.181009 -> 0.048461 -> 0.000000`
- `MAJ (0.1, 1.0)`, `(1.0, 0.1)`, `(0.1, 0.1)`: `0.000000` across all noise levels.

---

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

`5/7` targeted upstream PyPhi 4.0 defects were reproduced live during this study (`0/77` PyPhi files modified):
1. **`PYPHI-01` (`pyphi/new_big_phi/__init__.py:251-256`):** `8,825` unclamped negative raw `sia.phi` values observed (minimum `-1.000388` bits).
2. **`PYPHI-02` (`pyphi/validate.py:121-132`, called from `pyphi/subsystem.py:110-111`):** `38` full-state and `604` subset `StateUnreachableError` exceptions at `eps = 0.0` when conditioning on external nodes makes candidate-complex states unreachable.
3. **`PYPHI-03` (`pyphi/exceptions.py:13-19`):** `StateUnreachableError` pickle round-trip double-wraps the message (`"The state The state (0, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`) because `__reduce__` is missing.
4. **`PYPHI-04` (`pyphi/new_big_phi/__init__.py:380-392`, `shortcircuit_func=utils.is_falsy`):** `754/2,208` raw `sia.phi` relabeling asymmetries (`max = 0.513107` bits) from short-circuiting on the first non-positive partition in node-label order (clamped `Φ` had `0/2,208` asymmetries).
5. **`PYPHI-06` (`pyphi/new_big_phi/__init__.py:350-352`):** Unreachable dead code `if partitions == "GENERAL":` nested directly inside `if partitions is None:` (meant `partition_scheme == "GENERAL"`).
