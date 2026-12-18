# Findings: Byzantine Fault Tolerance & Adversarial Node Injection in Triadic Governance (n = 4)

- **Study**: `org_frontier/studies/consensus_voting_quorum_adversarial_byzantine_n4/`
- **Date**: 2026-12-18
- **Run summary**: 200 unique `n = 4` networks (`34,496` exact IIT-4.0 `sia()` calls, `704` `StateUnreachableError` catches on `Crash_Zero(q = 1.0)`), completed in **350.44s** (`--jobs 2`). Local `--quick` check runs in **48.16s**.
- **Software & disclosure**: PyPhi 4.0 (`b78d0e342`) on Python 3.13.5 (`/workspace/obgs-venv/bin/python`, default `PRECISION = 13`, `SHORTCIRCUIT_SIA = True`, `VALIDATE_SUBSYSTEM_STATES = True`). Local stub `graphillion.py` (exposing `setset`) is present in the venv and is not invoked by `n = 4` exact `sia()`.

## 1. Executive Summary

We tested whether IIT 4.0 maximal-complex exclusion structurally **quarantines** a faulty or Byzantine validator `B` out of a 4-node governance network `{V1, V2, V3, B}` into the honest triad `{V1, V2, V3}`, or whether active adversaries hijack 4-node integration.

**Headline result (1 of 6 pre-registered hypotheses supported, 5 informatively refuted by a single underlying mechanism — *dyadic fracture under threshold voting*):**

1. **Passive faults expel `B` completely, but fracture the honest validators into dyads rather than an honest triad (H1 refuted):** At `q = 1.0, ε = 0.05`, both `Crash_Zero` and `Random_Noise` drive whole-system `Φ_4(V1V2V3B)` to **`0.0000` bits** on 100% of reachable states across all 4 rules. Yet across the three fault-tolerant rules (`Majority_2of3`, `Supermajority_3of4`, `Parity_XOR`), the honest triad `{V1, V2, V3}` uniquely wins exclusion on **`0 / 8` (0.0%)** positive states under `Crash_Zero` and **`0 / 21` (0.0%)** under `Random_Noise`. Instead, exclusion breaks into honest **dyads** (`V1V2`, `V1V3`, `V2V3`). Ironically, the *only* rule where `{V1, V2, V3}` uniquely wins exclusion is `Unanimous_AND` (on state `1111` under `Random_Noise` and `Contrarian_Flip`, `0.2875` bits).
2. **Unanimity suffers total liveness collapse under crash-stop, but survives babbling (H2 supported):** On `Unanimous_AND` at `q = 1.0, ε = 0.05`, `Crash_Zero` drives `mean max_subset_phi` to **`0.0000` bits** (0/8 positive reachable states, because `B = 0` vetoes unanimity), whereas `Random_Noise` preserves **`0.2875` bits** via `{V1, V2, V3}` when `B = 1`.
3. **Active adversaries behave very differently across rules — only `Parity_XOR` rebounds symmetrically, while `Majority_2of3` splits into `V-B` adversarial dyads or asymmetric 4-node binding (H3, H4, H5 refuted):**
   - Under `Contrarian_Flip` (`q = 1.0, ε = 0.05`), whole-system `Φ_4` collapses to **`0.0000`** on `Majority_2of3`, `Supermajority_3of4`, and `Unanimous_AND` (`1.33e-18`), rebounding to **100.0%** of its `q = 0` value (`0.0579` bits, 2/2 unique 4-node wins) **only** on `Parity_XOR`. On `Majority_2of3`, instead of binding all 4 nodes, the contrarian captures **adversarial dyads** (`V1B`, `V2B`, `V3B`) on **12 / 14 (85.7%)** positive states (raising `mean max_subset_phi` to `0.7593` bits!).
   - Under `Equivocating_Split` (`q = 1.0, ε = 0.05`), two-faced messaging preserves substantial 4-node integration on `Majority_2of3` (**`0.3118` bits**, `-34.5%` vs `0.4764` at `q = 0`, winning **2 / 14** states uniquely and lifting `mean max_subset_phi` to **`0.9987` bits** — the highest of any fault regime!) and on `Parity_XOR` (**`0.0579` bits**, **2 / 2** unique wins). Pooled across all 4 rules, `Equivocating_Split` beats `Random_Noise` by **`+0.0924` bits** (just shy of the `+0.10` bar) and wins **`4 / 24` (16.7%)** positive states uniquely, while fracturing the remaining states into the split factions `{V2, V3}` (10 states) and `{V1, B}` (7 states).
