# ergodic_n4_pooled_fresh2 — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1471 re-tested seven findings on a fresh seed-107 stream. Two calls were open or reversed: (g) the within-F4 link between Φ and
cycles (original +0.0380, "absorbed"; fresh +0.0599 [+0.0032, +0.1153], FAILS), and (b)/(e) on fixed points (both UNRESOLVED).
Part A pools the three streams and tests the within-F4 link with a seed term. Part B scores one more fresh seed and repeats (b)
and (e) with the #1471 rules.

## Part A — pooled test of (g), seeds 71 + 89 + 107

- **Data:** triadic forms (Φ > 1e-6) of `seed71_stream.csv` (877), `seed89_stream.csv` (2,110) and `seed107_stream.csv` (1,800)
  = **4,787** forms; the files of #1471 are copied unchanged.
- **Seed term, fixed here: stratify by (seed, F4 level).** F4 levels (net sensitivity, as the integer round(8·F4)) with ≥ 100 forms
  in the pooled 4,787 (the #1466 rule applied to the pool); inside them, (seed, F4) cells with ≥ 30 forms; smaller cells are dropped.
  Statistic: pooled within-cell ρ(Φ, cycles) = Pearson correlation of within-cell centred ranks (as #1466–#1471). Cycles = number of
  attractor cycles of length ≥ 2 (C1). Also reported on the same forms: unstratified ρ(Φ, C1) and ratio = pooled / unstratified.
- **Bootstrap:** 2,000 resamples within cells, numpy seed 11, percentile 95%.
- **Call rule (fixed):** ABSORBED if the lower bound ≤ 0; PERSISTS if the lower bound > 0 and ratio ≥ 0.5; PARTIAL if the lower
  bound > 0 and ratio < 0.5.
- **Seed-heterogeneity check (fixed):** same cell rule applied separately to old (seeds 71 + 89) and fresh (seed 107), using the
  same F4 levels (≥ 100 in the pool). Δ = fresh − old pooled within-cell ρ; the same resamples give the interval. DIFFER if the
  interval excludes 0; NO_DIFFERENCE_DETECTED otherwise. Per-seed estimates (71, 89, 107) are reported with their intervals, no calls.
- **Secondary, no call:** strata by F4 level only (ignoring seed) on the same levels; and the same primary rule on all four
  seeds (71, 89, 107, 131) once Part B exists.

## Part B — a second fresh seed

- **Seed 131** (unused anywhere in `org_frontier`; checked by grep). **Target 1,500 triadic forms.**
- Same generator, family and pipeline as #1471: four 3-input truth tables, each `randrange(256)`, node j reads the other three
  nodes in index order; Φ = `classify_rules(...).max_phi`; attractors from `find_attractors(next_map(...))`; exact IIT 4.0 PyPhi
  pinned at b78d0e342, `/workspace/obgs-venv/bin/python`, with the **stub graphillion (disclosed)**; `--jobs 2`.
- **Timing:** #1471 scored 1,953 forms (1,800 triadic) in 1,402.8 s at 2 jobs, i.e. 0.72 s per scored form. 1,500 triadic is
  about 1,630 draws, about 20 minutes, so Part B **fits** in the 25-minute budget. Chunks of 120; stop at the draw that reaches
  1,500 triadic or after 35 minutes, whichever is first. If the guard is hit, the forms scored so far (in draw order, no selection)
  are used and the count is reported.
- **Exclusions:** any spec already in seeds 23/37/53/71/89/107, and duplicates inside the stream.
- **Tests, rules as in #1471:**
  - **(b1)** ρ(Φ, fixed points) on seed 131, unstratified. REPLICATES if |point| < 0.05 and the interval lies inside (−0.10, 0.10);
    FAILS if the interval lies entirely outside [−0.05, 0.05]; otherwise UNRESOLVED. Earlier: +0.0282 (71+89), +0.0509 (107).
  - **(e1)** F4-alone − none on seed 131, on the common set of (F4, F9) cells with ≥ 30 forms, F4 levels with ≥ 30 forms
    (#1469/#1471 rule), simple bootstrap. REPLICATES if the lower bound > 0; FAILS if the point ≤ 0; otherwise UNRESOLVED.
    Earlier: +0.0471 (71+89), +0.0021 (107).
  - **(b2), (e2):** the same two rules on the pooled fresh forms (seeds 107 + 131), no seed term.
- Fixed points = attractor count − cycles (exact identity, checked).

## Hypotheses (each true or false after the run)

- **H1:** Part A pooled within-(seed, F4) ρ(Φ, C1) has lower bound > 0 (call is not ABSORBED).
- **H2:** Part A ratio ≥ 0.5 (call PERSISTS).
- **H3:** Heterogeneity call is NO_DIFFERENCE_DETECTED.
- **H4:** (b1) seed-131 interval excludes 0 (lower bound > 0).
- **H5:** (e1) is UNRESOLVED.
- **H6:** (b2) pooled-fresh interval excludes 0.
- **H7:** (e2) is UNRESOLVED.

## Predictions (written before the run)

| Item | Predicted point | Predicted interval | Predicted call |
|---|---|---|---|
| A pooled within-(seed, F4) | +0.050 | [+0.020, +0.080] | PARTIAL or PERSISTS (H1 true; ratio near 0.45, so H2 a coin flip) |
| A Δ fresh − old | +0.020 | [−0.05, +0.09] | NO_DIFFERENCE_DETECTED |
| (b1) | +0.040 | [−0.005, +0.085] | UNRESOLVED |
| (e1) | +0.020 | [−0.02, +0.06] | UNRESOLVED |
| (b2) | +0.045 | [+0.015, +0.075] | UNRESOLVED |
| (e2) | +0.010 | [−0.015, +0.035] | UNRESOLVED |

## Controls (fixed here)

Gate (memoryless Φ = 2, sticky Φ = 0); 3-row spot recompute (first seed-131 triadic, first seed-131 dyadic, first seed-107
triadic); generator identity (`Random(89)` reproduces the first 5 seed-89 specs); no overlap with earlier seeds and no duplicates;
attractor count and basin entropy recomputed from spec for all seed-131 triadic forms. The same code on seeds 71+89 must
reproduce #1471's original numbers and on seed 107 must reproduce #1471's fresh numbers: (a) +0.1533, (b) +0.0509, (e) +0.0021,
(g) +0.0599 with ratio 0.5557 (8 F4 levels, 1,421 forms).

## Not done

No catalog.json, MAP.md or root README change; no new PyPhi beyond the seed-131 stream.
