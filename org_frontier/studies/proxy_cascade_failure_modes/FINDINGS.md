# Findings — Proxy & Cascade Failure Modes and Cut-Aware Rescue (O06)

**Verdict: PARTIAL WIN (H2, H3, H4, H6a, H6b SUPPORTED; H1, H5, H6c/H6 REFUTED).**
Adding 8 zero-PyPhi directional-cut structural features (`CUT_FEATURES`) to the Probe-131 random forest cuts the always-cheap miss rate by more than half on both unconstrained benchmarks ($n=4$: **7.5% → 3.3%**, FN|tri **10.1% → 4.7%**; $n=5$: **9.0% → 3.6%**, FN|tri **24.7% → 8.2%**) and drives post-$B=10\%$ margin-cascade triadic false negatives to **0.0%** on both benchmarks ($n=4$: **3.2% → 0.5%** miss, **0/297** FN; $n=5$: **4.6% → 0.6%** miss, **0/85** FN). Three pre-registered hypotheses were refuted — each revealing a sharper mechanism than we predicted:

1. **H1 refuted:** False positives are not separated from true positives by binary topology (`dir_min_cut == 1` holds for 100.0% of FPs and 96.6% of TPs, Fisher $p = 0.241$; `eff_sc_reach == 0` is 0/45). The true failure mode is **continuous directional-cut weakness**: FPs have mean `max_state_min_dircut_tv = 0.128` vs `0.383` for TPs ($n=4$) and `0.156` vs `0.355` ($n=5$). Over half of all strongly-connected dyads (57/103 on P1; 24/44 on P2) have `max_state_min_dircut_tv == 0.0`, and across all **2,200 forms**, `max_state_min_dircut_tv == 0.0` implied exact $\Phi = 0$ in **1,529/1,529 (100.0%)** cases.
2. **H5 refuted (upward):** The single zero-PyPhi feature `max_state_min_dircut_tv` alone reached **AUC = 0.9767** on P1 ($n=4$), **0.9814** on P2 ($n=5$), and **0.9836** on P4 (mixed $k \in \{1,2,3\}$), outperforming the entire 10-feature Probe-131 RF on P2 (0.9628) and P4 (0.9771). Because the single proxy was so strong, the combined `BASE + CUT` RF (0.9953 on P1) beat it by **+0.0185 AUC**, below our 0.030 gap bar.
3. **H6 refuted by 0.0010 AUC on H6c:** Train-on-P1 transfer strongly supported H6a ($n=4$ held-out: miss **8.7% → 5.7%**, cascade@10% **5.0% → 1.7%**) and H6b (out-of-family $n=4$ mixed $k \in \{1,2,3\}$: miss **6.4% → 3.2%**, cascade@10% **2.0% → 0.0%**). On cross-size transfer to fresh $n=5$ (P5, N=150), `BASE + CUT` lifted AUC **0.9565 → 0.9855 (+0.0290 vs 0.0300 bar)**, cut always-cheap miss **9.3% → 5.3%**, and collapsed $B=10\%$ cascade miss from **9.3% → 1.3%**.

In-silico; binary Boolean coordination forms; exact IIT-4.0 $\Phi_{\text{MIP}}$ via PyPhi `1.2.1.dev1470+gb78d0e342` (with stub `graphillion` disclosed; `graphillion` is unused by `new_big_phi.sia`). Hypotheses fixed in `hypotheses.md` before computing.

---

## Panels and instrument control

- **C1** ($n=3$ conjunctive triad): `triadic`, $\Phi = 2.000000$ — **PASS**.
- **C2** (live PyPhi spot-checks against saved fresh CSVs): `P3_n4_k2_holdout[0]` ($\Phi = 0.830075$, triadic) and `P4_n4_k123_oof[0]` ($\Phi = 0.000000$, dyadic) — **PASS**.
- Deterministic reconstruction of P1 (N=1000, seed 40) and P2 (N=500, seed 50) matched all 10 cached `BASE_FEATURES` on 100% of rows.
- 700 fresh forms (P3: 300, P4: 250, P5: 150) evaluated live with exact IIT-4.0 PyPhi (`--jobs 2`, 0 warnings).

