# Findings — Two-Sided Bipartite Platform Matching vs. Direct Disintermediation (n = 4)

**Study path:** `org_frontier/studies/bipartite_two_sided_platform_n4/`  
**Date:** 2026-12-18  
**Pre-registration:** `hypotheses.md` pushed alone as Commit 1 (`9ec61e94b`) before any PyPhi code ran.  
**Environment:** Python 3.13.5 (`/workspace/obgs-venv/bin/python`), PyPhi IIT 4.0 (`b78d0e342`), exact `pyphi.new_big_phi.sia()`, `--jobs 2`.  
**Environment disclosure:** The venv contains an unused `graphillion` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`.  
**PyPhi integrity:** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files verified identical before and after the run (`7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).

---

## 1. Executive Summary & Scale

- **Model:** Nodes `(B, S, M, P)` = Buyer, Seller, Algorithmic Matcher, Market Price. At `d = 0`, `B` and `S` each respond to the platform side `(M, P)` and there is no direct `B <-> S` edge; `d` moves each human side's input from the matcher `M` to the other human side. `p` sets the strength of the `P <-> M` price-feedback loop. The model is exactly symmetric under the twin swap `B <-> S` (and `B` and `S` inclusion rates are identical in all 105 cells).
- **Scale:** 105 unique 4-node networks (45 main-grid cells at `eps = 0.05` + 60 additional corner noise-sweep cells across `eps in {0.0, 0.01, 0.15, 0.30, 0.50}`), **16,743** sweep exact `sia()` calls, **4,224** C2 relabeling paired `sia()` calls (2,112 twin swap + 2,112 reversal), and **21,183** total exact `sia()` calls in **149.82 s**.
- **Controls (3/3 PASS):**
  - **C1 (TPM & CM structural validity):** PASS. All TPM entries lie in `[0, 1]`, all `cm[i, j] == 0` entries have exact zero causal dependence (`max |delta P| = 0.0`), and all 12 `eps = 0.50` cells have uniform `0.5` TPMs and `mean Phi_max = 0.0`.
  - **C2 (Node-relabeling invariance):** PASS on clamped `Phi` (`0/4,224` clamped asymmetries, `max |delta clamped Phi| = 0.0`). Exposed **217/4,224** raw `sia.phi` relabeling asymmetries: **106/2,112** under the `B <-> S` twin swap (max `1.757669` bits) and **111/2,112** under reversal (max `1.287972` bits). The twin swap maps the model onto itself, so these 106 asymmetries are pure PyPhi order artifacts (logged under H6).
  - **C3 (PyPhi SHA-256 & determinism):** PASS. Combined SHA-256 across all 77 `pyphi/**/*.py` files unchanged; deterministic re-run of `(d = 1.0, p = 1.0, XOR, 0.05)` gave `max |delta Phi| = 0.0`.
- **Hypothesis Verdicts (1/6 supported, 5/6 refuted):**
  - **H1 — REFUTED (platform lock only under `MAJ`, and only partially):** At pure bipartite intermediation with full price feedback `(d = 0.0, p = 1.0, eps = 0.05)`, only `MAJ` makes the platform dyad `{M, P}` the unique winner on a majority of positive-`Phi` states (`6/11 = 54.5%`), but `B` and `S` inclusion is `36.4%`, above the `25%` expulsion bound. `AND` splits into cross-side dyads `{B, M}, {B, P}, {S, M}, {S, P}` (`{M, P}` unique on `1/10 = 10.0%`; `B = S = 45.0%`). Under `XOR`, the full 4-node system `{B, S, M, P}` wins all `4/4` positive-`Phi` states (`B = S = 100%`; `{M, P}` unique `0/4`).
  - **H2 — REFUTED (3/9 disintermediated cells pass):** At `d = 1.0`, both humans are included `>= 50%` in 8/9 cells, but the human dyad `{B, S}` wins `>= 50%` of positive-`Phi` states in only 3/9: `(p = 0.5, XOR)` `8/16`, `(p = 0.5, MAJ)` `8/14`, `(p = 1.0, AND)` `7/12`. At `p = 0.0`, the market price stays bound to the humans: `XOR` gives `{B, S, P}` on `8/8` (`{B, S}` wins `0/8`), and `AND`/`MAJ` split across `{B, P}: 4, {B, S}: 4, {S, P}: 4, {B, S, P}: 2`. At `(p = 1.0, XOR)`, disintermediation plus price feedback produces the strongest integration in the study: `{B, S, M, P}` wins `16/16` at `mean Phi_4 = 1.508465` bits. At `(p = 1.0, MAJ)`, the platform dyad `{M, P}` still wins `8/13` and `B = S = 34.6%`.
  - **H3 — REFUTED (1/9 slices peak at `d = 0.50`):** Only `(p = 0.5, XOR)` peaks at `d = 0.50` (`0.104147` bits vs `0.037103` at `d = 0` and `0.020555` at `d = 1`). At `p = 0.0`, all three rules decline monotonically in `d` from the pure-platform end. At `(p = 1.0, XOR)`, `mean Phi_4` rises monotonically with `d` from `0.115397` to `1.508465` bits.
  - **H4 — REFUTED (grid ordering holds, pure-platform corner does not):** Main-grid grand mean `Phi_4` orders `XOR (0.192101) > AND (0.095334) > MAJ (0.039740)` bits, but at `(d = 0.0, p = 1.0)` `AND (0.182093)` exceeds `XOR (0.115397)`, and `MAJ` is `0.000000`.
  - **H5 — REFUTED (1/12 curves monotonic):** At `eps = 0.0`, 12–15 of 16 states are unreachable (`163` live `StateUnreachableError` states across the 12 corner cells), so `11/12` curves rise from `eps = 0.0` to `eps = 0.01`. Only `(d = 0.0, p = 1.0, XOR)` is monotonic from `eps = 0.0` (`0.125000 -> 0.123175`). All 12/12 curves decay monotonically on `[0.01, 0.50]` to `0.0` at `eps = 0.50`.
  - **H6 — SUPPORTED (7/9 PyPhi 4.0 upstream probes reproduced):** See Section 4.

