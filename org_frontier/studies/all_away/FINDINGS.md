# all_away — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses and proof committed first (`32cfc8ecc`), before any study code on this branch and before the PyPhi grid run; not amended. One timing run of one grid point (five-voter AND, p = 0.05, q = 0.3, η = 0.25) was made before registering and is disclosed there.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 105 rows), `results/results.json`.

**Scores: H1–H8 all SUPPORTED (8 of 8). No hypothesis was refuted.**

## The answer

**Theorem (proved; hypotheses.md).** For any number of voters n and any η in (0, ½]: if every single push Δ_j is positive and every interaction Δ_S (|S| ≥ 2) is non-negative, the table is AND. If every Δ_j is negative and every Δ_S non-positive, the table is the complement of AND. AND has Δ_S = η^(n − |S|) > 0 and σ = 0 at every p, q, η (P1 < F < θ), so it is all-away at every point of the model, and no other table is all-away at any point.

How the proof goes, in short. Δ_S is the derivative of the table over the voters in S, taken at η. Fix one voter at 1: what is left is a table on one voter fewer, and its derivatives are Δ_S + (1 − η) Δ_{S∪{k}}, still all ≥ 0 with positive singles. By induction it is AND on the others. That fixes the table everywhere except at all-zero. A 1 there would make every single push η^(n−1) − (1 − η)^(n−1) ≤ 0 for η ≤ ½. So the table is AND.

**Formula checks (H4).** Exact integer arithmetic at η = k/40, k = 1…20: for every table with 1, 2, 3 and 4 voters, the all-away tables are exactly AND (σ = 0) and its complement (σ = 1) at every η. For two voters at η = k/40, k = 21…39 (outside the model), "both agree" (1001) and its complement also qualify, which is why η ≤ ½ matters. Among 201,072 five-voter tables (200,000 random, AND and every table one or two entries away from it, the 7 study tables, and all their complements) only AND and its complement qualify at any of the 20 η values.

**Five voters with PyPhi.**
- **AND (H5, 15/15).** All-away by the formulas at every point; PyPhi's effect state has σ = 0; Φ is positive (6.19e-08 to 9.78e-05) and every one of the 31 voter-set class values is positive (smallest 1.48e-07).
- **The other six tables (H6, 90/90).** None is all-away at any point. Adding a single extra 1 to AND (at weight 1, 2 or 3) makes Φ negative at all 45 points (down to −0.0266 for weight 1, −0.0036 for weight 2, −0.00089 for weight 3). "All agree" (AND or all-zero) is negative at its 6 points with σ = 0 and exactly 0 at its 9 points with σ = 1 (see Deviations). "At least 4 of 5" and x0 x3 x4 (x1 or x2) are positive at all 30 points (smallest Φ 5.1e-06 and 1.9e-06), although some voter or group pushes toward σ there: **all-away is enough for Φ > 0 but not needed.**
- **Class signs (H3).** At all 105 points, for all 3,255 classes, φ_e(K, ∅) < −1e-9 exactly when G_K > 1e-9. The expansion of G_K and the vertex identity t(y) = Σ_S Δ_S Π_{i∈S}(y_i − η) held exactly at every point (H2).
- **All-voter cut (H7).** The all-voter class is negative exactly at the 15 points with F < P1 < θ ("AND plus weight 1" 9, "all agree" 6).
- No set-only point appeared (predicted 0, measured 0).

**`sia` next to the true minimum (reported, not studied).** The sign of `sia` Φ matched at all 105 points. `sia` equals the minimum (smallest Φ/E, ties to the larger Φ) at 81: all 45 positive, the 9 zero points and 27 of 51 negative. At the other 24 (all negative): for "AND plus weight 1" at 9 points `sia` is above the minimum (|sia|/|min| 0.22 to 0.37); for "AND plus weight 2" at all 15 points it is below it (1.497 to 1.500 times).

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction table | 105/105 — SUPPORTED |
| H2 | expansion of G_K and the vertex identity, exact | 105/105 — SUPPORTED |
| H3 | φ_e(K, ∅) < 0 iff G_K > 0, every class | 105/105 points (3,255 classes) — SUPPORTED |
| H4 | formula checks of the theorem (n = 1–4 all tables; n = 5, 201,072 tables; n = 2 above ½) | all match — SUPPORTED |
| H5 | AND: all-away, σ = 0, Φ > 0, every class positive | 15/15 — SUPPORTED |
| H6 | no other point all-away | 90/90 — SUPPORTED |
| H7 | all-voter class negative iff F < P1 < θ | 105/105 (15 points) — SUPPORTED |
| H8 | effect state (σ, 0…0), cause φ ≥ −1e-12 | 105/105 — SUPPORTED |

## Deviations, limits and disclosures

- **A miscount in the pre-registration prose.** hypotheses.md says Φ is positive at 54 points, including 9 of "all agree". At those 9 points (σ = 1) Φ is exactly 0, not positive: three cuts that each separate one node give a cause value of exactly 0 (in `results/` cache terms: parts {2}, {3}, {4} at the cause state 0 1 1 0 0 0), so the minimum is 0 and `sia` also returns 0. The prediction table already listed Φ_sa = 0.000000e+00 there; I misread its sign column ("+", meaning not negative) as positive. No scored hypothesis depends on this. The correct counts are 51 negative, 45 positive, 9 zero.
- The theorem is about strict all-away points (every single strictly away). The weak version, where a single push may be zero, involves dummy voters and is out of scope.
- The proof covers every n; PyPhi was run only with five voters, and the five-voter tables were chosen for structure, not freshness (AND and "at least 4 of 5" may appear in other studies, such as the fifth-voter line); the points are new. Six or more voters were not run.
- H6's formula part follows from the theorem; the screen's negative side (no interaction toward σ but a single voter toward σ) does not occur on these tables, so it is not tested here.
- Fixed state 0…0, f < ½, p < ½, one hub, equally reliable voters. No reliability ε vectors, dummy tables, six voters, κ or the fifth-voter threshold, and no study of the `sia` early stop.
- study.py was written after the pre-registration from a copy of #1538's code; H1 checks that it agrees with the table.

Reproduce: `python -m org_frontier.studies.all_away.study --quick`; `--compute --jobs 2` for all 105 points (cached); `--formulas` for the formula checks.
