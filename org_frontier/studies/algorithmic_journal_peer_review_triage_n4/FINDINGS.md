# Findings: Algorithmic Journal Peer Review & Desk-Reject Triage Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_journal_peer_review_triage_n4/`  
**Branch:** `study/dec18-peer-review-n4`  
**Pre-registration:** [`hypotheses.md`](hypotheses.md) (committed prior to running any PyPhi code)  
**Reproducibility:** `/workspace/obgs-venv/bin/python ci/reproduce.py journal-peer-review-triage-n4-quick`

---

## 1. Executive Summary

We modeled an academic journal's manuscript triage and peer-review loop as a 4-node binary dynamical network—Author (`U`), Handling Editor (`E`), Automated Desk-Reject / Integrity Screener (`A`), and Peer Referee (`R`)—and evaluated exact Integrated Information Theory (IIT 4.0) system integrated information (`pyphi.new_big_phi.sia()`) across **135 unique 4-node networks** (**22,574 exact `sia()` calls** in 92.97 s).

- **3 hypotheses supported (`H2`, `H4`, `H6`) and 3 refuted (`H1`, `H3`, `H5`).**
- **Automation expulsion works cleanly on every positive-$\Phi$ state, but misses the strict 16/16 all-states bar (`H1` refuted):** At full desk-triage automation with no override `(a = 1.0, r = 0.0, eps = 0.05)`, the algorithmic-editorial dyad `{E, A}` uniquely wins **100.00% of positive-$\Phi$ states** (`4/4` `AND`, `8/8` `XOR`, `4/4` `MAJ`), expelling Author `U` and Peer Referee `R` to `0.00%` inclusion with `mean Φ_4 = 0.000000` bits. Expulsion already completes by `a = 0.75`.
- **Editorial/referee override recovers both Author and Referee (`H2` supported):** At `(a = 1.0, r = 1.0, eps = 0.05)`, `U` and `R` recover above `50.0%` in all three rules (`XOR` `100.00%/100.00%`, `AND` `100.00%/100.00%`, `MAJ` `83.33%/83.33%`).
- **4-node integration vs fracture (`H3` refuted on `AND` positive-state share):** `XOR` forms a unique 4-node complex `{U, E, A, R}` on `100.00%` (`16/16`, `mean Φ_4 = 2.262697` bits) of states, and `MAJ` fractures to `33.33%` (`2/6` positive states; `12.50%` of all states; `mean Φ_4 = 0.158807` bits). `AND` integrates the full 4-node system on `100.00%` of its single positive-$\Phi$ state (`1/1`, `(1, 1, 1, 1)`, which is `6.25%` of all 16 states; `mean Φ_4 = 0.188558` bits), failing the pre-registered `< 50.0%` positive-state bar.
- **Global rule ordering and zero-override expulsion gradient (`H4` supported):** Main-grid mean clamped `Φ_4` strictly orders **`XOR (0.135086) > AND (0.030055) > MAJ (0.007045)` bits**, and along `r = 0.0`, Author `U` inclusion falls monotonically from `100.00%` at `a = 0.0` to `0.00%` at `a = 1.0` across all three rules.
- **Stochastic resonance in traditional majority-vote peer review (`H5` refuted):** `11/12` noise curves decay monotonically to `0.0` at `eps = 0.50`, but traditional 3-node peer review `(a = 0.0, r = 1.0, MAJ)` locks into unanimous consensus at `eps = 0.0` (`mean max Φ = 0.000000` bits) and *gains* integration with execution noise: `0.137861` (`eps = 0.01`), `0.144067` (`0.05`), peaking at `0.147779` bits (`0.15`) before dropping to `0.110633` (`0.30`) and `0.000000` (`0.50`).
- **PyPhi 4.0 upstream audit (`H6` supported, `9/9` reproduced):** We logged **4,780/22,574 negative raw `sia.phi` calls** (down to `-1.687811` bits), **56/528 raw** and **4/528 clamped** node-relabeling asymmetries up to **`0.876872` bits** under exact TPM isomorphism (`max |ΔTPM| = 0.0`), **74/75** `sbn2sbs -> sbs2sbn` `infer_cm()` mutations (**246 false edges**), a **`19.92×`** `cm=None` slowdown, live `StateUnreachableError` pickle message doubling inside `ProcessPoolExecutor`, and 4 additional API/partition defects.

