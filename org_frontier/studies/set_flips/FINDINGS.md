# set_flips — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`d175b8e9a`), before any study code on this branch or any PyPhi evaluation of the 278 points; not amended.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 278 rows), `results/results.json`.

**Scores: H1–H10 all SUPPORTED (10 of 10). No hypothesis was refuted.**

## The answer

**The inequality.** With s = +1 if σ = 1 and −1 if σ = 0, u = ½ − η, and Δ_S = Σ_y t(y) Π_{i∉S} w(y_i) Π_{i∈S}(2y_i − 1) (w(1) = η, w(0) = 1 − η), the gain of cutting the voters in K is G_K = s (T_K(0) − T(0)) = s (1 − 2p) Σ_{∅≠S⊆K} u^|S| Δ_S. Φ < 0 iff G_K > 0 for some K. This expansion equals the direct difference to 1e-40 at every set at every point (H2, 278/278).

- **Pair inequality (shortest test).** If voters j and k both push away from σ (s Δ_j ≤ 0, s Δ_k ≤ 0), the pair moves the reading toward σ iff **(½ − η) s Δ_jk > −s (Δ_j + Δ_k)**. Only the table and η enter. It matched the sign of PyPhi's pair-class effect value in all 1,119 pairs tested (272 points; H6, 272/272); 45 of those pairs flip. Because ½ − η < ½, a flipping pair needs s Δ_jk to be more than twice −s(Δ_j + Δ_k): the 45 ratios ran from 2.57 to 13.9.
- **General set.** G_K > 0 iff Σ_{∅≠S⊆K} (½ − η)^|S| s Δ_S > 0. PyPhi's class value φ_e(K, ∅) was negative exactly when G_K > 1e-9, for all 15 voter sets at all 278 points, 4,170 of 4,170 classes (H3).
- **Screen (Theorem A).** If s Δ_S ≤ 0 for every set S of two or more voters, no voter set can flip the sign unless a single voter does, so the single-voter rule is exact. It was exact at the 6 points where the screen applies (H4, 6/6; both D tables, all negative). A set-only point needs some s Δ_S > 0 with |S| ≥ 2.

**Where it matters.** A voter set moves the reading toward σ and no single voter does at 56 of 278 points (set-only), 56 of the 179 negative points; all 56 are on the 7 A tables (R4_1001011101010000 15, R4_0100011101110000 12, R4_1001011100011000 11, R4_0101011001100000 9, R4_1000011100010000 3, R4_1001000101100001 3, R4_0111100111000000 3), at η = 0.18 (12), 0.26 (9) and 0.34 (3) of the regular grid plus 32 boundary points, none at η = 0.03, 0.1 or 0.42. At all 56 Φ was negative, no single class was negative and a class of two or more voters was (H5, 56/56). The smallest flipping set was a pair at 34 points and a triple at 22; four voters were never needed. The single-voter rule is wrong at those 56 points and nowhere else (H9, 278/278). On the other tables the single voters already decide: B tables (2): 36 of 36 points negative from single voters; C tables (2): 36 of 36 positive; D tables (2): 36 of 36 negative from single voters.

**Example.** R4_1000011100010000, p = 0.05, q = 0.3, η = 0.26 (σ = 1). With s Δ_j = −0.2128, −0.2128, −0.0880, −0.4728 for voters 0–3, every single voter pushes away. No pair flips: for {0, 1}, u (sΔ_0 + sΔ_1) + u² sΔ_01 = 0.24 × (−0.4256) + 0.0576 × 0.5476 < 0. The triple {0, 1, 2} flips: −0.1235 (singles) + 0.1499 (pairs) − 0.0240 (the triple term) = +0.0026, times (1 − 2p) = 0.9 gives G = 0.002328. Φ = −8.04e-04 and `sia` found the same value.

**Boundary points (H10, 44/44).** For 11 of the (table, cell) combinations I solved G_jk = +2e-4, +5e-5, −5e-5, −2e-4 for η. At all 44 points the sign of every class and the sign of Φ followed G_K: the 32 points with G_jk > 0 were negative (all set-only) and the 12 with G_jk < 0 positive. Smallest |Φ| there: 1.21e-05.

**`sia` next to the true minimum (reported, not studied).** The sign of `sia` Φ matched the sign of the all-cuts minimum at all 278 points. `sia` Φ equals the minimum (smallest Φ/E, ties to the larger Φ) at 160 of 278: all 99 positive points and 61 of 179 negative. At the other 118 (all negative) `sia` is above the minimum (less negative) at 97, by 0.1% to 97% of its size (|sia|/|min| from 0.0012 to 0.968), and below it (more negative) at 21, at 1.09 to 1.31 times its size. At the 56 set-only points `sia` equals the minimum at 43; at the other 13 it is above it, by 83% to 99.9%.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction table | 278/278 — SUPPORTED |
| H2 | G_K from T equals the expansion in the Δ_S, every K | 278/278 points — SUPPORTED |
| H3 | φ_e(K, ∅) < 0 iff G_K > 0, every class | 278/278 points (4,170 classes) — SUPPORTED |
| H4 | no interaction toward σ ⇒ single-voter rule exact | 6/6 — SUPPORTED |
| H5 | at set-only points Φ < 0, no single class negative, a set class negative | 56/56 — SUPPORTED |
| H6 | pair inequality exact for pairs whose singles push away | 272/272 points (1,119 pairs) — SUPPORTED |
| H7 | #1524 winning class attains the minimum at negative points, with its predicted φ | 179/179 — SUPPORTED |
| H8 | effect state (σ, 0…0) and cause φ ≥ −1e-12 | 278/278 — SUPPORTED |
| H9 | sign of Φ = some set has G_K > 0; single-voter rule wrong exactly at set-only | 278/278 — SUPPORTED |
| H10 | H3 and H9 at the 44 boundary points | 44/44 — SUPPORTED |

## Limits and disclosures

- All 13 tables have n = 4. There are 7 unused n = 3 classes with f < ½ and no dummy; none has a set-only point on the grid, so none is in the study. Whether any three-voter table can has not been tested.
- The pair inequality covers pairs whose two single voters push away. A triple needs the full seven-term sum; it is exact (H3) but not shorter. 22 of the 56 set-only points had no flipping pair.
- The screen was tested at only 6 points (2 tables), because nearly every unused table has an interaction term toward σ at the grid η; only the negative side of the screen was tested, since all 6 points are negative.
- The A tables were chosen to contain set-only points, so the 56/278 rate is a property of the selection, not a population rate. The boundary points were built around pairs only, from formulas, with all single voters pushing away.
- Fixed state 0…0, f < ½, p < ½, one hub, equally reliable voters, three (p, q) cells. No unequal reliabilities, dummy tables, six voters, κ or the fifth-voter threshold, and no study of the `sia` early stop.
- Deviations from the plan: the plan was to include three-voter tables (none qualified) and the screen group D had to be added after no table met the first threshold (at least 14 of 18 points free of interaction toward σ; none did, only two tables have any such points). Before pushing hypotheses.md I corrected the wording of H1 and H3 and a sentence about the checking of H2; after the push it was not changed. study.py was written after the pre-registration from a copy of #1530's code; H1 checks that it agrees with the table.

Reproduce: `python -m org_frontier.studies.set_flips.study --quick`; `--compute --jobs 2` for all 278 points (cached).
