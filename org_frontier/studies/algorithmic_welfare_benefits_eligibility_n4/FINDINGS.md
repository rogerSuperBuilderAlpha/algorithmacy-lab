# Findings: Automated Public Benefits Eligibility & Fair-Hearing Triad (n = 4)

- **Study slug**: `algorithmic_welfare_benefits_eligibility_n4`
- **Branch**: `study/dec18-welfare-eligibility-n4`
- **Pre-registration commit**: `1390014563a6342688a87c3cf34bc9f58362f342` (`hypotheses.md` committed before any PyPhi execution)
- **Instrument & integrity**: Exact IIT 4.0 via pinned PyPhi (`b78d0e342`) on `/workspace/obgs-venv/bin/python` (Python 3.13.5). All 77 `pyphi/**/*.py` files verified unchanged before and after execution (SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`). An unused `graphillion.py` stub is present in `site-packages` and is never invoked by whole-system `sia`.
- **Scale & runtime**: `156` cells (`75` main grid at `eps = 0.05`, `48` extra noise-sweep cells across `eps in {0.01, 0.15, 0.30, 0.50}`, `15` deterministic anchors at `eps = 0.0`, `9` C1 decoupled controls, `9` C2 relabeling controls), `25,909` exact `sia` calls completed in `131.89 s` (`--jobs 2`).

## 1. Controls (3/3 PASS)

| Control | Specification | Outcome | Exact Metrics |
|---|---|---|---|
| **C1** | Claimant `C` decoupled (independent noisy self-loop, removed from all other inputs) | **PASS** | `max_incl_C_any = 0.0%`, `max_phi4_raw = 0.000000` across 9 cells |
| **C2** | Node relabeling `(C, W, E, B) -> (E, C, B, W)` on 9 cells | **PASS** | `144` state-pairs checked, `max |ΔΦ_4| = 2.50e-15`, `0` winner mismatches |
| **C3** | Maximum-entropy noise collapse (`eps = 0.50`) | **PASS** | `max_best_phi = 0.000000` across all subsets, states, and rules |

## 2. Pre-Registered Hypothesis Verdicts

| Hypothesis | Verdict | Summary of Exact Results |
|---|---|---|
| **H1** (Automated delegation expulsion without fair hearing) | **SUPPORTED** | At `(d = 1.0, h = 0.0, eps = 0.05)`, `C` and `W` inclusion are `0.0%` in all 3 rules; `{E, B}` is the unique winning complex on `100.0%` of positive states (`4/4` `AND`, `8/8` `XOR`, `4/4` `MAJ`). |
| **H2** (Statutory fair hearing restores claimant inclusion under full delegation) | **SUPPORTED** | At `d = 1.0, eps = 0.05`, raising `h` from `0.0` to `1.0` lifts `C` inclusion (any-winner) from `0.0%` to `100.0%` (`AND`, `1/1` positive state), `100.0%` (`XOR`, `16/16`), and `62.5%` (`MAJ`, `5/8`; `37.5%` strict). |
| **H3** (Full 4-node re-integration at `(d = 1.0, h = 1.0)`) | **REFUTED** | `0/3` rules reach `>= 25%` unique 4-node wins at `(d = 1.0, h = 1.0, eps = 0.05)`: unique 4-node wins are `0.0%` in `AND`, `XOR`, and `MAJ`. Despite strong 4-node connectivity, the system fragments into competing subcomplexes. |
| **H4** (Logic-rule ordering of whole-system `Phi_4`) | **SUPPORTED** | Across the 75-cell main grid (`eps = 0.05`), mean clamped `Phi_4` strictly orders `XOR (0.076705) > AND (0.032538) > MAJ (0.000937)` bits. |
| **H5** (Monotonic noise decay across `eps`) | **REFUTED** | `XOR` (`0.245265 -> 0.196137 -> 0.104966 -> 0.031064 -> 0.0`) and `AND` (`0.044546 -> 0.035001 -> 0.018017 -> 0.005099 -> 0.0`) decay strictly monotonically to `0.0`, but `MAJ` has `mean_phi4_clamped = 0.0` at all five noise levels across the 4 anchors. |
| **H6** (PyPhi 4.0 upstream audit) | **SUPPORTED** | `8/9` audit checks empirically reproduced on pinned PyPhi `b78d0e342` with exact `file:line` locations and minimal reproducers in `results/pyphi_audit.json`. |

## 3. Core Substantive Finding: Fair Hearings Restore Standing Without Re-Integrating the Bureaucracy

The central institutional finding is the contrast between **H1/H2** and **H3**:

1. **Automated bureaucratic capture (`d = 1.0, h = 0.0`)**: When eligibility determination is fully delegated to the Automated Eligibility Engine `E` and there is no effective statutory fair hearing, both the Claimant `C` and Human Caseworker `W` are completely expelled from the governing causal complex (`0.0%` inclusion across all three rules). The engine and audit board `{E, B}` form a self-contained dyad capturing `100.0%` of positive states.
2. **Statutory fair hearing restores claimant standing, but splits the system (`d = 1.0, h = 1.0`)**: Adding a strong statutory fair hearing (`h = 1.0`) makes the full 4-node network `{C, W, E, B}` strongly connected and brings Claimant `C` back into the winning complex (`100%` in `XOR` and `AND`, `62.5%` in `MAJ`). Yet the full 4-node system **never wins outright (`0.0%` across all three rules)**:
   - Under **`XOR`**, even though whole-system `Phi_4` jumps to `0.754232` bits, all `16/16` positive states end in an exact tie between two overlapping 3-node coalitions: `{B, C, E}` (claimant–engine–board) and `{B, E, W}` (caseworker–engine–board). The appeals board `B` and engine `E` mediate separate triads with `C` and `W`, rather than reunifying claimant and caseworker into a single 4-node whole.
   - Under **`AND`**, the lone positive state ends in a 3-way dyad tie `{B, C} | {B, E} | {B, W}` radiating from the Appeals Board `B`.
   - Under **`MAJ`**, positive states fragment across `{B, E}` (`2/8`), `{B, C}|{B, W}` (`2/8`), `{B, C, W}` (`2/8`), `{B, E, W}` (`1/8`), and `{B, C, E}` (`1/8`).
3. **Whole-grid scarcity of 4-node integration**: Across all 75 main-grid cells (`1,200` states), unique 4-node wins occur on only `28/302` (`9.3%`) `XOR` positive states, `2/286` (`0.7%`) `MAJ` positive states, and `0/76` (`0.0%`) `AND` positive states, appearing exclusively at intermediate `(d, h)` mixing regimes rather than at the full-delegation, full-hearing corner.

## 4. Deterministic Anchors (`eps = 0.0`)

On the 15 deterministic anchor cells (`eps = 0.0`), unreachable states range from `0/16` (`XOR` and `MAJ` at `d = 0.5, h = 0.5`) to `14/16` (`AND` at `d = 1, h = 1` and `MAJ` at `d = 0, h = 1`). At `(d = 1, h = 0, eps = 0.0)`, `{E, B}` still captures `100.0%` of positive states with `0.0%` `C` inclusion across all three rules. At `(d = 1, h = 1, eps = 0.0)`, `mean_phi4_clamped` reaches `1.0` bit in both `AND` (`1/2` reachable states positive) and `XOR` (`8/8` reachable states positive), while unique 4-node wins remain `0.0%` in all three rules.

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`, 8/9 Reproduced)