---

## In-panel 5-fold CV and $B=10\%$ margin cascade

| Panel | N | Triadic | BASE miss | BASE FN\|tri | BASE AUC | BASE casc@10% (FN\|tri) | CUT miss | CUT FN\|tri | CUT AUC | CUT casc@10% (FN\|tri) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P1 (`n4_bench`) | 1000 | 297 (29.7%) | 7.5% | 10.1% | 0.9808 | 3.2% (3.7%) | **3.3%** | **4.7%** | **0.9953** | **0.5% (0.0%)** |
| P2 (`n5_bench`) | 500 | 85 (17.0%) | 9.0% | 24.7% | 0.9628 | 4.6% (10.6%) | **3.6%** | **8.2%** | **0.9901** | **0.6% (0.0%)** |
| P3 (`n4_k2_holdout`) | 300 | 98 (32.7%) | 10.3% | 16.3% | 0.9712 | 5.7% (9.2%) | **6.3%** | **5.1%** | **0.9790** | **4.0% (3.1%)** |
| P4 (`n4_k123_oof`) | 250 | 62 (24.8%) | 8.0% | 11.3% | 0.9771 | 2.8% (0.0%) | **2.0%** | **1.6%** | **0.9985** | **0.0% (0.0%)** |
| P5 (`n5_k2_holdout`) | 150 | 28 (18.7%) | 12.0% | 32.1% | 0.9454 | 6.0% (17.9%) | **6.7%** | **14.3%** | **0.9794** | **2.0% (3.6%)** |

Compared with the earlier honest null in `fn_tail_feature_redesign` (local fragility + algebraic table features: P1 miss 7.5% → 7.1%, FN|tri 10.1% → 9.8%; P2 FN|tri 24.7% → 25.9%), directional-cut features directly target the bipartition structure of $\Phi_{\text{MIP}}$ and close over half of the residual before spending a single exact-Φ call.

---

## Out-of-sample, out-of-family, and cross-size transfer (trained on P1)

| Train → Test | BASE miss | BASE FN\|tri | BASE AUC | BASE casc@10% | CUT miss | CUT FN\|tri | CUT AUC | CUT casc@10% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P1 → P3 (fresh $n=4, k=2$, N=300) | 8.7% | 11.2% | 0.9700 | 5.0% | **5.7%** | **9.2%** | **0.9878** | **1.7%** |
| P1 → P4 (fresh $n=4, k\in\{1,2,3\}$, N=250) | 6.4% | 6.5% | 0.9789 | 2.0% | **3.2%** | **3.2%** | **0.9975** | **0.0%** |
| P1 → P5 (fresh $n=5, k=2$, N=150) | 9.3% | 0.0% | 0.9565 | 9.3% | **5.3%** | **0.0%** | **0.9855** | **1.3%** |

Notice that under `BASE`, cross-size transfer ($n=4 \to n=5$) at $B=10\%$ cascade fails to reduce misses at all (stuck at 9.3%), because Probe-131's uncalibrated size-dependent features put confident false positives outside the margin band. Adding `CUT_FEATURES` restores cross-size margin calibration and drops $B=10\%$ cascade miss to **1.3%** (2/150).

---

## Failure-mode anatomy and top features

On P1 (`BASE`), all 45 pre-cascade FPs and all 21 post-cascade@10% FPs have `strongly_connected == 1`, `dir_min_cut == 1`, and `eff_sc_reach == 1` — indistinguishable from true positives by binary graph connectivity. What separates them is **continuous directional-cut strength**:

| Slice (P1, BASE) | n | `strongly_connected=1` | `dir_min_cut=1` | mean `max_state_min_dircut_tv` |
| --- | ---: | ---: | ---: | ---: |
| Pre-cascade FP | 45 | 45 | 45 | **0.128** |
| Pre-cascade TP | 267 | 267 | 258 | **0.383** |
| Pre-cascade FN | 30 | 30 | 29 | **0.325** |
| Post-cascade@10% FP | 21 | 21 | 21 | **0.155** |
| Post-cascade@10% FN | 11 | 11 | 11 | **0.295** |

