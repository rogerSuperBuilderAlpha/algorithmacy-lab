# ergodic_n4_f4_masking_decomposition — findings

**Status: RUN.** Do ρ(Φ, F6), ρ(F4, Φ) and ρ(F4, F6) reproduce the F4 masking Δ (F4-alone − none) in seeds 71, 89 and 107, and what makes seed 107's Δ small?
Pre-registered in [`hypotheses.md`](hypotheses.md) (commit `69ccbe79`, before any code). No new scoring: streams copied unchanged from #1469 and #1471.

**Answer: yes, within chance in every seed — and seed 107's small Δ comes from F4 being almost unrelated to fixed points there (ρ(F4, F6) −0.011, against −0.144 in seed 71 and −0.046 in seed 89), plus a negative level-by-level remainder. Each part accounts for about half of the OLD − FRESH gap, and neither is clear alone.**

## The decomposition (exact identity)

With n = ρ(Φ, F6), a = ρ(F4, Φ), b = ρ(F4, F6): partial = (n − a·b)/√((1 − a²)(1 − b²)); Δ_obs = strat − n = Δ_partial + R, with Δ_partial = partial − n and R = strat − partial;
Δ_partial = T1 + T2 with T1 = −a·b/√(…) (suppression) and T2 = n·(1/√(…) − 1) (rescaling). Identities hold to 1e-12 in every unit and resample (checked in the run).

## Controls (all PASS, `results/analyze_output.txt`)

Gate; 3/3 PyPhi spot recomputes; attractor count and basin entropy recomputed for all 4,787 forms. OLD 2,629 forms and FRESH 1,566 forms reproduce #1469 / #1471 / #1482 to 4 dp
(none, F4-alone, Δ, ρ(F4, Φ), ρ(F4, F6)); the bootstrap reproduces Δ_OLD [+0.0209, +0.0745], Δ_FRESH [−0.0340, +0.0405] and D [−0.0015, +0.0907]; the per-seed forms (671 / 1,840 / 1,566), Δ and intervals reproduce #1482.
Bootstrap: 2,000 resamples, numpy seed 11, percentile 95%.

## Key numbers (estimate [95% interval])

| unit | none | ρ(F4, Φ) | ρ(F4, F6) | F4-alone | partial | Δ_obs | Δ_partial | R | T1 | T2 |
|---|---|---|---|---|---|---|---|---|---|---|
| OLD (71+89), 2,629 | +0.0406 | +0.4615 | −0.0558 | +0.0877 | +0.0749 | +0.0471 [+0.0209, +0.0745] | +0.0343 [+0.0165, +0.0534] | +0.0128 [−0.0071, +0.0316] | +0.0291 [+0.0093, +0.0494] | +0.0052 [+0.0002, +0.0101] |
| FRESH (107), 1,566 | +0.0701 | +0.4486 | −0.0112 | +0.0722 | +0.0840 | +0.0021 [−0.0340, +0.0405] | +0.0139 [−0.0087, +0.0391] | −0.0118 [−0.0425, +0.0200] | +0.0056 [−0.0198, +0.0313] | +0.0083 [+0.0026, +0.0149] |
| seed 71, 671 | −0.0218 | +0.3679 | −0.1436 | +0.0427 | +0.0337 | +0.0646 [+0.0168, +0.1152] | +0.0555 [+0.0264, +0.0846] | +0.0091 [−0.0292, +0.0475] | +0.0574 [+0.0263, +0.0886] | −0.0019 [−0.0094, +0.0043] |
| seed 89, 1,840 | +0.0572 | +0.4459 | −0.0457 | +0.1042 | +0.0868 | +0.0470 [+0.0145, +0.0796] | +0.0296 [+0.0077, +0.0509] | +0.0174 [−0.0070, +0.0430] | +0.0228 [−0.0011, +0.0459] | +0.0068 [+0.0015, +0.0123] |
| seed 107, 1,566 | +0.0701 | +0.4486 | −0.0112 | +0.0722 | +0.0840 | +0.0021 [−0.0346, +0.0379] | +0.0139 [−0.0093, +0.0366] | −0.0118 [−0.0434, +0.0173] | +0.0056 [−0.0201, +0.0297] | +0.0083 [+0.0027, +0.0146] |

**Contrasts OLD − FRESH** (D = +0.0450 [−0.0015, +0.0907]):

| component | contrast [95%] | share of D | call |
|---|---|---|---|
| Δ_partial (the three correlations) | +0.0204 [−0.0095, +0.0508] | +0.45 | CONTRIBUTES |
| T1 suppression (E1) | +0.0235 [−0.0091, +0.0564] | +0.52 | CONTRIBUTES |
| R remainder (E2) | +0.0246 [−0.0125, +0.0603] | +0.55 | CONTRIBUTES |
| T2 baseline rescaling (E3) | −0.0031 [−0.0111, +0.0047] | −0.07 | NO |

## Hypothesis tally (call rules in `hypotheses.md`)

All of H1–H9 are true: R is REPRODUCED for OLD, FRESH and all three seeds (H1, H2, H8); the Δ_partial, R and T1 contrasts CONTRIBUTE and T2 gives NO (H3–H6);
Δ_partial is smallest in seed 107 (H7); no component EXPLAINS (H9). **9 of 9 true; the prediction matched on 8 of 9** (H8 was predicted false).

## Reading

- The three correlations carry the masking. In each seed R's interval includes 0, and Δ_partial is positive with a lower bound above 0 for OLD, seed 71 and seed 89.
- The size of Δ follows b = ρ(F4, F6). F4 tracks Φ about equally everywhere (+0.37 to +0.46); what changes is how much F4 also runs against fixed points: −0.144 (seed 71), −0.046 (seed 89), −0.011 (seed 107).
  When F4 and fixed points are unrelated, holding F4 fixed has little to uncover (T1 +0.006 in seed 107, against +0.057 in seed 71).
- Seed 107's higher baseline (none +0.070) adds a little through T2 (+0.008), which works the other way; it does not explain the small Δ (contrast −0.003).
- **No single part is clear.** The Δ_partial and R contrasts each carry about half of D and their intervals include 0, so the pre-registered overall call is NOT_EXPLAINED_BEYOND_NOISE.
  The best description is: weaker suppression and a negative remainder both point the same way in seed 107, neither separately.

## Caveats

Two samples (three seeds), one four-node 3-input family. The R intervals are wide (about ±0.03), so "reproduced" means "no detectable remainder", not "exactly equal". The partial formula treats F4 as a straight line in rank; R is
whatever that misses. T1 and R are not independent estimates of separate effects. Seed 71 is the smallest unit (671 forms) and its none is negative (−0.0218).

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
