# ergodic_n4_power_seed89 — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131, copied unchanged from #1477
(5,780 triadic forms). Hypotheses: [`hypotheses.md`](hypotheses.md), committed before any code. All numbers below are from
`results/analyze_output.txt` (`--quick`, about 45 s).

## Controls (all PASS)

Gate; CSV counts (triadic 877 / 2,110 / 1,800 / 993, pooled 5,780); attractor count and basin entropy recomputed from spec equal the CSV,
count − cycles = fixed points, and P2 + L3 = cycles, for all 5,780 triadic forms; no duplicate specs across the four seeds; #1477's per-seed
within-F4 ρ(Φ, cycles) reproduced (71 +0.0865, 89 +0.0229, 107 +0.0615).

## (1) Power for (e)

Four-seed pool: 5,780 triadic forms; common set 5,471 forms in 37 (F4, F9) cells with ≥ 30 (15 F4 strata); (e) Δ = F4-alone − none
= **+0.0405 [+0.0208, +0.0600]** (none +0.0377, F4-alone +0.0782), bootstrap SE 0.0099. On the pooled data the masking effect is separable
from 0.

| δ | Analysis forms needed for 80% power (normal approximation) | Multiple of current 5,471 | Total triadic forms needed | Subsampling check: smallest fraction with power ≥ 0.80 | Call |
|---|---|---|---|---|---|
| Pooled point +0.0405 | 2,565 | 0.47× | 2,710 | 0.4 (about 2,188 analysis forms) | POWER_OK |
| #1469's +0.0471 | 1,896 | 0.35× | 2,003 | 0.3 (about 1,641 analysis forms) | POWER_OK |

Subsampling power by fraction (pooled point): 0.2: 0.57, 0.3: 0.75, 0.4: 0.90, 0.5: 0.99, 0.6–0.9: 1.00, 1.0: 0.98. At δ = 0.0471:
0.2: 0.70, 0.3: 0.87, 0.4: 0.97, 0.5–1.0: 1.00.

**Reading.** The pooled sample is already large enough for (e): about 2,600 analysis forms would give 80% power at the pooled estimate, and
about 1,900 at +0.0471, against 5,471 available. The earlier UNRESOLVED calls came from small fresh samples (seed 107: 1,566 forms in the
common set; seed 131: 612), not from a vanishing effect. Caveat: the pooled estimate uses the same data that estimate the SE, so the required n
inherits the uncertainty of Δ (+0.0208 to +0.0600); at the lower end of that interval the required n would be larger.

## (2) Why seed 89 is lower

Gap G = mean(+0.0865, +0.0615) − (+0.0229) = **+0.0511**.

| Candidate | Result | Call |
|---|---|---|
| E1 F4-level distribution | own-weighted gap +0.0438, common-weighted gap +0.0457, share explained −0.042 (11 common F4 levels) | NOT |
| E2 range restriction | SD Φ ratio 1.0039; SD cycles ratio 1.0029 (SDs Φ 0.5459/0.5373/0.5245; cycles 0.6146/0.6281/0.6380 for 71/89/107) | NOT_RESTRICTED |
| E3 cycle-length mix | within-F4 ρ(Φ, P2): −0.0182 / −0.0370 / −0.0176 (gap +0.0191); ρ(Φ, L3): +0.1070 / +0.0559 / +0.0831 (gap +0.0392); share of cycles of length ≥ 3: 0.6551/0.6420/0.6201 | UNCLEAR |
| E4 triadic/dyadic composition | triadic share 0.8976 / 0.9134 / 0.9217 / 0.9194 (71/89/107/131); spread 0.0240 | SIMILAR |
| E5 sampling noise | permutation of seed labels, 2,000 permutations: T_obs +0.0511, 133 permutations ≥ T_obs, p = 0.0670 | NOISE_CONSISTENT |

**Reading.** None of the structural candidates explains seed 89's lower value: reweighting to a common F4 mix leaves the gap (slightly larger),
spreads of Φ and cycles are the same, and triadic shares differ by at most 0.024. The cycle-length split is UNCLEAR by the pre-registered rule:
the gap sits mostly in cycles of length ≥ 3 (+0.039 of +0.051), while the length-2 part is small (+0.019), but neither part meets the MIX
thresholds. The permutation test gives p = 0.067, above 0.05, so the gap is consistent with sampling noise, though only just.

## (3) Fixed-effects meta-estimate

| Seed | Cells | Forms | Within-F4 ρ(Φ, cycles) | 95% interval | Bootstrap SE |
|---|---|---|---|---|---|
| 71 | 11 | 799 | +0.0865 | [+0.0089, +0.1697] | 0.0411 |
| 89 | 13 | 2,029 | +0.0229 | [−0.0264, +0.0702] | 0.0248 |
| 107 | 13 | 1,730 | +0.0616 | [+0.0090, +0.1134] | 0.0275 |
| 131 | 11 | 917 | +0.1148 | [+0.0396, +0.1940] | 0.0385 |
| **Meta** | | | **+0.0587** | **[+0.0285, +0.0889]** | 0.0154 |

Cochran Q = 4.681 (df 3), p = 0.1967: no evidence that the seeds differ. The pooled within-(seed, F4) estimate is +0.0438 (#1477's four-seed
secondary). Both are positive; the meta-estimate weights seeds by precision.

## Hypotheses

H1 FALSE (n_req at the pooled point is 2,565 < 5,471, POWER_OK); H2 TRUE; H3 TRUE (E1 NOT); H4 TRUE; H5 FALSE (E3 UNCLEAR); H6 TRUE; H7 TRUE
(p = 0.067); H8 TRUE. **6 of 8 true.**

## Analysis note (disclosed)

The subsampling check draws without replacement, so at fraction 1.0 every subsample is the whole analysis set and its SD is 0. For that one
fraction the bootstrap SE (0.0099) is used instead. No other change to the pre-registered method.

## Caveats

Four random-form streams, four-node 3-input family only; seed 131 is short of its 1,500 target. PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ is read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractors, cycles, fixed points, F4 and F9 are recomputed from each spec by the deterministic transition map.
