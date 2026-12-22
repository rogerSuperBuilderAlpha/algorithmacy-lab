# Findings: Why IIT 4.0? PID, O-information and Transfer Entropy vs Exact IIT 4.0 (Wave 108)

## Method
PyPhi 2.0 `main` `929093f0`, `IIT_4_0_2026`, `eps = 0.05`.
- **Part A:** all 16 Boolean mediator gates `g(W,C)` on the canonical Wave 95 triad (`W'=S, S'=g(W,C), C'=S`).
- **Part B:** Literacy → Algorithmacy dial (Wave 91 construction, `tpm = (1-alpha) tpm_mod + alpha tpm_med`) for AND, XOR, W_AND_NOT_C at `alpha ∈ {0, 0.005, 0.01, 0.05, 0.1, 0.25, 0.5, 0.75, 1}`.
- Information measures from the exact stationary distribution and exact one-step joint: Williams–Beer `I_min` PID of `I(W_t, C_t; S_{t+1})`, MMI PID, O-information `Ω(W,S,C)` on `π`, transfer entropies `TE(W,C→S)`, `TE(S→W,C)` and net TE.
- IIT measures: `E_π[φ_s micro]`, macro `φ_s`, `π_TM` from `complexes` (listed only) and from `valid_systems` (maximal candidate is macro, with macro–micro ties not counted), and `E_π[Φ]`.

## Part A — 16 gates

| Gate | PID syn | PID red (I_min) | U_W | U_C | MMI red | Ω | TE(W,C→S) | TE(S→W,C) | φ_s micro | φ_s macro | π_TM (cx) | π_TM (valid) | ties mass | CES Φ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CONST_0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.2438 | 0.0000 | 0.0000 | 0.0% | 0.0% | 0.0% | 0.000 |
| CONST_1 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.2438 | 0.0000 | 0.0000 | 0.0% | 0.0% | 0.0% | 0.000 |
| PROJ_W | 0.0000 | 0.4277 | 0.2859 | 0.0000 | 0.4277 | 0.0000 | 0.7136 | 0.8801 | 0.0000 | 0.1480 | 0.0% | 0.0% | 0.0% | 2.995 |
| PROJ_C | 0.0000 | 0.4277 | 0.0000 | 0.2859 | 0.4277 | 0.0000 | 0.7136 | 0.8801 | 0.0000 | 0.1480 | 0.0% | 0.0% | 0.0% | 2.995 |
| NOT_W | 0.0000 | 0.4277 | 0.2859 | 0.0000 | 0.4277 | 0.0000 | 0.7136 | 0.8801 | 0.0000 | 0.1480 | 0.0% | 0.0% | 0.0% | 1.718 |
| NOT_C | 0.0000 | 0.4277 | 0.0000 | 0.2859 | 0.4277 | 0.0000 | 0.7136 | 0.8801 | 0.0000 | 0.1480 | 0.0% | 0.0% | 0.0% | 1.718 |
| AND | 0.1115 | 0.4221 | 0.0143 | 0.0143 | 0.4364 | 0.0000 | 0.5622 | 0.7447 | 0.0148 | 0.0498 | 16.4% | 34.5% | 18.1% | 4.123 |
| OR | 0.1115 | 0.4221 | 0.0143 | 0.0143 | 0.4364 | 0.0000 | 0.5622 | 0.7447 | 0.0148 | 0.0498 | 16.4% | 34.5% | 18.1% | 4.053 |
| NAND | 0.1438 | 0.5675 | 0.0004 | 0.0004 | 0.5678 | 0.0000 | 0.7120 | 0.8787 | 0.0486 | 0.0974 | 32.1% | 56.9% | 24.8% | 3.415 |
| NOR | 0.1438 | 0.5675 | 0.0004 | 0.0004 | 0.5678 | 0.0000 | 0.7120 | 0.8787 | 0.0486 | 0.0974 | 32.1% | 56.9% | 24.8% | 3.380 |
| W_AND_NOT_C | 0.0880 | 0.0020 | 0.0684 | 0.0007 | 0.0028 | 0.0000 | 0.1592 | 0.3851 | 0.0000 | 0.2284 | 95.2% | 95.2% | 0.0% | 1.233 |
| NOT_W_AND_C | 0.0880 | 0.0020 | 0.0007 | 0.0684 | 0.0028 | 0.0000 | 0.1592 | 0.3851 | 0.0000 | 0.2284 | 95.2% | 95.2% | 0.0% | 1.233 |
| W_IMP_C | 0.0880 | 0.0020 | 0.0007 | 0.0684 | 0.0028 | 0.0000 | 0.1592 | 0.3851 | 0.0000 | 0.2284 | 95.3% | 95.3% | 0.0% | 1.120 |
| C_IMP_W | 0.0880 | 0.0020 | 0.0684 | 0.0007 | 0.0028 | 0.0000 | 0.1592 | 0.3851 | 0.0000 | 0.2284 | 95.2% | 95.2% | 0.0% | 1.120 |
| XOR | 0.2530 | 0.0241 | 0.0044 | 0.0044 | 0.0285 | 0.0000 | 0.2859 | 0.4980 | 0.2009 | 0.3517 | 90.5% | 90.5% | 0.0% | 2.323 |
| XNOR | 0.2530 | 0.0241 | 0.0044 | 0.0044 | 0.0285 | 0.0000 | 0.2859 | 0.4980 | 0.2009 | 0.3517 | 90.5% | 90.5% | 0.0% | 2.287 |

