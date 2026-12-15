# four_voter_sigma_reach — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0 0 0 0 0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`68590e705`), before the study code was pushed and before any PyPhi evaluation of the 604 points; not amended. The 770 points, the closed form, the two grid checks and the choice of points were made with formula code only before registering (hypotheses.md says so). The first PyPhi numbers of this study were the four points in `--quick`, run after the commit; they are four of the 604.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 604 rows), `results/results.json`.

**Scores: H1–H10 SUPPORTED, H11 REFUTED (10 of 11 supported).** The refutation is in H11's second clause (the sign of `sia` Φ); the first clause (the all-cuts minimum is negative at all 604 points) holds.

## The answer

**324 of the 770 points (42%) can be matched by the hub's own reading σ at some (p, q); 446 cannot at any.** The 324 are 162 complement pairs in 32 of the 73 symmetry classes, with η from 0.09 to 0.33. They all need σ = 0 once the table is complemented to f ≤ ½: the hub has to read the output that its table gives *less* often.

**The test needs two numbers, τ0 and f.** Write f = (ones in the table)/16, τ0(η) = the hub's chance of reading 1 when all four voters read 0 through noise η, and ρ = (τ0 − f)/(½ − f) (the position of the hub's chance P1 between the average F and ½; the same for every p and q). Then, for f < ½:
- ρ ≤ 0 means P1 ≤ F and σ = 0 at every (p, q);
- ρ ≥ 1 means P1 ≥ ½ and σ = 1 at every (p, q);
- in between, σ = 1 iff c(q) < c* = h0(P1, F)/(1 − 2 P1), with c(q) = log2(2/(1 + (q/(1 − q))^4)), h0(x, F) = x log2(x/F) − (1 − x) log2((1 − x)/(1 − F)); this is a threshold q > q*, q* = r/(1 + r), r^4 = 2^(1 − c*) − 1;
- the hub's threshold position is at most ln 2/(1 + ln 2) = 0.409384 (the limit p → ½, q → 0; the same value as #1543, because c(q) → 1 as q → 0 for any number of voters). So **σ = 0 is possible iff ρ < 0.409384**, and σ = 1 iff ρ > 0. For f = ½ the hub reads 1 iff τ0 > ½, whatever p and q are.
A point is reachable iff the σ its sign needs (after complementing to f ≤ ½) is possible. The test agrees with a brute-force search over 150 (p, q) cells at all 770 points (H4). Complementing the table and flipping the sign leaves every gain unchanged and flips σ, so the 770 come in 385 complement pairs with identical reachability.

**The 446 unreachable points, by reason:**
- **282 (25 classes)** need σ = 1 but have ρ between −0.356 and −0.011: P1 ≤ F, the hub reads 0 at every (p, q). The table gives 1 less often than average when the voters read 0, and the sign that makes all four voters necessary needs the hub to read 1.
- **128 (10 classes)** need σ = 0 but have ρ between 0.418611 and 0.610125, above the limit 0.409384: the hub reads 1 at every (p, q). Reachable classes stop at ρ = 0.398400; there is no class between 0.398400 and 0.418611.
- **36 (6 classes)** have f = ½ and τ0 on the wrong side of ½.

**The region (for each reachable class): q ≤ q*(p), σ = 0.** It is not empty for any p we tried: c*(p = 0.0001) is at most 0.958011 (< 1, so q* > 0), c* falls as p rises on the 101-point grid, and q* runs from 0.293060 to 0.499018 over the 32 classes and that grid. q* hardly depends on p (class c01: 0.487719 at p = 0.2, 0.487772 at p = 0.495). Beyond q*, σ = 1, the sign s flips and the same table is a single-voter point. On a lattice of 640 (p, q) cells around q*, the direct σ equals 0 iff q ≤ q*, and equals the closed form, at 640 of 640 (H5). That c* falls with p, and that the sup of the threshold position is the corner, are checked on grids here and in #1543, not proved.

## PyPhi (604 points)

