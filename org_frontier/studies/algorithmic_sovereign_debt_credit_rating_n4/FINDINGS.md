# Findings: Algorithmic Sovereign Debt Credit Rating & Bond Market Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_sovereign_debt_credit_rating_n4/`  
**Branch:** `study/dec18-sovereign-rating-n4`  
**Pre-registration:** [`hypotheses.md`](hypotheses.md) (committed before any PyPhi execution)  
**Instrument & Integrity:** Exact IIT 4.0 via pinned PyPhi `b78d0e342` (`pyphi.new_big_phi.sia()`), `--jobs 2`. Combined SHA-256 across all `77/77` `site-packages/pyphi/**/*.py` files before and after execution: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` (unchanged).  
**Environment Disclosure:** The Python environment contains an unused stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. This study evaluates exact `sia()` exclusively and never invokes `graphillion` relation enumeration.

## 1. Executive Summary

We modeled sovereign debt credit rating and bond market coordination as a 4-node system: Finance Ministry `M`, Rating Analyst `N`, Quantitative Risk Model `A`, and Institutional Bond Investor `I`. Across **135 unique 4-node networks** and **22,111 exact `sia()` sweep evaluations** (plus 3,344 control evaluations; full runtime **108.95 s**):

- **4 hypotheses supported (`H1`, `H2`, `H5`, `H6`), 2 refuted (`H3`, `H4`).**
- **Automation expulsion is total (`H1` supported):** At full model automation without committee dialogue or override `(a = 1.0, d = 0.0, eps = 0.05)`, the algorithmic-market dyad `{A, I}` uniquely wins `16/16` (`100.0%`) of states across `AND`, `XOR`, and `MAJ`, expelling `M` and `N` to `0.0%` (`mean clamped Phi_4 = 0.000000` bits). Along `d = 0.0`, expulsion is already complete by `a = 0.75`.
- **Committee dialogue and override restore human participation (`H2` supported):** At `(a = 1.0, d = 1.0, eps = 0.05)`, both `M` and `N` recover above `50.0%` inclusion across all three rules: `XOR` `100.00%`, `MAJ` `66.67%`, and `AND` `55.56%`.
- **Majority inertia beats XOR on 4-node `Phi_4` (`H3` & `H4` refuted):** Although `XOR` uniquely wins `4/4` (`100.00%`) of its positive-`Phi` states as the 4-node complex `{M, N, A, I}` at `(1.0, 1.0)` while `AND` (`1/9 = 11.11%`) and `MAJ` (`2/6 = 33.33%`) fracture, **`mean clamped Phi_4` reversed the predicted rule order** to `MAJ (0.364185) > AND (0.182093) > XOR (0.115111)` bits at `(1.0, 1.0)`, and across the 75-cell main grid to `MAJ (0.034666) > AND (0.033294) > XOR (0.031986)` bits. In addition, at `(0.0, 1.0, XOR, eps = 0.05)`, `XOR` did not form the 3-node `{M, N, I}` triad; it collapsed `16/16` (`100.0%`) into the `{N, I}` dyad (`M = 0.0%`).
- **Noise decays monotonically (`H5` supported):** All `12/12` noise curves decay strictly monotonically across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` to `0.000000` bits at `eps = 0.50`.
- **PyPhi 4.0 upstream audit (`H6` supported):** Reproduced **10/10** distinct PyPhi 4.0 defects with exact `file:line` references, including **8 clamped node-relabeling breaks up to `0.876872` bits** under exact TPM isomorphism.

## 2. Scale & Controls

| Check | Scope | Result | Exact Measurement |
| :--- | :--- | :--- | :--- |
| Full sweep | 75 main-grid + 48 noise + 12 `eps = 0.0` cells | **135 cells / 22,111 `sia()` calls** | Completed in `108.95 s` (`--jobs 2`) |
| `C1` Decoupled null | `cm = 0`, uniform `0.5` TPM (`176` evals) | **PASS** | `max clamped Phi = 0.000000` bits |
| `C2` Node-relabeling invariance | Reverse `(M,N,A,I) -> (I,A,N,M)` on 6 anchors (`1,056` evals) | **TPM ISO PASS / PYPHI DEFECT** | `max |Delta TPM| = 0.0`; `124` raw asym (max `0.889137` bits), `8` clamped asym (max `0.876872` bits) |
| `C3` `eps = 0.50` noise collapse | 12 anchor cells (`2,112` evals) | **PASS** | `max clamped Phi = 0.000000` bits |
| PyPhi disk integrity | All `77` `site-packages/pyphi/**/*.py` files | **PASS** | Unchanged SHA-256 `7bf48781b0d3824a...` |

