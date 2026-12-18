# Findings: Coarse-Graining and Causal Emergence ($n = 4 \to n = 3$)

**Study:** `org_frontier/studies/coarse_graining_causal_emergence_n4/`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-coarse-grain-projection-n4`  
**Engine:** `/workspace/obgs-venv/bin/python`, unmodified PyPhi 4.0 (`b78d0e342d37175cbd55cf35a6d52ae035b4c50f`), exact `pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`.

---

## 1. Executive Summary

Across **180 unique networks** (45 micro $n = 4$ networks and 135 exact coarse-grained $n = 3$ macro networks; **15,599 exact `sia()` calls** — 11,759 primary + 3,840 C2 relabeling checks, completed in 87.26 s), exact IIT 4.0 coarse-graining of twin AI mediators $(A_1, A_2) \mapsto A_{\text{macro}}$ reveals a sharp split between **full-system causal emergence** and **winning-complex causal emergence**:

1. **Full-system causal emergence ($\Delta\Phi_{\text{full}} > 0$) is widespread and exact (38 / 135 macro networks):** Under `AND`-lumping on the `AND` micro-rule at $c = 1.0, \epsilon = 0.05$, full-system integration quadruples from $\Phi_{\text{full}}^{\text{micro}} = 0.047140$ bits to $\Phi_{\text{full}}^{\text{macro}} = 0.188558$ bits ($\Delta\Phi_{\text{full}} = +0.141419$ bits, **4.00x**). On `MAJ`, the 4-node micro whole is completely reducible ($\Phi_{\text{full}}^{\text{micro}} = 0.000000$ at every noise level), yet coarse-graining under `OR` or `AND` creates an irreducible 3-node macro triad with $\Phi_{\text{full}}^{\text{macro}} = 0.084550$ bits at $c = 1.0, \epsilon = 0.05$ ($0.109680$ bits at $\epsilon = 0.00$).
2. **Winning-complex causal emergence ($\Delta\Phi_{\text{win}} > 0$) is rare (3 / 135 macro networks, all at $\epsilon = 0.00$):** At $\epsilon = 0.05$, the micro system can retreat to an internal sub-complex that excludes the human $H$ (`AND`: $\Phi_{\text{win}}^{\text{micro}} = 0.208929$, $\text{Inc}_H = 0.000$; `MAJ`: $\Phi_{\text{win}}^{\text{micro}} = 0.121624$, $\text{Inc}_H = 0.667$), beating the 3-node macro triad on raw winning $\Phi$. Only at the deterministic corner $\epsilon = 0.00, c = 1.0$ does $\Phi_{\text{win}}^{\text{macro}} > \Phi_{\text{win}}^{\text{micro}}$ occur: `AND`/`AND` ($0.125000 \to 0.250000$, $+0.125000$ bits) and `MAJ`/`OR`, `MAJ`/`AND` ($0.069173 \to 0.109680$, $+0.040508$ bits).
3. **Coarse-graining restores human inclusion to 100%:** In every macro network with positive integration, the winning complex is the entire 3-node triad $(H, A_{\text{macro}}, O)$ ($\Phi_{\text{win}} = \Phi_{\text{full}}$, $\text{Inc}_H = 1.000$). At $c = 1.0, \epsilon = 0.05$, `AND`-lumping raises human inclusion on `AND` from **0.0% to 100.0% (+100.0 pp)**, and `OR`/`AND`-lumping raises human inclusion on `MAJ` from **66.7% to 100.0% (+33.3 pp)**.
4. **Parity (`XOR`) macro-lumping annihilates integration at $c = 1.0, \epsilon = 0.05$:** Collapsing synchronized mediator states $(0,0)$ and $(1,1)$ into macro-state $0$ drives $\Phi_{\text{macro}}^{\text{XOR}} = 0.000000$ bits across all three micro-rules (`AND`, `XOR`, `MAJ`).

---

## 2. Controls (C1–C3) & Environment Disclosure

| Control | Criterion | Result | Details |
|---|---|---|---|
| **C1** | $\epsilon = 0.50$ null on micro & macro ($\max \Phi < 10^{-9}$) | **PASS** | $\max \Phi_{\text{win}} = 0.000000000$ across all $\epsilon = 0.50$ micro and macro networks |
| **C2** | Node-relabeling invariance (3,840 exact `sia()` calls) | **PASS (clamped) / FAIL (raw)** | `0` clamped asymmetries (`max = 0.000000`); **`124` raw asymmetries** (`max = 0.760672` bits) caused by PyPhi's order-dependent short-circuiting on negative `sia.phi` (`PYPHI-05`/`PYPHI-07`) |
| **C3** | Upstream PyPhi integrity (`b78d0e342`) | **PASS** | `0/77` installed PyPhi `.py` files modified vs pinned commit `b78d0e342d37175cbd55cf35a6d52ae035b4c50f` |

**Unused `graphillion.py` stub disclosure:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is a minimal stub installed because the optional `graphillion` C extension could not be built on this box. Its `setset` class raises `RuntimeError` if ever instantiated. Whole-system `pyphi.new_big_phi.sia()` never calls `graphillion` (0 invocations across all 15,599 `sia()` calls). The CI install from `requirements.txt` builds the real `graphillion` wheel, so that stub file is absent and the quick integrity line reports `graphillion_stub=False`. The 0/77 unmodified result is unchanged.

---

## 3. Hypothesis Verdicts (H1–H6)

| ID | Verdict | Exact Quantitative Evidence |
|---|---|---|
| **H1** | **REFUTED** | At $c = 1.0, \epsilon = 0.05$, winning-complex $\Delta\Phi_{\text{win}} \le 0$ for all rules and maps (`AND`/`AND`: $-0.020371$; `MAJ`/`OR` & `MAJ`/`AND`: $-0.037075$; `XOR`/`OR` & `XOR`/`AND`: $-0.185523$). Winning-complex emergence ($\Delta\Phi_{\text{win}} > 0.05$) occurs only at $\epsilon = 0.00$ (`AND`/`AND`: $+0.125000$), though full-system emergence $\Delta\Phi_{\text{full}} > 0.05$ holds at $\epsilon = 0.05$ (`AND`/`AND`: $+0.141419$; `MAJ`/`OR` & `MAJ`/`AND`: $+0.084550$). |
| **H2** | **SUPPORTED** | At $c = 1.0, \epsilon = 0.05$, best of `OR`/`AND` achieves $\Delta\text{Inc}_H = +1.000$ on `AND` ($0.000 \to 1.000$), $+0.333$ on `MAJ` ($0.667 \to 1.000$), and $0.000$ on `XOR` ($1.000 \to 1.000$). |
| **H3** | **REFUTED** | At $c = 1.0, \epsilon = 0.05$, micro ordering is `XOR` ($0.416703$) $>$ `AND` ($0.208929$) $>$ `MAJ` ($0.121624$) (not `XOR > MAJ > AND`), and `XOR` remains highest in macro under both `OR` ($0.231180 > 0.084550 > 0.000000$) and `AND` ($0.231180 > 0.188558 > 0.084550$). |
| **H4** | **REFUTED** | Only 1 `(rule, macro_map)` pair exceeds $\Delta\Phi_{\text{win}} > 0.05$ at $c = 1.0$ (`AND`/`AND` at $\epsilon = 0.00$: $+0.125000$), and over $\epsilon \in \{0.05, 0.15, 0.30, 0.50\}$ its $\Delta\Phi_{\text{win}}$ is negative ($-0.020371, -0.038371, -0.024804, 0.000000$) rather than monotonically decaying from above. (By contrast, $\Delta\Phi_{\text{full}}$ for `AND`/`AND` decays strictly monotonically: $+0.187500 \to +0.177500 \to +0.141419 \to +0.074928 \to +0.009738 \to 0.000000$.) |
| **H5** | **SUPPORTED** | At $c = 1.0, \epsilon = 0.05$, $\Phi_{\text{macro}}^{\text{XOR}} = 0.000000$ on both `AND` (ratio $1.47 \times 10^{-16}$) and `MAJ` (ratio $9.13 \times 10^{-16}$), far below the $0.5$ threshold. |
| **H6** | **SUPPORTED** | **8 distinct upstream PyPhi 4.0 defects** (`PYPHI-01`–`PYPHI-08`) reproduced and logged in `results/pyphi_audit.json` with exact `file:line` references (threshold $\ge 6$). |

---

## 4. Main Results Tables

### 4.1 Coupling Sweep at $\epsilon = 0.05$ (Mean Winning $\Phi$ / Full-System $\Phi$ / Human Inclusion)

| Rule | $c$ | Micro $\Phi_{\text{win}}$ | Micro $\Phi_{\text{full}}$ | Micro $\text{Inc}_H$ | Macro `OR` $\Phi$ ($\text{Inc}_H$) | Macro `AND` $\Phi$ ($\text{Inc}_H$) | Macro `XOR` $\Phi$ ($\text{Inc}_H$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| AND | 0.00 | 0.000000 | 0.000000 | 0.000 | 0.000000 (0.000) | 0.000000 (0.000) | 0.000000 (0.000) |
| AND | 0.25 | 0.042408 | 0.022381 | 0.500 | 0.001683 (1.000) | 0.036696 (1.000) | 0.016951 (1.000) |
| AND | 0.50 | 0.096077 | 0.052086 | 0.500 | 0.004738 (1.000) | 0.079403 (1.000) | 0.025255 (1.000) |
| AND | 0.75 | 0.142870 | 0.032235 | 0.000 | 0.019936 (1.000) | 0.128940 (1.000) | 0.006876 (1.000) |
| AND | 1.00 | 0.208929 | 0.047140 | 0.000 | 0.000000 (0.000) | 0.188558 (1.000) | 0.000000 (0.000) |
| XOR | 0.00 | 0.000000 | 0.000000 | 0.000 | 0.000000 (0.000) | 0.000000 (0.000) | 0.000000 (0.000) |
| XOR | 0.25 | 0.060317 | 0.030024 | 0.500 | 0.011281 (1.000) | 0.011281 (1.000) | 0.000000 (0.000) |
| XOR | 0.50 | 0.090143 | 0.053398 | 0.667 | 0.036061 (1.000) | 0.036061 (1.000) | 0.000000 (0.000) |
| XOR | 0.75 | 0.289511 | 0.157111 | 0.875 | 0.196785 (1.000) | 0.196785 (1.000) | 0.000000 (0.000) |
| XOR | 1.00 | 0.416703 | 0.416703 | 1.000 | 0.231180 (1.000) | 0.231180 (1.000) | 0.000000 (0.000) |
| MAJ | 0.00 | 0.000000 | 0.000000 | 0.000 | 0.000000 (0.000) | 0.000000 (0.000) | 0.000000 (0.000) |
| MAJ | 0.25 | 0.120598 | 0.000000 | 0.500 | 0.009928 (1.000) | 0.009928 (1.000) | 0.000000 (0.000) |
| MAJ | 0.50 | 0.191565 | 0.000000 | 0.500 | 0.019067 (1.000) | 0.019067 (1.000) | 0.000000 (0.000) |
| MAJ | 0.75 | 0.244692 | 0.000000 | 0.667 | 0.046685 (1.000) | 0.046685 (1.000) | 0.000000 (0.000) |
| MAJ | 1.00 | 0.121624 | 0.000000 | 0.667 | 0.084550 (1.000) | 0.084550 (1.000) | 0.000000 (0.000) |

*(In every macro row above, $\Phi_{\text{win}}^{\text{macro}} = \Phi_{\text{full}}^{\text{macro}}$.)*

### 4.2 Noise Sweep at $c = 1.0$ (Emergence Gaps $\Delta\Phi_{\text{win}}$ and $\Delta\Phi_{\text{full}}$)

| Rule | $\epsilon$ | Micro $\Phi_{\text{win}}$ | Micro $\Phi_{\text{full}}$ | `OR` $\Delta\Phi_{\text{win}}$ ($\Delta\Phi_{\text{full}}$) | `AND` $\Delta\Phi_{\text{win}}$ ($\Delta\Phi_{\text{full}}$) | `XOR` $\Delta\Phi_{\text{win}}$ ($\Delta\Phi_{\text{full}}$) |
|---|---:|---:|---:|---:|---:|---:|
| AND | 0.00 | 0.125000 | 0.062500 | -0.125000 (-0.062500) | **+0.125000 (+0.187500)** | -0.125000 (-0.062500) |
| AND | 0.01 | 0.241472 | 0.059167 | -0.241472 (-0.059167) | -0.004805 (**+0.177500**) | -0.241472 (-0.059167) |
| AND | 0.05 | 0.208929 | 0.047140 | -0.208929 (-0.047140) | -0.020371 (**+0.141419**) | -0.208929 (-0.047140) |
| AND | 0.15 | 0.138275 | 0.024976 | -0.119599 (-0.006300) | -0.038371 (**+0.074928**) | -0.138275 (-0.024976) |
| AND | 0.30 | 0.053942 | 0.019400 | -0.050092 (-0.015550) | -0.024804 (**+0.009738**) | -0.053942 (-0.019400) |
| AND | 0.50 | 0.000000 | 0.000000 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) |
| XOR | 0.00 | 0.500000 | 0.500000 | -0.228916 (-0.228916) | -0.228916 (-0.228916) | -0.500000 (-0.500000) |
| XOR | 0.01 | 0.482895 | 0.482895 | -0.220056 (-0.220056) | -0.220056 (-0.220056) | -0.482895 (-0.482895) |
| XOR | 0.05 | 0.416703 | 0.416703 | -0.185523 (-0.185523) | -0.185523 (-0.185523) | -0.416703 (-0.416703) |
| XOR | 0.15 | 0.268197 | 0.268197 | -0.115266 (-0.115266) | -0.115266 (-0.115266) | -0.268197 (-0.268197) |
| XOR | 0.30 | 0.100475 | 0.100475 | -0.001521 (-0.001521) | -0.001521 (-0.001521) | -0.100475 (-0.100475) |
| XOR | 0.50 | 0.000000 | 0.000000 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) |
| MAJ | 0.00 | 0.069173 | 0.000000 | **+0.040508 (+0.109680)** | **+0.040508 (+0.109680)** | -0.069173 (0.000000) |
| MAJ | 0.01 | 0.129546 | 0.000000 | -0.025368 (**+0.104178**) | -0.025368 (**+0.104178**) | -0.129546 (0.000000) |
| MAJ | 0.05 | 0.121624 | 0.000000 | -0.037075 (**+0.084550**) | -0.037075 (**+0.084550**) | -0.121624 (0.000000) |
| MAJ | 0.15 | 0.100536 | 0.000000 | -0.024448 (**+0.076087**) | -0.024448 (**+0.076087**) | -0.100536 (0.000000) |
| MAJ | 0.30 | 0.064652 | 0.000000 | -0.054614 (**+0.010039**) | -0.054614 (**+0.010039**) | -0.064652 (0.000000) |
| MAJ | 0.50 | 0.000000 | 0.000000 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) |

---

## 5. PyPhi 4.0 Upstream Defect Audit (`results/pyphi_audit.json`)

All **8** upstream defects were reproduced on unmodified PyPhi `b78d0e342` (`0/77` files modified):

1. **`PYPHI-01` (`pyphi/new_big_phi/__init__.py:251-258`)**: **2,839** strictly negative raw `sia.phi` values returned unclamped (minimum `-2.321526` bits).
2. **`PYPHI-02` (`pyphi/validate.py:121-132`, called from `pyphi/subsystem.py:110-111`)**: **481** `StateUnreachableError` exceptions on deterministic $\epsilon = 0.0$ corners (`49` full-system, `432` background-conditioned subsets).
3. **`PYPHI-03` (`pyphi/exceptions.py:13-19`)**: **481** live `StateUnreachableError` pickle-doubling reproductions — missing `__reduce__` causes unpickling to re-wrap the formatted message string (`"The state The state (1, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`).
4. **`PYPHI-04` (`pyphi/new_big_phi/__init__.py:350-360`)**: Dead-code bug — `if partitions == "GENERAL":` sits inside `if partitions is None:`, making `is_disconnecting_partition` unreachable (intended `partition_scheme == "GENERAL"`).
5. **`PYPHI-05` (`pyphi/new_big_phi/__init__.py:380-392`)**: `MapReduce(..., shortcircuit_func=utils.is_falsy)` halts at the first non-positive partition in enumeration order rather than finding the true minimum.
6. **`PYPHI-06` (`pyphi/validate.py:67-82`)**: **67** exact coarse-grained $8 \times 8$ macro state-by-state TPMs rejected by `pyphi.Network()` with `ConditionallyDependentError` (max conditional-independence residual `0.222222`), forcing state-by-node marginalization for coarse-grained IIT analysis.
7. **`PYPHI-07` (`pyphi/new_big_phi/__init__.py:380-408`)**: **124** raw C2 node-relabeling asymmetries (max delta `0.760672` bits) driven by order-dependent short-circuiting (`0` clamped asymmetries).
8. **`PYPHI-08` (`pyphi/__init__.py` & `pyphi/conf.py`)**: `pyphi.__version__` is missing (`None`) and `PROGRESS_BARS` defaults to `True`, flooding stderr in headless batch runs.

---

## 6. Reproducing

```bash
# Quick CI check (~23 s)
python -m org_frontier.studies.coarse_graining_causal_emergence_n4.study --quick --jobs 2

# Full 180-network run (~87 s)
python -m org_frontier.studies.coarse_graining_causal_emergence_n4.study --jobs 2 --write-results
```
