# ergodic_n4_f9_parts — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1487. Hypotheses:
[`hypotheses.md`](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`, a couple of minutes; no timing printed).
Statistic, design and bootstrap as #1487 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds).

## Controls (all PASS)

Gate; CSV counts; attractor count and basin entropy recomputed from spec equal the CSV; P2 + L3 = C1; F8 = PMP + MMP + F9 + XMP for every form; F9 recomputation equals
#1487's; no duplicate specs; #1487's per-seed M0, M3, M4 reproduced exactly (e.g. M4: +0.0869, +0.0253, +0.0566, +0.0388). Meta M0 +0.0732 [+0.0431, +0.1033];
M3 (K + H) +0.0742 [+0.0438, +0.1046]; M4 (K + H + F9) +0.0464 [+0.0159, +0.0769].

## 1. What inside F9 carries the link? (outcome L3; drop vs M3 = K + H, meta [95% CI])

| Added control | Meta partial | Drop vs M3 | Call |
|---|---|---|---|
| F9 (negative mutual pairs: one + edge, one − edge) | +0.0464 | **+0.0278 [+0.0187, +0.0368]** (37%) | CARRIES |
| PMP (both edges +) | +0.0843 | −0.0093 [−0.0149, −0.0037] | NOT_CARRY |
| MMP (both edges −) | +0.0886 | −0.0134 [−0.0196, −0.0071] | NOT_CARRY |
| XMP (a mixed edge) | +0.0658 | +0.0077 [−0.0022, +0.0177] | NOT_CARRY |
| F8 (all mutual pairs) | +0.0745 | +0.0004 [−0.0045, +0.0054] | NOT_CARRY |
| All four types (PMP, MMP, XMP, F9) | +0.0672 | +0.0071 [−0.0080, +0.0222] | NOT_CARRY |
| Signed edge counts (EPOS, ENEG, EMIX) | +0.0582 | +0.0161 [+0.0019, +0.0304] (22%) | CARRIES |
| Six pair indicators N_ij | +0.0442 | +0.0304 [+0.0178, +0.0430] | CARRIES |
| Six pair indicators beyond F9 (drop vs M4) | — | +0.0019 [−0.0070, +0.0108] | COUNT_ONLY |

**Within-F4 correlations (meta):** ρ(Φ, F9) = +0.1038 [+0.0735, +0.1342]; ρ(F9, L3) = +0.2291 [+0.2007, +0.2575]. By type: ρ(Φ, PMP) +0.0836, ρ(PMP, L3) −0.1134;
ρ(Φ, MMP) +0.1009, ρ(MMP, L3) −0.1346; ρ(Φ, XMP) −0.2905, ρ(XMP, L3) −0.0347 (all eight 95% intervals exclude 0).

**Reading.** F9 carries the part because it is the one kind of mutual pair that rises with Φ **and** with long cycles: a negative two-node loop (one node switches the
other on, the other switches it off) is the loop type that can keep a system moving. Mutual pairs of the same sign (PMP, MMP) also rise with Φ but go **against** long cycles
(−0.11, −0.13), so controlling for them makes the Φ link larger, not smaller; that is why the "all four types" model removes only +0.0071, much less than F9 alone. By the
pre-registered rule the dominance call is **F9_DOMINANT** (ratio 3.9, well above 0.75), but the ratio is above 1 because the other types push the other way, not because F9
absorbs everything. Which node pair carries a negative loop does not matter beyond how many there are (COUNT_ONLY).

## 2. Does F9 also carry Φ's link to all cycles? (outcome C1; drop C3 − C4)

| Model | Meta partial ρ(Φ, all cycles) |
|---|---|
| none (C0) | +0.0589 [+0.0286, +0.0892] |
| K + H (C3) | +0.0557 [+0.0244, +0.0870] |
| K + H + F9 (C4) | +0.0399 [+0.0085, +0.0713] |

Drop from F9 **+0.0152 [+0.0085, +0.0219]**, 27% of C3: **CARRIES**, a smaller share than for long cycles (37%). For length-2 cycles (descriptive) the link is already about
zero: P0 −0.0119, P3 −0.0256, P4 −0.0077 [−0.0381, +0.0227] (drop −0.0176; F9 raises the length-2 partial).

## 3. F2, F3 and F7 against the remaining +0.046 (outcome L3; drop vs M4)

| Added to M4 | Meta partial | Drop vs M4 | Call |
|---|---|---|---|
| F2 (n_canalizing) | +0.0452 | +0.0011 [−0.0050, +0.0072] | NOT_CARRY |
| F3 (bias) | +0.0407 | +0.0048 [−0.0085, +0.0182] | NOT_CARRY |
| F7 (n_unate) | +0.0478 | −0.0018 [−0.0076, +0.0041] | NOT_CARRY |
| All three (B4) | **+0.0397 [+0.0085, +0.0709]** | +0.0056 [−0.0096, +0.0209] | REMAINS |

None of the three takes up the remainder; a link of +0.0397 stays after K, H, F9, F2, F3 and F7.

## Hypotheses

H1 TRUE; H2 TRUE; H3 TRUE; H4 TRUE (see caveat on dominance); H5 TRUE; H6 TRUE; H7 TRUE; H8 TRUE; H9 TRUE; H10 TRUE. **10 of 10 true.** Predictions that missed in size:
the all-four-types drop was predicted +0.03 to +0.035 and came out +0.0071; the signed edge counts were predicted about +0.02 (got +0.0161); F9's drop for all cycles was
predicted +0.02 (got +0.0152).

## Caveats

Four random-form streams, four-node 3-input family only; seed 131 is short of its 1,500 target (completion deferred). F9, PMP, MMP and XMP are counts out of six node pairs and are
correlated with one another, so the control models share variation; these are partial correlations, not causal paths, and K counts attractors including the long cycles (#1487
caveat). The pre-registered F9_DOMINANT label depends on a ratio whose denominator is small (+0.0071). PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Cycle lengths, F4, F9 and the other structural features are recomputed from each spec by the deterministic transition map.