## 3. Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Key Exact Evidence (`results/summary.json`, `results/pyphi_audit.json`) |
| :--- | :--- | :--- |
| **H1** (Automation expulsion at `(1.0, 0.0)`) | **SUPPORTED** | `{A, I}` uniquely wins `16/16` (`100.0%`) in `AND`, `XOR`, and `MAJ`; `M = N = 0.0%`; `mean Phi_4 = 0.000000` bits. |
| **H2** (Committee recovery at `(1.0, 1.0)`) | **SUPPORTED** | `M` and `N` both `>= 50.0%` in all rules: `XOR` `100.00%` (`4/4`), `MAJ` `66.67%` (`6` pos states), `AND` `55.56%` (`9` pos states). |
| **H3** (4-node integration vs. fracture at `(1.0, 1.0)`) | **REFUTED** | Unique `{M,N,A,I}` wins matched (`XOR` `4/4 = 100.00%` vs `AND` `1/9 = 11.11%`, `MAJ` `2/6 = 33.33%`), **but** `mean clamped Phi_4` reversed to `MAJ (0.364185) > AND (0.182093) > XOR (0.115111)` bits. |
| **H4** (Global rule order & manual-triad baseline) | **REFUTED** | Manual `(0.0, 0.0)` passed (`{M, N}` `16/16` all rules), **but** main-grid `mean Phi_4` ordered `MAJ (0.034666) > AND (0.033294) > XOR (0.031986)` bits, and `(0.0, 1.0, XOR)` won `{N, I}` `16/16` (`0/16` `{M, N, I}`). |
| **H5** (Monotonic noise decay) | **SUPPORTED** | `12/12` anchor noise curves decay strictly monotonically across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` to `0.000000` bits. |
| **H6** (PyPhi 4.0 upstream audit) | **SUPPORTED** | `10/10` pre-registered PyPhi 4.0 probes reproduced with exact `file:line` references in `results/pyphi_audit.json`. |

## 4. Detailed Empirical Results

### 4.1 Automation Sweep Without Committee Override (`d = 0.0, eps = 0.05`)

Along `d = 0.0`, all three rules are identical because every node uses 1-input copy gates at the `(0, 0)` and `(1, 0)` corners. The transition from the human committee `{M, N}` to the algorithmic-market loop `{A, I}` is sharp:

| `a` | `M` inclusion | `N` inclusion | Unique `{M, N}` wins | Unique `{A, I}` wins | `mean clamped Phi_4` (bits) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `0.00` | `100.0%` | `100.0%` | `16/16` | `0/16` | `0.000000` |
| `0.25` | `100.0%` | `100.0%` | `16/16` | `0/16` | `0.016659` |
| `0.50` | `56.3%` | `56.3%` | `2/16` | `2/16` | `0.083935` |
| `0.75` | `0.0%` | `0.0%` | `0/16` | `16/16` | `0.016659` |
| `1.00` | `0.0%` | `0.0%` | `0/16` | `16/16` | `0.000000` |

### 4.2 Committee Dialogue & Override Sweep Under Full Automation (`a = 1.0, eps = 0.05`)

| Rule | `d = 0.00` `M/N` (`Phi_4`) | `d = 0.25` `M/N` (`Phi_4`) | `d = 0.50` `M/N` (`Phi_4`) | `d = 0.75` `M/N` (`Phi_4`) | `d = 1.00` `M/N` (`Phi_4`) | `d = 1.00` unique `{M,N,A,I}` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `AND` | `0.00%` (`0.000000`) | `0.00%` (`0.009014`) | `3.13%` (`0.029632`) | `31.25%` (`0.064470`) | `55.56%` (`0.182093`) | `1/9` (`11.11%`) |
| `XOR` | `0.00%` (`0.000000`) | `0.00%` (`0.008160`) | `77.78%` (`0.020112`) | `43.75%` (`0.123640`) | `100.00%` (`0.115111`) | `4/4` (`100.00%`) |
| `MAJ` | `0.00%` (`0.000000`) | `0.00%` (`0.016307`) | `0.00%` (`0.051879`) | `6.25%` (`0.122138`) | `66.67%` (`0.364185`) | `2/6` (`33.33%`) |

**Why H3 and H4 were refuted:** At `(1.0, 1.0)`, `M` and `A` share inputs `(N, I)` while `N` and `I` share inputs `(M, A)`. Under `XOR`, this bipartite symmetry forces parity collapse on `12/16` states, leaving only `4/16` positive-`Phi` states (`mean Phi_4 = 0.115111` bits; `0.500000` bits at `eps = 0.0`). Under `MAJ`, each node's status-quo self-inertia (`x + y + self >= 2`) breaks the identical-twin degeneracy between `M`/`A` and `N`/`I`, producing **`3.16x` higher `mean Phi_4`** (`0.364185` bits at `eps = 0.05`; `1.000000` bit at `eps = 0.0`) and pushing `MAJ` to first place on the 75-cell main grid (`0.034666` vs `AND 0.033294` vs `XOR 0.031986` bits).

At `(0.0, 1.0, eps = 0.05)` (manual committee with market dialogue, no model automation):
- `XOR` collapsed `16/16` (`100.0%`) into the `{N, I}` dyad (`M = 0.0%`, `mean max Phi = 1.402154` bits), because 3-node mutual `XOR` leaves a 2-node parity loop stronger than the full triad.
- `AND` achieved `2/14` unique `{M, N, I}` triad wins (plus `4` `NI`, `3` `MI`, `3` `MN`, `2` ties; `71.43%` inclusion each).
- `MAJ` split evenly `4/4/4` across `{N, I}`, `{M, I}`, and `{M, N}` (`66.67%` inclusion each).

### 4.3 Noise Sweeps (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`) & Deterministic `eps = 0.0` Corners

