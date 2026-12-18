# Findings: Cross-Institutional Federated Learning Consortium (n = 5)

**Study directory**: `org_frontier/studies/federated_learning_consortium_n5/`  
**Branch**: `study/dec18-federated-learning-n5`  
**Date**: 2026-12-18  
**Pre-registration**: Commit `4d572b1a197d6724a9e9fc4aa36c0910bbe5cf30` (`hypotheses.md` pushed alone before any PyPhi runs)  
**Runtime**: Exact IIT 4.0 (`pyphi.new_big_phi.sia`, pinned PyPhi 4.0 commit `b78d0e342`, `/workspace/obgs-venv/bin/python`, `--jobs 2`).  
**Integrity & Stub Disclosure**: `site-packages/pyphi/*.py` SHA-256 unchanged before and after runs (`328f29aa5b6ed5c38079a1dc3f2e0c51b015b18efcbdf6f99b1afb15989cd332`). The unused `graphillion` stub in `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (which raises `RuntimeError` only if `setset` is called by relations/combinatorics paths) was never invoked by whole-system `sia`.

---

## 1. Run Scale & Summary

- **Systems evaluated**: 39 total (36 core systems across $dp \in \{0.0, 0.25, 0.50, 1.0\} \times v \in \{0.0, 0.50, 1.0\} \times \{\text{AND}, \text{XOR}, \text{MAJ}\}$ at $\varepsilon = 0.05$, plus 3 high-noise collapse controls at $(dp = 0.50, v = 1.0, \varepsilon = 0.50)$).
- **Exact `sia` evaluations**: **10,176** total (of which **3,432** returned negative raw `sia.phi`).
- **Total wall time**: **357.14 s** (5 min 57 s) with `--jobs 2`.
- **Quick CI runtime**: `study.py --quick --jobs 2` completes in **24.58 s** (verified via `ci/reproduce.py federated-learning-consortium-n5-quick`).

---

## 2. Structural Controls

| Control | Criterion | Result | Verdict |
|---|---|---|---|
| **C1 (`U`-Decoupled, $v = 0.0$)** | `inc_U = 0.0%` and $\max(0, \Phi_5) = 0.0$ across all 12 $v = 0$ systems (384 states) | `max_inc_U = 0.0000`, `max_phi_5 = 0.000000` | **PASS** |
| **C2 ($H_1 \leftrightarrow H_2$ Mirror Symmetry)** | $|\Phi(s, M) - \Phi(\sigma(s), \sigma(M))| \le 10^{-10}$ on all untied positive pairs | **877/893 (98.21%)** obey symmetry; **16/893** flip sign across zero, `max_diff = 0.699275` bits | **FAIL (PyPhi 4.0 upstream bug `PYPHI-FL5-03`)** |
| **C3 (High-Noise Collapse, $\varepsilon = 0.50$)** | $\max(0, \Phi) = 0.0$ across all 3 rules (96 states, 1,344 `sia` calls) | `0` positive states, `max_mean_phi = 0.000000` | **PASS** |

---

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

**Tally**: **3 Supported (H1, H2, H6)**, **3 Refuted (H3, H4, H5)**.

| Hypothesis | Verdict | Exact Evidence |
|---|---|---|
| **H1 (Full DP-Bottleneck `{A, P}` Capture)** | **SUPPORTED** | At $(dp = 1.0, v = 0.0)$, **100%** of positive-$\Phi$ states are captured exclusively by `{A, P}`: `AND` **8/8**, `XOR` **16/16**, `MAJ` **24/24**; `H1`, `H2`, and `U` inclusion are all **0.0%**. |
| **H2 (Partial DP Bottleneck Traps Integration Internally Without Validation)** | **SUPPORTED** | Across $(dp \in \{0.25, 0.50\}, v = 0.0)$, internal capture ($\subseteq \{A, P\}$ or $\subseteq \{H_1, H_2, A\}$) accounts for **85.71%** (`12/14`) on `AND`, **100.00%** (`50/50`) on `XOR`, and **93.33%** (`56/60`) on `MAJ` — exceeding 50% on all 3/3 rules. |
| **H3 (Peer/User Validation Unlocks 5-Node Consortium Integration)** | **REFUTED** | Across all 4 interior 5-node cells ($dp \in \{0.25, 0.50\}, v \in \{0.50, 1.0\}$), **0** unique (and **0** tied) 5-node `{H1, H2, A, P, U}` maximal-complex wins occur on any rule (`AND: 0`, `XOR: 0`, `MAJ: 0`). Moreover, `AND` keeps `inc_U = 0.0%` even at $v > 0$ (`XOR`: `0% -> 7.81%`, `MAJ`: `0% -> 8.59%`). |
| **H4 (Parity `XOR` Dominance on $\Phi_5$ and `U` Inclusion)** | **REFUTED** | Across the 4 interior cells, `XOR` leads on mean $\max(0, \Phi_5)$ (**`XOR 0.017943 > AND 0.013662 > MAJ 0.000000`** bits), but `MAJ` edges out `XOR` on mean downstream user `U` inclusion (**`MAJ 8.59% > XOR 7.81% > AND 0.00%`**). |
| **H5 ($H_1 \leftrightarrow H_2$ Mirror Symmetry $\ge 99\%$ on $\Phi > 0$ + Breaks on $\Phi \le 0$ & `maximal_complex()`)** | **REFUTED** | Positive-$\Phi$ mirror symmetry fell **below 99%** at **98.21%** (`16/893` pairs flipped sign across zero by `0.699275` bits). Both sub-claims held: raw negative `sia.phi` broke symmetry on **327/1,445** pairs (`max_diff = 1.183869` bits), and `maximal_complex()` showed directional bias (**`0` `H1` vs `4` `H2`** wins across `101` tied states; remaining `97` resolved to non-hospital-asymmetric subsets). |
| **H6 (PyPhi 4.0 Upstream `n = 5` Audit)** | **SUPPORTED** | Omitting `cm` (`cm=None`) caused a **77.94×** slowdown on `AND` (**42.86×** `XOR`, **27.35×** `MAJ`) and spurious negative $\Phi_5$ (`-0.144075` bits on `MAJ`); **5/5** distinct PyPhi 4.0 upstream issues were reproduced with exact `file:line` references in `results/pyphi_audit.json`. |

---

## 4. Key Mechanistic Findings

1. **Privacy Bottlenecks Split the Consortium into Internal Silos**:
   - Without differential-privacy clipping or validation ($(dp = 0, v = 0)$), causal integration sits inside the hospital–aggregator triad `{H1, H2, A}` (`XOR`: 16/16 `{H1, H2, A}`; `MAJ`: 32/32 inside `{H1, H2, A}`; `AND`: 4/4 `{H1, A} | {H2, A}`).
   - As DP clipping rises ($dp = 0.25 \to 0.50 \to 1.0$ at $v = 0$), the aggregator–accountant loop `{A, P}` progressively captures positive-$\Phi$ states (`AND`: `0 -> 6/10 -> 8/8`; `XOR`: `0 -> 4/18 -> 16/16`; `MAJ`: `0 -> 4/28 -> 24/24`), completely excluding both hospitals and downstream users at $dp = 1.0$.

2. **Why Peer/User Validation Fails to Produce 5-Node Integration (Peer-Dyad Bypass)**:
   - Making the 5-node consortium strongly connected ($dp \in \{0.25, 0.50\}, v \in \{0.50, 1.0\}$) does generate small nonzero $\Phi_5$ on `XOR` (up to `0.206870` bits, mean `0.017943`) and `AND` (up to `0.603466` bits, mean `0.013662`), though `MAJ` stays at `0.000000` bits.
   - However, **zero** states across the entire 36-system grid award the maximal complex to the 5-node whole `{H1, H2, A, P, U}`.
   - Instead, turning up peer cross-silo validation ($v = 1.0$) causes the two hospitals to lock into a tight **peer hospital dyad `{H1, H2}`** that outcompetes the full consortium: at $(dp = 0.50, v = 1.0)$, `{H1, H2}` wins **32/32** states on `XOR` (mean $\Phi = 1.402154$ bits), **13/30** on `MAJ`, and **8/18** on `AND`.
   - Downstream clinical user `U` only enters winning complexes through intermediate 3- and 4-node subsets (`{H1, H2, A, U}` on `XOR` at $v = 0.50$ and `MAJ` at $v = 1.0$; `{H1, A, U} | {H2, A, U}` on `MAJ` at $dp = 0.50, v = 1.0$), never via a 5-node whole that also includes the DP accountant `P`.

### Selected Interior & Boundary Cell Metrics (from `results/grid_results.csv`)

| Cell `(dp, v)` | Rule | Pos States | Mean $\max(0, \Phi_5)$ | Mean Max $\Phi$ | `{A,P}` Wins | Internal Capture | Unique 5-Node | `inc_U` | Dominant Winner(s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `(0.00, 0.00)` | AND | 4 | 0.000000 | 0.208929 | 0 | 4 | 0 | 0.00% | `{H1,A}\|{H2,A}` (4) |
| `(0.00, 0.00)` | XOR | 16 | 0.000000 | 0.229592 | 0 | 16 | 0 | 0.00% | `{H1,H2,A}` (16) |
| `(0.00, 0.00)` | MAJ | 32 | 0.000000 | 0.242909 | 0 | 32 | 0 | 0.00% | `{H1,H2,A}`, `{H1,A}`, `{H2,A}` (32) |
| `(0.50, 0.00)` | AND | 10 | 0.000000 | 0.122252 | 6 | 8 | 0 | 0.00% | `{A,P}` (6), `{H1,H2,A}` (2) |
| `(0.50, 0.00)` | XOR | 18 | 0.000000 | 0.093474 | 4 | 18 | 0 | 0.00% | `{H1,H2,A}` (8), `{A,P}` (4) |
| `(0.50, 0.00)` | MAJ | 28 | 0.000000 | 0.121705 | 4 | 24 | 0 | 0.00% | `{H1,A}`/`{H2,A}` (16), `{A,P}` (4), `{H1,H2,A,P}` (4) |
| `(0.50, 0.50)` | AND | 19 | 0.018201 | 0.147930 | 5 | 17 | 0 | 0.00% | `{A,P}` (5), `{H1,A}`/`{H2,A}` (7), `{H1,H2,A}` (3) |
| `(0.50, 0.50)` | XOR | 26 | 0.012929 | 0.367076 | 2 | 24 | 0 | 6.25% | `{H1,H2}` (22), `{A,P}` (2), `{H1,H2,A,U}` (2) |
| `(0.50, 0.50)` | MAJ | 32 | 0.000000 | 0.160288 | 0 | 30 | 0 | 0.00% | `{H1,H2}` (12), `{H1,A}`/`{H2,A}` (16), `{H1,H2,A,P}` (2) |
| `(0.50, 1.00)` | AND | 18 | 0.018858 | 0.274322 | 4 | 18 | 0 | 0.00% | `{H1,H2}` (8), `{A,P}` (4), `{H1,A}`/`{H2,A}` (6) |
| `(0.50, 1.00)` | XOR | 32 | 0.024069 | 1.402154 | 0 | 32 | 0 | 0.00% | `{H1,H2}` (32) |
| `(0.50, 1.00)` | MAJ | 30 | 0.000000 | 0.361313 | 6 | 23 | 0 | 21.88% | `{H1,H2}` (13), `{A,P}` (6), `{H1,A,U}\|{H2,A,U}` (5), `{H1,H2,A,U}` (2) |
| `(1.00, 0.00)` | AND | 8 | 0.000000 | 0.417857 | 8 | 8 | 0 | 0.00% | `{A,P}` (8) |
| `(1.00, 0.00)` | XOR | 16 | 0.000000 | 0.461721 | 16 | 16 | 0 | 0.00% | `{A,P}` (16) |
| `(1.00, 0.00)` | MAJ | 24 | 0.000000 | 0.358294 | 24 | 24 | 0 | 0.00% | `{A,P}` (24) |

---

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

All 5 audit checks reproduced empirically on pinned PyPhi 4.0 (`b78d0e342`):

1. **`PYPHI-FL5-03` (CRITICAL — `pyphi/subsystem.py:977`, `Subsystem.intrinsic_information`)**:
   - Under exact $H_1 \leftrightarrow H_2$ mirror symmetry ($\sigma = (1, 0, 2, 3, 4)$), **16/893** positive-$\Phi$ pairs flipped sign across zero by **`0.699275` bits**.
   - Minimal example: `XOR`, `dp = 0.0`, `v = 0.50`, 2-node subset `{H1, H2}`: state `(1,0,0,0,0)` returns `sia.phi = -0.268026` bits while its exact mirror `(0,1,0,0,0)` returns `+0.431248` bits. The same 4-pair sign flip recurs across all four `XOR, v = 0.50` cells (`dp in {0.0, 0.25, 0.50, 1.0}`, totaling 16 pairs).
   - Additionally, raw negative `sia.phi` broke mirror symmetry on **327/1,445** pairs (`max_diff = 1.183869` bits), and `maximal_complex()` showed deterministic directional bias (**`0` `H1` vs `4` `H2`** wins on `101` tied states; specifically 4/4 ties at `AND, dp = 0, v = 0` went to `H2`).
2. **`PYPHI-FL5-01` (HIGH — `pyphi/network.py:58`, `Network.__init__`)**:
   - Omitting `cm` (`Network(tpm, cm=None)`) defaults to an all-ones 5×5 matrix (25 edges vs 10 true edges on `dp = 1.0, v = 0.0`), causing a **77.94×** slowdown on `AND`, **42.86×** on `XOR`, and **27.35×** on `MAJ`, and producing spurious nonzero negative `sia.phi` (`-0.144075` and `-0.060473` bits) on `MAJ` where the exact sparse `cm` gives `0.0`.
3. **`PYPHI-FL5-02` (HIGH — `pyphi/tpm.py:446`, `ExplicitTPM.infer_edge`)**:
   - `infer_edge()` uses exact float `!=` with zero tolerance. Perturbing `dp = 0 -> 1e-6` at `v = 1.0` inflates inferred edges from `11` to `14`, triggering a **625.70×** slowdown on `XOR`, **247.83×** on `AND`, and **147.49×** on `MAJ`, and causing **2 false-positive `Φ_5 > 0` sign flips** on `MAJ` when comparing `PRECISION = 6` vs `13`.
4. **`PYPHI-FL5-04` (MEDIUM — `pyphi/tpm.py:329`, `pyphi/conf.py:288`, `pyphi/jsonify.py:131,186`)**:
   - `ExplicitTPM(tpm_32x5).conditionally_independent()` crashes on 2D state-by-node TPMs with `ValueError: operands could not be broadcast together with shapes (32,5) (2,2,2,2,2,5)`.
   - Exiting `pyphi.config.override(PROGRESS_BARS=False)` emits a spurious `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION` caching even though that option was never changed.
   - `pyphi.jsonify.dumps(sia)` emits 3 `PyPhiWarning`s (`pyphi/jsonify.py:131`) warning that tie information is silently dropped on `SystemIrreducibilityAnalysis`, `RepertoireIrreducibilityAnalysis`, and `StateSpecification`.
   - `pyphi` does not expose `pyphi.__version__`.
5. **`PYPHI-FL5-05` (MEDIUM — `pyphi/new_big_phi/__init__.py:352`)**:
   - Inside `sia()` (defined at line 297), the branch `if partitions == "GENERAL":` at line 352 is nested inside `if partitions is None:` and is statically unreachable.
