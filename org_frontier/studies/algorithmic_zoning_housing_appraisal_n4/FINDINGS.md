# Findings: Algorithmic Zoning & Housing Appraisal AVM Triad (n = 4)

- **Study slug**: `algorithmic_zoning_housing_appraisal_n4`
- **Date**: 2026-12-18
- **Instrument**: Exact IIT 4.0 via PyPhi (pinned commit `b78d0e342`, Python 3.13.5, `/workspace/obgs-venv/bin/python`, `--jobs 2`).
- **PyPhi source integrity**: All 77 `pyphi/**/*.py` files verified unchanged before and after the run (aggregate SHA-256: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`). Unused `graphillion.py` stub in site-packages is disclosed and not invoked.
- **Scale**: **120 systems** (75 main-grid cells + 24 extra noise-sweep cells + 9 deterministic anchors + 12 control systems), **21,120 exact `sia` calls**, completed in **95.93 s**.

## 1. Controls (3/3 Passed)

| Control | Description | Result | Exact Metric |
| :--- | :--- | :--- | :--- |
| **C1** | Decoupled `{B, L} \| {A, M}` (3 rules, 48 states) | **PASS** | `max Φ_4 = 0.0` |
| **C2** | Node relabeling `(B,L,A,M) → (M,A,L,B)` (6 systems, 73 positive states) | **PASS** | `max |ΔΦ_4| = 1.39e-16`, `max |ΔΦ_win| = 1.11e-15` |
| **C3** | Maximum-entropy noise collapse `eps = 0.50` (3 rules, 48 states) | **PASS** | `max Φ_4 = 0.0` |

## 2. Pre-Registered Hypothesis Verdicts

| Hypothesis | Verdict | Key Empirical Evidence (`results/summary.json`) |
| :--- | :--- | :--- |
| **H1** (AVM-waiver exclusion at `a=1, r=0`) | **SUPPORTED** | `{A, M}` wins `100%` (`16/16`) of positive states across `AND`, `XOR`, and `MAJ`; `B` and `L` inclusion are `0.0%` in all three rules. |
| **H2** (ROV re-integration & rule divergence at `a=1, r=1`) | **REFUTED** | `XOR` reaches `100%` (`8/8`) unique 4-node `{B,L,A,M}` wins (`Φ_4 = 0.416703`) and `MAJ` stays at `0.0%` (`B=75%`, `L=75%`). However, under `AND`, Local Appraiser `L` recovers to only **`44.44%`** (`4/9` positive states, below the `>50%` threshold), with `0.0%` unique 4-node wins and `{A, M}` tied as modal unique winner (`22.22%`). |
| **H3** (Rule ordering across 75-cell main grid) | **SUPPORTED** | Mean clamped `Φ_4`: **`XOR` (`0.050453`) > `AND` (`0.022822`) > `MAJ` (`0.009895`)** bits. |
| **H4** (Monotonic appraiser expulsion along `r = 0`) | **SUPPORTED** | `L` inclusion is monotonically non-increasing in `a` for all rules: `AND` `78.57%→50.00%→6.25%→0%→0%`; `XOR` `100%→100%→57.14%→0%→0%`; `MAJ` `66.67%→42.86%→0%→0%→0%`. |
| **H5** (Monotonic noise decay & deterministic anchor) | **REFUTED** | Five of six noise curves decay monotonically to `0.0` at `eps=0.50`, but hybrid `XOR` at `(a=0.50, r=0.50)` exhibits a non-monotonic bump at `eps=0.15` (`0.021745 → 0.019476 → 0.031544 → 0.012279 → 0.000000`). |
| **H6** (PyPhi 4.0 upstream issue audit) | **SUPPORTED** | **8/8** PyPhi 4.0 upstream issues reproduced with exact `file:line` references in `results/pyphi_audit.json`. |

## 3. Regime Comparison at Key Corners (`eps = 0.05`)

| Rule | Corner `(a, r)` | Pos States | Mean Clamped `Φ_4` | `{A,M}` Unique | `{B,L,A,M}` Unique | `B` Inc | `L` Inc | Top Winner |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `AND` | `(0.0, 0.0)` Traditional | 14/16 | 0.000000 | 0.0% | 0.0% | 71.4% | 78.6% | `{L,M}` (4/14) |
| `AND` | `(1.0, 0.0)` Full AVM Waiver | 16/16 | 0.000000 | **100.0%** | 0.0% | **0.0%** | **0.0%** | `{A,M}` (16/16) |
| `AND` | `(1.0, 1.0)` AVM + Full ROV | 9/16 | 0.094279 | 22.2% | 0.0% | 66.7% | **44.4%** | `{A,M}` / `{B,M}` (2/9 each) |
| `XOR` | `(0.0, 0.0)` Traditional | 8/16 | 0.000000 | 0.0% | 0.0% | 100.0% | 100.0% | `{B,L,M}` (8/8) |
| `XOR` | `(1.0, 0.0)` Full AVM Waiver | 16/16 | 0.000000 | **100.0%** | 0.0% | **0.0%** | **0.0%** | `{A,M}` (16/16) |
| `XOR` | `(1.0, 1.0)` AVM + Full ROV | 8/16 | **0.416703** | 0.0% | **100.0%** | 100.0% | 100.0% | `{B,L,A,M}` (8/8) |
| `MAJ` | `(0.0, 0.0)` Traditional | 12/16 | 0.000000 | 0.0% | 0.0% | 66.7% | 66.7% | `{L,M}`/`{B,M}`/`{B,L}` (4/12 each) |
| `MAJ` | `(1.0, 0.0)` Full AVM Waiver | 16/16 | 0.000000 | **100.0%** | 0.0% | **0.0%** | **0.0%** | `{A,M}` (16/16) |
| `MAJ` | `(1.0, 1.0)` AVM + Full ROV | 8/16 | 0.094279 | 0.0% | 0.0% | 75.0% | 75.0% | `{B,A,M}`/`{B,L}`/`{B,L,A}`/`{L,A}` (2/8 each) |

### Deterministic Anchors (`eps = 0.0`)
At `eps = 0.0`, `(1.0, 0.0)` still yields `100%` `{A, M}` capture across all three rules (8/8 positive states). At `(1.0, 1.0)`, `XOR` achieves `100%` unique 4-node wins (`mean Φ_4 = 0.500000`), `MAJ` achieves `100%` unique 4-node wins on its 2 positive states (`mean Φ_4 = 0.125000`), and `AND` collapses to a 7-way tie on its single positive state (`mean Φ_4 = 0.125000`).

## 4. PyPhi 4.0 Upstream Issue Audit (`results/pyphi_audit.json`, 8/8 Reproduced)

1. **`PYPHI-HA-01` (Medium, `pyphi/new_big_phi/__init__.py:297-413`)**: `new_big_phi.sia()` returned **3,667 negative `phi` values** across `72/75` main-grid cells (minimum raw `phi = -1.021382`, e.g. `AND (0, 0)` state `[1,1,0,0]` subset `{B,L,M}` `-0.477215`).
2. **`PYPHI-HA-02` (High, `pyphi/convert.py:218-391; pyphi/tpm.py:478-488`)**: `sbn2sbs → sbs2sbn` round-trip introduces `2.22e-16` floating-point drift, causing `ExplicitTPM.infer_cm()` to mutate **75/75 main-grid networks** and inject **322 false causal edges**.
3. **`PYPHI-HA-03` (Medium, `pyphi/tpm.py:329-347`)**: `ExplicitTPM.conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 2D state-by-node TPMs.
4. **`PYPHI-HA-04` (High, `pyphi/network.py:58-75`)**: `Network(tpm, cm=None)` defaults to all-to-all connectivity, causing up to a **`19.19×` slowdown** (`AND (1,0)`) and **`0.230340`-bit `sia.phi` drift** (`MAJ (0,0)`).
5. **`PYPHI-HA-05` (High, `pyphi/tpm.py:478-488; pyphi/new_big_phi/__init__.py:297-413`)**: Injecting `±1e-9` ghost perturbations into sparse `XOR (1,0)` promotes CM from 4 to 16 edges and causes a **`20.91×` slowdown** with `phi = 0.0` unchanged.
6. **`PYPHI-HA-06` (High, `pyphi/conf.py; pyphi/new_big_phi/__init__.py:297-413`)**: Default `PRECISION = 6` diverges from `PRECISION = 13` on ghost-edge `XOR`, producing **2 sign flips** across zero (up to `5.76e-9` abs diff).
7. **`PYPHI-HA-07` (Medium, `pyphi/new_big_phi/__init__.py:578-582`)**: `maximal_complex()` selects **12 single-node complexes** (e.g. `MAJ` `[1,1,0,0]` picks singleton `{A}` at `Φ = 0.713534`) and **flips tied winners on 11 positive states** under node relabeling `(B,L,A,M) → (M,A,L,B)`.
8. **`PYPHI-HA-08` (Medium, `pyphi/new_big_phi/__init__.py:459,578-582`)**: `maximal_complex()` returns `NullPhiStructure` (an incompatible type lacking `.node_indices`) on **17 zero-`phi` states**, causing `AttributeError` for callers expecting a uniform `SystemIrreducibilityAnalysis` interface.

## 5. Reproduction

```bash
# Quick CI check (<10s)
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_zoning_housing_appraisal_n4.study --quick

# Full study (~96s with --jobs 2)
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_zoning_housing_appraisal_n4.study --jobs 2
```