---

## 2. Environment, Integrity & Controls

- **Python & PyPhi:** `/workspace/obgs-venv/bin/python` running pinned PyPhi 4.0 (`b78d0e342`).
- **On-disk immutability:** Zero files in `site-packages/pyphi/` were modified. Combined SHA-256 across all **77** `site-packages/pyphi/**/*.py` files matched before and after the run:
  `452919a51cbba61310537ca451e77fc6ad8561589ba8340f784747f75d70bc20`.
- **Environment disclosure:** The virtual environment contains an unused `graphillion` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; no code in this study invokes `graphillion`.
- **Run scale:** 135 unique 4-node networks (75 main-grid cells at `eps = 0.05`, 48 additional noise-sweep cells across `eps ∈ {0.01, 0.15, 0.30, 0.50}`, and 12 deterministic `eps = 0.0` corners), totaling **22,574 exact `sia()` evaluations** in **92.97 s** (`--jobs 2`).

| Control | Scope | Exact Result | Verdict |
|---|---|---|---|
| **C1 (Decoupled null)** | `CM = I_4`, `eps = 0.05`, 176 `sia()` calls | `max clamped Φ = 0.000000`, `max |raw Φ| = 0.000000` | **PASS** |
| **C2 (Node-relabeling invariance)** | `(U,E,A,R) -> (R,A,E,U)` on `(1.0, 1.0, eps=0.05)` × 3 rules (528 pairs) | `max |ΔTPM| = 0.0`, `max |ΔΦ_4 clamped| = 4.44e-16` (invariant); **4/528 proper-subsystem clamped asymmetries** up to `0.876872` bits and **56/528 raw asymmetries** up to `1.176724` bits (logged as `PYPHI-PR-02`) | **PASS** (`Φ_4` invariant; proper-subsystem break logged) |
| **C3 (Maximum-noise collapse)** | `eps = 0.50` across 4 anchors × 3 rules (12 networks, 2,112 `sia()` calls) | `max mean max Φ = 0.000000` bits | **PASS** |

---

## 3. Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Key Traced Evidence (`results/summary.json`, `results/pyphi_audit.json`) |
|---|---|---|
| **H1 (Automated desk-reject expulsion)** | **REFUTED** | At `(1.0, 0.0, 0.05)`, `{E, A}` uniquely wins `100.00%` of positive-$\Phi$ states (`4/4` `AND`, `8/8` `XOR`, `4/4` `MAJ`), with `U = 0.00%`, `R = 0.00%`, and `mean Φ_4 = 0.000000` bits; misses the strict `16/16` all-states bar because the symmetric copy-coupled dyad has `0` positive-$\Phi$ states on mismatched `(E, A)` inputs. |
| **H2 (Editorial/referee override recovery)** | **SUPPORTED** | At `(1.0, 1.0, 0.05)`, `U` and `R` inclusion (positive-$\Phi$ states): `AND` `100.00% / 100.00%` (`1/1`), `XOR` `100.00% / 100.00%` (`16/16`), `MAJ` `83.33% / 83.33%` (`6/16`) — all `>= 50.0%`. |
| **H3 (Rule-dependent 4-node integration vs fracture)** | **REFUTED** | At `(1.0, 1.0, 0.05)`, `XOR` achieves `100.00%` (`16/16`, `2.262697` bits) and `MAJ` drops to `33.33%` (`2/6` positive; `12.50%` all; `0.158807` bits), but `AND` wins `100.00%` of its single positive state (`1/1`, `6.25%` of all states; `0.188558` bits), failing `AND < 50.0%` on positive states. |
| **H4 (Global rule ordering & zero-override gradient)** | **SUPPORTED** | Main-grid `mean clamped Φ_4`: `XOR (0.135086) > AND (0.030055) > MAJ (0.007045)` bits. Along `r = 0.0`, `U` inclusion falls monotonically `100% -> 0%` in all 3 rules (`AND`, `MAJ`: `100, 100, 66.67, 0, 0%`; `XOR`: `100, 100, 100, 0, 0%`). |
| **H5 (Monotonic noise decay)** | **REFUTED** | `11/12` curves decay monotonically to `0.0` at `eps = 0.50`; `(0.0, 1.0, MAJ)` rises from `0.000000` (`eps = 0.0`) to `0.137861` (`0.01`), `0.144067` (`0.05`), and peaks at `0.147779` bits (`0.15`) before dropping to `0.110633` (`0.30`) and `0.000000` (`0.50`). |
| **H6 (PyPhi 4.0 upstream audit)** | **SUPPORTED** | `9/9` targeted PyPhi 4.0 upstream defects reproduced with exact `file:line` citations (threshold `>= 6`). |

