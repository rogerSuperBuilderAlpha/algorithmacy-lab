# theta_two_voters — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0 0 0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed). Part 1 is a proof plus formula checks (no PyPhi); Part 2 uses PyPhi on two-voter systems (three nodes).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`8c8f38d6f` blob; commit `5c6931814`), before the study code was pushed and before any PyPhi evaluation of the 144 points; not amended. The identity, the grid checks, the exact scan and the choice of points were made with formula code only before registering.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 144 rows), `results/results.json`.

**Scores: H1–H8 all SUPPORTED (8 of 8). No hypothesis was refuted.**

## Part 1 — ρθ rises with p, so η_sup is a proved supremum

**Theorem.** Let F < ½ be the hub's average output, v = 1 − 2F = (1 − 2p)(1 − 2f) and c = log2(2/(1 + (q/(1 − q))^n)) in (0, 1). Measure the threshold θ by ρθ = (θ − F)/(½ − F). Then ρθ is strictly increasing in p, strictly decreasing in q, and satisfies ρθ < c ln2/(1 + c ln2) < ln2/(1 + ln2) = 0.409384, for every table with f < ½ and every n. For P1 in [F, ½), σ = 1 iff P1 > θ.

**Proof, in short.** Put x = ½ − r v/2 (so x = F at r = 1 and x = ½ at r = 0). Expanding the logarithms gives the exact identity h(x) ln 2 = v N(r, v), N(r, v) = 1 − r(1 + c ln 2) + Σ_{k≥1} v^(2k) w_k(r), w_k(r) = 1/(2k + 1) + r^(2k+1)/(2k(2k + 1)) − r/(2k). Each w_k has w_k(1) = 0 and w_k' = (r^(2k) − 1)/(2k) < 0, so w_k > 0 on [0, 1). Then N(0, v) > 0 > N(1, v) = −c ln 2, ∂N/∂r < 0, ∂N/∂v > 0 and ∂N/∂c < 0. So there is exactly one root r(v, c) in (0, 1), h is negative below it and positive above it, and by the implicit function theorem r rises with v and falls with c. ρθ = 1 − r. As v → 0, r → 1/(1 + c ln 2). ∎ (Full steps in hypotheses.md.)