4. **Peer majority and unanimity beat all-4 parity on whole-system `Φ_4`; noise attenuates integration (H6 refuted on rule ranking):** Pooled over `q ∈ {0, 0.25, 0.50, 0.75, 1.0}` at `ε = 0.05`, mean whole-system `Φ_4` ranks **`Majority_2of3` (`0.1706`) > `Unanimous_AND` (`0.1361`) > `Parity_XOR` (`0.0259`) > `Supermajority_3of4` (`0.0000`)** (`XOR / AND = 0.190×`, inverting the `≥ 2.0×` prior because identical all-4 functions on `Supermajority_3of4` and `Parity_XOR` only integrate on a tiny fraction of states: `0/16` and `2/16`, respectively). Raising noise from `ε = 0.05` to `ε = 0.15` reduced mean whole-system `Φ_4` in **`13 / 16`** `(rule, mode)` pairs (the 3 non-drops are `0.0 → 0.0` ties on `Supermajority_3of4`).

## 2. Controls (C1–C4)

| Control | Check | Result | Verdict |
|---|---|---|---|
| **C1** | `q = 0` exact `S_4` TPM equivariance (all 24 perms, 4 rules, `ε ∈ {0.05, 0.15}`) | `max_tpm_err = 0.0e+00` | **PASS** |
| **C2** | `S_3` (`V1,V2,V3`) TPM symmetry (non-equivocating) & `V2 ↔ V3` (`Equivocating_Split`) | `s3 = 0.0e+00`, `v2v3 = 0.0e+00` | **PASS** |
| **C3** | Analytical identity `Contrarian_Flip(q = 0.5) ≡ Random_Noise(q = 1.0)` | `max_tpm_err = 0.0e+00`, `max_phi_err = 0.0e+00` | **PASS** |
| **C4** | Pure-noise zero-integration floor (`ε = 0.50`, all 4 rules × 4 modes) | `max_phi = 0.0e+00` | **PASS** |

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

| Hypothesis | Pre-Registered Bar | Observed Result | Verdict |
|---|---|---|---|
| **H1** (Passive quarantine into `{V1,V2,V3}`) | `max_whole_phi = 0` AND honest triad unique win rate `≥ 75%` on FT rules under `Crash_Zero` & `Random_Noise` | `max_whole_phi = 0.0`, but honest triad unique wins = **0 / 8 (0.0%)** (`Crash_Zero`) & **0 / 21 (0.0%)** (`Random_Noise`) | **REFUTED** |
| **H2** (Unanimity crash vs babble) | `Unanimous_AND(q=1)`: `Crash_Zero < 0.01` AND `Random_Noise > 0.05` | `Crash_Zero = 0.0000` vs `Random_Noise = 0.2875` bits | **SUPPORTED** |
| **H3** (Contrarian hijacking) | `Contrarian_Flip(q=1)`: `mean_whole_phi > 0.10` in all 4 rules AND `whole` unique win rate `≥ 50%` | Per-rule `whole_phi`: `Maj=0.0`, `Sup=0.0`, `AND=1.3e-18`, `XOR=0.0579`; unique wins = **2 / 27 (7.4%)** | **REFUTED** |
| **H4** (Contrarian V-shape rebound) | `max_whole_phi(q=0.5) = 0` AND `q=1 / q=0 ≥ 80%` in `≥ 3/4` rules | `q=0.5` max = `0.0`, but `≥ 80%` rebound in only **1 / 4** rules (`Parity_XOR = 100.0%`; others `0%`) | **REFUTED** |
| **H5** (Equivocation split binding) | `whole` unique win `≥ 50%`, `Δ(Eq - RN) ≥ +0.10`, and `≥ 10%` rel. change on both threshold rules | Unique wins **4 / 24 (16.7%)**, `Δ = +0.0924` bits; rel. change `Maj = 34.5%`, `Sup = 0.0%` (`0 → 0`) | **REFUTED** |
| **H6** (Rule hierarchy & noise) | `Parity_XOR` highest & `≥ 2.0× Unanimous_AND`; noise drop in `≥ 12/16` pairs | `Maj (0.1706) > AND (0.1361) > XOR (0.0259) > Sup (0.0)` (`XOR/AND = 0.190×`); noise drops **13 / 16** | **REFUTED** |

## 4. Key Quantitative Results (`ε = 0.05`)

