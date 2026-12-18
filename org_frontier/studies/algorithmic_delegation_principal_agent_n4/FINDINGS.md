# Findings: Algorithmic Delegation — Principal–Agent–Algorithm–Monitor (n = 4)

**Study:** `org_frontier/studies/algorithmic_delegation_principal_agent_n4/`  
**Pre-registration:** `hypotheses.md` (Commit 1, `bc0ac1e2`, pushed prior to running any experiments)  
**Date:** 2026-12-18  
**Instrument & Disclosure:** Exact IIT-4.0 whole-system `pyphi.new_big_phi.sia` using PyPhi `1.2.1.dev1470+gb78d0e342` (`--jobs 2`). On this host, `graphillion` is a minimal stub (`setset` raises `RuntimeError`); whole-system `sia` never invokes `graphillion`, so all 53,504 `sia` evaluations are exact and unaffected.

---

## 1. Run Overview

- **Planned cells:** 515 (Slice A Main Factorial = 243; Slice B Fine 5×5 $(d, m)$ Sweep = 200; Slice C Noise Sweep = 72)
- **Unique 4-node networks evaluated:** 304 (after deduplicating identical TPMs across $m = 0$ and overlapping slices)
- **Exact `sia` evaluations:** 53,504 (304 networks × 16 states × 11 subsets with $|S| \ge 2$; 62 unreachable-state calls at $\varepsilon = 0.0$)
- **Wall-clock time:** 284.1s (`--jobs 2`)

---

## 2. Quantitative Controls (4 / 4 PASS)

| Control | Scope | Result | Verdict |
|---|---|---|---:|
| **C1: Decoupled Monitor ($m = 0$)** | 18 unique $m = 0$ networks (2,016 `Mo`-subset calls) | `0` positive-`Φ` calls containing `Mo` | **PASS** |
| **C2: Pure Noise Floor ($\varepsilon = 0.50$)** | 12 networks (2,112 `sia` calls) | `0` positive-`Φ` calls | **PASS** |
| **C3: Bit-Flip Duality (`Aligned + MAJ`)** | 21 unique networks (1,848 state pairs) | `max_tpm_err = 1.11e-16`, `0` breaks on `Φ > 0` (`max_diff = 1.11e-15`); 22 breaks on `Φ ≤ 0` (up to `0.454452` bits, logged as `PYPHI-PA-02`) | **PASS** |
| **C4: `Pr ↔ Ag` Swap Symmetry (`Aligned, m = 0`)** | 7 unique networks (756 state-subset pairs) | `max_tpm_err = 0.0`, `0` breaks on `Φ > 0` (`max_diff = 4.44e-16`); 18 breaks on `Φ ≤ 0` (up to `0.772305` bits, logged as `PYPHI-PA-02`) | **PASS** |

---

## 3. Pre-Registered Hypothesis Verdicts (1 Supported, 5 Informatively Refuted)

| Hypothesis | Verdict | Exact Numbers | Mechanism / Takeaway |
|---|---:|---|---|
| **H1: Passive Audit Exclusion** | **SUPPORTED** | `Mo` inclusion = **0.00%** (54 cells), `mean_phi_pos(WHOLE_4) = 0.000000` | A one-way passive monitor (`Ag, Al → Mo` only) is a causal sink and can never enter an irreducible governance complex. |
| **H2: Aligned Delegation Triad** | **REFUTED** | `AND = 0.128970`, `XOR = 0.126605`, `MAJ = 0.077383` (`XOR/AND = 0.98×`, `XOR/MAJ = 1.64×`); at `d = 1.0`, `XOR` `PrAgAl` wins **100.0%** (8/8) | All 3 rules yield positive triadic `Φ` and `XOR` wins 100% at full delegation (`d = 1.0`, `0.2193` bits), but partial delegation (`d = 0.5`) collapses `XOR` to `0.0339` bits (0% triad wins), pulling the pooled ratio below `2.0×`. |
| **H3: Gaming Capture & Principal Exclusion** | **REFUTED** | `Pr` inclusion: `64.74% → 52.98%` (**-11.75 pp**, bar `≥ 25 pp`); `AgAl/AgAlMo` capture: `23.03% → 33.90%` (**+10.87 pp**, bar `> 50%`) | Directionally confirmed, but two structural forces bounded the gap: (1) `TwoWay_Sanction_Audit` already expels `Pr` even under `Aligned` (`Pr` inclusion = `27.9%`), and (2) `Principal_Mediated_Audit` at `d = 1, m = 1` (`XOR`) re-captures `Gaming` into **100% `WHOLE_4`** (`1.5085` bits). |
| **H4: Principal-Mediated vs Two-Way Sanction** | **REFUTED** | `WHOLE_4` mean `Φ`: **`0.114986` vs `0.085435`** (+34.6%); `WHOLE_4` wins: **`9.16%` vs `2.26%`** (4.06×); `AgAlMo` wins: **`6.46%` vs `0.00%`** (+6.46 pp, bar `≥ 10 pp`) | Both whole-system predictions held decisively, but `TwoWay_Sanction_Audit` fractured even further down to the **2-node `{Al, Mo}` dyad** (dyad wins `87.1%–91.5%`) instead of stopping at the 3-node `{Ag, Al, Mo}` triad. |
| **H5: Misaligned Hidden Action Fractures Whole Integration** | **REFUTED** | `WHOLE_4` mean `Φ`: `0.118355 → 0.063652` (**-46.22%**, bar `≥ 15%`); dyad wins: `79.27% → 79.05%` (-0.22 pp) | Hidden-action inversion slashed whole-system `Φ` nearly in half (-66.1% under `Principal_Mediated_Audit`), but dyadic dominance was already ~79% in `Aligned`, and `Misaligned` preserved `WHOLE_4` exclusion wins (`9.7%` vs `9.4%`) at lower magnitude (`0.4362` vs `1.5085` bits). |
| **H6: Monotonic Noise Decay** | **REFUTED** | **12 / 12 (100.0%)** monotonic series (bar `≥ 10/12`); mean drop `ε = 0.02 → 0.20` = **50.92%** (range `39.39%–64.58%`, bar `> 70%`) | Noise decay is strictly monotonic in every series and hits `0.0` at `ε = 0.50`, but dyadic subcomplexes at `d = 0.5, m = 0.5` are far more noise-tolerant than 4-node complexes. |