## Spearman correlations across the 16 gates (Pearson in summary.json)

| Info metric | φ_s micro | φ_s macro | π_TM (cx) | π_TM (valid) | CES Φ |
|---|---:|---:|---:|---:|---:|
| PID redundancy (I_min) | 0.36 | −0.10 | −0.31 | −0.31 | 0.78 |
| PID unique W | 0.03 | 0.36 | 0.28 | 0.28 | 0.20 |
| PID unique C | 0.03 | 0.36 | 0.28 | 0.28 | 0.20 |
| PID synergy (I_min) | **0.90** | 0.34 | 0.62 | 0.62 | 0.48 |
| PID redundancy (MMI) | 0.52 | −0.22 | −0.21 | −0.21 | **0.93** |
| PID synergy (MMI) | 0.90 | 0.34 | 0.62 | 0.62 | 0.48 |
| O-information Ω | n/a (Ω = 0 for all 16 gates) | | | | |
| TE(W,C→S) | 0.14 | −0.02 | −0.46 | −0.46 | 0.69 |
| TE(S→W,C) | 0.14 | −0.02 | −0.46 | −0.46 | 0.69 |
| TE net | 0.14 | −0.02 | −0.46 | −0.46 | 0.69 |

## Dissociation pairs (identical PID, Ω and TE)
- **PROJ_W vs NOT_W** (also PROJ_C/NOT_C cross pairs): identical PID (red 0.4277, syn 0), Ω = 0, TE(W,C→S) = 0.7136, yet CES Φ **2.995 vs 1.718**.
- **W_AND_NOT_C vs W_IMP_C**: identical info metrics, CES Φ **1.233 vs 1.120**.
- **AND vs OR**: identical info metrics, CES Φ 4.123 vs 4.053.
- **XOR vs XNOR**: identical info metrics, CES Φ 2.323 vs 2.287.
- The observational measures are invariant to output negation / De Morgan duals in ways that IIT's cause–effect structure is not.

## Part B — dial (selected)
| Gate | alpha | Ω | PID syn | TE(W,C→S) | φ_s micro | π_TM (cx) | π_TM (valid) | CES Φ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AND | 0.00 | +0.0204 | 0.1378 | 0.0000 | 0.0000 | 0.0% | 0.0% | 4.586 |
| AND | 0.25 | +0.1238 | 0.0860 | 0.0221 | 0.0209 | 11.2% | 11.2% | 6.318 |
| AND | 1.00 | 0.0000 | 0.1115 | 0.5622 | 0.0148 | 16.4% | 34.5% | 4.123 |
| XOR | 0.25 | +0.0694 | 0.1074 | 0.0436 | 0.0425 | 9.1% | 11.8% | 5.661 |
| XOR | 0.50 | +0.0521 | 0.1117 | 0.1186 | 0.0886 | 70.6% | 75.1% | 4.840 |
| XOR | 0.75 | +0.0184 | 0.1723 | 0.2108 | 0.1896 | 100.0% | 100.0% | 2.640 |
| XOR | 1.00 | 0.0000 | 0.2530 | 0.2859 | 0.2009 | 90.5% | 90.5% | 2.323 |
| W_AND_NOT_C | 0.25 | +0.0527 | 0.0330 | 0.0244 | 0.0000 | 8.1% | 8.1% | 3.219 |
| W_AND_NOT_C | 0.50 | +0.0327 | 0.0156 | 0.0655 | 0.0000 | 77.0% | 77.0% | 1.520 |
| W_AND_NOT_C | 1.00 | 0.0000 | 0.0880 | 0.1592 | 0.0000 | 95.2% | 95.2% | 1.233 |

## Takeaways
1. **O-information cannot separate the 16 gates:** `Ω = 0` exactly for every gate at stationarity, so it carries no information about which gates are macro-emergent.
2. **PID synergy tracks micro integration but not macro emergence.** Spearman 0.90 with `φ_s micro`, only 0.62 with `π_TM`. The asymmetric gates (W_AND_NOT_C family) have low synergy (0.088) but 95% TRUE_MACRO mass; NAND has higher synergy (0.144) but only 57%.
3. **Transfer entropy is negatively related to macro emergence** (Spearman −0.46 with `π_TM`): the highest TE(W,C→S) gates (projections, 0.714) have 0% TRUE_MACRO.
4. **Identical observational signatures, different IIT structure:** several gate pairs share identical PID, Ω and TE but differ in CES Φ (PROJ_W vs NOT_W: 2.995 vs 1.718).
5. **Dial:** Ω, PID synergy and TE vary smoothly with alpha, while `π_TM` jumps sharply between alpha = 0.25 and 0.50 for XOR (11.8% → 75.1%) and W_AND_NOT_C (8.1% → 77.0%). For XOR, Ω falls while TRUE_MACRO rises from alpha 0.25 onward, so the two move in opposite directions.
6. **Ties caveat:** `complexes` excludes tied candidates from iteration (`.ties`), so `π_TM` from `complexes` is lower than from `valid_systems` for AND/OR (16.4% vs 34.5%) and NAND/NOR (32.1% vs 56.9%).

## PyPhi 2.0 bug watch
No genuine new PyPhi 2.0 bug was found.