| Rule | Mode (`q = 1.0`) | Mean Whole `Φ_4` | Mean Honest Triad `Φ_4` | Mean Max-Subset `Φ_4` | Pos States | Dominant Exclusion Winners |
|---|---|---:|---:|---:|---:|---|
| `Majority_2of3` | Honest (`q = 0.0`) | 0.4764 | 0.2332 | 0.7722 | 14 / 16 | Tied dyads (14/14) |
| `Majority_2of3` | `Crash_Zero` | 0.0000 | 0.1720 | 0.2795 | 7 / 8 | Honest dyads `V1V2, V1V3, V2V3` (7/7) |
| `Majority_2of3` | `Random_Noise` | 0.0000 | 0.1720 | 0.2795 | 14 / 16 | Honest dyads `V1V2, V1V3, V2V3` (14/14) |
| `Majority_2of3` | `Contrarian_Flip` | 0.0000 | 0.0529 | 0.7593 | 14 / 16 | Adversarial dyads `V*B` (12/14), honest dyads (2/14) |
| `Majority_2of3` | `Equivocating_Split` | **0.3118** | 0.1506 | **0.9987** | 14 / 16 | `V2V3` (6), `V1B` (4), `V1V2V3B` (2), `V2B+V3B` (2) |
| `Supermajority_3of4` | Honest (`q = 0.0`) | 0.0000 | 0.0070 | 0.1467 | 10 / 16 | Dyads (10/10) |
| `Supermajority_3of4` | `Crash_Zero` | 0.0000 | 0.0138 | 0.0427 | 1 / 8 | `V1V2+V1V3+V2V3` (1/1) |
| `Supermajority_3of4` | `Random_Noise` | 0.0000 | 0.0069 | 0.1035 | 7 / 16 | Honest dyads (7/7) |
| `Supermajority_3of4` | `Contrarian_Flip` | 0.0000 | 0.0069 | 0.2501 | 10 / 16 | Honest dyads (7), `V*B` dyads (3) |
| `Supermajority_3of4` | `Equivocating_Split` | 0.0000 | 0.0320 | 0.1084 | 6 / 16 | `V2V3` (3), `V1B` (2), `V1V2+V1V3` (1) |
| `Unanimous_AND` | Honest (`q = 0.0`) | 0.5187 | 0.2875 | 0.5187 | 1 / 16 | `V1V2V3B` (1/1) |
| `Unanimous_AND` | `Crash_Zero` | 0.0000 | 0.0000 | 0.0000 | 0 / 8 | None (total liveness collapse) |
| `Unanimous_AND` | `Random_Noise` | 0.0000 | **0.2875** | 0.2875 | 1 / 16 | **`V1V2V3`** (1/1, unique honest triad) |
| `Unanimous_AND` | `Contrarian_Flip` | 0.0000 | **0.2875** | 0.2875 | 1 / 16 | **`V1V2V3`** (1/1, unique honest triad) |
| `Unanimous_AND` | `Equivocating_Split` | 0.0000 | 0.0000 | 0.2089 | 2 / 16 | `V2V3` (1), `V1B` (1) (split-brain factions) |
| `Parity_XOR` | Honest (`q = 0.0`) | 0.0579 | 0.0000 | 0.0579 | 2 / 16 | `V1V2V3B` (2/2) |
| `Parity_XOR` | `Crash_Zero` / `Random_Noise` | 0.0000 | 0.0000 | 0.0000 | 0 / 8 & 0 / 16 | None |
| `Parity_XOR` | `Contrarian_Flip` | **0.0579** | 0.0000 | 0.0579 | 2 / 16 | **`V1V2V3B`** (2/2, exact 100% V-rebound) |
| `Parity_XOR` | `Equivocating_Split` | **0.0579** | 0.0000 | 0.0579 | 2 / 16 | **`V1V2V3B`** (2/2, exact 100% V-rebound) |