---

## 4. Detailed Empirical Results

### 4.1 Key Institutional Anchors at `eps = 0.05`

| Regime `(a, r)` | Rule | Positive States | `mean Φ_4` (bits) | `mean max Φ` (bits) | `U` / `E` / `A` / `R` Inclusion (% pos) | Winning Complexes (counts) |
|---|---|---:|---:|---:|---|---|
| `(0.00, 0.00)` Manual desk | `AND` | 4/16 | 0.000000 | 0.417857 | 100 / 100 / 0 / 0 | `UE`: 4 |
| `(0.00, 0.00)` Manual desk | `XOR` | 8/16 | 0.000000 | 0.461721 | 100 / 100 / 0 / 0 | `UE`: 8 |
| `(0.00, 0.00)` Manual desk | `MAJ` | 4/16 | 0.000000 | 0.417857 | 100 / 100 / 0 / 0 | `UE`: 4 |
| `(1.00, 0.00)` Auto desk-reject | `AND` | 4/16 | 0.000000 | 0.417857 | 0 / 100 / 100 / 0 | `EA`: 4 |
| `(1.00, 0.00)` Auto desk-reject | `XOR` | 8/16 | 0.000000 | 0.461721 | 0 / 100 / 100 / 0 | `EA`: 8 |
| `(1.00, 0.00)` Auto desk-reject | `MAJ` | 4/16 | 0.000000 | 0.417857 | 0 / 100 / 100 / 0 | `EA`: 4 |
| `(0.00, 1.00)` Traditional peer review | `AND` | 2/16 | 0.000000 | 0.575029 | 100 / 100 / 0 / 100 | `UER`: 2 |
| `(0.00, 1.00)` Traditional peer review | `XOR` | 4/16 | 0.000000 | 0.173600 | 100 / 100 / 0 / 100 | `UER`: 4 |
| `(0.00, 1.00)` Traditional peer review | `MAJ` | 12/16 | 0.000000 | 0.144067 | 66.67 / 66.67 / 0 / 66.67 | `UE`: 4, `UR`: 4, `ER`: 4 |
| `(1.00, 1.00)` Full HITL + screener | `AND` | 1/16 | 0.188558 | 0.188558 | 100 / 100 / 100 / 100 | `UEAR`: 1 |
| `(1.00, 1.00)` Full HITL + screener | `XOR` | 16/16 | 2.262697 | 2.262697 | 100 / 100 / 100 / 100 | `UEAR`: 16 |
| `(1.00, 1.00)` Full HITL + screener | `MAJ` | 6/16 | 0.158807 | 0.397941 | 83.33 / 83.33 / 83.33 / 83.33 | `UEAR`: 2, `EA`: 1, `UR`: 1, `TIE:EA+UR`: 2 |

### 4.2 Zero-Override Automation Transition (`r = 0.0, eps = 0.05`)

At `a = 0.50` (balanced manual/automated desk triage), `AND` and `MAJ` fracture across `UE` (2), `EA` (2), and `TIE:EA+UE` (2), dropping Author `U` inclusion to `66.67%`. Under `XOR`, `a = 0.50` forms a transient 3-node `{U, E, A}` bridge (`2/2` positive states, `U = 100.00%`). By `a = 0.75`, all three rules snap completely to `{E, A}` (`U = 0.00%`, `R = 0.00%`), showing that Author expulsion occurs well before full `a = 1.0` automation.