**What it settles.**
- **X:** the region needs ρ_X(η) = 24η(1 − η)² − 3 < ρθ < ln2/(1 + ln2) and ρ_X rises with η below ⅓, so η < η_sup, with 24η_sup(1 − η_sup)² − 3 = ln2/(1 + ln2): **η_sup = 0.2580725, now a proved supremum** (not attained: p = ½ and q = 0 are limits). Every η below it is reached for p near ½ and q near 0. For each q the end of the region is below η_lim(q): 0.2580725 (q = 0.001), 0.2580598 (0.05), 0.2567281 (0.2), 0.2353337 (0.4).
- **Y:** q*(p, η) rises with p, so **q > q_env(η) suffices for every p**, where q_env is the p → ½ limit: 0.3207224 at the start of Y's window, 0.3725972 (η = 0.32), 0.4718863 (0.36), 0.4886314 (0.38) and 0.4898567 at its end (0.381966). This turns #1543's "at most 0.4898567" into an exact bound.
- **Checks (H2–H5, formulas only):** the identity held at 150/150 lattice points (largest difference 2.5e-48) and N fell in r and rose in v at all of them; the series root equalled the root of h (the study code of #1543) to 1e-30 at all 1,386 (p, q) grid points of #1543, with ρθ rising in p and falling in q at all of them, and also for f = 1/8, 1/4, 3/8 and 0.45; every grid ρθ was below 0.409384 (largest 0.409384, strictly smaller); at p = 0.499999 ρθ was within 1.1e-14 of c ln2/(1 + c ln2); η = 0.2 … 0.258072 lie in the X region at p = 0.499999, q = 1e-9 and 0.258073, 0.2581, 0.26, 0.3 fail ρ_X < ln2/(1 + ln2); for Y, q* was below q_env at all 20,000 (p, η) points and within 1.7e-14 of it at p = 0.499999. The checks test the transcription of the algebra and the numbers; the proof is the argument above.

## Part 2 — two voters

**Theorem 2.** No two-voter table has a set-only point, for either sign and any η in (0, ½]: if both single gains are ≤ 0, the pair gain is ≤ 0. Proof: for s = +1 (complementing a table turns s = −1 into s = +1), Δ_0 = X0 − ud, Δ_1 = X1 − ud, X0 + X1 = E − A, and the pair gain is (1 − 2p) u (E − A − ud). Both singles ≤ 0 gives E − A ≤ 2ud; a positive pair gain gives E − A > ud; together d > 0, E − A = 1 and ud ≥ ½, but d ≤ 1 and u < ½. ∎
**Exact scan (H6).** All 16 two-voter tables, both signs, η = k/400 for k = 1 … 200 (6,400 points, exact rationals): 0 set-only points; the largest pair gain among points with both singles ≤ 0 is exactly 0; the tables that are all-away at every η are exactly AND (0001, s = −1) and its complement (1110, s = +1). (The six tables with a dummy voter and the f ≥ ½ tables appear only as rows of this count; they were not studied or run.)

**PyPhi, 144 points** (the four non-dummy two-voter tables with f < ½: AND = 0001, NOR = 1000, and 0100, 0010 ("x and not y"), at 4 cells × 9 values of η).
- **No point was set-only (H7a, 144/144), and Φ was negative exactly when a single class was negative (H7b, 144/144).** 75 points negative, 69 positive. Class signs matched the gain formula for all 432 classes (H8a).
- **AND (σ = 0 at all 36 points):** all-away at every point, Φ from +0.00360 to +0.02442, every class value above 1e-9 (H8b, 36/36).
- **NOR (σ = 1 at 33 points):** Φ positive (+0.00360 to +0.03176) and no class negative, although the pair's interaction points toward σ at every one of these points: positive Φ without all-away, the two-voter version of #1540's finding. At the other 3 points (σ = 0) all three classes {0}, {1}, {0, 1} are negative and Φ runs −0.0343 to −0.0104.
- **0100 and 0010 (σ = 0 at all 72 points):** one single class is negative at every point (voter 1 for 0100, voter 0 for 0010); Φ from −0.04079 to −0.00449.
- **Effect state (σ, 0, 0) and no negative cause value at all 144 points (H8c).**

**`sia` next to the true minimum (reported, not studied).** At all 144 points `sia` Φ equals the minimum over the SET_UNI/BI partitions (smallest Φ/E, ties to the larger Φ). On three voters (#1538, #1543) it did not at many points; with two voters it always did here.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction table | 144/144 — SUPPORTED |
| H2 | identity h ln2/v = N(r, v); N falls in r, rises in v | 150/150, 150/150 — SUPPORTED |
| H3 | series root = root of h on the 1,386-point grid; ρθ rises in p, falls in q (also for f = 1/8, 1/4, 3/8, 0.45) | all hold — SUPPORTED |
| H4 | ρθ below ln2/(1 + ln2); p → ½ limit; η_sup = 0.2580725; reach and beyond checks | all hold — SUPPORTED |
| H5 | Y: q* below q_env at 20,000 points; q_env = 0.3207224 and 0.4898567 at the window ends | all hold — SUPPORTED |
| H6 | exact two-voter scan: no set-only point; best pair gain 0; all-away = AND and its complement | 6,400 points — SUPPORTED |
| H7 | PyPhi: no set-only point; Φ < 0 iff a single class is negative | 144/144, 144/144 — SUPPORTED |
| H8 | class signs; AND all-away with Φ > 0 and all classes positive; effect state and cause | 144/144, 36/36, 144/144 — SUPPORTED |

## Limits and disclosures

- The proof is for the one-hub model with equally reliable voters and fixed state 0…0. ρθ depends on the table only through f; the X and Y region statements use #1543's table-specific formulas (three voters).
- The proved supremum is for table X's σ = 0 region; it does not say anything about four voters.
- Two voters: four non-dummy f < ½ tables in PyPhi (three up to relabelling); XOR, XNOR and f > ½ tables formula-only, dummy tables not studied; no reliability ε vectors, six voters, κ or the fifth-voter threshold.
- Those two-voter classes may appear in earlier studies; the points are new. `study.py` was written after the pre-registration from a trimmed copy of #1543's code (open PR, nothing imported); H1 checks that it agrees with the table.
- Part 1's quick run takes about 90 s (high-precision grids); the PyPhi part is cached and quick.

Reproduce: `python -m org_frontier.studies.theta_two_voters.study --quick`; `--compute --jobs 2` for all 144 points (cached); `--formulas` for the checks without PyPhi.
