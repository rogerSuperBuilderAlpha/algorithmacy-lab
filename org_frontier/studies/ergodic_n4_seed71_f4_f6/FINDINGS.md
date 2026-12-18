# ergodic_n4_seed71_f4_f6 — findings

**Status: RUN.** What makes seed 71 different: is its ρ(F4, F6) difference from seeds 89 and 107 spread across F4 levels and fixed-point counts, or concentrated in a few?
Pre-registered in [`hypotheses.md`](hypotheses.md) (commit `044e54d3`, before any code). No new scoring: streams copied unchanged from #1469 (seeds 71, 89) and #1471 (seed 107).

**Answer: by the pre-registered rule both decompositions are CONCENTRATED, but the level decomposition is not reliable — its shares are unstable (intervals span several units) because leave-one-level-out influences are small. The fixed-point-count decomposition is clearer: the forms with no fixed point (F6 = 0) carry the difference (share +1.8666 [+0.8358, +4.6472]).**

## Units and controls (all PASS, `results/analyze_output.txt`)

- Seed units as in #1482 / #1485 / #1494: seed 71 671 forms, seed 89 1,840, seed 107 1,566. Reference "others" = seeds 89 + 107 pooled, 3,406 forms.
- Gate; 3/3 PyPhi spot recomputes; 4,787 triadic forms with attractor count and basin entropy recomputed from spec equal the CSV; count − cycles = fixed points.
- #1494 reproduced: 671 / 1,840 / 1,566 forms, ρ(F4, F6) = −0.1436 / −0.0457 / −0.0112.
- Bootstrap: 2,000 resamples within each seed unit, one numpy `default_rng(11)`, seeds in order 71, 89, 107, percentile 95%.

## Gap

| quantity | estimate [95%] |
|---|---|
| seed 71 ρ(F4, F6) | −0.1436 [−0.2135, −0.0682] |
| others (89 + 107) ρ(F4, F6) | −0.0296 [−0.0615, +0.0063] |
| **G = others − seed 71** | **+0.1141 [+0.0311, +0.1915]** |
| permutation of the seed-71 / others label within F4 level (2,000) | p = 0.0055 |

## Leave-one-F4-level-out (primary)

Influence I_k = ρ(without level k) − ρ(all); share S_k = (I_k^71 − I_k^others) / Σ_j (I_j^71 − I_j^others).

| F4 | n seed 71 | n others | mean F6 seed 71 | mean F6 others | influence seed 71 [95%] | influence others | share of gap [95%] |
|---|---|---|---|---|---|---|---|
| 5.25 | 58 | 249 | 1.069 | 1.084 | +0.0006 [−0.0310, +0.0325] | +0.0101 | −0.4660 [−8.0834, +4.6606] |
| 5.50 | 84 | 337 | 1.119 | 0.967 | +0.0129 [−0.0201, +0.0469] | −0.0090 | +1.0680 [−4.6635, +10.0625] |
| 5.75 | 89 | 456 | 1.090 | 1.024 | +0.0000 [−0.0255, +0.0253] | −0.0027 | +0.1321 [−4.0610, +4.2106] |
| 6.00 | 120 | 469 | 0.992 | 1.058 | −0.0117 [−0.0282, +0.0036] | −0.0006 | −0.5421 [−6.6874, +3.8286] |
| 6.25 | 104 | 441 | 0.933 | 1.011 | −0.0096 [−0.0294, +0.0109] | −0.0009 | −0.4241 [−5.8776, +3.4608] |
| 6.50 | 84 | 410 | 0.952 | 0.983 | −0.0085 [−0.0387, +0.0190] | +0.0018 | −0.5023 [−9.1084, +4.5891] |
| 6.75 | 72 | 364 | 0.847 | 1.066 | +0.0053 [−0.0302, +0.0422] | −0.0066 | +0.5784 [−5.5120, +9.6617] |
| 7.00 | 60 | 246 | 0.750 | 0.980 | +0.0285 [−0.0153, +0.0702] | +0.0048 | +1.1561 [−6.7098, +14.1144] |

Largest share at F4 = 7.00: +1.1561 [−6.7098, +14.1144]; 3 of 8 levels have share ≥ 0.25 → **CONCENTRATED** by the pre-registered rule.
The share intervals are many units wide and the shares sum to 1 only by construction with large positive and negative terms, so this call carries little information:
the leave-one-level-out influences are of order 0.01, smaller than their own bootstrap spread.

## Leave-one-fixed-point-count-out

| F6 | n seed 71 | n others | influence seed 71 | influence others | share of gap [95%] |
|---|---|---|---|---|---|
| 0 | 214 | 997 | +0.1853 | +0.0646 | **+1.8666 [+0.8358, +4.6472]** |
| 1 | 284 | 1,524 | −0.0233 | +0.0083 | −0.4899 [−2.4049, +0.0509] |
| 2 | 150 | 733 | −0.0228 | +0.0038 | −0.4123 [−2.9400, +1.0137] |
| 3 | 21 | 134 | −0.0215 | −0.0212 | −0.0040 [−0.4368, +1.0218] |
| 4 | 2 | 16 | −0.0041 | −0.0067 | +0.0396 [−0.1206, +0.3228] |

Largest share at F6 = 0: +1.8666 [+0.8358, +4.6472]; 1 of 5 counts has share ≥ 0.25 → **CONCENTRATED**. Removing the forms with no fixed point moves seed 71's ρ by +0.1853
(from −0.1436 to about +0.042), against +0.0646 for the others. The forms with one or two fixed points pull the other way (shares −0.49 and −0.41).

## Level profile

Level mean-F6 difference (seed 71 − others), by level: −0.015, +0.152, +0.066, −0.066, −0.079, −0.031, −0.219, −0.230; the sign changes 2 times.
Seed 71 has more fixed points than the others at F4 = 5.50 and 5.75 and fewer at F4 ≥ 6.00, most at F4 = 6.75 and 7.00: a steeper fall of mean F6 with F4.

## Hypothesis tally (call rules in `hypotheses.md`)

True: H3 (G +0.1141, lower bound +0.0311 > 0), H4 (largest level share interval includes values below 0.50), H5 (sign changes 2 ≥ 1), H6 (permutation p 0.0055 < 0.05).
False: H1 (level decomposition CONCENTRATED, predicted SPREAD or MIXED), H2 (fixed-point-count decomposition CONCENTRATED). **4 of 6 true; the prediction (all six true) matched on 4 of 6.**

## Reading

- Seed 71's ρ(F4, F6) is −0.1436 against −0.0296 for seeds 89 and 107 together, a gap of +0.1141 [+0.0311, +0.1915].
- By fixed-point count the difference sits in the forms with **no fixed point**: they are the group whose removal changes seed 71's correlation most, and their share of the gap is above 1 with an interval above 0.8.
- By F4 level the pre-registered call is CONCENTRATED at F4 = 7.00, but the level shares are too unstable to support that reading; the level profile instead shows seed 71's mean F6 falling faster with F4.
- These are descriptions of where the difference sits, not causes. No deviation from the pre-registered procedure was made.

## Caveats

Three seeds, one four-node 3-input family. Seed 71 is the smallest unit (671 forms). The share decomposition is not an exact additive decomposition of G.
Seed 71's F6 = 4 group has 2 forms.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
