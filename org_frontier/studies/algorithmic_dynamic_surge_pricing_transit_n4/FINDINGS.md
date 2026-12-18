# Findings: Dynamic Transit & Congestion Pricing Triad (n = 4)

**Study directory**: `org_frontier/studies/algorithmic_dynamic_surge_pricing_transit_n4/`  
**Pre-registration**: Commit `c62fd6c` (`hypotheses.md` committed before running any PyPhi code)  
**Scale**: 135 unique cells (75 main 5×5 grid cells at `eps = 0.05`, 48 additional noise-sweep cells across `eps in {0.01, 0.15, 0.30, 0.50}`, and 12 deterministic `eps = 0.0` anchors), **22,185 exact IIT 4.0 `sia()` calls** in 120.4 s (`--jobs 2`).  
**Instrument & Integrity**: Unmodified pinned PyPhi (`b78d0e342`) on `/workspace/obgs-venv/bin/python` (Python 3.13.5). All 77 `pyphi/**/*.py` files verified unchanged before and after the run (`SHA-256 = cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).  
**Environment disclosure**: An unused `graphillion.py` stub is present in `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. Exact `Subsystem.sia()` and `new_big_phi.maximal_complex()` calls used in this study do not invoke `graphillion` (only full `phi_structure()` relation enumeration touches it, which is not used in the main grid).

---

## 1. Headline Result

Delegating transit pricing and routing to a dynamic algorithm (`p = 1.0`) without a municipal cap (`r = 0.0`) locks the causal core onto the **operator–algorithm dyad `{O, A}`** on **100% (16/16)** of positive-`Phi` states across all three governance rules (`AND`, `XOR`, `MAJ`), completely excluding both commuters (`C = 0.0%`) and the municipal regulator (`R = 0.0%`).

Adding full municipal cap and override authority (`p = 1.0, r = 1.0`) **does not automatically bring commuters back into the causal core**:
- Under **synergistic mismatch governance (`XOR`)**, full municipal override restores commuter inclusion to **100.0% (16/16)** and produces a unique 4-node complex `{C, O, A, R}` on **100.0% (16/16)** of positive states with mean clamped `Phi_4 = 1.508465` bits.
- Under **veto/consensus governance (`AND`)**, full municipal override restores commuter inclusion to only **10.0% (1/10 positive states)** and achieves **0.0%** unique 4-node wins (mean clamped `Phi_4 = 0.094279` bits).
- Under **inertial majority governance (`MAJ`)**, full municipal override restores commuter inclusion to only **22.22% (2/9 positive states)**, and 4-node clamped `Phi_4` stays at **0.000000 bits** across the entire 5×5 grid.

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Key Empirical Evidence (traced to `results/summary.json`) |
| --- | --- | --- |
| **H1** (Algorithmic lock-in excludes `C` and `R`) | **SUPPORTED** | At `(p = 1.0, r = 0.0, eps = 0.05)`, `{O, A}` uniquely wins **100.0% (16/16)** of positive states across `AND`, `XOR`, and `MAJ`; `any_inc_C = 0.0%` and `any_inc_R = 0.0%` in all 3 rules. |
| **H2** (Full municipal cap restores `C > 50%` in all 3 rules) | **REFUTED** | At `(p = 1.0, r = 1.0, eps = 0.05)`, `any_inc_C` is **100.0%** (`16/16`) under `XOR`, but only **10.0%** (`1/10`) under `AND` and **22.22%** (`2/9`) under `MAJ` (both below `50%`). |
| **H3** (`XOR` dominates unique 4-node integration; `MAJ < 50%`) | **SUPPORTED** | At `(p = 1.0, r = 1.0, eps = 0.05)`, `XOR` achieves **100.0%** unique `{C, O, A, R}` wins (`mean_phi4_clamped = 1.508465` bits), vs **0.0%** (`0.094279` bits) for `AND` and **0.0%** (`0.000000` bits) for `MAJ`. |
| **H4** (5×5 main-grid mean clamped `Phi_4` orders `XOR > AND > MAJ`) | **SUPPORTED** | Across all 25 `(p, r)` cells (400 cell-states/rule, `eps = 0.05`): **`XOR = 0.110954 > AND = 0.012965 > MAJ = 0.000000`** bits. |
| **H5** (Monotonic noise decay & collapse to `0.0` at `eps = 0.50`) | **SUPPORTED** | **12/12** `(anchor, rule)` curves are monotonically non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` (0 violations) and hit exactly `0.0` at `eps = 0.50`. |
| **H6** (PyPhi 4.0 upstream software-engineering audit, `>= 6` issues) | **SUPPORTED** | **9 of 10** tested upstream PyPhi 4.0 issues reproduced with exact `file:line` citations and minimal reproducers in `results/pyphi_audit.json`. |

---

## 3. Control Verdicts (C1–C3)

- **C1 (Decoupled Node Control)**: **PASS**. At `(p = 0.0, r = 0.0, eps = 0.05)`, `A` and `R` have total graph degree `0` in `cm`, `0.0%` winner inclusion across all 16 states and all 3 rules, and `{C, O}` uniquely wins **100.0% (16/16)** of positive states.
- **C2 (Node Relabeling Invariance Control)**: **FAIL on 2/96 states; EXACT on 94/96 states** (`64/64` `AND`/`XOR` states and `30/32` `MAJ` states have `max |Delta Phi_max| = 0.0` and `0` winner mismatches). On the remaining **2 `MAJ` states** at `(p = 1.0, r = 1.0, eps = 0.05)` — `(1, 0, 1, 0)` and `(0, 1, 0, 1)` — reversing the node numbering `(C, O, A, R) -> (R, A, O, C)` flips `Subsystem.sia().phi` on `{A, R}` between **`-0.281769`** and **`+0.387447` bits** (`|Delta Phi| = 0.669216` bits; `max |Delta Phi_max| = 0.387447`). We verified our TPM/CM permutation mathematically to `< 1e-15` and traced the flip directly to PyPhi's index-order tie-breaker on `cause_ties = 2` (logged as `PYPHI-TRANSIT-10`). Additionally, `123` raw negative-`sia.phi` values showed relabeling asymmetry `> 1e-6` (max `0.760672` bits).
- **C3 (Noise Collapse Control)**: **PASS**. At `eps = 0.50` across all 4 anchor regimes × 3 rules (12 cells, 192 cell-states), `max_phi4_clamped = 0.0` and `max_mean_complex_phi = 0.0`.

---

## 4. Main 5×5 Grid Dynamics (`eps = 0.05`)

Across all three rules, increasing algorithmic delegation `p` with no municipal cap (`r = 0.0`) produces a sharp **commuter-exclusion cliff** between `p = 0.50` and `p = 0.75`: commuter inclusion `any_inc_C` drops from `100%` (`p = 0.00, 0.25`) to `75%` (`p = 0.50`) and then to **`0%`** (`p = 0.75, 1.00`).

### Commuter Any-Winner Inclusion (`any_inc_C`) & Mean Clamped `Phi_4` (bits)

| Delegation `p` | `r = 0.00` | `r = 0.25` | `r = 0.50` | `r = 0.75` | `r = 1.00` |
| --- | --- | --- | --- | --- | --- |
| **AND** `p = 0.00` | 100% / 0.0000 | 100% / 0.0000 | 100% / 0.0000 | 63% / 0.0000 | 33% / 0.0000 |
| **AND** `p = 0.50` | 75% / 0.0000 | 69% / 0.0000 | 69% / 0.0107 | 63% / 0.0217 | 53% / 0.0389 |
| **AND** `p = 1.00` | **0% / 0.0000** | 0% / 0.0000 | 0% / 0.0209 | 6% / 0.0351 | **10% / 0.0943** |
| **XOR** `p = 0.00` | 100% / 0.0000 | 100% / 0.0000 | 50% / 0.0000 | 75% / 0.0000 | 100% / 0.0000 |
| **XOR** `p = 0.50` | 75% / 0.0000 | 75% / 0.0066 | 56% / 0.0253 | 81% / 0.0268 | 50% / 0.0856 |
| **XOR** `p = 1.00` | **0% / 0.0000** | 0% / 0.0069 | 50% / 0.0390 | 50% / 0.5699 | **100% / 1.5085** |
| **MAJ** `p = 0.00` | 100% / 0.0000 | 100% / 0.0000 | 100% / 0.0000 | 75% / 0.0000 | 67% / 0.0000 |
| **MAJ** `p = 0.50` | 75% / 0.0000 | 69% / 0.0000 | 81% / 0.0000 | 81% / 0.0000 | 57% / 0.0000 |
| **MAJ** `p = 1.00` | **0% / 0.0000** | 0% / 0.0000 | 0% / 0.0000 | 13% / 0.0000 | **22% / 0.0000** |

### Noise Sweep (`mean_phi4_clamped`, bits) on Positive-`Phi_4` Anchors
- **Regulated surge `(1.0, 1.0)`**:
  - `XOR`: `1.893336 -> 1.508465 -> 0.799228 -> 0.233102 -> 0.000000`
  - `AND`: `0.118333 -> 0.094279 -> 0.049952 -> 0.019400 -> 0.000000`
  - `MAJ`: `0.000000` at all `eps`
- **Hybrid center `(0.50, 0.50)`**:
  - `XOR`: `0.029118 -> 0.025301 -> 0.016698 -> 0.006815 -> 0.000000`
  - `AND`: `0.012491 -> 0.010684 -> 0.006888 -> 0.002866 -> 0.000000`
  - `MAJ`: `0.000000` at all `eps`

### Deterministic Anchors (`eps = 0.0`)
At `eps = 0.0`, only `2/16` states are reachable on the corner anchors (`5/16` for hybrid `AND`, `10/16` for hybrid `XOR` and `MAJ`). On reachable states, regulated surge `(1.0, 1.0)` reaches `mean_phi4_clamped = 2.0` bits under `XOR` and `1.0` bit under `AND` (both with `any_inc_C = 100%`), while `MAJ` has `0` positive states (`mean_phi4_clamped = 0.0`).

---

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (`results/pyphi_audit.json`)

**9 of 10** tested issues reproduced on unmodified PyPhi `b78d0e342`:

1. **`PYPHI-TRANSIT-01` (Reproduced)** — `Subsystem.sia()` (`pyphi/subsystem.py:1255-1258`) returned strictly negative `phi` on **2,759 / 22,185 calls (12.44%)**, with minimum **`-4.473492` bits**.
2. **`PYPHI-TRANSIT-02` (Reproduced)** — Omitting `cm` (`cm=None`, `pyphi/network.py:58-75`) caused a **17.084× slowdown** (`0.12063 s` vs `0.00706 s` on 8 states) AND a **`0.394479`-bit `sia.phi` drift** on the sparse `(1.0, 0.0, AND)` network; a single `1e-9` ghost edge added 1 false edge in `ExplicitTPM.infer_cm()` (`pyphi/tpm.py:478-488`).
3. **`PYPHI-TRANSIT-03` (Reproduced)** — `state_by_node2state_by_state -> state_by_state2state_by_node` (`pyphi/convert.py:218-275`) introduced `2.22e-16` floating-point drift that mutated **75 / 75 (100%)** main-grid networks in `ExplicitTPM.infer_cm()`, injecting **337 false edges**.
4. **`PYPHI-TRANSIT-04` (Reproduced)** — `new_big_phi.maximal_complex()` (`pyphi/new_big_phi/__init__.py:578-582`) returned **20 / 96** 1-node singleton complexes (e.g., node `R` alone with `phi = 0.657190` on `MAJ (1.0, 1.0)`).
5. **`PYPHI-TRANSIT-05` (Not reproduced here)** — `config.PRECISION = 6` vs `13` (`pyphi/utils.py:104-108`) showed `0` differences `> 1e-7` and `0` sign flips on the tested states.
6. **`PYPHI-TRANSIT-06` (Reproduced)** — `ExplicitTPM.conditionally_independent()` (`pyphi/tpm.py:329-347`) raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM.
7. **`PYPHI-TRANSIT-07` (Reproduced)** — `NullPhiStructure` (`pyphi/new_big_phi/__init__.py:519-526`) returned by `maximal_complex()` on zero-`Phi` states raises `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'`.
8. **`PYPHI-TRANSIT-08` (Reproduced)** — `StateUnreachableError` (`pyphi/exceptions.py:13-19`) doubles its error message upon `pickle.loads(pickle.dumps(...))` round-trip.
9. **`PYPHI-TRANSIT-09` (Reproduced)** — `pyphi.jsonify.dumps(sia)` (`pyphi/jsonify.py:186-188`) emits **7 `PyPhiWarning`s** and silently drops tie information.
10. **`PYPHI-TRANSIT-10` (Reproduced — C2 Discovery)** — `Subsystem.sia()` (`pyphi/subsystem.py:1255-1258`) breaks node-relabeling invariance when `cause.specified_state.ties` has 2 tied states: reversing `(C, O, A, R) -> (R, A, O, C)` on `MAJ (1.0, 1.0, eps = 0.05)` flips `{A, R}` `sia.phi` from **`-0.281769`** to **`+0.387447` bits** (`|Delta Phi| = 0.669216` bits).

---

## 6. Reproduction

```bash
# Full study (135 cells, 22,185 sia calls, ~120 s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_dynamic_surge_pricing_transit_n4.study --jobs 2

# Fast CI verification (<25 s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_dynamic_surge_pricing_transit_n4.study --quick --jobs 2
```
