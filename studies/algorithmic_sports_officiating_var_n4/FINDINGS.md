# Findings: Automated Sports Officiating & Video Review Triad (n = 4)

**Study:** `studies/algorithmic_sports_officiating_var_n4/`  
**Instrument:** Exact IIT 4.0 (`pyphi` pinned at `b78d0e342`, `pyphi.new_big_phi.sia`, `pyphi.new_big_phi.maximal_complex`)  
**Scale:** 123 unique parameter cells (75 main 5×5×3 grid cells at `eps = 0.05`, 45 noise-sweep cells across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` with 9 shared at `eps = 0.05`, and 12 deterministic `eps = 0.0` corner anchors) × 16 states × 11 multi-node subsystems = **21,648 exact `sia()` calls** (runtime `129.75 s` with `--jobs 2`).  
**Environment disclosure:** `/workspace/obgs-venv/bin/python` contains an unused minimal `graphillion.py` stub in `site-packages` (not invoked by whole-system `sia()`). All 77 `site-packages/pyphi/**/*.py` files remained byte-for-byte unmodified (SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` before and after all runs).

---

## Summary Verdicts

| Hypothesis | Verdict | Key Traced Evidence (`results/summary.json`, `results/pyphi_audit.json`) |
|---|---|---|
| **H1** | **Supported** | At `(a = 1.0, c = 0.0, eps = 0.05)`, `{A, L}` uniquely wins **100.0%** (16/16 positive states) across `AND`, `XOR`, and `MAJ`; `P` and `R` inclusion are both **0.0%**. |
| **H2** | **Supported** | At `(a = 1.0, c = 1.0, eps = 0.05)`, `P` and `R` any-winner inclusion both recover to `>= 50%` across all 3 rules (`XOR`: 100%/100%, `AND`: 100%/50.0%, `MAJ`: 100%/66.7%). Unique 4-node `{P, R, A, L}` wins reach **100.0%** under `XOR` (`mean Φ_4 = 1.508465` bits), vs **25.0%** under `AND` (`0.055650` bits) and **16.7%** under `MAJ` (`0.079403` bits). |
| **H3** | **Supported** | At `a = 0.0, eps = 0.05`, `{P, R}` uniquely wins **100.0%** of positive states across all **15/15** cells (`c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` × 3 rules), with `A` and `L` at **0.0%**. |
| **H4** | **Supported** | Main-grid mean clamped `Φ_4` strictly orders **`XOR (0.111740) > AND (0.017399) > MAJ (0.015085)`** bits. Along `c = 0.0`, on-field referee `R` inclusion drops monotonically from `100%` to `0%` identically in all 3 rules: `[100.0%, 100.0%, 50.0%, 0.0%, 0.0%]`. |
| **H5** | **Supported** | All 9 `(rule, regime)` noise curves across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` are monotonically non-increasing and reach **0.0** at `eps = 0.50`. |
| **H6** | **Supported** | **6/8** probed upstream PyPhi 4.0 issues reproduced on these sports officiating networks with exact `file:line` references and standalone reproducers (`results/pyphi_audit.json`); `pyphi` source SHA-256 unchanged. |

**Controls:** **3/3 PASS**
- **C1 (TPM & CM validity):** `123/123` cells match analytical `CM` via `ExplicitTPM.infer_cm()`; all probabilities lie in `[0, 1]`; `eps = 0.0` cells are exact binary `{0, 1}`; `eps = 0.50` cells are exact `0.5`.
- **C2 (Node-relabeling invariance):** Under permutation `(2, 3, 0, 1)` across `144` state pairs (3 anchor regimes × 3 rules × 16 states at `eps = 0.05`), clamped `Φ_4 = max(0, sia.phi)` matches within `4.44e-16` (`< 1e-9`).
- **C3 (Null & decoupled 2+2 baseline):** At `eps = 0.50`, max `Φ` across all 11 multi-node subsystems is `0.0`. On the decoupled 2+2 baseline (`P <-> R`, `A <-> L` at `eps = 0.05`), `Φ_4 = 0.0` on 16/16 states while `Φ_2({P, R}) = Φ_2({A, L}) = 1.671429` bits (max pair difference `1.78e-15`).

---

## Key Empirical Findings

### 1. Full Automated Authority Without Override Locks Out the Field (H1, H3, H4)
- When automated authority is off (`a = 0.0`), the on-field athlete–referee dyad `{P, R}` owns 100% of the integrated core across every challenge setting and rule (`15/15` cells).
- When automated authority is maxed out and referee override is off (`a = 1.0, c = 0.0`), the core flips completely to the automated VAR–League dyad `{A, L}` (**100.0%**, 16/16 states across `AND`, `XOR`, and `MAJ`). Both the athlete/captain `P` and the on-field referee `R` become passive downstream recipients (**0.0%** inclusion).
- Along the zero-override slice (`c = 0.0, eps = 0.05`), referee displacement is sharp rather than gradual: `R` stays at **100.0%** at `a = 0.0` and `a = 0.25`, splits the core at **50.0%** at `a = 0.50`, and drops to **0.0%** by `a = 0.75` and `a = 1.0` under all three adjudication rules.

### 2. Referee Override Restores On-Field Actors, but Only XOR Unifies All Four Parties (H2)
At full automated authority with full referee override/challenge (`a = 1.0, c = 1.0, eps = 0.05`):

| Rule | Positive States | `P` Inclusion | `R` Inclusion | Unique 4-Node `{P,R,A,L}` | Mean Clamped `Φ_4` (bits) |
|---|---:|---:|---:|---:|---:|
| `AND` | 4 / 16 | 100.0% | 50.0% | 25.0% | 0.055650 |
| `XOR` | 16 / 16 | 100.0% | 100.0% | 100.0% | 1.508465 |
| `MAJ` | 12 / 16 | 100.0% | 66.7% | 16.7% | 0.079403 |

- Under **`XOR`** (parity adjudication where every input can flip the call), full referee override binds all four actors into a single unique 4-node complex on **16/16** states (`1.508465` bits).
- Under **`AND`** (unanimity required to overturn) and **`MAJ`** (simple majority), referee override restores `P` and `R` into the winning core, but the full 4-node system still rarely wins uniquely (**25.0%** for `AND`, **16.7%** for `MAJ`). In fact, across the 5×5 main grid, both `AND` and `MAJ` reach their peak whole-system `Φ_4` at *partial* override `(a = 1.0, c = 0.75)` (`AND`: `0.086958` bits, `37.5%` unique 4-node; `MAJ`: `0.097057` bits, `25.0%` unique 4-node), slightly above `(a = 1.0, c = 1.0)`.
- At the deterministic `eps = 0.0` anchor for `(a = 1.0, c = 1.0, XOR)`, `mean Φ_4` hits `2.000000` bits, but 16/16 states tie with a 3-node subsystem (`tied_state_rate = 100.0%`); adding `eps = 0.05` noise breaks every tie cleanly in favor of `{P, R, A, L}`.

### 3. Noise Decay Is Monotonic Across Every Regime (H5)
Across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`:
- **`(a = 1.0, c = 0.0)` (full VAR, no override):** `Φ_4 = 0.0` at all noise levels for all three rules.
- **`(a = 1.0, c = 1.0)` (full VAR + full override):**
  - `XOR`: `1.893336 → 1.508465 → 0.799228 → 0.233102 → 0.0`
  - `MAJ`: `0.098506 → 0.079403 → 0.043402 → 0.013349 → 0.0`
  - `AND`: `0.070389 → 0.055650 → 0.029257 → 0.008617 → 0.0`
