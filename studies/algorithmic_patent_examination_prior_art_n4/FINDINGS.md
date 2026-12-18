# Findings: AI-Assisted Patent Examination & Prior-Art Triad (n = 4)

**Study directory:** `studies/algorithmic_patent_examination_prior_art_n4/`  
**Pre-registered hypotheses:** `hypotheses.md` (committed alone in `b2cfe4ca` before any PyPhi runs)  
**Instrument & environment:** Exact IIT 4.0 (`pyphi.new_big_phi.sia`), PyPhi pinned at `b78d0e342`, Python 3.13.5 (`/workspace/obgs-venv/bin/python`, `--jobs 2`). An unused `graphillion` stub is present in the environment and is never invoked by this study. SHA-256 over all 77 `site-packages/pyphi/**/*.py` files verified identical before and after the run (`cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).

---

## 1. Executive Summary

We tested whether an AI prior-art screener (`A`) alters who forms the causal core of patent examination alongside an Inventor/Applicant (`I`), Patent Examiner (`E`), and Appeal Board (`B`). Across `111` unique 4-node networks (`18,392` exact sweep `sia()` calls plus `528` uniform-noise control calls in `80.88 s`), all three controls passed (`C1`, `C2`, `C3`).

**Three pre-registered hypotheses were supported (`H4`, `H5`, `H6`) and three were refuted (`H1`, `H2`, `H3`):**

1. **Closing the appeal channel excludes the Inventor completely, and removing AI deference excludes the AI completely—but neither corner reliably forms a 3-node triad under `AND` or `MAJ` (H1 & H2 refuted).** At full AI deference without appeal (`s = 1.0, r = 0.0, eps = 0.05`), Inventor `I` inclusion is `0.0%` across all three rules, yet the institutional triad `{E, A, B}` wins uniquely on `100.0%` (`8/8`) of positive states only under `XOR`—dropping to `14.29%` (`2/14`) under `AND` and `0.0%` (`0/12`) under `MAJ`, where the Examiner–Board dyad `{B, E}` leads. Symmetrically, at zero AI deference with full appeal (`s = 0.0, r = 1.0, eps = 0.05`), AI Screener `A` inclusion is `0.0%` across all three rules, but the human triad `{I, E, B}` wins uniquely on `100.0%` (`8/8`) only under `XOR`, versus `14.29%` (`2/14`) under `AND` and `0.0%` (`0/12`) under `MAJ`.
2. **Adding a full appeal channel under full AI deference binds all four actors ONLY under `XOR` (H3 refuted on `MAJ` Inventor recovery).** At `(s = 1.0, r = 1.0, eps = 0.05)`, `XOR` produces a `100.0%` (`8/8`) unique 4-node complex `{I, E, A, B}` (`mean Φ_4 = 0.416703` bits). Under `AND`, Inventor inclusion recovers to `53.85%` (`7/13`, strict `38.46%`), but unique 4-node wins stay at `0.0%` (`mean Φ_4 = 0.094279` bits; `{B, I}` leads at `38.46%`). Under `MAJ`, unique 4-node wins stay at `0.0%` (`mean Φ_4 = 0.0` bits) and Inventor any-winner inclusion reaches only `44.44%` (`4/9`, strict `22.22%`), falling short of H3's `50%` recovery threshold.
3. **Across the full 5×5 grid, 4-node integration orders `XOR > AND > MAJ` and decays monotonically with noise (H4 & H5 supported).** Main-grid mean clamped `Φ_4` is `0.055372` bits for `XOR`, `0.017642` bits for `AND`, and `0.000000` bits (`1.77e-18`) for `MAJ`. Only `4/25` cells across the entire 75-cell grid produce any unique 4-node complex—all under `XOR` in the high-deference, high-appeal quadrant (`(0.75, 0.75)` at `50.0%`, `(0.75, 1.0)` at `66.7%`, `(1.0, 0.75)` at `50.0%`, and `(1.0, 1.0)` at `100.0%`). All `6/6` noise curves decay monotonically to `0.0` at `eps = 0.50`.
4. **Seven of eight probed PyPhi 4.0 upstream issues reproduced directly on these networks (H6 supported).** Full diagnostics, exact `file:line` locations, and minimal reproducers are recorded in `results/pyphi_audit.json`.

---

## 2. Controls Verification (`results/summary.json`)

| Control | Check | Result | Exact Measurement |
|---|---|---|---|
| **C1** | Uniform noise null (`eps = 0.50`, all 11 subsets × 16 states × 3 rules) | **PASS** | `max |sia.phi| = 0.0` across `528` calls |
| **C2** | Node-relabeling invariance `(0,1,2,3) -> (2,0,3,1)` on `AND (1,1)`, `XOR (1,1)`, `MAJ (0.5,0.5)` | **PASS** | `max |ΔΦ_4| = 5.55e-17`, `0` state-winner mismatches |
| **C3** | Deterministic `eps = 0.0` binary TPM exactness, `cm == infer_cm(tpm)`, and corner isolation | **PASS** | `0` non-binary TPMs, `0` CM mismatches, isolation verified |

---

## 3. Hypothesis Verdicts (H1–H6)

| ID | Pre-Registered Claim | Verdict | Key Numbers (`results/summary.json`) |
|---|---|---|---|
| **H1** | At `(s=1.0, r=0.0, eps=0.05)`, `I` inclusion = `0.0%` AND unique `{E,A,B}` >= `75%` for all 3 rules | **REFUTED** | `I` incl = `0.0%` (all 3); unique `{E,A,B}`: `XOR 100.0%` (`8/8`), `AND 14.29%` (`2/14`), `MAJ 0.0%` (`0/12`) |
| **H2** | At `(s=0.0, r=1.0, eps=0.05)`, `A` inclusion = `0.0%` AND unique `{I,E,B}` >= `75%` for all 3 rules | **REFUTED** | `A` incl = `0.0%` (all 3); unique `{I,E,B}`: `XOR 100.0%` (`8/8`), `AND 14.29%` (`2/14`), `MAJ 0.0%` (`0/12`) |
| **H3** | At `(s=1.0, r=1.0, eps=0.05)`, `I` incl >= `50%` (all 3), >=1 rule unique 4-node >= `50%`, `MAJ` < `25%` | **REFUTED** | `XOR`: `I=100.0%`, 4-node `100.0%`; `AND`: `I=53.85%`, 4-node `0.0%`; `MAJ`: `I=44.44%` (<50%), 4-node `0.0%` |
| **H4** | Main-grid mean clamped `Φ_4` orders `XOR > AND > MAJ` | **SUPPORTED** | `XOR = 0.055372` > `AND = 0.017642` > `MAJ = 0.000000` bits |
| **H5** | Monotonic non-increasing `mean_phi4_clamped` across `eps ∈ {0.01,0.05,0.15,0.30,0.50}` to `0.0` | **SUPPORTED** | `6/6` curves monotonic to `0.0` at `eps = 0.50` |
| **H6** | At least 6 distinct reproducible PyPhi 4.0 upstream issues logged | **SUPPORTED** | `7/8` probed issues reproduced in `results/pyphi_audit.json` |

---

## 4. Detailed Empirical Results

### 4.1 Corner Regimes at `eps = 0.05` (`results/grid_results.csv`)

| Regime `(s, r)` | Rule | Pos. States | `mean Φ_4` (bits) | `I` Incl. (any) | `A` Incl. (any) | Unique 4-node | Unique `{E,A,B}` | Unique `{I,E,B}` | Top Winner (Share) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `(1.0, 0.0)` Full AI, No Appeal | `AND` | 14 | 0.000000 | 0.0% | 85.7% | 0.0% | 14.3% | 0.0% | `{B,E}` (14.3%) |
| `(1.0, 0.0)` Full AI, No Appeal | `XOR` | 8 | 0.000000 | 0.0% | 100.0% | 0.0% | 100.0% | 0.0% | `{A,B,E}` (100.0%) |
| `(1.0, 0.0)` Full AI, No Appeal | `MAJ` | 12 | 0.000000 | 0.0% | 66.7% | 0.0% | 0.0% | 0.0% | `{B,E}` (33.3%) |
| `(0.0, 1.0)` Human + Appeal | `AND` | 14 | 0.000000 | 78.6% | 0.0% | 0.0% | 0.0% | 14.3% | `{E,I}` (28.6%) |
| `(0.0, 1.0)` Human + Appeal | `XOR` | 8 | 0.000000 | 100.0% | 0.0% | 0.0% | 0.0% | 100.0% | `{B,E,I}` (100.0%) |
| `(0.0, 1.0)` Human + Appeal | `MAJ` | 12 | 0.000000 | 66.7% | 0.0% | 0.0% | 0.0% | 0.0% | `{E,I}` (33.3%) |
| `(1.0, 1.0)` Full AI + Appeal | `AND` | 13 | 0.094279 | 53.8% | 53.8% | 0.0% | 0.0% | 0.0% | `{B,I}` (38.5%) |
| `(1.0, 1.0)` Full AI + Appeal | `XOR` | 8 | 0.416703 | 100.0% | 100.0% | 100.0% | 0.0% | 0.0% | `{A,B,E,I}` (100.0%) |
| `(1.0, 1.0)` Full AI + Appeal | `MAJ` | 9 | 0.000000 | 44.4% | 44.4% | 0.0% | 0.0% | 0.0% | `{B,E}` (33.3%) |

### 4.2 Noise Sweep (`mean_phi4_clamped`, bits)

| Anchor | Rule | `eps = 0.01` | `eps = 0.05` | `eps = 0.15` | `eps = 0.30` | `eps = 0.50` |
|---|---|---:|---:|---:|---:|---:|
| `(1.0, 1.0)` | `XOR` | 0.482895 | 0.416703 | 0.268197 | 0.100475 | 0.000000 |
| `(1.0, 1.0)` | `AND` | 0.118333 | 0.094279 | 0.049952 | 0.014569 | 0.000000 |
| `(1.0, 1.0)` | `MAJ` | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `(0.50, 0.50)` | `AND` | 0.031594 | 0.028692 | 0.017385 | 0.005221 | 0.000000 |
| `(0.50, 0.50)` | `XOR` | 0.023812 | 0.021338 | 0.014870 | 0.005959 | 0.000000 |
| `(0.50, 0.50)` | `MAJ` | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |

### 4.3 Deterministic Corner Anchors (`eps = 0.0`)

At `eps = 0.0`, `XOR` at `(1.0, 1.0)` reaches `mean Φ_4 = 1.0` bit with `100.0%` (`8/8`) unique 4-node wins; `AND` at `(1.0, 1.0)` reaches `mean Φ_4 = 0.285714` bits with `0.0%` unique 4-node wins (`{B, I}` leads among `3` positive states); and `MAJ` at `(1.0, 1.0)` stays at `0.0` bits (tying `{A, E}` and `{B, I}` on `2/2` positive states). At `(1.0, 0.0)` and `(0.0, 1.0)`, both `AND` and `XOR` lock cleanly onto `{E, A, B}` and `{I, E, B}` on `100%` of their reachable positive states, while `MAJ` has `0` positive states.

---

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Seven of eight probed upstream issues in pinned PyPhi `b78d0e342` were reproduced directly during this study (with `site-packages/pyphi/` verified untouched):

1. **`PYPHI-PAT-01` (High, `pyphi/new_big_phi/__init__.py:297-413`):** `sia()` returned negative `phi` on **`4,185 / 18,392`** sweep calls, down to **`-4.930333` bits** (`AND`, `s = 1.0, r = 1.0, eps = 0.01, state = (0, 1, 1, 1), subset = {I, E, A, B}`).
2. **`PYPHI-PAT-02` (High, `pyphi/convert.py:278-391`; `pyphi/tpm.py:478-488`):** Round-tripping `sbn2sbs → sbs2sbn` introduces `1.11e-16` floating-point drift that mutates **`68 / 75`** main-grid networks in `ExplicitTPM.infer_cm()`, injecting **`254` false edges**.
3. **`PYPHI-PAT-03` (Medium, `pyphi/network.py:58-75`):** Omitting `cm` (`cm=None`) defaults to a fully connected CM, producing a **`16.866×` slowdown** (`0.2277 s` vs `0.0135 s`) and up to **`1.111812` bits** of `sia.phi` drift on sparse corner networks.
4. **`PYPHI-PAT-04` (High, `pyphi/new_big_phi/__init__.py:578-582`):** `maximal_complex()` returns **`40 / 64`** 1-node singleton complexes on tested states (`0` relabeling flips on those 64 states).
5. **`PYPHI-PAT-05` (Medium, `pyphi/tpm.py:329-347`):** `ExplicitTPM.conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 2D state-by-node TPMs.
6. **`PYPHI-PAT-06` (Low, `pyphi/new_big_phi/__init__.py:519-526, 578-582`):** `NullPhiStructure` returned by `maximal_complex()` on zero-`Φ` states omits `.node_indices`.
7. **`PYPHI-PAT-07` (Low, `pyphi/exceptions.py:13-19`):** `StateUnreachableError` duplicates its error message upon pickling/unpickling (directly observed in `multiprocessing.Pool` worker tracebacks on deterministic `eps = 0.0` unreachable states).
8. **`PYPHI-PAT-08` (Low, `pyphi/new_big_phi/__init__.py:199-228`, NOT reproduced):** `PRECISION = 6` vs `13` showed `max |ΔΦ| = 0.0` and `0` sign flips on the tested interior `(0.50, 0.50, 0.05)` cells.

---

## 6. Reproducibility

- Full study: `python studies/algorithmic_patent_examination_prior_art_n4/study.py --jobs 2` (`80.88 s`)
- Fast CI check: `python studies/algorithmic_patent_examination_prior_art_n4/study.py --quick` (`15.11 s`)
