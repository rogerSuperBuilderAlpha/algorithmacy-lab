# Findings: Precision Agriculture Sensor/Prescription Lock-In Triad (n = 4)

- **Study slug:** `algorithmic_crop_precision_agriculture_n4`
- **Branch:** `study/dec18-precision-ag-n4`
- **Engine:** Exact IIT 4.0 via `/workspace/obgs-venv/bin/python` (PyPhi pinned commit `b78d0e342`, `--jobs 2`, `PRECISION = 13`).
- **Environment integrity:** Unused `graphillion` stub disclosed (`/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`); `site-packages/pyphi/` unmodified (77 `.py` files, SHA-256 before and after: `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).
- **Scale:** `150` cells (`75` main-grid cells + `48` noise-sweep cells + `12` deterministic anchors + `3` C1 cells + `12` C2 relabeling cells), `24,818` exact `sia` calls, total runtime `202.27 s`.

## Controls

| Control | Scope | Result | Key Metric |
|---|---|---|---|
| **C1 (Decoupled Farmer `F`)** | 3 rules at `(p=0.5, o=0.5, eps=0.05)` | **PASS** | `max Φ_4 = 0.000000`, `max inc_F = 0.000000` |
| **C2 (Node Relabeling Invariance)** | Cyclic shift `(1,2,3,0)`, 12 cells, `116` positive state pairs | **PASS** | `max |ΔΦ_4| = 4.44e-16`, `max |Δmax_sub_Φ| = 4.44e-16` |
| **C3 (`eps = 0.50` Collapse)** | 12 cells at `eps = 0.50` across all rules & corners | **PASS** | `max Φ_4 = 0.000000`, `max sub Φ = 0.000000` |

## Hypothesis Verdicts (Pre-Registered in Commit 1)

| Hypothesis | Verdict | Summary Evidence |
|---|---|---|
| **H1** | **SUPPORTED** | At `(p=1.0, o=0.0, eps=0.05)`, `{S, I}` is the unique winning complex on `100.0%` of positive states in all 3 rules (`4/4` AND, `8/8` XOR, `4/4` MAJ) and Farmer `F` inclusion is `0.0%` in all 3 rules. |
| **H2** | **REFUTED** | At `(p=1.0, o=1.0, eps=0.05)`, unique 4-node wins are `0.0%` in all 3 rules (confirming non-reintegration), **but** Farmer `F` inclusion reaches `>= 50%` only in `MAJ` (`55.6%`, `5/9`), falling short in `AND` (`40.0%`, `2/5`) and staying `0.0%` in `XOR` (`0/4`). |
| **H3** | **REFUTED** | Across the 75-cell main grid (`eps = 0.05`), mean clamped `Φ_4` ordered `XOR` (`0.236860`) > `AND` (`0.084528`) > `MAJ` (`0.030971`), rather than `XOR > MAJ > AND`. |
| **H4** | **SUPPORTED** | At `(p=0.0, o=0.0)`, mean clamped `Φ_4` decays strictly monotonically across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` in every rule, reaching `0.000000` at `eps = 0.50`. |
| **H5** | **REFUTED** | Across `p ∈ {0.25, 0.50, 0.75}, o = 0.0, eps = 0.05`, mean Agronomist `G` inclusion exceeded Farmer `F` inclusion only in `MAJ` (`38.6%` vs `18.1%`); in `AND` `F` led slightly (`37.9%` vs `34.8%`) and in `XOR` they tied (`60.4%` vs `60.4%`). |
| **H6** | **SUPPORTED** | `10/10` logged PyPhi 4.0 upstream issues empirically reproduced with exact `file:line` locations and minimal reproducers in `results/pyphi_audit.json`. |

## Key Empirical Tables

### 1. Key Corners of the Main Grid (`eps = 0.05`)

| Rule | `(p, o)` | Mean `Φ_4` | Pos States | Tied | `inc(F, G, S, I)` | Unique `{S,I}` | Unique `{F,G}` | Unique 4-node |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| AND | (0.00, 0.00) | 0.518736 | 11/16 | 4 | (0.727, 0.727, 0.727, 0.727) | 9.1% | 9.1% | 9.1% |
| AND | (0.50, 0.00) | 0.063888 | 10/16 | 0 | (0.200, 0.200, 0.800, 0.800) | 60.0% | 0.0% | 0.0% |
| AND | (1.00, 0.00) | 0.000000 | 4/16 | 0 | (0.000, 0.000, 1.000, 1.000) | 100.0% | 0.0% | 0.0% |
| AND | (1.00, 0.50) | 0.014023 | 6/16 | 0 | (0.333, 0.167, 0.833, 0.667) | 66.7% | 16.7% | 0.0% |
| AND | (1.00, 1.00) | 0.032235 | 5/16 | 1 | (0.400, 0.400, 0.800, 0.800) | 60.0% | 20.0% | 0.0% |
| XOR | (0.00, 0.00) | 3.016929 | 16/16 | 0 | (1.000, 1.000, 1.000, 1.000) | 0.0% | 0.0% | 100.0% |
| XOR | (0.50, 0.00) | 0.033016 | 16/16 | 0 | (0.688, 0.500, 0.188, 0.813) | 18.8% | 18.8% | 0.0% |
| XOR | (1.00, 0.00) | 0.000000 | 8/16 | 0 | (0.000, 0.000, 1.000, 1.000) | 100.0% | 0.0% | 0.0% |
| XOR | (1.00, 0.50) | 0.004376 | 11/16 | 0 | (0.273, 0.182, 0.818, 0.727) | 72.7% | 18.2% | 0.0% |
| XOR | (1.00, 1.00) | 0.006067 | 4/16 | 0 | (0.000, 0.000, 1.000, 1.000) | 100.0% | 0.0% | 0.0% |
| MAJ | (0.00, 0.00) | 0.476421 | 14/16 | 14 | (0.857, 0.857, 0.857, 0.857) | 0.0% | 0.0% | 0.0% |
| MAJ | (0.50, 0.00) | 0.000000 | 15/16 | 1 | (0.200, 0.400, 0.800, 0.667) | 46.7% | 6.7% | 0.0% |
| MAJ | (1.00, 0.00) | 0.000000 | 4/16 | 0 | (0.000, 0.000, 1.000, 1.000) | 100.0% | 0.0% | 0.0% |
| MAJ | (1.00, 0.50) | 0.000000 | 12/16 | 0 | (0.583, 0.333, 0.833, 0.333) | 33.3% | 16.7% | 0.0% |
| MAJ | (1.00, 1.00) | 0.000000 | 9/16 | 0 | (0.556, 0.556, 0.556, 0.333) | 33.3% | 44.4% | 0.0% |

### 2. Main Grid Totals (25 Cells per Rule, `eps = 0.05`)

- **AND:** mean `Φ_4 = 0.084528`, `214` positive states, `84` unique `{S, I}` wins, `34` unique `{F, G}` wins, `4` unique `{F, G, S}` wins, `5` unique 4-node wins.
- **XOR:** mean `Φ_4 = 0.236860`, `323` positive states, `112` unique `{S, I}` wins, `50` unique `{F, G}` wins, `0` unique `{F, G, S}` wins, `64` unique 4-node wins.
- **MAJ:** mean `Φ_4 = 0.030971`, `330` positive states, `131` unique `{S, I}` wins, `77` unique `{F, G}` wins, `7` unique `{F, G, S}` wins, `0` unique 4-node wins.

### 3. Noise Sweep at Open Baseline `(p = 0.0, o = 0.0)`

| Rule | `eps = 0.01` | `eps = 0.05` | `eps = 0.15` | `eps = 0.30` | `eps = 0.50` |
|---|---:|---:|---:|---:|---:|
| AND | 0.696777 | 0.518736 | 0.240062 | 0.060025 | 0.000000 |
| XOR | 3.786671 | 3.016929 | 1.598456 | 0.466204 | 0.000000 |
| MAJ | 0.591038 | 0.476421 | 0.260410 | 0.080095 | 0.000000 |

### 4. Deterministic Anchors (`eps = 0.0`)

- At `(p = 1.0, o = 0.0)`, all three rules produce `100%` unique `{S, I}` capture (`2/2` reachable positive states) and `0.0%` `F`/`G` inclusion.
- At `(p = 0.0, o = 0.0)`, `AND` reaches `Φ_4 = 6.000000` (`2/16` reachable, `1` positive) and `XOR` reaches `Φ_4 = 4.000000` (`8/16` reachable, `8/8` unique 4-node wins), whereas `MAJ` collapses to `0` positive reachable states (`2/16` fixed points).
- At `(p = 1.0, o = 1.0)`, `XOR` still yields `100%` `{S, I}` capture (`2/2` positive states, `0%` `F` inclusion), while `MAJ` splits `66.7%` `{F, G}` vs `33.3%` `{S, I}` (`3` positive states).

## PyPhi 4.0 Upstream Issue Audit (`results/pyphi_audit.json`, 10/10 Reproduced)

1. **`PYPHI-AG-01` (`pyphi/new_big_phi/__init__.py:297`)**: `5,584` negative raw `sia.phi` calls across `108/150` cells (min `-3.408413` bits).
2. **`PYPHI-AG-02` (`pyphi/network.py:58`)**: `cm=None` defaults to an all-ones CM (`16` vs `7` edges), causing a `12.81×` slowdown (`0.2042 s` vs `0.0159 s`) on `XOR (p=1.0, o=0.0)`.
3. **`PYPHI-AG-03` (`pyphi/new_big_phi/__init__.py:297`)**: A single `1e-9` ghost edge `F -> S` defeats connectivity pruning and causes a `2.78×` slowdown (`0.0047 s` vs `0.0017 s`).
4. **`PYPHI-AG-04` (`pyphi/utils.py:104`)**: Default `PRECISION = 6` vs `13` causes `4` positivity flips (max `|ΔΦ| = 3.255e-7`) on `1e-7` near-zero-edge networks.
5. **`PYPHI-AG-05` (`pyphi/new_big_phi/__init__.py:578`)**: `maximal_complex()` returns `48` 1-node singleton winners (e.g., `AND p=1.0 o=0.0 state=(0,0,1,0)` returns `(3,)` at `Φ = 0.009389`) and flips tied winners under cyclic relabeling on `19/112` positive states.
6. **`PYPHI-AG-06` (`pyphi/tpm.py:478`)**: `sbn2sbs -> sbs2sbn` round-trip adds `2.22e-16` drift, causing `ExplicitTPM.infer_cm()` to mutate `46/75` main-grid networks and inject `127` false edges.
7. **`PYPHI-AG-07` (`pyphi/tpm.py:329`)**: `ExplicitTPM.conditionally_independent()` raises `ValueError` on 2D `(16, 4)` state-by-node TPMs.
8. **`PYPHI-AG-08` (`pyphi/models/cuts.py:202`)**: `SystemPartition` ignores `direction` in `__eq__` and `__hash__`, collapsing `Direction.CAUSE` and `Direction.EFFECT` partitions (`len({sp_c, sp_e}) == 1`).
9. **`PYPHI-AG-09` (`pyphi/exceptions.py:13`)**: `StateUnreachableError` duplicates its message after `pickle` round-trip (`1.79×` length).
10. **`PYPHI-AG-10` (`pyphi/new_big_phi/__init__.py:519`)**: `maximal_complex()` returns `NullPhiStructure` on `32` zero-phi states lacking `.node_indices`, raising `AttributeError` on polymorphic callers.

## Reproduction

```bash
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_crop_precision_agriculture_n4.study --quick --jobs 2
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_crop_precision_agriculture_n4.study --jobs 2
```