- **`(a = 0.50, c = 0.50)` (hybrid officiating):**
  - `XOR`: `0.021811 → 0.019334 → 0.013334 → 0.005555 → 0.0`
  - `AND`: `0.015911 → 0.014167 → 0.009875 → 0.004164 → 0.0`
  - `MAJ`: `0.009059 → 0.008150 → 0.005845 → 0.002591 → 0.0`

---

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Six of eight probed upstream issues in PyPhi 4.0 (`b78d0e342`) reproduced directly on these sports officiating networks:

1. **`PYPHI-VAR-01` (High — `pyphi/new_big_phi/__init__.py:297-413`):** `new_big_phi.sia()` returned strictly negative `sia.phi` on **2,287 / 21,648** calls (**10.56%**, min `-1.323996` bits). On the C2 node-relabeling control, negative `sia.phi` values exhibited **21** relabeling asymmetries up to `0.324687` bits, whereas clamped `max(0, sia.phi)` was invariant to `4.44e-16`.
2. **`PYPHI-VAR-02` (High — `pyphi/convert.py:218-391; pyphi/tpm.py:478-488`):** Round-tripping `sbn2sbs → sbs2sbn` introduced up to `2.22e-16` floating-point drift and mutated **75 / 75** (100%) main-grid networks in `ExplicitTPM.infer_cm()`, injecting **496** false edges. (In addition, `sbs2sbn` returns ND `(2, 2, 2, 2, 4)` even when `sbn2sbs` receives 2D `(16, 4)`.)
3. **`PYPHI-VAR-03` (High — `pyphi/network.py:58-75; pyphi/tpm.py:478-488`):** Constructing `Network(tpm, cm=None)` on sparse `(a = 1.0, c = 0.0, AND, eps = 0.05)` defaulted to an all-ones 16-edge CM (vs 4 true edges), causing a **19.41×** slowdown (`0.1733 s` vs `0.0089 s`) and `0.749510`-bit raw `sia.phi` drift. Adding a single `1e-9` ghost perturbation inflated `infer_cm()` to 7 edges and caused a **19.66×** slowdown (`0.1755 s`).
4. **`PYPHI-VAR-05` (Medium — `pyphi/tpm.py:329-347`):** `ExplicitTPM.conditionally_independent()` raised `ValueError` (`operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`) on **15 / 15** valid 2D state-by-node TPMs tested.
5. **`PYPHI-VAR-06` (Medium — `pyphi/new_big_phi/__init__.py:519-526`):** `NullPhiStructure` returned by `maximal_complex()` on **16 / 16** zero-`Φ` states (`eps = 0.50`) lacks `.node_indices`, breaking uniform inspection of complex membership.
6. **`PYPHI-VAR-07` (Low — `pyphi/exceptions.py:13-19`):** `StateUnreachableError` duplicates its message string on `pickle.loads(pickle.dumps(err))` (`58 → 104` characters), corrupting error messages across multiprocessing workers.

Two additional probes did not trigger on this system: `PYPHI-VAR-04` (`maximal_complex()` singletons / relabeling flips: `0/192` anchor states) and `PYPHI-VAR-08` (`PRECISION = 6` vs `13` on hybrid `XOR`: `0/16` sign flips, `max diff = 0.0`).

---

## Reproduction

```bash
# Fast CI check (~20 s)
python ci/reproduce.py sports-var-officiating-n4-quick

# Full exact sweep (~130 s, max 2 workers)
python -m studies.algorithmic_sports_officiating_var_n4.study --jobs 2
```