---

## 2. Main-Grid Results (`eps = 0.05`, 45 Cells)

**Price-feedback `p = 0.00`**

| Rule | `d` | Pos states | `mean Phi_4` | `mean Phi_max` | `B` % | `S` % | `M` % | `P` % | Top winning complex(es) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| AND | 0.00 | 9 | 0.182093 | 0.326446 | 55.6 | 55.6 | 55.6 | 55.6 | `BM: 2, BP: 2, SM: 2, SP: 2` |
| AND | 0.25 | 14 | 0.064470 | 0.239195 | 60.7 | 60.7 | 35.7 | 50.0 | `BP: 3, SP: 3, BM: 2.5, SM: 2.5` |
| AND | 0.50 | 14 | 0.037890 | 0.301877 | 71.4 | 71.4 | 0.0 | 71.4 | `BP: 4, BS: 4, SP: 4, BSP: 2` |
| AND | 0.75 | 14 | 0.014295 | 0.441218 | 71.4 | 71.4 | 0.0 | 71.4 | `BP: 4, BS: 4, SP: 4, BSP: 2` |
| AND | 1.00 | 14 | 0.000000 | 0.818347 | 71.4 | 71.4 | 0.0 | 71.4 | `BP: 4, BS: 4, SP: 4, BSP: 2` |
| XOR | 0.00 | 4 | 0.115111 | 0.115111 | 100.0 | 100.0 | 100.0 | 100.0 | `BSMP: 4` |
| XOR | 0.25 | 10 | 0.082749 | 0.157599 | 100.0 | 100.0 | 40.0 | 100.0 | `BSP: 6, BSMP: 4` |
| XOR | 0.50 | 2 | 0.037103 | 0.065404 | 100.0 | 100.0 | 50.0 | 100.0 | `BSMP: 1, BSP: 1` |
| XOR | 0.75 | 8 | 0.006802 | 0.242520 | 100.0 | 100.0 | 0.0 | 100.0 | `BSP: 8` |
| XOR | 1.00 | 8 | 0.000000 | 0.688776 | 100.0 | 100.0 | 0.0 | 100.0 | `BSP: 8` |
| MAJ | 0.00 | 9 | 0.182093 | 0.326446 | 55.6 | 55.6 | 55.6 | 55.6 | `BM: 2, BP: 2, SM: 2, SP: 2` |
| MAJ | 0.25 | 14 | 0.064470 | 0.239195 | 60.7 | 60.7 | 35.7 | 50.0 | `BP: 3, SP: 3, BM: 2.5, SM: 2.5` |
| MAJ | 0.50 | 14 | 0.037890 | 0.301877 | 71.4 | 71.4 | 0.0 | 71.4 | `BP: 4, BS: 4, SP: 4, BSP: 2` |
| MAJ | 0.75 | 14 | 0.014295 | 0.441218 | 71.4 | 71.4 | 0.0 | 71.4 | `BP: 4, BS: 4, SP: 4, BSP: 2` |
| MAJ | 1.00 | 14 | 0.000000 | 0.818347 | 71.4 | 71.4 | 0.0 | 71.4 | `BP: 4, BS: 4, SP: 4, BSP: 2` |

