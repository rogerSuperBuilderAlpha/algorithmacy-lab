# ergodic_n4_length3_partials — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1483.
Hypotheses: [`hypotheses.md`](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`, about a minute; no timing
is printed).

## Controls (all PASS)

Gate; CSV counts (877 / 2,110 / 1,800 / 993); attractor count and basin entropy recomputed from spec equal the CSV; P2 + L3 = cycles; no duplicate specs;
#1483's per-seed within-F4 ρ(Φ, L3) reproduced as M0 (71 +0.1070, 89 +0.0559, 107 +0.0833, 131 +0.0617). Design as #1483: 13 F4 levels with ≥ 100 forms;
(seed, F4) cells with ≥ 30 forms (seed 71, 11 cells / 799 forms; 89, 13 / 2,029; 107, 13 / 1,730; 131, 11 / 917).

## Per-seed partial ρ(Φ, length-≥3 cycles) within F4 (95% bootstrap intervals, 2,000 within-cell resamples, numpy seed 11)

| Model (controls) | Seed 71 | Seed 89 | Seed 107 | Seed 131 |
|---|---|---|---|---|
| M0 none | +0.1070 [+0.0263, +0.1816] | +0.0559 [+0.0059, +0.1038] | +0.0833 [+0.0296, +0.1343] | +0.0617 [−0.0104, +0.1316] |
| M1 K | +0.1047 [+0.0239, +0.1804] | +0.0489 [−0.0008, +0.0978] | +0.0774 [+0.0228, +0.1294] | +0.0567 [−0.0185, +0.1250] |
| M2 basin entropy H | +0.1063 [+0.0261, +0.1810] | +0.0513 [+0.0010, +0.0985] | +0.0792 [+0.0257, +0.1320] | +0.0606 [−0.0139, +0.1310] |
| M3 K + H | +0.1099 [+0.0296, +0.1882] | +0.0592 [+0.0082, +0.1088] | +0.0842 [+0.0284, +0.1351] | +0.0558 [−0.0220, +0.1275] |
| M4 K + H + F9 | +0.0869 [+0.0043, +0.1670] | +0.0253 [−0.0259, +0.0733] | +0.0566 [+0.0009, +0.1074] | +0.0388 [−0.0386, +0.1105] |
| M5 K + H + P2 | +0.1010 [+0.0195, +0.1807] | +0.0414 [−0.0100, +0.0925] | +0.0846 [+0.0278, +0.1370] | +0.0884 [+0.0043, +0.1630] |

## Fixed-effects meta-analysis across the four seeds

| Model | Meta partial ρ [95% CI] | Retention vs M0 | Cochran Q p | Drop vs M0 [95% CI] | Calls |
|---|---|---|---|---|---|
| M0 none | +0.0732 [+0.0431, +0.1033] | 1.000 | 0.7019 | — | — |
| M1 K | +0.0677 [+0.0374, +0.0979] | 0.924 | 0.6568 | +0.0058 [+0.0002, +0.0113] | RETAINED, SHRINKS |
| M2 H | +0.0700 [+0.0398, +0.1002] | 0.956 | 0.6726 | +0.0033 [−0.0017, +0.0082] | RETAINED, NO_SHRINK |
| M3 K + H | +0.0742 [+0.0438, +0.1046] | 1.014 | 0.6858 | −0.0012 [−0.0092, +0.0069] | RETAINED, NO_SHRINK |
| M4 K + H + F9 | +0.0464 [+0.0159, +0.0769] | 0.634 | 0.6102 | +0.0267 [+0.0148, +0.0386] | RETAINED, SHRINKS |
| M5 K + H + P2 | +0.0715 [+0.0403, +0.1026] | 0.977 | 0.5201 | +0.0017 [−0.0164, +0.0198] | RETAINED, NO_SHRINK |

Presence check: meta ρ(Φ, has any cycle of length ≥ 3) = +0.0653 [+0.0350, +0.0956], ratio to ρ(Φ, L3) 0.892 → MIXED (just under the 0.9 bar for PRESENCE_DRIVEN).

## Reading

- **The attractor count and basin entropy do not carry the link.** Controlling for K, basin entropy or both leaves 92–101% of the within-F4 link (+0.068 to +0.074 against
  +0.073). The only detectable drop from K alone is +0.0058 [+0.0002, +0.0113] — real by the pre-registered rule, but under 8% of the link. Controlling for the length-2
  cycles as well changes nothing (+0.0715).
- **F9 (number of negative mutual pairs) carries part of it.** Adding F9 to K and H removes +0.0267 [+0.0148, +0.0386], about 37% of the link; the partial falls to
  +0.0464 [+0.0159, +0.0769], still above 0 in the meta-analysis, but it is below 0 in seed 89 (+0.0253, interval includes 0) and no longer separable in seed 131. F9 was an
  extra control not tied to K or H, so this shows that part of Φ's link to long cycles is shared with the negative-loop structure of the rules, not that F9 causes it.
- **Presence versus count:** a yes/no indicator for "has a long cycle" carries 89% of the link (+0.0653 against +0.0732), so most of it is about whether a form has any
  long cycle at all, with a small extra from having more of them.
- **Seeds agree** in every model (Cochran Q p between 0.52 and 0.69).
- **Interpretation caveat.** K counts attractors including the long cycles, so controlling for K removes part of L3 mechanically. The calls describe how much of the link is
  shared with each feature, not a causal path.

## Hypotheses

H1 FALSE (K control is RETAINED, 92%); H2 TRUE; H3 FALSE (K + H is RETAINED, 101%); H4 TRUE; H5 FALSE (F9 moves the partial by 0.0278, not under 0.01); H6 TRUE (Q p 0.69);
H7 FALSE (0.892 is MIXED); H8 TRUE (SHRINKS, by a small amount). **4 of 8 true.** Predictions that missed: K and K + H were predicted to cut the link to about +0.03 and +0.025;
they leave it at +0.068 and +0.074.

## Caveats

Four random-form streams, four-node 3-input family only; seed 131 is short of its 1,500 target (completion deferred). Partial correlations are rank-based and
within (seed, F4) cells; F4 levels are those with ≥ 100 forms in the pool. PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ, attractor count and basin entropy are read from the committed CSVs; only the gate (two PyPhi calls) runs. Cycle lengths, F4 and F9 are recomputed from each spec by the deterministic transition map.