---

## 4. Core Scientific Findings (Slice A & Slice B)

### 4.1 Audit Architecture Matters More Than Agent Intent for Principal Inclusion

Across Slice A ($d \ge 0.50, m \ge 0.50$, $\varepsilon = 0.05$):

| Alignment | Audit Topology | `WHOLE_4` Mean `Φ` | `WHOLE_4` Win % | `PrAgAl` Win % | `AgAlMo` Win % | `PrAlMo` Win % | `AgAl` Win % | `Pr` Incl % | Capture % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Aligned` | `OneWay_Passive_Audit` | 0.0000 | 0.0% | 12.2% | 0.0% | 0.0% | 16.3% | 83.7% | 16.3% |
| `Aligned` | `TwoWay_Sanction_Audit` | 0.0902 | 3.1% | 1.6% | 4.9% | 0.5% | 12.2% | **27.9%** | 17.1% |
| `Aligned` | `Principal_Mediated_Audit` | **0.1465** | **9.4%** | 8.5% | 0.0% | 7.0% | 47.3% | 52.7% | 47.3% |
| `Misaligned` | `OneWay_Passive_Audit` | 0.0000 | 0.0% | 20.0% | 0.0% | 0.0% | 9.9% | 90.1% | 9.9% |
| `Misaligned` | `TwoWay_Sanction_Audit` | 0.0777 | 1.0% | 1.0% | 5.9% | 0.5% | 5.1% | 33.6% | 11.0% |
| `Misaligned` | `Principal_Mediated_Audit` | 0.0496 | 9.7% | 3.5% | 0.0% | 6.7% | 28.6% | 71.4% | 28.6% |
| `Gaming` | `OneWay_Passive_Audit` | 0.0000 | 0.0% | 15.3% | 0.0% | 0.0% | 31.9% | 68.1% | 31.9% |
| `Gaming` | `TwoWay_Sanction_Audit` | 0.0884 | 2.6% | 0.6% | **8.6%** | 1.0% | 12.6% | **19.8%** | 21.2% |
| `Gaming` | `Principal_Mediated_Audit` | **0.1489** | 8.3% | 5.9% | 0.0% | **11.4%** | 51.5% | 48.5% | 51.5% |

Three structural laws stand out:
1. **Direct sanctioning (`TwoWay_Sanction_Audit`) expels the Principal.** Giving `Mo` direct two-way sanctioning over `Ag` and `Al` creates a tight `{Al, Mo}` / `{Ag, Al, Mo}` enforcement core that drops Principal `Pr` inclusion to **27.9%** under `Aligned` and **19.8%** under `Gaming`. Even at peak `XOR` ($d = 1, m = 1$), `WHOLE_4` reaches `0.7542` bits yet wins **0.0%** of states because the `{Al, Mo}` enforcement dyad out-integrates it.
2. **Principal-mediated auditing (`Mo → Pr → Al`) is the ONLY topology that achieves 100% 4-node integration—even under `Gaming`.** At $d = 1.0, m = 1.0$ (`XOR`), `Principal_Mediated_Audit` hits **`1.5085` bits** with **100.0%** `WHOLE_4` exclusion wins under both `Aligned` and `Gaming` (and **100.0%** at `0.4362` bits under `Misaligned`). Closing the oversight loop *through* the Principal turns the agent's metric-gaming into a closed 4-node feedback loop `Pr → Al → Ag → Mo → Pr`.
3. **Surveillance-without-agent (`{Pr, Al, Mo}`) is a signature of `Principal_Mediated_Audit` under `Gaming`.** Across Slice A ($d \ge 0.5, m \ge 0.5$), `{Pr, Al, Mo}` wins **11.4%** of positive states under `Gaming + Principal_Mediated_Audit` (peaking at **20.0%** under `AND, d = 1, m = 1`), vs **0.69%** pooled under `TwoWay_Sanction_Audit`.

### 4.2 Fine $(d, m)$ Phase Transition (Slice B, `XOR`)

Under `Gaming + Principal_Mediated_Audit` (`XOR`), increasing $m$ at full delegation ($d = 1.0$) produces a sharp **capture-to-integration phase transition**:
- $m = 0.00$: `Pr` inclusion = `100%`, `WHOLE_4` = `0%`
- $m = 0.25$: `AgAl` capture = `50%`, `Pr` inclusion = `50%`, `WHOLE_4` = `0%`
- $m = 0.50$: `AgAl` capture peaks at **`75%`**, `Pr` inclusion drops to **`25%`**, `WHOLE_4` = `0%`
- $m = 0.75$ and $m = 1.00$: **`WHOLE_4` snaps to `100%`**, `Pr` inclusion = **`100%`**, capture = **`0%`**!

By contrast, under `Gaming + TwoWay_Sanction_Audit` (`XOR`) at $d = 1.0$, `Pr` inclusion falls monotonically from `100%` ($m=0$) → `50%` ($m=0.25$) → `25%` ($m=0.5, 0.75$) → **`0%`** ($m = 1.0$).

---

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Every `sia` call (53,504 total) plus 6 targeted micro-probes was audited against PyPhi `1.2.1.dev1470+gb78d0e342`:

| ID | PyPhi File & Line | Finding in This Study |
|---|---|---|
| **`PYPHI-PA-01`** | `pyphi/new_big_phi/__init__.py:372-415` | **4,969 / 53,504 (9.29%)** `sia` calls returned negative `sia.phi < -1e-12`; worst = **`-2.109045` bits** (`Aligned, TwoWay_Sanction_Audit, AND, d=1, m=1`, state `(0,1,1,1)`, `PrAgAlMo`). |
| **`PYPHI-PA-02`** | `pyphi/new_big_phi/__init__.py:369-415` | **22** bit-flip duality breaks on self-dual `MAJ` (up to **`0.454452` bits**) and **18** `Pr ↔ Ag` swap breaks (up to **`0.772305` bits**), all on `Φ ≤ 0` (`0` breaks on `Φ > 0`). |
| **`PYPHI-PA-03`** | `pyphi/new_big_phi/__init__.py:369-370` | **3,199 / 53,504 (5.98%)** calls had tied `system_state` pairs. In the 64-state probe (14 tied states), **1 / 14** (`Gaming, TwoWay_Sanction_Audit, AND, d=1, m=0.5`, state `(0,1,0,0)`) diverged across 6 tied pairs by **`0.178641` bits** (`0.0` vs `-0.178641`; `0` positive-`Φ` flips). |
| **`PYPHI-PA-04`** | `pyphi/new_big_phi/__init__.py:578-583` | **40** states had exact multi-subset max-`Φ` ties. On **8 / 8 (100%)** probed `Pr ↔ Ag`-symmetric tied states, `maximal_complex()` silently dropped `PrAl` and flipped the canonical winner under `Pr ↔ Ag` relabeling. |
| **`PYPHI-PA-05`** | `pyphi/tpm.py:478` | **0 / 304** networks had spurious `infer_cm()` edges (negative control: dyadic rational weights `{0, 0.25, 0.5, 0.75, 1.0}` avoided float drift). |
| **`PYPHI-PA-06`** | `pyphi/network.py:98-100` | Default `cm=None` (all-ones CM) caused **14.91×** to **21.74×** slowdown vs explicit CM on decoupled `m = 0` networks. |
| **`PYPHI-PA-07`** | `pyphi/new_big_phi/__init__.py:290-295` | **0 / 8** states shifted across `PRECISION ∈ {4, 6, 8, 12}` at `ε = 1e-4` and `ε = 0.05` (`max_diff = 0.0`). |
| **`PYPHI-PA-08`** | `pyphi/exceptions.py:13-20`, `subsystem.py`, `tpm.py` | `StateUnreachableError` corrupted its message on **100%** of `pickle` and `multiprocessing.Pool(1)` round-trips (`"The state The state (1, 0, 0, 0)..."`), and `VALIDATE_SUBSYSTEM_STATES = False` still raised `StateUnreachableError`. |
| **`PYPHI-PA-09`** | `pyphi/tpm.py:329` | `ExplicitTPM(tpm).conditionally_independent()` crashed with `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 2D state-by-node TPMs. |

---

## 6. Reproduction

```bash
# Quick CI gate (< 60s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_delegation_principal_agent_n4.study --quick --jobs 2

# Full study (~284s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_delegation_principal_agent_n4.study --jobs 2
```