### Mechanistic Interpretation
- **Why passive faults fracture into dyads instead of an honest triad:** In `Majority_2of3` and `Supermajority_3of4`, removing `B` leaves three symmetric honest validators whose pairwise mutual constraints (`{V1, V2}`, `{V1, V3}`, `{V2, V3}`) are stronger than the 3-node weakest cut, so exclusion skips the triad and lands on honest dyads. Only `Unanimous_AND` has a genuine 3-way conjunctive bottleneck where `{V1, V2, V3}` beats every dyad.
- **Why `Equivocating_Split` is structurally the most dangerous attack:** Across `Majority_2of3`, `Supermajority_3of4`, and `Unanimous_AND`, sending `x_B` to `V1` and `1 - x_B` to `{V2, V3}` carves the governance network into two competing maximal complexes — the isolated honest pair **`{V2, V3}`** and the adversary-captured pair **`{V1, B}`** — while on `Majority_2of3` it *also* spikes `mean max_subset_phi` to **`0.9987` bits** (`+29.3%` above the honest baseline `0.7722`!) and retains **`0.3118` bits** of 4-node integration.

## 5. Mandatory PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Across `34,496` exact `sia()` calls, we logged 6 concrete upstream PyPhi 4.0 (`b78d0e342`) findings:

1. **`PYPHI-BYZ-01` — `S_4` and `S_3` permutation-invariance breaks on `Φ ≤ 0` (`pyphi/new_big_phi/__init__.py:297-413` & `32-62`):**
   - `S_4` (`q = 0`): **`0 / 36`** breaks on `Φ > 0`, **`30 / 220` (13.6%)** breaks on `Φ ≤ 0` (max `|ΔΦ| = 0.183234` bits; minimal reproducer: `Majority_2of3, q = 0, ε = 0.05, state = (1,0,0,0), perm = (1,0,2,3)`: `0.0` vs `-0.183234`).
   - `S_3` (`V1,V2,V3`): **`0 / 186`** breaks on `Φ > 0`, **`262 / 2,022` (13.0%)** breaks on `Φ ≤ 0` (max `|ΔΦ| = 1.169705` bits).
   - Main sweep recorded **`5,844 / 34,496` (16.94%)** negative `sia.phi < -1e-12` calls (worst **`-1.632603` bits**).
2. **`PYPHI-BYZ-02` — `system_state` tie divergence (`pyphi/new_big_phi/__init__.py:32-62`):**
   - `31,648 / 34,496` (91.74%) main-sweep calls had tied `system_state` specifications.
   - In the dedicated Cartesian tie audit across 192 states (`192 / 192` tied), **`37 / 192` (19.3%)** states produced diverging `sia.phi` across tied `(cause, effect)` pairs (max spread **`0.700165` bits**; all observed spreads were on `Φ ≤ 0`).
3. **`PYPHI-BYZ-03` — `maximal_complex()` silent tie drops & relabeling flips (`pyphi/new_big_phi/__init__.py:578-582`):**
   - `93` positive states at `q ∈ {0, 0.5, 1.0}, ε = 0.05` had exact subset ties.
   - Across 32 tested tied states, `maximal_complex()` silently dropped ties and **flipped its returned complex under `V1 ↔ V2` (or `V2 ↔ V3`) node relabeling on `14 / 32` (43.8%) states** (e.g., `Majority_2of3, q = 0, state = (1,1,0,0)`: returns `V2B` before relabeling and `V1B` after mapping back).
4. **`PYPHI-BYZ-04` — `PRECISION` & near-fault `q = 0.9999` runtime blowup (`pyphi/new_big_phi/__init__.py:297-413`):**
   - Across 18 tested states (`PRECISION ∈ {6, 9, 13}`), `PRECISION = 6` had **`0 / 18`** false positives and **`0 / 18`** MIP flips here, but `q = 0.9999` ran up to **`136.87×` slower** than exact `q = 1.0` because tiny `1e-4` edges prevent CM pruning.
5. **`PYPHI-BYZ-05` — `cm=None` default all-ones CM slowdown (`pyphi/network.py:58-75` & `pyphi/tpm.py:478-488`):**
   - Passing `cm=None` on decoupled fault networks caused a **`47.48×` to `62.62×`** wall-time slowdown (`39.03 ms` vs `0.62 ms` on `Majority_2of3, Random_Noise, q = 1.0`) with identical `Φ = 0.0`. `ExplicitTPM.infer_cm()` produced `0` spurious edges on these rational binary-grid TPMs.
6. **`PYPHI-BYZ-06` — `StateUnreachableError` pickling corruption (`pyphi/exceptions.py:13-19`):**
   - Confirmed on `Crash_Zero(q = 1.0), state = (0,0,0,1)`: `pickle.loads(pickle.dumps(e))` corrupts the message into `"The state The state (0, 0, 0, 1) cannot be reached in the given TPM. cannot be reached in the given TPM."` (which breaks `ProcessPoolExecutor` error propagation).
