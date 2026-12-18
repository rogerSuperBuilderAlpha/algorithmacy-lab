# Findings: Algorithmic Child Welfare & Risk-Screening Triad (n = 4)

**Study directory**: `org_frontier/studies/algorithmic_child_welfare_screening_n4/`  
**Pre-registration**: Commit `ed978f2c3` (`hypotheses.md` committed alone before running any PyPhi code)  
**Scale**: 135 unique cells (75 main 5×5 grid cells at `eps = 0.05`, 48 additional noise-sweep cells across `eps in {0.01, 0.15, 0.30, 0.50}`, and 12 deterministic `eps = 0.0` anchors), **22,185 exact IIT 4.0 `sia()` calls** (16 states × 11 non-singleton subsets per reachable cell; `Subsystem.sia()` delegates to `pyphi.new_big_phi.sia`). Full run wall time 115.0 s on the first run and 238.2 s on the rerun after audit-label fixes (`--jobs 2`; the box was shared with other runs).  
**Instrument & Integrity**: Unmodified pinned PyPhi (`b78d0e342`) on `/workspace/obgs-venv/bin/python` (Python 3.13). All 77 `pyphi/**/*.py` files verified unchanged before and after every run (`SHA-256 = cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).  
**Environment disclosure**: An unused `graphillion.py` stub is present in `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (it raises `RuntimeError` if its `setset` is used). The exact `Subsystem.sia()` and `new_big_phi.maximal_complex()` calls used in this study do not invoke `graphillion`.

**Model disclosure**: The pre-registered update equations for `(F, W, A, J)` with parameters `(a, o)` are structurally identical, under the relabeling `C→F, O→W, A→A, R→J, p→a, r→o`, to the equations of the transit surge-pricing study (`algorithmic_dynamic_surge_pricing_transit_n4`). We checked this after the run: the maximum absolute TPM difference across all grid values and noise levels is exactly `0.0`. So the numerical results below reproduce that study's numbers under new labels. They are a valid exact computation of the pre-registered child-welfare model, but they are **not an independent numerical replication**. The child-welfare interpretation is a domain reading of the same formal structure, not new formal evidence that the structure is specific to child welfare.

---

## 1. Headline Result

Handing intake screening fully to the risk-scoring algorithm (`a = 1.0`) with no override (`o = 0.0`) locks the winning causal core onto the **caseworker–algorithm dyad `{W, A}`** on **100% (16/16)** of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`). Both the family (`F = 0.0%`) and the court/supervisor (`J = 0.0%`) are excluded.

Adding full judicial/supervisor override (`a = 1.0, o = 1.0`) **does not reliably bring the family back into the causal core**:
- Under **`XOR`**, full override restores family inclusion to **100.0% (16/16)** and makes the unique 4-node complex `{F, W, A, J}` the sole winner on **100.0% (16/16)** of positive states (mean clamped `Phi_4 = 1.508465` bits).
- Under **`AND`**, full override restores family inclusion to only **10.0% (1/10 positive states)**, with **0.0%** unique 4-node wins (mean clamped `Phi_4 = 0.094279` bits). The caseworker–algorithm dyad `{W, A}` still uniquely wins 80%.
- Under **`MAJ`**, full override restores family inclusion to only **22.22% (2/9 positive states)**, with **0.0%** unique 4-node wins, and clamped `Phi_4 = 0.000000` bits across the whole 5×5 grid.

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Key Empirical Evidence (traced to `results/summary.json`) |
| --- | --- | --- |
| **H1** (Automated screening lock-in excludes `F` and `J`) | **SUPPORTED** | At `(a = 1.0, o = 0.0, eps = 0.05)`, `{W, A}` uniquely wins **100.0% (16/16)** of positive states under `AND`, `XOR`, and `MAJ`; `any_inc_F = 0.0%` and `any_inc_J = 0.0%` in all 3 rules. |
| **H2** (Full override restores `F > 50%` in all 3 rules) | **REFUTED** | At `(a = 1.0, o = 1.0, eps = 0.05)`, `any_inc_F` is **100.0%** (16/16) under `XOR`, but only **10.0%** (1/10) under `AND` and **22.22%** (2/9) under `MAJ` (both below 50%). |
| **H3** (`XOR` dominates unique 4-node integration; `MAJ < 50%`) | **SUPPORTED** | At `(a = 1.0, o = 1.0, eps = 0.05)`, `XOR` achieves **100.0%** unique `{F, W, A, J}` wins (`mean_phi4_clamped = 1.508465` bits), vs **0.0%** (`0.094279` bits) for `AND` and **0.0%** (`0.000000` bits) for `MAJ`. |
| **H4** (5×5 main-grid mean clamped `Phi_4` orders `XOR > AND > MAJ`) | **SUPPORTED** | Across all 25 `(a, o)` cells per rule (`eps = 0.05`): **`XOR = 0.110954 > AND = 0.012965 > MAJ = 0.000000`** bits. |
| **H5** (Monotonic noise decay & collapse to `0.0` at `eps = 0.50`) | **SUPPORTED** | **12/12** `(anchor, rule)` curves are monotonically non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` and reach exactly `0.0` at `eps = 0.50`. 9 of the 12 curves are identically `0.0` at every `eps` (all `MAJ` curves, and all rules at baseline casework and lock-in anchors, where `Phi_4 = 0`), so the substantive decay is carried by 3 curves. |
| **H6** (PyPhi 4.0 upstream audit, `>= 6` issues) | **SUPPORTED** | **9 of 10** tested upstream PyPhi 4.0 issues reproduced, with `file:line` citations and minimal reproducers in `results/pyphi_audit.json`. |

---

## 3. Control Verdicts (C1–C3)

- **C1 (Decoupled Node Control)**: **PASS**. At `(a = 0.0, o = 0.0, eps = 0.05)`, `A` and `J` have total degree `0` in `cm`, `0.0%` any-winner inclusion in all 3 rules, and `{F, W}` uniquely wins **100.0% (16/16)** of positive states.
- **C2 (Node Relabeling Invariance Control)**: **FAIL on 2/96 states; exact on 94/96** (`64/64` `AND`/`XOR` states and `30/32` `MAJ` states have `max |Delta Phi_max| = 0.0` and no winner mismatch; `and_xor_pass = true`). On the 2 `MAJ` states at `(a = 1.0, o = 1.0, eps = 0.05)`, states `(1, 0, 1, 0)` and `(0, 1, 0, 1)`, reversing the node order `(F, W, A, J) -> (J, A, W, F)` flips `Subsystem.sia().phi` on the algorithm–court dyad `{A, J}` between **`-0.281769`** and **`+0.387447` bits** (`|Delta Phi| = 0.669216`; `max |Delta Phi_max| = 0.387447`). On state `(1, 0, 1, 0)` the original labeling gives max clamped `Phi = 0` (no winner) while the reversed labeling gives `{A, J}` as winner at `0.387447`; the opposite happens on `(0, 1, 0, 1)`. Both `sia` results report 2 tied cause states. This is logged as `PYPHI-CHILDWELFARE-10`. Also, `123` raw negative-`sia.phi` comparisons differed by more than `1e-6` under relabeling (max `0.760672` bits).
- **C3 (Noise Collapse Control)**: **PASS**. At `eps = 0.50` across all 4 anchors × 3 rules (12 cells, 192 cell-states), `max_phi4_clamped = 0.0` and the mean maximum complex `Phi = 0.0`.

---

## 4. Main 5×5 Grid Dynamics (`eps = 0.05`)

With no override (`o = 0.0`), raising the automated screening weight `a` produces a sharp family-exclusion cliff between `a = 0.50` and `a = 0.75`: family inclusion is `100%` at `a = 0.00, 0.25`, `75%` at `a = 0.50`, and **`0%`** at `a = 0.75, 1.00`, identically across all three rules.

### Family Any-Winner Inclusion (`any_inc_F`) / Mean Clamped `Phi_4` (bits)

| | o = 0.0 | o = 0.25 | o = 0.5 | o = 0.75 | o = 1.0 |
| --- | --- | --- | --- | --- | --- |
| **AND** a = 0.0 | 100% / 0.0000 | 100% / 0.0000 | 100% / 0.0000 | 62.5% / 0.0000 | 33.3% / 0.0000 |
| **AND** a = 0.25 | 100% / 0.0000 | 100% / 0.0000 | 100% / 0.0000 | 62.5% / 0.0006 | 50% / 0.0027 |
| **AND** a = 0.5 | 75% / 0.0000 | 68.8% / 0.0000 | 68.8% / 0.0107 | 62.5% / 0.0217 | 53.3% / 0.0389 |
| **AND** a = 0.75 | 0% / 0.0000 | 0% / 0.0000 | 0% / 0.0194 | 12.5% / 0.0294 | 23.1% / 0.0503 |
| **AND** a = 1.0 | **0% / 0.0000** | 0% / 0.0000 | 0% / 0.0209 | 6.2% / 0.0351 | **10% / 0.0943** |

| | o = 0.0 | o = 0.25 | o = 0.5 | o = 0.75 | o = 1.0 |
| --- | --- | --- | --- | --- | --- |
| **XOR** a = 0.0 | 100% / 0.0000 | 100% / 0.0000 | 50% / 0.0000 | 75% / 0.0000 | 100% / 0.0000 |
| **XOR** a = 0.25 | 100% / 0.0000 | 100% / 0.0057 | 62.5% / 0.0033 | 87.5% / 0.0058 | 100% / 0.0104 |
| **XOR** a = 0.5 | 75% / 0.0000 | 75% / 0.0066 | 56.2% / 0.0253 | 81.2% / 0.0268 | 50% / 0.0856 |
| **XOR** a = 0.75 | 0% / 0.0000 | 0% / 0.0067 | 37.5% / 0.0227 | 68.8% / 0.1630 | 43.8% / 0.2876 |
| **XOR** a = 1.0 | **0% / 0.0000** | 0% / 0.0069 | 50% / 0.0390 | 50% / 0.5699 | **100% / 1.5085** |

| | o = 0.0 | o = 0.25 | o = 0.5 | o = 0.75 | o = 1.0 |
| --- | --- | --- | --- | --- | --- |
| **MAJ** a = 0.0 | 100% / 0.0000 | 100% / 0.0000 | 100% / 0.0000 | 75% / 0.0000 | 66.7% / 0.0000 |
| **MAJ** a = 0.25 | 100% / 0.0000 | 100% / 0.0000 | 100% / 0.0000 | 75% / 0.0000 | 71.4% / 0.0000 |
| **MAJ** a = 0.5 | 75% / 0.0000 | 68.8% / 0.0000 | 81.2% / 0.0000 | 81.2% / 0.0000 | 57.1% / 0.0000 |
| **MAJ** a = 0.75 | 0% / 0.0000 | 0% / 0.0000 | 0% / 0.0000 | 14.3% / 0.0000 | 33.3% / 0.0000 |
| **MAJ** a = 1.0 | **0% / 0.0000** | 0% / 0.0000 | 0% / 0.0000 | 12.5% / 0.0000 | **22.2% / 0.0000** |

Unique 4-node `{F, W, A, J}` wins occur in **6/25** main-grid cells under `XOR` (peak `100%` at `(1.0, 1.0)`; `50%` at `(1.0, 0.75)`), **2/25** under `AND` (at most `6.7%`, at `(0.5, 1.0)`), and **0/25** under `MAJ`. Main-grid peaks of mean clamped `Phi_4` are at `(1.0, 1.0)` for `XOR` (`1.508465`) and `AND` (`0.094279`); `MAJ` peaks at only `6.45e-18` at `(0.75, 0.5)`, which is numerical zero.

### Noise Sweep (`mean_phi4_clamped`, bits), `eps = 0.01 -> 0.05 -> 0.15 -> 0.30 -> 0.50`
- **Screening + override `(1.0, 1.0)`**:
  - `XOR`: `1.893336 -> 1.508465 -> 0.799228 -> 0.233102 -> 0.000000`
  - `AND`: `0.118333 -> 0.094279 -> 0.049952 -> 0.019400 -> 0.000000`
  - `MAJ`: `0.000000` at all `eps`
- **Hybrid center `(0.50, 0.50)`**:
  - `XOR`: `0.029118 -> 0.025301 -> 0.016698 -> 0.006815 -> 0.000000`
  - `AND`: `0.012491 -> 0.010684 -> 0.006888 -> 0.002866 -> 0.000000`
  - `MAJ`: `0.000000` at all `eps`

### Deterministic Anchors (`eps = 0.0`)
At `eps = 0.0`, only `2/16` states are reachable on the corner anchors (`5/16` for hybrid `AND`, `10/16` for hybrid `XOR` and `MAJ`); 149 of 192 deterministic cell-states are unreachable. On reachable states at screening + override `(1.0, 1.0)`, `mean_phi4_clamped = 2.0` bits under `XOR` and `1.0` bit under `AND` (both with `any_inc_F = 100%`, and `0%` unique 4-node wins), while `MAJ` has `0` positive states.

---

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (`results/pyphi_audit.json`)

**9 of 10** tested issues reproduced on unmodified PyPhi `b78d0e342`:

1. **`PYPHI-CHILDWELFARE-01` (Reproduced)** — `Subsystem.sia()` (`pyphi/subsystem.py:1255-1258`, delegating to `pyphi/new_big_phi/__init__.py:297`) returned strictly negative `phi` on **2,759 / 22,185 calls (12.44%)**, minimum **`-4.473492` bits**.
2. **`PYPHI-CHILDWELFARE-02` (Reproduced, partly)** — `cm=None` (`pyphi/network.py:58-75`) caused an **18.545× slowdown** (`0.08805 s` vs `0.00475 s`, 8 states) and a **`0.394479`-bit `sia.phi` drift** on the sparse `(1.0, 0.0, AND)` network. A single `1e-9` ghost edge `J -> F` did add 1 edge in `ExplicitTPM.infer_cm()` (`pyphi/tpm.py:478-488`, 3 → 4 edges) but caused **no slowdown here** (`1.003×`), unlike in some earlier studies.
3. **`PYPHI-CHILDWELFARE-03` (Reproduced)** — `state_by_node2state_by_state -> state_by_state2state_by_node` (`pyphi/convert.py:218-275`) introduced up to `2.22e-16` drift that mutated **75/75** main-grid networks in `infer_cm()`, injecting **337 false edges**.
4. **`PYPHI-CHILDWELFARE-04` (Reproduced)** — `new_big_phi.maximal_complex()` (`pyphi/new_big_phi/__init__.py:578-582`) returned **20/96** 1-node singleton complexes (e.g., node `J` alone, reported `phi = 0.657190`, on `MAJ (1.0, 1.0)` state `(1, 0, 0, 0)`); 0 relabeling winner flips in this probe.
5. **`PYPHI-CHILDWELFARE-05` (Not reproduced)** — `config.PRECISION = 6` vs `13` showed 0 differences `> 1e-7` and 0 sign flips.
6. **`PYPHI-CHILDWELFARE-06` (Reproduced)** — `ExplicitTPM.conditionally_independent()` (`pyphi/tpm.py:329-347`) raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM.
7. **`PYPHI-CHILDWELFARE-07` (Reproduced)** — `NullPhiStructure` (`pyphi/new_big_phi/__init__.py:519-526`) lacks `.node_indices`: `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'`.
8. **`PYPHI-CHILDWELFARE-08` (Reproduced)** — `StateUnreachableError` (`pyphi/exceptions.py:13-19`) doubles its message after a pickle round-trip: `"The state The state (0, 1, 0, 1) cannot be reached in the given TPM. cannot be reached in the given TPM."`
9. **`PYPHI-CHILDWELFARE-09` (Reproduced)** — `pyphi.jsonify.dumps(sia)` (`pyphi/jsonify.py:186-188`) emits **7 `PyPhiWarning`s** and drops tie information.
10. **`PYPHI-CHILDWELFARE-10` (Reproduced, found by C2)** — `Subsystem.sia()` breaks node-relabeling invariance under 2-way cause ties: reversing node order on `MAJ (1.0, 1.0, eps = 0.05)`, state `(1, 0, 1, 0)`, subset `{A, J}`, flips `sia.phi` from **`-0.281769`** to **`+0.387447` bits**.

---

## 6. Reproduction

```bash
# Full study (135 cells, 22,185 sia calls)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_child_welfare_screening_n4.study --jobs 2

# Fast CI verification (<45 s): ci/reproduce.py child-welfare-screening-n4-quick
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_child_welfare_screening_n4.study --quick --jobs 2
```