| ID | Severity | Location | Empirical Finding |
|---|---|---|---|
| **PYPHI-WEL-01** | medium | `pyphi/new_big_phi/__init__.py:297` | `5,199` negative `sia.phi` calls across the 75-cell main grid (min `-1.504560` bits at `AND, d=0.25, h=1.0, eps=0.05`). |
| **PYPHI-WEL-03** | high | `pyphi/network.py:58` | `Network(..., cm=None)` defaults to a 16-edge fully-connected CM instead of exact 8-edge causal support on `(XOR, d=1, h=0)`, causing a `20.211x` slowdown (`0.10132 s` vs `0.00501 s`). |
| **PYPHI-WEL-04** | medium | `pyphi/new_big_phi/__init__.py:297` | All-ones ghost-edge CM on sparse `(MAJ, d=1, h=0)` causes a `15.432x` slowdown (`0.09149 s` vs `0.00593 s`). |
| **PYPHI-WEL-05** | high | `pyphi/new_big_phi/__init__.py:578` | `maximal_complex()` returns 1-node singletons on `31/64` tested states (e.g., `{E}` at `0.255482` bits) and flips winners under node relabeling on `2/64` states (`{B}` vs `{W}` at `0.087167` bits). |
| **PYPHI-WEL-06** | high | `pyphi/convert.py:218` & `pyphi/tpm.py:478` | `sbn2sbs -> sbs2sbn` round-trip adds `2.22e-16` drift, mutating `ExplicitTPM.infer_cm()` on `45/75` main-grid networks and injecting `122` false edges. |
| **PYPHI-WEL-07** | medium | `pyphi/tpm.py:329` | `ExplicitTPM(2d_sbn).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`. |
| **PYPHI-WEL-08** | low | `pyphi/exceptions.py:13` | `StateUnreachableError` doubles its error message after `pickle.loads(pickle.dumps(e))`. |
| **PYPHI-WEL-09** | medium | `pyphi/new_big_phi/__init__.py:519` | `NullPhiStructure` returned by `maximal_complex()` lacks `.node_indices`, raising `AttributeError` and breaking duck-typing with `SystemIrreducibilityAnalysis`. |

*Note on `PYPHI-WEL-02`*: `PRECISION = 6` vs `PRECISION = 13` showed `0.0` drift and `0` sign flips across `96` checked states on these exact-support TPMs, confirming that `PRECISION = 6` instability is specifically triggered by near-zero / ghost-edge couplings rather than exact-support networks.

## 6. Reproducibility

```bash
# Full run (~132s with --jobs 2)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_welfare_benefits_eligibility_n4.study --jobs 2

# Quick CI run (~22s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_welfare_benefits_eligibility_n4.study --quick --jobs 2
```
