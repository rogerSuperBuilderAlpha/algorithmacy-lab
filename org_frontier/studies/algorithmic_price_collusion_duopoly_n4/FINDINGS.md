# Findings: Algorithmic Pricing Collusion & Hub-and-Spoke Market Transparency (n = 4)

- **Study**: `org_frontier/studies/algorithmic_price_collusion_duopoly_n4`
- **Branch**: `study/dec18-price-collusion-n4`
- **Pre-registration**: Commit 1 (`dd75595d`, `hypotheses.md` pushed before the study experiments)
- **Engine**: PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)
- **Scale**: 75 main-grid cells (`5 h x 5 e x 3 rules`) at `eps = 0.05` + 60 noise-sweep cells (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}` x 4 points x 3 rules) = 135 cells; 23,760 exact `sia` calls for grid + noise, 39,072 including the `F1 <-> F2` symmetry control and the `eps = 0.50` control. Full run `--jobs 2`: `380.73s` wall on a box under heavy parallel load (load average ~25-30; an earlier identical run took `207.6s`). Local CI `--quick`: ~28-30s, PASS.

## 1. Summary & Verdicts

All three controls (**C1, C2, C3**) passed. Of the six pre-registered hypotheses, **H5** and **H6** were **SUPPORTED**; **H1, H2, H3, H4** were **REFUTED** (informatively).

| Item | Verdict | Key exact result |
|---|---|---|
| **C1** (C-decoupled cartel control, `e = 0`) | **PASS** | 15/15 cells: no `cm` edges into or out of `C`, `Phi_4 <= 0` on all states, `C` inclusion `0%`, every winner inside `{F1, F2, P}` |
| **C2** (`F1 <-> F2` symmetry) | **PASS** | 988 positive states checked (480 untied), 0 breaks, max clamped diff `3.61e-16`; 54/212 non-positive states break symmetry (max diff `0.2199` bits), logged for H6 |
| **C3** (high-noise collapse, `eps = 0.50`) | **PASS** | 12/12 cells: TPM all `0.5`, max `sia.phi` over all subsets and states `<= 0` |
| **H1** (`{F1,F2,P}` cartel at `h=1, e=0`) | **REFUTED** | `C` inclusion `0%` in all rules, but `{F1,F2,P}` is the unique winner on `100%` (`XOR`) vs only `16.7%` (`AND`, `MAJ`), where hub-spoke dyads `{F1,P}`/`{F2,P}` win |
| **H2** (critical `h*`) | **REFUTED** | `h*` exists only for `XOR` (`h* = 0.25`); `AND` and `MAJ` never reach `50%` (max `33.3%` at `h = 0.25`); no curve is non-decreasing |
| **H3** (exit elasticity restores market integration) | **REFUTED** | At `h = 1`, `e: 0 -> 1` raises `C` inclusion `0% -> 100%` in all rules, but the cartel drop is only `16.7 pp` for `AND`/`MAJ` (`100 pp` `XOR`), and at `e = 1` the winners are tied consumer dyads `{F1,C}`/`{F2,C}` (16/16 each), not `{F1,F2,P,C}` or `{F1,F2,C}` (`0%`) |
| **H4** (`XOR > MAJ > AND`) | **REFUTED** | Unique rate `XOR 100% > MAJ 16.7% = AND 16.7%`; peak cartel `Phi_3` `AND = MAJ = 1.5334 > XOR 0.4386` |
| **H5** (noise decay) | **SUPPORTED** | Mean best `Phi` falls monotonically to `0` at `eps = 0.50` in all 6 rule x point curves |
| **H6** (PyPhi audit) | **SUPPORTED** | 7 upstream issues logged (`PYPHI-COLL-01` .. `07`) |

## 2. Core findings

### 2.1 Only the price-dispersion rule (`XOR`) builds a three-party cartel (H1, H4 refuted)

At full hub delegation with an inelastic consumer (`h = 1, e = 0`), the consumer is expelled (`C` inclusion `0%`) in every rule, as C1 requires. But the hub-and-spoke arrangement produces a single `{F1, F2, P}` complex only under `XOR`: `{F1, F2, P}` is the unique maximal complex on `8/8` positive states. Under `AND` and `MAJ`, the hub instead forms two separate spokes: unique winners are `{F1,P}` (4), `{F2,P}` (4) and `{F1,F2,P}` (2) out of 12 positive states, so the cartel triad is unique on only `16.7%`. Paradoxically, the spoke complexes under `AND`/`MAJ` are stronger in absolute terms: peak `{F1,F2,P}` `Phi_3 = 1.5334` bits vs `0.4386` for `XOR`. So H4's two criteria point in opposite directions, and `AND` and `MAJ` are exactly identical at this corner.

Interpretation: when the vendor's recommendation is a monotone function of the two prices (`AND`, `OR`), each firm-hub pair is a self-contained loop and the two firms are not bound to each other through the hub. When the recommendation tracks price *differences* (`XOR`), neither firm-hub pair is closed on its own, and the three parties form one complex.

### 2.2 No clean delegation threshold (H2 refuted)

`{F1,F2,P}` unique-win rate at `e = 0` across `h = 0, 0.25, 0.5, 0.75, 1.0`:
- `AND`: `0%, 33.3%, 20.0%, 16.7%, 16.7%`
- `MAJ`: `0%, 33.3%, 20.0%, 16.7%, 16.7%`
- `XOR`: `0%, 50.0%, 40.0%, 66.7%, 100.0%`

At `h = 0` with `e = 0` there is no positive complex at all (firms hold their own price, `P` is a read-out). Partial delegation creates cartel wins early, but for `AND`/`MAJ` stronger delegation then shifts weight to the spokes.

### 2.3 Consumer exit brings the consumer back, but splits the market into consumer dyads (H3 refuted)

At `h = 1`, `C` inclusion across `e = 0, 0.25, 0.5, 0.75, 1.0`: `AND` `0%, 25.0%, 31.2%, 100%, 100%`; `XOR` `0%, 25.0%, 31.2%, 100%, 100%`; `MAJ` `0%, 14.3%, 43.8%, 100%, 100%`. At the same time `P` inclusion falls to `0%` at `e = 0.75` and `e = 1.0` in all rules.

At `(h = 1, e = 1)` the firms price entirely to consumer participation, so the hub becomes a read-out with no outgoing edge. Every state has two tied winners, `{F1,C}` and `{F2,C}`. Consumer discipline therefore **disintermediates the pricing hub** rather than integrating the four-party market: `{F1,F2,P,C}` and `{F1,F2,C}` win `0%`.

Four-party integration is rare everywhere: `{F1,F2,P,C}` is a maximal complex only in 4 `XOR` cells, at most `7.7%` of positive states (`XOR`, `h = 0.25, e = 0.25`), and `{F1,F2,C}` only in 5 `AND`/`MAJ` cells at `e = 0.25`, at most `7.7%`. `Phi_4 > 0` occurs in 12 of 75 main cells (max mean `max(0, Phi_4) = 0.0466` bits, `XOR` at `h = 1, e = 0.5`).

### 2.4 Noise decay (H5 supported)

Mean best-complex `Phi` across `eps = 0.01, 0.05, 0.15, 0.30, 0.50`:
- `(h,e) = (0.5, 0.5)`: `AND 0.1593, 0.1403, 0.0986, 0.0474, 0.0`; `XOR 0.1512, 0.1324, 0.0898, 0.0444, 0.0`; `MAJ 0.1356, 0.1206, 0.0862, 0.0428, 0.0`
- `(h,e) = (0.5, 0.25)`: `AND 0.2096, 0.1825, 0.1241, 0.0576, 0.0`; `XOR 0.1860, 0.1620, 0.1010, 0.0409, 0.0`; `MAJ 0.2028, 0.1779, 0.1172, 0.0572, 0.0`

The duplicated `eps = 0.05` noise cells match the main grid exactly (max diff `0.0`).

### 2.5 Ties are common

`508` of `988` positive main-grid states (`51.4%`) have tied maximal complexes, mostly `F1`/`F2` mirror ties such as `{F1,C}` vs `{F2,C}` and `{F1,P}` vs `{F2,P}`. All ties are kept as tie sets.

## 3. Full main grid (eps = 0.05)

| Rule | h | e | Positive states | Tied states | `{F1,F2,P}` unique | `{F1,F2,P}` any | `{F1,F2,P,C}` any | `{F1,F2,C}` any | `C` incl. | `P` incl. | Mean best `Phi` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `AND` | 0.00 | 0.00 | 0 | 0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0000 |
| `AND` | 0.00 | 0.25 | 0 | 0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0000 |
| `AND` | 0.00 | 0.50 | 13 | 5 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0807 |
| `AND` | 0.00 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2094 |
| `AND` | 0.00 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `AND` | 0.25 | 0.00 | 6 | 0 | 33.3% | 33.3% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0528 |
| `AND` | 0.25 | 0.25 | 8 | 0 | 25.0% | 25.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0572 |
| `AND` | 0.25 | 0.50 | 15 | 6 | 6.7% | 6.7% | 0.0% | 0.0% | 93.3% | 6.7% | 0.1143 |
| `AND` | 0.25 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2137 |
| `AND` | 0.25 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `AND` | 0.50 | 0.00 | 10 | 0 | 20.0% | 20.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.2319 |
| `AND` | 0.50 | 0.25 | 13 | 3 | 15.4% | 15.4% | 0.0% | 0.0% | 15.4% | 84.6% | 0.1825 |
| `AND` | 0.50 | 0.50 | 16 | 6 | 12.5% | 12.5% | 0.0% | 0.0% | 62.5% | 37.5% | 0.1403 |
| `AND` | 0.50 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2174 |
| `AND` | 0.50 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `AND` | 0.75 | 0.00 | 12 | 2 | 16.7% | 16.7% | 0.0% | 0.0% | 0.0% | 100.0% | 0.3829 |
| `AND` | 0.75 | 0.25 | 16 | 5 | 12.5% | 12.5% | 0.0% | 6.2% | 25.0% | 75.0% | 0.2878 |
| `AND` | 0.75 | 0.50 | 16 | 6 | 12.5% | 12.5% | 0.0% | 0.0% | 31.2% | 68.8% | 0.1937 |
| `AND` | 0.75 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2174 |
| `AND` | 0.75 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `AND` | 1.00 | 0.00 | 12 | 2 | 16.7% | 16.7% | 0.0% | 0.0% | 0.0% | 100.0% | 0.4529 |
| `AND` | 1.00 | 0.25 | 16 | 5 | 12.5% | 12.5% | 0.0% | 6.2% | 25.0% | 75.0% | 0.3373 |
| `AND` | 1.00 | 0.50 | 16 | 6 | 12.5% | 12.5% | 0.0% | 0.0% | 31.2% | 68.8% | 0.2303 |
| `AND` | 1.00 | 0.75 | 16 | 12 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2146 |
| `AND` | 1.00 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `XOR` | 0.00 | 0.00 | 0 | 0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0000 |
| `XOR` | 0.00 | 0.25 | 0 | 0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0000 |
| `XOR` | 0.00 | 0.50 | 14 | 6 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0909 |
| `XOR` | 0.00 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2035 |
| `XOR` | 0.00 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3059 |
| `XOR` | 0.25 | 0.00 | 8 | 0 | 50.0% | 50.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0609 |
| `XOR` | 0.25 | 0.25 | 13 | 1 | 23.1% | 23.1% | 7.7% | 0.0% | 7.7% | 100.0% | 0.0686 |
| `XOR` | 0.25 | 0.50 | 15 | 6 | 6.7% | 6.7% | 0.0% | 0.0% | 93.3% | 6.7% | 0.1079 |
| `XOR` | 0.25 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2056 |
| `XOR` | 0.25 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3059 |
| `XOR` | 0.50 | 0.00 | 10 | 6 | 40.0% | 40.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.1718 |
| `XOR` | 0.50 | 0.25 | 15 | 3 | 26.7% | 26.7% | 0.0% | 0.0% | 6.7% | 93.3% | 0.1620 |
| `XOR` | 0.50 | 0.50 | 16 | 5 | 12.5% | 12.5% | 6.2% | 0.0% | 62.5% | 43.8% | 0.1324 |
| `XOR` | 0.50 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2043 |
| `XOR` | 0.50 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3059 |
| `XOR` | 0.75 | 0.00 | 12 | 4 | 66.7% | 66.7% | 0.0% | 0.0% | 0.0% | 100.0% | 0.3397 |
| `XOR` | 0.75 | 0.25 | 16 | 0 | 50.0% | 50.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.3243 |
| `XOR` | 0.75 | 0.50 | 16 | 2 | 31.2% | 31.2% | 6.2% | 0.0% | 18.8% | 87.5% | 0.1756 |
| `XOR` | 0.75 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.1989 |
| `XOR` | 0.75 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3059 |
| `XOR` | 1.00 | 0.00 | 8 | 0 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.2193 |
| `XOR` | 1.00 | 0.25 | 16 | 6 | 37.5% | 37.5% | 0.0% | 0.0% | 25.0% | 75.0% | 0.2832 |
| `XOR` | 1.00 | 0.50 | 16 | 6 | 43.8% | 43.8% | 6.2% | 0.0% | 31.2% | 75.0% | 0.2264 |
| `XOR` | 1.00 | 0.75 | 16 | 14 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.1942 |
| `XOR` | 1.00 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3059 |
| `MAJ` | 0.00 | 0.00 | 0 | 0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0000 |
| `MAJ` | 0.00 | 0.25 | 0 | 0 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0000 |
| `MAJ` | 0.00 | 0.50 | 14 | 6 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0988 |
| `MAJ` | 0.00 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2072 |
| `MAJ` | 0.00 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `MAJ` | 0.25 | 0.00 | 6 | 0 | 33.3% | 33.3% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0528 |
| `MAJ` | 0.25 | 0.25 | 8 | 0 | 25.0% | 25.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0567 |
| `MAJ` | 0.25 | 0.50 | 14 | 6 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.1079 |
| `MAJ` | 0.25 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2100 |
| `MAJ` | 0.25 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `MAJ` | 0.50 | 0.00 | 10 | 0 | 20.0% | 20.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.2319 |
| `MAJ` | 0.50 | 0.25 | 13 | 2 | 15.4% | 15.4% | 0.0% | 7.7% | 15.4% | 84.6% | 0.1779 |
| `MAJ` | 0.50 | 0.50 | 15 | 7 | 13.3% | 13.3% | 0.0% | 0.0% | 73.3% | 40.0% | 0.1206 |
| `MAJ` | 0.50 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2098 |
| `MAJ` | 0.50 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `MAJ` | 0.75 | 0.00 | 12 | 2 | 16.7% | 16.7% | 0.0% | 0.0% | 0.0% | 100.0% | 0.3829 |
| `MAJ` | 0.75 | 0.25 | 14 | 3 | 14.3% | 14.3% | 0.0% | 7.1% | 14.3% | 85.7% | 0.2633 |
| `MAJ` | 0.75 | 0.50 | 16 | 6 | 12.5% | 12.5% | 0.0% | 0.0% | 31.2% | 68.8% | 0.1848 |
| `MAJ` | 0.75 | 0.75 | 16 | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2072 |
| `MAJ` | 0.75 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |
| `MAJ` | 1.00 | 0.00 | 12 | 2 | 16.7% | 16.7% | 0.0% | 0.0% | 0.0% | 100.0% | 0.4529 |
| `MAJ` | 1.00 | 0.25 | 14 | 3 | 14.3% | 14.3% | 0.0% | 7.1% | 14.3% | 85.7% | 0.3198 |
| `MAJ` | 1.00 | 0.50 | 16 | 6 | 12.5% | 12.5% | 0.0% | 0.0% | 43.8% | 56.2% | 0.2200 |
| `MAJ` | 1.00 | 0.75 | 16 | 12 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.2045 |
| `MAJ` | 1.00 | 1.00 | 16 | 16 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.3159 |

## 4. PyPhi 4.0 upstream audit (H6)

Logged in `results/pyphi_audit.json`. No file in site-packages `pyphi/` was modified.

| ID | Issue | Source | Evidence |
|---|---|---|---|
| `PYPHI-COLL-01` | `Network(tpm, cm=None)` assumes all-ones connectivity, defeating the `is_strong()` short-circuit when `C` is decoupled | `pyphi/network.py:94-106`; `pyphi/new_big_phi/__init__.py:325-327` | `2.59x` slowdown; `16` vs `4` edges; `41` negative `sia.phi` values under `cm=None` |
| `PYPHI-COLL-02` | Negative `sia.phi`; `F1 <-> F2` symmetry breaks on non-positive states | `pyphi/new_big_phi/__init__.py:290-295`, `:404-413` | `5,822 / 23,760` (`24.50%`) negative, worst `-2.2607` bits; `54/212` non-positive states break symmetry, max diff `0.2199`; positive states `0/988` breaks |
| `PYPHI-COLL-03` | `maximal_complex()` drops ties via `max()`; returns monad complexes (single self-looping nodes) by default; `NullPhiStructure` lacks `node_indices` | `pyphi/new_big_phi/__init__.py:578-582`, `:572-575`, `:335-341`; `pyphi/conf.py:757` | `118/192` probe calls on tied states; `418/1200` (`34.83%`) main-grid calls return a monad; `22` unique-`>=2`-winner probe states got a monad; `16/16` nulls lack `node_indices` |
| `PYPHI-COLL-04` | Exact `!=` in `infer_edge()` treats `1e-6` ghost couplings as edges; `PRECISION = 6` changes `Phi` | `pyphi/tpm.py:446-475` (line `473`), `:478-488` | At `h = 1-1e-6, e = 1e-6`: `10` vs `4` edges; `sia` slowdown `62.37x` (`AND`), `37.51x` (`XOR`), `32.30x` (`MAJ`); `PRECISION 6 vs 13` max error `0.1643` bits, `11` sign flips |
| `PYPHI-COLL-05` | `system_intrinsic_information()` arbitrarily breaks cause/effect state ties | `pyphi/new_big_phi/__init__.py:32-61` (lines `40`, `50`) | `1,647 / 23,760` (`6.93%`) `sia` calls have system-state ties; no positive-state symmetry break observed here |
| `PYPHI-COLL-06` | Dead code: `if partitions == "GENERAL"` nested inside `if partitions is None` | `pyphi/new_big_phi/__init__.py:350-352` | Verified by inspection |
| `PYPHI-COLL-07` | `ExplicitTPM.conditionally_independent()` raises `ValueError` on valid 2D state-by-node TPMs | `pyphi/tpm.py:329-345` | `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` in all 3 rules |

No Python warnings were raised during the audit probes.

## 5. Reproduction

```
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.algorithmic_price_collusion_duopoly_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.algorithmic_price_collusion_duopoly_n4.study --quick --jobs 2
python ci/reproduce.py algorithmic-price-collusion-duopoly-n4-quick
```
