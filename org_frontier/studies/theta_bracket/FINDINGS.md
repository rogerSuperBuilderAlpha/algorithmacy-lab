# theta_bracket — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`b1eb8aec2`), before any study code on this branch or any PyPhi evaluation of the 300 points; not amended.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 300 rows), `results/results.json`.

**Scores: H1–H9 all SUPPORTED (9 of 9).**

## The answer

**θ has explicit bounds.** With F = (1 − p) f + p (1 − f), c = log2[2/(1 + (q/(1 − q))^n)] and c' = c ln 2, h is convex and increasing on [F, ½], h(F) = −c(1 − 2F) and h(½) = ½ log2((1 − F)/F). A tangent at F gives θ ≤ hi1 = F + (1 − 2F) c'/(2(1 + c')); the chord from F to ½ gives θ ≥ lo1 = F + (½ − F) c (1 − 2F)/[½ log2((1 − F)/F) + c(1 − 2F)]; one more Newton step and one more chord give hi2 and lo2. At all 300 points F < lo1 ≤ lo2 ≤ θ ≤ hi2 ≤ hi1 < ½, and the signs of h at the four bounds are as stated (H2, 300/300). The widest level-1 bracket is 0.003728 and the widest level-2 bracket 2.4e-05, inside the registered limits 0.004 and 3e-05 (H7, 300/300).

**σ follows from P1 against the bounds.** P1 ≥ hi2 gives σ = 1 and P1 ≤ lo2 gives σ = 0: PyPhi's effect state agreed at 298/298 such points (H3; 232 of them are already decided by level 1). At the 2 points inside the level-2 bracket, σ = 1 iff P1 > θ held (H4, 2/2). The simple cut-off P1 > ½ would have been right at 195 of 300; σ = 1 at 174 points, 105 of them with P1 < ½. All 180 boundary points, 30 each at P1 = θ + δ for δ = +0.002, +0.0002, +0.00001, −0.00001, −0.0002, −0.002 (closest to θ: 1.0e-05), had measured σ = 1 iff δ > 0 (H6, 180/180).

**The sign of Φ is an inequality in P1.** With s = +1 if σ = 1 and −1 if σ = 0, Φ < 0 iff s (P1^K − P1) > 0 for some voter set K. At the 298 points where the bounds decide σ, this gave the measured sign (H5, 298/298); at all 300 points with σ(θ), it also did (156 negative down to −0.0691, 144 positive up to 0.00765, none within 6.8e-05 of zero). On the 180 boundary points the same holds (H6).

**The single-voter shortcut is not exact (H9).** #1524 and #1526 used "Φ < 0 iff some single voter pushes towards σ". On this grid the prediction table listed 33 points where that rule and the all-voter-set rule disagree (3 on the regular grid, 30 boundary points; four tables: R4_0110110010010000 12, R4_1001000100010000 9, R4_1001001100000011 9, R4_1001001000010001 3). At all 33 PyPhi's sign is the all-voter-set sign and the shortcut is wrong (H9, 33/33). The shortcut had held at 800 of 800 points in #1524 and #1526, where tables were either monotone, mixed or random; here a voter set of size 2 or more moves the reading even though every single voter pushes the other way.

**`sia` next to the true minimum (reported, not studied).** `sia` Φ equals the all-cuts minimum (tie rule) at 243 of 300 points: all 144 positive and 99 of 156 negative. At the other 57 (all negative; 21 on the regular grid, 36 at boundary points; tables R4_1001000100010000 15, R4_1000000000010101 15, R4_1001001100000011 15, R4_1001001000010001 12) `sia` is above the minimum, by 36% to 89% of it. My plain-float version of PyPhi's key (m_exact) never differed from the tie-rule minimum.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction table | 300/300 — SUPPORTED |
| H2 | F < lo1 ≤ lo2 ≤ θ ≤ hi2 ≤ hi1 < ½ and the signs of h at the bounds | 300/300 — SUPPORTED |
| H3 | σ from the bracket (P1 ≥ hi2 or ≤ lo2) equals PyPhi's σ | 298/298 — SUPPORTED |
| H4 | inside the bracket, σ = 1 iff P1 > θ | 2/2 — SUPPORTED |
| H5 | sign of Φ from the voter-set inequality with the bracket's σ | 298/298 — SUPPORTED |
| H6 | boundary points: σ = 1 iff δ > 0, and the voter-set sign | 180/180 — SUPPORTED |
| H7 | level-1 bracket ≤ 0.004 and level-2 ≤ 3e-05 wide | 300/300 — SUPPORTED |
| H8 | effect state (σ(θ), 0…0), cause state (0, x*), cause φ ≥ 0 | 300/300 — SUPPORTED |
| H9 | the voter-set sign, not the single-voter one, at the 33 points where they differ | 33/33 — SUPPORTED |

## Limits and disclosures

- The bounds were derived by calculus and checked on 200,000 random (F, c) pairs without PyPhi or any table (hypotheses.md). Nothing was developed on this grid.
- Cells all have c between 0.70 and 1 (q ≤ 0.38, n ≥ 3), so brackets are narrow (level 1 within 0.0037). With c small and F small the level-1 bracket is wider (up to 0.088 in my random check) and was not tested against PyPhi.
- Only 10 tables passed the filters: one with n = 3 and nine with n = 4. The boundary η were chosen from the formulas with a requirement that all single-voter pushes have the same sign at the boundary, which is why the shortcut and the voter-set rule could differ at them. No monotone or mixed table is in this grid on purpose.
- The two-level bound uses a log and a Newton step; it is explicit but not a one-line expression. θ itself is still a root.
- State 0…0 only, n = 3, 4, f < ½; no unequal voter reliabilities, dummy tables, six voters, κ of the two-branch rule, or study of the `sia` early stop.
- study.py was written after the pre-registration, from a copy of #1526's code; H1 checks that it agrees with the table. After the commit I changed the label of the quick output (to print the voter-set sign); the scored code was not changed.

Reproduce: `python -m org_frontier.studies.theta_bracket.study --quick`; `--compute --jobs 2` for all 300 points (cached).