### 4.3 Noise Sweeps & Stochastic Resonance

Eleven of twelve noise-sweep curves decay monotonically from `eps = 0.0` to `0.000000` at `eps = 0.50` (for example, `(1.0, 1.0, XOR)` decays `3.000000 -> 2.840003 -> 2.262697 -> 1.198842 -> 0.349653 -> 0.000000` bits). The sole exception is traditional peer review under majority vote, `(0.0, 1.0, MAJ)`: at `eps = 0.0`, the 3-node majority rule locks into consensus attractors with `0/4` positive-$\Phi$ reachable states (`mean max Φ = 0.000000`). Small execution noise breaks consensus lock-in, lifting `mean max Φ` to `0.137861` (`eps = 0.01`), `0.144067` (`0.05`), and peaking at `0.147779` bits (`0.15`) before decaying to `0.110633` (`0.30`) and `0.000000` (`0.50`).

---

## 5. PyPhi 4.0 Upstream Defect Audit (`9/9` Reproduced)

All 9 defects were reproduced against unmodified pinned PyPhi `b78d0e342` and recorded in `results/pyphi_audit.json`:

| ID | PyPhi 4.0 Location | Exact Reproduced Evidence |
|---|---|---|
| **PYPHI-PR-01** | `pyphi/new_big_phi/__init__.py:297-413` | **4,422/13,200** main-grid `sia()` calls (**4,780/22,574** full sweep) returned negative raw `sia.phi`, down to **`-1.687811` bits** (`AND`, `(1.0, 1.0, 0.05)`, state `(0,1,1,1)`, `UEAR`). |
| **PYPHI-PR-02** | `pyphi/new_big_phi/__init__.py:297-413` | Under exact node reversal `(U,E,A,R) -> (R,A,E,U)` (`max |ΔTPM| = 0.0`), **56/528** raw asymmetries up to **`1.176724` bits** (`AND`, `(0,1,1,1)`, `UEAR`: `-1.687811` vs `-0.511087`) and **4/528 clamped asymmetries** up to **`0.876872` bits** (`MAJ`, `(1.0, 1.0, 0.05)`, state `(0,1,0,1)`, subsystem `UR`: `+0.876872` vs `-0.012264` → clamped `0.0`). |
| **PYPHI-PR-03** | `pyphi/convert.py:278-391`; `pyphi/convert.py:218-275`; `pyphi/tpm.py:478-488` | `sbn2sbs -> sbs2sbn` round-trip float drift (`2.22e-16`) mutated `ExplicitTPM.infer_cm()` on **74/75** main-grid networks, adding **246 false causal edges**. |
| **PYPHI-PR-04** | `pyphi/network.py:58-75` | `Network(tpm, cm=None)` defaults to a dense all-ones CM, slowing sparse `(1.0, 0.0, XOR, 0.05)` by **`19.92×`** (`0.184378 s` vs `0.009256 s` across 16 states). |
| **PYPHI-PR-05** | `pyphi/new_big_phi/__init__.py:519-526` | `NullPhiStructure` lacks `.node_indices` (`AttributeError` on `16/16` null-complex states). |
| **PYPHI-PR-06** | `pyphi/tpm.py:329-347` | `ExplicitTPM.conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on 2D SBN TPMs. |
| **PYPHI-PR-07** | `pyphi/exceptions.py:13-19` | `StateUnreachableError` doubles its message on pickle/unpickle (**`58 -> 104` chars**) and fired live inside `ProcessPoolExecutor` during deterministic `eps = 0.0` runs. |
| **PYPHI-PR-08** | `pyphi/partition.py:721-745` | `pyphi.partition._cut_matrices(4, symmetric=True)` returns **32/63** asymmetric matrices. |
| **PYPHI-PR-09** | `pyphi/new_big_phi/__init__.py:578-582` | `pyphi.new_big_phi.maximal_complex()` selects 1-node singletons on **8/16** states of `(1.0, 1.0, MAJ, 0.05)`. |