Top RF feature importances on P1 (`BASE + CUT`): `frac_jac_sc_reach` (0.2525), `max_state_min_dircut_tv` (0.2121), `min_dircut_tv_mean` (0.1255), `eff_sc_reach` (0.0828), `dir_min_cut` (0.0658).

Single zero-PyPhi feature AUCs on P1 / P2 / P4:
- `max_state_min_dircut_tv`: **0.9767** / **0.9814** / **0.9836**
- `min_dircut_tv_mean`: 0.9624 / 0.9710 / **0.9883**
- `dir_min_cut`: 0.9278 / 0.9476 / 0.9640
- `min_bipart_ei`: 0.8990 / 0.8755 / 0.8867

---

## Hypothesis tally

| Hypothesis | Verdict | Observed |
| --- | --- | --- |
| H1 (FP bottleneck/eff_sc=0 ≥70% & Fisher p<0.01) | **REFUTED** | 100.0% (45/45) vs TP 96.6% (258/267), $p = 0.241$ |
| H2 (P1 BASE+CUT miss ≤5.5% & FN\|tri ≤7.6%) | **SUPPORTED** | miss 3.3%, FN\|tri 4.7% |
| H3 (P2 BASE+CUT miss ≤7.0% & FN\|tri ≤19.7%) | **SUPPORTED** | miss 3.6%, FN\|tri 8.2% |
| H4 (casc@10% P1 miss ≤2.0% & P2 FN\|tri ≤7.5%) | **SUPPORTED** | P1 0.5%, P2 FN\|tri 0.0% |
| H5 (single TV AUC ≥0.85 & RF gap ≥0.03) | **REFUTED** | TV 0.9767, RF 0.9953, gap +0.0185 |
| H6a (P1→P3 miss drop ≥1.5 pp) | **SUPPORTED** | −3.00 pp (8.7% → 5.7%) |
| H6b (P1→P4 miss drop ≥2.0 pp & casc@10% ≤4.0%) | **SUPPORTED** | −3.20 pp (6.4% → 3.2%), casc@10% 0.0% |
| H6c (P1→P5 AUC lift ≥0.03 & casc@10% ≤6.0%) | **REFUTED** | AUC lift +0.0290, casc@10% 1.3% |
| H6 (all of H6a, H6b, H6c) | **REFUTED** | H6a S, H6b S, H6c R (missed by 0.0010 AUC) |

**TALLY:** `H1:R H2:S H3:S H4:S H5:R H6:R`

---

## PyPhi upstream audit (standing rule)

1. **Bug (dead code → silent wrong answer `phi = 0.0`) in `pyphi/new_big_phi/__init__.py:352`:** Inside `if partitions is None:` (line 350), line 352 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. Because `partitions` is always `None` there, `is_disconnecting_partition` is never attached, non-disconnecting partitions (including the all-zeros no-op cut) leak into the partition stream, and `sia(sub, partition_scheme="GENERAL")` returns `phi = 0.0` on genuinely integrated systems (verified on the canonical 3-node conjunctive triad at state `(1,1,1)`: returns `0.0` with `is_strong_after_cut = True` instead of `2.0`).
2. **Performance PR candidate in `pyphi/new_big_phi/__init__.py:372-392`:** Across 2,200 forms, 113 strongly-connected dyads bypassed line 330's `connectivity.is_strong` check yet had an exact zero-TV directional cut (`max_state_min_dircut_tv == 0.0`). Across the 700 fresh forms, PyPhi spent 13.96s on these zero-effect-cut forms (9.87s on 7 $n=5$ forms, 1.41s/form). Evaluating or short-circuiting zero-effect directional cuts first would trigger `shortcircuit_func=utils.is_falsy` immediately with zero approximation.

---

## Reproduce

```bash
python org_frontier/studies/proxy_cascade_failure_modes/study.py
```