**Price-feedback `p = 0.50`**

| Rule | `d` | Pos states | `mean Phi_4` | `mean Phi_max` | `B` % | `S` % | `M` % | `P` % | Top winning complex(es) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| AND | 0.00 | 10 | 0.215706 | 0.308336 | 50.0 | 50.0 | 60.0 | 60.0 | `BM: 2, BP: 2, SM: 2, SP: 2` |
| AND | 0.25 | 14 | 0.221794 | 0.346407 | 60.7 | 60.7 | 28.6 | 64.3 | `BP: 4, SP: 4, BS: 2, BM: 1.5` |
| AND | 0.50 | 14 | 0.059553 | 0.290381 | 64.3 | 64.3 | 0.0 | 85.7 | `BP: 5, SP: 5, BS: 2, BSP: 2` |
| AND | 0.75 | 14 | 0.035931 | 0.355646 | 71.4 | 71.4 | 0.0 | 64.3 | `BS: 5, BP: 4, SP: 4, BSP: 1` |
| AND | 1.00 | 14 | 0.015938 | 0.564512 | 71.4 | 71.4 | 0.0 | 64.3 | `BS: 5, BP: 4, SP: 4, BSP: 1` |
| XOR | 0.00 | 12 | 0.037103 | 0.158795 | 41.7 | 41.7 | 83.3 | 83.3 | `MP: 7, BSM: 2, BSP: 2, BSMP: 1` |
| XOR | 0.25 | 16 | 0.054507 | 0.195505 | 31.2 | 31.2 | 75.0 | 75.0 | `MP: 9, BS: 2, BM: 1, BP: 1` |
| XOR | 0.50 | 16 | 0.104147 | 0.277523 | 31.2 | 31.2 | 68.8 | 81.2 | `MP: 10, BS: 3, BP: 1, BSMP: 1` |
| XOR | 0.75 | 16 | 0.021742 | 0.227601 | 37.5 | 37.5 | 68.8 | 87.5 | `MP: 10, BSP: 3, BS: 2, BSMP: 1` |
| XOR | 1.00 | 16 | 0.020555 | 0.446613 | 50.0 | 50.0 | 50.0 | 50.0 | `BS: 8, MP: 8` |
| MAJ | 0.00 | 14 | 0.031137 | 0.303677 | 46.4 | 46.4 | 67.9 | 67.9 | `BM: 2, BP: 2, MP: 2, SM: 2` |
| MAJ | 0.25 | 15 | 0.039681 | 0.286909 | 43.3 | 43.3 | 60.0 | 73.3 | `BP: 3, SP: 3, BM: 2, MP: 2` |
| MAJ | 0.50 | 15 | 0.030916 | 0.291412 | 50.0 | 50.0 | 33.3 | 93.3 | `BP: 3.5, SP: 3.5, MP: 3, BSP: 2` |
| MAJ | 0.75 | 15 | 0.012981 | 0.296677 | 60.0 | 60.0 | 26.7 | 53.3 | `BS: 7, MP: 4, BP: 2, SP: 2` |
| MAJ | 1.00 | 14 | 0.000000 | 0.432795 | 64.3 | 64.3 | 28.6 | 42.9 | `BS: 8, MP: 4, BP: 1, SP: 1` |

**Price-feedback `p = 1.00`**