All `12/12` anchor noise curves decayed strictly monotonically to `0.000000` bits at `eps = 0.50`:
- `(0.0, 0.0)` and `(1.0, 0.0)` (all 3 rules): `1.931778 -> 1.671429 -> 1.106198 -> 0.475718 -> 0.000000` bits (`2.000000` bits at `eps = 0.0`, `4/16` reachable states).
- `(0.0, 1.0)`: `AND` `1.025216 -> 0.823614 -> 0.468056 -> 0.175841 -> 0.000000`; `XOR` `1.866143 -> 1.402154 -> 0.844407 -> 0.306761 -> 0.000000`; `MAJ` `0.308331 -> 0.266835 -> 0.194998 -> 0.116217 -> 0.000000`.
- `(1.0, 1.0)`: `AND` `0.392974 -> 0.326446 -> 0.200598 -> 0.083753 -> 0.000000`; `XOR` `0.123162 -> 0.115111 -> 0.089999 -> 0.043308 -> 0.000000`; `MAJ` `0.952900 -> 0.782043 -> 0.436186 -> 0.120650 -> 0.000000`.
- Deterministic `eps = 0.0` at `(1.0, 1.0)`: `AND` `4/16` reachable (`1` unique `MNAI`, `mean Phi_4 = 1.000000`), `XOR` `4/16` reachable (`4` unique `MNAI`, `mean Phi_4 = 0.500000`), `MAJ` `8/16` reachable (`2` unique `MNAI`, `mean Phi_4 = 1.000000`).

## 5. PyPhi 4.0 Upstream Audit (`10/10` Reproduced)

Full machine-readable evidence is recorded in [`results/pyphi_audit.json`](results/pyphi_audit.json):

| ID | Location | Reproduced Finding |
| :--- | :--- | :--- |
| `PYPHI-SOV-01` | `pyphi/new_big_phi/__init__.py:297-413` | **`3,142 / 13,200`** main-grid `sia()` calls returned negative raw `sia.phi` (min **`-0.834146` bits** at `(0.0, 1.0, MAJ)`, state `(1,1,1,0)`, `NI`). |
| `PYPHI-SOV-02` | `pyphi/new_big_phi/__init__.py:297-413` | Under exact isomorphic node reversal (`max |Delta TPM| = 0.0`), **`124/1,056`** raw `sia.phi` asymmetries (max `0.889137` bits) and **`8/1,056` clamped `max(0, sia.phi)` asymmetries (max `0.876872` bits)** on `(1.0, 1.0, MAJ)`, state `(1,0,1,0)`, `MN` (`0.0` vs `+0.876872` bits). |
| `PYPHI-SOV-03` | `pyphi/convert.py:278-391; 218-275; pyphi/tpm.py:478-488` | `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutated `ExplicitTPM.infer_cm()` on **`68/75`** main-grid networks (**`246`** false edges). |
| `PYPHI-SOV-04` | `pyphi/network.py:58-75` | `Network(tpm, cm=None)` slowed `(1.0, 0.0, XOR)` by **`26.71x`** (`0.0093 s -> 0.2479 s`) with `0.414094`-bit raw `sia.phi` drift. |
| `PYPHI-SOV-05` | `pyphi/tpm.py:478-488` | A single `1e-9` TPM perturbation added **`3`** false edges in `infer_cm()` and slowed `sia()` by **`23.81x`**. |
| `PYPHI-SOV-06` | `pyphi/new_big_phi/__init__.py:519-526` | `NullPhiStructure` lacks `.node_indices` (`16/16` checks; also surfaced live when calling `maximal_complex()`). |
| `PYPHI-SOV-07` | `pyphi/tpm.py:329-347` | `ExplicitTPM.conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`. |
| `PYPHI-SOV-08` | `pyphi/exceptions.py:13-19` | `StateUnreachableError` doubled its message on pickle (`58 -> 104` chars) and fired live **`309`** times across `eps = 0.0` runs. |
| `PYPHI-SOV-09` | `pyphi/partition.py:721-745` | `_cut_matrices(4, symmetric=True)` returned **`32/63`** asymmetric cut matrices. |
| `PYPHI-SOV-10` | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` returned **`8/48`** 1-node singletons and **`14/48`** relabeling flips under node reversal. |
