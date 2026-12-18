# IIT 3.0 vs IIT 4.0 Major-Complex & Non-Binding Disagreements Under Execution Noise — Findings

**Verdict: 1 SUPPORTED (H5), 5 REFUTED (H1, H2, H3, H4, H6) — every refutation is sharp and mechanistically explained.**

Follow-up to `org_frontier/studies/iit3_vs_iit4_4096` (PR #1571). Pre-registered hypotheses were locked in `hypotheses.md` (commit `a7750227`) before any study script was written or executed.

## Headline Discoveries

1. **The 240-form IIT 4.0 tie and 0/40 strict-mediation disjointness in PR #1571 are a zero-noise discontinuity artifact of `sia_minimization_key = (normalized_phi, -phi)` (H1 & H2 refuted).**
   - At `ε = 0.0`, all 7 tied orbits (240 forms: orbits `53, 59, 86, 99, 103, 107, 108`) tie a 2-node subset and the 3-node triad at `Φ_4 = 2.0`.
   - At `ε = 0.001` (and `0.01, 0.05, 0.10, 0.20`), **7/7 orbits have 0 remaining ties**, and **7/7 (100% — 240/240 forms) break strictly in favor of the 3-node triad**, NOT the 2-node dyad (refuting H1).
   - **Exact mechanism:** On a deterministic 2-node subset (e.g., orbit 53 `code=307`, state `(0,0,1)`, subsystem `(0,2)`), the bidirectional cut (`2` edges, `Φ=2.0`) and unidirectional cut (`1` edge, `Φ=1.0`) both have `normalized_phi = 1.0`. Because `pyphi/new_big_phi/__init__.py:291-295` breaks `normalized_phi` ties by `-sia.phi` (maximizing raw `Φ`), PyPhi reports `Φ_4 = 2.0` at `ε = 0`. At `ε = 1e-6` (under default `PRECISION=12`), the unidirectional cut's `normalized_phi` drops `2 × 10^-12` below the bidirectional cut's, causing `Φ_4` of the 2-node subset to **drop discontinuously by a full 1.0 bit** (`2.000000 → 0.999997`), while the 3-node triad stays continuous (`2.000000 → 1.999990`) and wins cleanly!
   - On the 40 all-links-live strict-mediation forms, this immediately lifts IIT 3.0 vs IIT 4.0 strict 3-node major-complex overlap from **0/40 (`ε = 0`) → 16/40 (`ε ∈ {0.001..0.20}`)** on the 16 aligned AND/OR forms (orbits `53, 99`), refuting H2.
   - Even on the 3 AND+AND+AND control orbits where IIT 4.0 strictly preferred a 2-node subset at `ε = 0` (`O37, O38, O46`), noise causes the 2-node subset to fall below the 3-node triad so all 3 flip to strict 3-node major complex in IIT 4.0 by `ε = 0.05–0.10`.

2. **The 288-form strongly connected non-binding gap is a noise-robust structural invariant of IIT 4.0 (H3 refuted).**
   - Across all 7 strongly connected non-binding orbits (`41, 52, 62, 63, 64, 72, 88`; 288 forms), execution noise rescues **0/7 orbits (0/288 forms)** in IIT 4.0: `Φ_4 = 0.000000` at every `ε ∈ {0.0, 0.01, 0.05, 0.10}` (and `0.001, 0.20` on orbit `62`).
   - Meanwhile, IIT 3.0 remains `Φ_3 > 0` on **7/7 orbits** — and on 6 of 7 orbits, peak `Φ_3` *increases* at `ε = 0.01` (e.g., orbit `88`: `0.383 → 1.429`; orbit `64`: `0.375 → 1.098`) because off-attractor states become reachable. On orbit `62` (16 strict-mediation forms), newly reachable states also flip IIT 3.0 from 2-node MC to strict 3-node MC (`det_reach_only` stays `False`), making those 16 forms permanently IIT-3.0-only across all `ε > 0`.

3. **2 of 3 IIT-4.0-only XOR orbits reconcile under noise, leaving only strict-mediation XOR/XNOR (orbit 106, 24 forms) permanently IIT-4.0-only (H4 refuted).**
   - On orbits `74` and `76` (`and+one-input+xor`, 96 forms total), newly reachable states at `ε = 0.01` flip IIT 3.0 from 2-node MC (`Φ_3 = 0.687`) to strict 3-node MC (`Φ_3 = 1.086`), reconciling them with IIT 4.0 (`det_reach_only` stays `False`).
   - Orbit `106` (`one-input+one-input+xor`, 24 forms, including all 8 strict-mediation XOR/XNOR forms) stays strictly IIT-4.0-only across the entire grid `ε ∈ [0, 0.20]`.

4. **Monotonicity holds 100%, but XOR is far more noise-resilient than aligned AND/OR (H6 refuted on the 50% drop bar).**
   - From `ε = 0.01` to `ε = 0.20`, peak whole-system `Φ` decreases monotonically with **0 violations** across all 4 strict-mediation orbits in both versions.
   - However, at `ε = 0.20`, only IIT 4.0 on aligned AND/OR (`O53, O99`: `1.8988 → 0.6106`, 32.2% retained) drops below 50% of its `ε = 0.01` value. IIT 4.0 on XOR (`O106`) retains **52.3%** (`0.4878 → 0.2553`), while IIT 3.0 retains **56.5%** on `O53/O99` (`0.4231 → 0.2392`) and **77.9%** on `O106` (`0.2499 → 0.1946`).

## Controls & Pre-Registered Hypothesis Table

| ID | Description | Result | Exact Evidence |
|---|---|---|---|
| **C1** | `ε = 0.0` baseline match to PR #1571 | **PASS** | 0 mismatches across all 25 Panel B orbits and all 40 strict-mediation forms in both IIT 3.0 and IIT 4.0 |
| **C2** | Orbit invariance under noise (`S_3 × Z_2^3`) | **PASS** (positive Φ & MC) | 0 mismatches on positive `Φ` and MC verdicts in both versions; 13 negative-`Φ` symmetry breaks in IIT 4.0 logged in PyPhi audit |
| **H1** | 7 IIT-4.0 tied orbits break toward 2-node dyads at `ε = 0.01` | **REFUTED** | 7/7 have 0 ties, **7/7 break to 3-node triad**, 0/7 to 2-node dyad |
| **H2** | SM-40 strict 3-node MC overlap stays `≤ 8/40` for all `ε > 0` | **REFUTED** | Overlap jumps from `0/40` (`ε=0`) to **16/40** at every `ε ∈ {0.001, 0.01, 0.05, 0.10, 0.20}` |
| **H3** | Noise rescues `≥ 5/7` SC non-binding orbits in IIT 4.0 at `ε = 0.01` | **REFUTED** | **0/7 orbits (0/288 forms)** rescued in IIT 4.0 (`Φ_4 = 0`); 7/7 stay `Φ_3 > 0` in IIT 3.0 |
| **H4** | On 3 IIT-4.0-only XOR orbits, IIT 4.0 keeps 3/3 and IIT 3.0 rejects `≥ 2/3` at `ε = 0.01` | **REFUTED** | IIT 4.0 keeps 3/3, but IIT 3.0 flips to strict 3-node on 2/3 (`O74, O76`), leaving only 1/3 (`O106`) rejected |
| **H5** | Non-SC controls stay `Φ=0`; agreeing strict-3 controls stay strict-3 | **SUPPORTED** | `O1, O6` stay `Φ=0` at all `ε`; `O40, O50, O60` stay strict 3-node in both versions at all `ε` |
| **H6** | Monotonic decay `0.01→0.20` AND `Φ(0.20) < 0.5 Φ(0.01)` on `O53, O99, O106` | **REFUTED** | 0 monotonicity violations; 4/6 `(ver, orbit)` pairs retain `> 50%` at `ε=0.20` |

## Panel A Summary: 40 All-Links-Live Strict-Mediation Forms

| `ε` | IIT 3.0 strict 3-node | IIT 4.0 strict 3-node | Overlap | IIT-3.0-only | IIT-4.0-only |
|---|---|---|---|---|---|
| `0.000` | 16/40 (`O53, O99`) | 8/40 (`O106`) | **0/40** | 16 (`O53, O99`) | 8 (`O106`) |
| `0.001` | 32/40 (`O53, O62, O99`) | 24/40 (`O53, O99, O106`) | **16/40** (`O53, O99`) | 16 (`O62`) | 8 (`O106`) |
| `0.010` | 32/40 | 24/40 | **16/40** | 16 (`O62`) | 8 (`O106`) |
| `0.050` | 32/40 | 24/40 | **16/40** | 16 (`O62`) | 8 (`O106`) |
| `0.100` | 32/40 | 24/40 | **16/40** | 16 (`O62`) | 8 (`O106`) |
| `0.200` | 32/40 | 24/40 | **16/40** | 16 (`O62`) | 8 (`O106`) |

## PyPhi Upstream Issue Audit (Standing Rule)

Full structured log with minimal reproducers in `results/pyphi_audit.json`:

1. **NEW — 1.0-bit jump discontinuity & `PRECISION` sensitivity in `sia_minimization_key` (`pyphi/new_big_phi/__init__.py:291-295`):** Because `sia_minimization_key(sia)` returns `(sia.normalized_phi, -sia.phi)`, exact `normalized_phi` ties between bidirectional and unidirectional cuts on 2-node subsystems are broken by maximizing raw `Φ` (`2.0` instead of `1.0`). Under infinitesimal noise `ε = 1e-6`, `normalized_phi` differs by `2 × 10^-12`: with `pyphi.config.PRECISION = 6`, `sia.phi` returns `1.999993`, whereas with `PRECISION = 12` (default), `sia.phi` drops discontinuously by a full **1.0 bit** to `0.999997`. Minimal reproducer: `code=307`, `eps=1e-6`, `state=(0,0,1)`, `Subsystem(net, (0,0,1), (0,2))`.
2. **Negative-`sia.phi` permutation-symmetry breaking persists under noise (`pyphi/new_big_phi/__init__.py:381-394`):** `MapReduce(..., shortcircuit_func=utils.is_falsy)` stops at the first partition with `phi <= 0` in list order. Across noisy TPMs, **88/167 pairs (252 states)** return negative whole-system `Φ` (down to `-3.971687`), and **13/24** noisy C2 orbit-invariance checks return mismatched negative `Φ` multisets between isomorphic orbit members (e.g., orbit `53` codes `307` vs `789` at `ε = 0.01`).
3. **Silent `system_state` tie ambiguity persists under noise (`pyphi/new_big_phi/__init__.py:369-370`):** **88/108** noisy pairs still have tied maximal intrinsic-information states, and **19** sampled states at `ε = 0.01` produce distinct `sia.phi` values across tied cause/effect states (spread up to **2.260673 bits** on `code=316`, `state=(1,1,1)`, `[-2.260673, 0.0]`) with zero warning.
4. **`maximal_complex()` `NullPhiStructure` `AttributeError` on noisy reducible states (`pyphi/new_big_phi/__init__.py:578-582`):** Triggered **265** times on noisy states (**336** total). Minimal reproducer: `code=316`, `eps=0.01`, `state=(1,1,0)`.
5. **Dead-code `if partitions == "GENERAL":` (`pyphi/new_big_phi/__init__.py:352`) & `cut_matrix(n)` ergonomics (`pyphi/models/cuts.py:301-305`):** Confirmed during partition diagnostics (`cut_matrix(2)` raises `IndexError` on a 2-node subsystem with `node_indices=(0, 2)`).
6. **PyPhi 1.2.0 noisy-TPM performance:** 2.5× slower on noisy vs deterministic 3-node TPMs (`0.6741s → 1.6834s` mean, max `3.8465s`; `109.05s` total vs `33.23s` for PyPhi 4.0), with 0 anomalies and 0 negative `Φ` values.

## Reproduction

- IIT 3.0 (`PyPhi 1.2.0`, Python 3.9): `PYPHI_WELCOME_OFF=yes /workspace/iit3-venv/bin/python org_frontier/studies/iit3_vs_iit4_stochastic_mc/run_iit3.py --jobs 2`
- IIT 4.0 (`PyPhi b78d0e342`, Python 3.13, stub `graphillion`): `PYPHI_WELCOME_OFF=true PYTHONPATH=. /workspace/obgs-venv/bin/python org_frontier/studies/iit3_vs_iit4_stochastic_mc/analyze.py --write --jobs 2`
- Fast CI check: `PYPHI_WELCOME_OFF=true PYTHONPATH=. python org_frontier/studies/iit3_vs_iit4_stochastic_mc/analyze.py --ci --jobs 2`