| Rule | `d` | Pos states | `mean Phi_4` | `mean Phi_max` | `B` % | `S` % | `M` % | `P` % | Top winning complex(es) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| AND | 0.00 | 10 | 0.182093 | 0.411767 | 45.0 | 45.0 | 60.0 | 60.0 | `BM: 2, BP: 2, SM: 2, SP: 2` |
| AND | 0.25 | 12 | 0.182093 | 0.293913 | 62.5 | 62.5 | 33.3 | 58.3 | `BS: 4, BP: 2, MP: 2, SP: 2` |
| AND | 0.50 | 12 | 0.086841 | 0.283405 | 66.7 | 66.7 | 16.7 | 58.3 | `BS: 5, BP: 2, MP: 2, SP: 2` |
| AND | 0.75 | 12 | 0.074910 | 0.367541 | 66.7 | 66.7 | 16.7 | 58.3 | `BS: 5, BP: 2, MP: 2, SP: 2` |
| AND | 1.00 | 12 | 0.056396 | 0.584014 | 75.0 | 75.0 | 16.7 | 41.7 | `BS: 7, MP: 2, BP: 1, BSP: 1` |
| XOR | 0.00 | 4 | 0.115397 | 0.115397 | 100.0 | 100.0 | 100.0 | 100.0 | `BSMP: 4` |
| XOR | 0.25 | 16 | 0.152068 | 0.471991 | 50.0 | 50.0 | 100.0 | 100.0 | `BMP: 4, BSMP: 4, MP: 4, SMP: 4` |
| XOR | 0.50 | 16 | 0.195245 | 0.562156 | 25.0 | 25.0 | 100.0 | 100.0 | `MP: 10, BMP: 2, BSMP: 2, SMP: 2` |
| XOR | 0.75 | 16 | 0.430529 | 0.825441 | 31.2 | 31.2 | 100.0 | 100.0 | `MP: 8, BMP: 3, SMP: 3, BSMP: 2` |
| XOR | 1.00 | 16 | 1.508465 | 1.508465 | 100.0 | 100.0 | 100.0 | 100.0 | `BSMP: 16` |
| MAJ | 0.00 | 11 | 0.000000 | 0.381109 | 36.4 | 36.4 | 77.3 | 77.3 | `MP: 6, BSM: 1.5, BSP: 1.5, BM: 0.5` |
| MAJ | 0.25 | 14 | 0.004339 | 0.412682 | 42.9 | 42.9 | 50.0 | 78.6 | `MP: 6, BP: 2, BS: 2, SP: 2` |
| MAJ | 0.50 | 14 | 0.050121 | 0.472649 | 32.1 | 32.1 | 57.1 | 78.6 | `MP: 8, BS: 3, BP: 1.5, SP: 1.5` |
| MAJ | 0.75 | 14 | 0.050168 | 0.587692 | 35.7 | 35.7 | 57.1 | 71.4 | `MP: 8, BS: 4, BP: 1, SP: 1` |
| MAJ | 1.00 | 13 | 0.078007 | 0.756186 | 34.6 | 34.6 | 61.5 | 69.2 | `MP: 8, BS: 4, BP: 0.5, SP: 0.5` |


**Reading the grid.**
- Without price feedback (`p = 0.0`), disintermediation removes the matcher but not the price: at `d >= 0.75`, `M` inclusion is `0.0%` while `P` stays at `71.4%` (`AND`/`MAJ`) or `100%` (`XOR`). `mean Phi_4` falls to `0.000000` at `d = 1.0` for all three rules, while `mean Phi_max` rises (e.g. `XOR` `0.115111 -> 0.688776`).
- With partial price feedback (`p = 0.5`), `XOR` is dominated by the platform dyad `{M, P}` (`7`–`10` wins per cell for `d <= 0.75`), and at `d = 1.0` the system splits evenly between `{B, S}: 8` and `{M, P}: 8`.
- With full price feedback (`p = 1.0`), `XOR` shows a non-monotonic path: full 4-node integration at `d = 0.0` (`4/4`), platform capture at `d = 0.5`–`0.75` (`{M, P}` wins `10` and `8` of 16; `B = S = 25.0%` and `31.2%`), then full 4-node integration at `d = 1.0` (`16/16`, `1.508465` bits). Direct human contact plus the closed `P <-> M` loop ties all four parties together through `P`.

---

## 3. Noise Sweep (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

Mean clamped `Phi_max` over all 16 states:

| Corner `(d, p)` | Rule | `eps=0.0` | `0.01` | `0.05` | `0.15` | `0.30` | `0.50` | Unreachable states at `eps=0.0` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| (0.0, 0.0) | AND | 0.250000 | 0.392974 | 0.326446 | 0.200598 | 0.083753 | 0.000000 | 14/16 |
| (0.0, 0.0) | XOR | 0.031250 | 0.123162 | 0.115111 | 0.089999 | 0.043308 | 0.000000 | 15/16 |
| (0.0, 0.0) | MAJ | 0.250000 | 0.392974 | 0.326446 | 0.200598 | 0.083753 | 0.000000 | 14/16 |
| (0.0, 1.0) | AND | 0.375000 | 0.508547 | 0.411767 | 0.228433 | 0.079470 | 0.000000 | 14/16 |
| (0.0, 1.0) | XOR | 0.125000 | 0.123175 | 0.115397 | 0.091823 | 0.045245 | 0.000000 | 12/16 |
| (0.0, 1.0) | MAJ | 0.000000 | 0.523049 | 0.381109 | 0.208045 | 0.099207 | 0.000000 | 14/16 |
| (1.0, 0.0) | AND | 0.375000 | 1.024541 | 0.818347 | 0.463355 | 0.174503 | 0.000000 | 14/16 |
| (1.0, 0.0) | XOR | 0.375000 | 0.738899 | 0.688776 | 0.525094 | 0.234729 | 0.000000 | 12/16 |
| (1.0, 0.0) | MAJ | 0.375000 | 1.024541 | 0.818347 | 0.463355 | 0.174503 | 0.000000 | 14/16 |
| (1.0, 1.0) | AND | 0.375000 | 0.713266 | 0.584014 | 0.332586 | 0.118435 | 0.000000 | 14/16 |
| (1.0, 1.0) | XOR | 0.500000 | 1.893336 | 1.508465 | 0.799228 | 0.233102 | 0.000000 | 12/16 |
| (1.0, 1.0) | MAJ | 0.125000 | 0.980471 | 0.756186 | 0.417374 | 0.159829 | 0.000000 | 14/16 |

At `eps = 0.0` the deterministic TPMs make most states unreachable, which pulls the 16-state mean down. A `1%` noise level makes every state reachable, and from there integration decays steadily to `0.0` at `eps = 0.50`.

---

## 4. PyPhi 4.0 Upstream Software-Engineering Audit (H6: 7/9 Reproduced)

All probes ran against unmodified PyPhi `b78d0e342` (77 files, SHA-256 unchanged).

| # | Defect | Verified Location | Result |
|---:|---|---|---|
| 1 | Negative raw `sia.phi` | `pyphi/new_big_phi/__init__.py:297-413` | **Reproduced:** `1,630 / 16,743` sweep calls negative, min `-4.158639` bits. |
| 2 | Node-relabeling raw `sia.phi` asymmetry | `pyphi/new_big_phi/__init__.py:297-413` | **Reproduced:** `217 / 4,224` C2 paired calls asymmetric, max `1.757669` bits (`0` clamped). Twin swap `B <-> S`: `106/2,112`, max `1.757669`; reversal: `111/2,112`, max `1.287972`. |
| 3 | `ExplicitTPM.infer_cm()` clean round-trip false edges | `pyphi/tpm.py:478-488` | **Not reproduced** on exact TPMs (`0/45` mutated). |
| 4 | `Network(tpm, cm=None)` slowdown & drift | `pyphi/network.py:58-75` | **Not reproduced** on `(0.0, 0.0, XOR, 0.05)`: inferred `cm` is fully connected (`8 -> 16` edges), but `0.82x` time (`1.1635 s -> 0.9494 s`) and `0.0`-bit raw `sia.phi` drift. |
| 5 | `1e-9` ghost-edge sensitivity in `infer_cm()` | `pyphi/tpm.py:478-488` | **Reproduced:** adding `1e-9` to `tpm[0, 0]` added `+2` false edges (`8 -> 10`); 4-state `sia()` time ratio `1.06x`. |
| 6 | `maximal_complex()` `NullPhiStructure` type mismatch | `pyphi/new_big_phi/__init__.py:519-526,578-582` | **Reproduced:** `7/48` states returned `NullPhiStructure`, raising `AttributeError` on `.node_indices` in `7/7` cases; `1/48` reversal flip; `0` singletons. |
| 7 | `ExplicitTPM.conditionally_independent()` crash on 2D SBN TPM | `pyphi/tpm.py:329-343` | **Reproduced:** raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 16x4 state-by-node TPM (the `sbn2sbs()` form succeeds and returns `True`). |
| 8 | `StateUnreachableError` pickle-doubling across `ProcessPoolExecutor` | `pyphi/exceptions.py:13-19` | **Reproduced live:** `58 -> 104` chars (`"The state The state (1, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`), with `163` live unreachable states at `eps = 0.0`. |
| 9 | `_cut_matrices(4, symmetric=True)` asymmetry | `pyphi/partition.py:721-745` (bug at line 739, `triu = tril = combination`) | **Reproduced:** `32 / 63` returned matrices satisfy `M != M.T`. |

---

## 5. Reproduction

```bash
# Fast CI check (~11 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.bipartite_two_sided_platform_n4.study --quick --jobs 2

# Full study (~150 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.bipartite_two_sided_platform_n4.study --jobs 2
```