128 R-in (just inside the region, q = 0.9 q*), 128 R-out (just outside), 328 U (unreachable classes, four corner cells) and 20 U-corner.
- **R-in (H6, 128/128):** the negative classes were exactly {0 1 2 3} at all 128: no single voter, pair or triple, only all four voters together. Φ (all-cuts minimum) from −0.024570 to −2.58e-5; the all-cuts minimum cuts the links from all four voters to the hub at every one. The measured negative classes equal the formula's list at all 604 points.
- **R-out (H7):** PyPhi's effect state was the other σ at 128/128, the negative classes were the 14 classes other than {0 1 2 3} (singles, pairs, triples), not quad-only.
- **U and U-corner (H7, 348/348):** σ was never the needed one; a single class was negative at all 348 (14 negative classes at 340 points; 8 classes {0 1 2 3 02 03 12 13} at the 8 points of class c49, f = ½). With R-out that is 476/476 not quad-only.
- **Effect state (H8, 604/604):** (σ, 0, 0, 0, 0) with σ from the closed form and the direct formula; no negative cause value below −1e-12.
- **Class signs (H9, 604/604 points, 9,060 classes):** φ_e(K, ∅) < −1e-9 exactly when G_K > 1e-9.
- **Complement pairs (H10, 302/302):** σ opposite, all 15 class signs equal, quad-only status equal.
- **H11 refuted.** Φ (all-cuts minimum) was negative at 604/604 (−0.18441 to −2.58e-5). But `sia` Φ was not below −1e-9 at 8 points: all 8 are class c49 (table 0110111011100000, η = 0.25, f = ½; U points). There `sia` cuts voters {1, 2, 3} off and reports Φ = 0 (to 4e-16), while the all-cuts minimum (cutting voter 0 or voter 1 alone) is −0.0027 to −0.0584.

**`sia` next to the true minimum (reported, not studied).** The minimum is the smallest Φ/E over all partitions, ties to the larger Φ, as in #1543.
- `sia` equals it at 140 of 604 points: all 128 R-in points and 12 U points (classes c63 and c65).
- `sia` is above it (less negative) at 452: 444 with |sia|/|min| from 0.0006 to 0.925, and the 8 class-c49 points with Φ = 0. All 128 R-out points are among them.
- `sia` is **below** it at 12 U points (classes c65 and c68, η = 0.31 and 0.32): sia cuts voters {1, 2, 3} for Φ about 1.45 to 1.50 times the Φ of the all-cuts minimum (which cuts voter 1 alone). #1543 had no such point.
- The sign of `sia` Φ matches at 596 of 604.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction tables | 677/677 rows (73 class, 604 point) — SUPPORTED |
| H2 | the 770 points of #1538 reproduce | 770, 385 per sign, 260 tables, 73 classes, 770/770 with partner — SUPPORTED |
| H3 | 324 reachable, 446 not (282 + 36 + 128) | exact — SUPPORTED |
| H4 | the two-number test equals brute-force search | 770/770 — SUPPORTED |
| H5 | region facts (ρ ≤ 0.398400, c*(0.0001) ≤ 0.958011, c* falls with p, q* 0.293060 to 0.499018, lattice) | all hold (640/640 lattice) — SUPPORTED |
| H6 | R-in points quad-only | 128/128 — SUPPORTED |
| H7 | R-out and U points not quad-only, a single class negative | 476/476 — SUPPORTED |
| H8 | effect state (σ, 0, 0, 0, 0) and no negative cause value | 604/604 — SUPPORTED |
| H9 | φ_e(K, ∅) < 0 iff G_K > 0, every class | 604/604 points (9,060 classes) — SUPPORTED |
| H10 | complement pairs: σ opposite, class signs and quad-only equal | 302/302 — SUPPORTED |
| H11 | all-cuts minimum Φ < 0 and sia sign matches | minimum: 604/604; sia sign: 596/604 — **REFUTED** (8 points of class c49: sia Φ = 0) |

## Limits and disclosures

- Four voters, the 770 points of #1538's 0.01 η grid, fixed state 0 0 0 0 0, p < ½, q < ½, one hub, equally reliable voters. Between grid values of η the reachable range is not studied here (backlog 1).
- The 604 PyPhi points sit at the formula boundary (0.9 q* and 1.1 q*) and at fixed corners; they test the boundary, not a random sample. In the unreachable classes the four corner cells tested whether any single, pair or triple class is negative at the wrong σ; they are not a scan of (p, q).
- The p-dependence of the hub's threshold position (hence "the supremum is the p → ½, q → 0 corner" and "σ = 0 iff ρ < 0.409384") is checked on the 101 × 15 grid and in #1543, not proved. The closed form, the q-monotonicity and the limit value are exact.
- `study.py` was written after the pre-registration, with #1543's PyPhi code as the model and a re-implementation of #1538's four-voter scan (that PR's code was read from the PR; nothing is imported from it). H1 and H2 check that it agrees with the registered tables and counts.
- No reliability ε vectors, dummy tables, six voters, κ or fifth-voter threshold; no ρθ-monotonicity proof, two-voter 16-table scan or X/Y three-voter region study; no study of the `sia` early stop (the 8 + 12 points above are reported only).

Reproduce: `python -m org_frontier.studies.four_voter_sigma_reach.study --quick` (about 80 s cold, mostly the 770-point scan; four PyPhi points); `--compute --jobs 2` for all 604 points (about 12 minutes cold, cached); `--formulas` for the formula facts.
