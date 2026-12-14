# four_voter_eta_windows — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0 0 0 0 0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`b73191f96`), before the study code was pushed and before any PyPhi evaluation of the 452 points; not amended. The exact windows, the float scan, the closed form and the choice of points were made with exact arithmetic and formula code only before registering (hypotheses.md says so). The first PyPhi numbers of this study were the four points of `--quick`, run after the commit; they are four of the 452.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 452 rows), `results/results.json`.

**Scores: H1–H12 all SUPPORTED (12 of 12). No hypothesis was refuted.**

## The answer

**The 770 points of #1538 are 22 windows in η, and the 0.01 grid missed none of them.** For every one of the 131,072 (table, sign) pairs (3,984 symmetry classes) the set of η in (0, ½) where no single voter, pair or triple moves the reading toward σ but all four do is computed exactly. Exactly 22 classes have such a set, each a single interval, with widths from 0.0103411 to 0.0590170. Each holds at least one grid value (1 to 6), and exact evaluation at η = k/100 returns #1538's 770 points (385 per sign, 260 tables, 73 classes of (window, k)). An independent float scan in #1538's style at 1,000 η values off the grid finds 14,954 points; the exact windows give the same 14,954, and the same (class, η) sets (H5).

**Every window starts where τ0 = f.** The sum of the table's output chances over the 16 voter readings is the constant "number of ones", so the all-four gain is G = s (1 − 2p) (f − τ0) with f = ones/16, at all 65,536 tables (H3). All four voters move the reading toward σ exactly when τ0 (the hub's output chance when every voter reads 0) is on the far side of f from σ. So the left edge of each of the 22 windows is the root of τ0 = f (22 of 22).

**Which windows σ can match.** Using #1545's test (after complementing to f ≤ ½, ρ = (τ0 − f)/(½ − f); σ = 0 is possible iff ρ < ρ_sup = 0.409384, σ = 1 iff ρ > 0), the identity shows that the answer is fixed by the sign before any number is run:
- oriented sign +1 needs σ = 1 but τ0 < f, so the hub reads 0 at every (p, q): unreachable (9 windows, 282 grid points);
- f = ½ and sign −1 needs σ = 0 but τ0 > ½: unreachable (1 window, 36 points);
- oriented sign −1 and f < ½: reachable while ρ < ρ_sup (12 windows). **Seven of them end at ρ_sup** (the hub always reads 1 beyond it; the end is a supremum, not attained): ends η = 0.1680572 (w05), 0.1805653 (w06, w07), 0.1959105 (w08, w09), 0.2007430 (w10), 0.2191681 (w11). 128 grid points of those 7 windows lie beyond their ends. **Five end first at a smaller voter set's gain turning positive:** w01 0.1300461, w02 0.1320438, w03 0.1392895, w04 0.1406452 and w21 = **1/3 exactly** (to 40 digits).
So 12 of 22 windows and 324 of the 770 grid points are reachable (282 + 36 + 128 = 446 are not), as in #1545. The reachable η run from 0.0803566 to 1/3. On the grid the largest reachable η was 0.33; the exact supremum is 1/3, in window w21 (0.3190795 to 1/3, two grid values, 0.32 and 0.33). Among the windows that end at ρ_sup the largest end is 0.2191681. At the five smaller-set ends ρ is at most 0.369954, below ρ_sup.

## PyPhi (452 points)

212 points in the 12 reachable windows (106 per orientation: left edge ± δ, right end ∓ δ, middle; δ = a tenth of the reachable width) and 240 in the 10 unreachable windows (middle at four corner cells, edges ± δ at two cells).
- **Inside and middle (H6, 130/130):** the negative classes were exactly {0 1 2 3} at all 130 and σ was the needed one. This includes the 14 points just inside a ρ_sup end at p = 0.495.
- **Just outside a reachable part (H7, 82/82 not quad-only):**
  - Beyond a left edge (48 points): σ is still the needed one, **no class is negative, and Φ turns positive**: the all-cuts minimum Φ is +4.1e-5 to +4.5e-3 at all 48 (and at the 4 matching points of w12; 52 of 52).
  - Beyond a right edge set by a smaller voter set (16 points, windows w02, w03, w04, w21): σ is the needed one and the negative classes are exactly the edge's sets plus {0 1 2 3} (w02: 023, 123; w03: 013, 023, 123; w04: 012, 013, 023, 123; w21: 0, 1, 01).
  - Beyond a ρ_sup end (14 points, p = 0.495) and beyond the right edge of w01 (4 points, where ρ is already past ρ_sup): PyPhi's σ was the other one, and the negative classes were the 14 other classes (singles, pairs and triples).
- **Unreachable windows (H8, 240/240 not quad-only):** σ was never the needed one at 236 points; the 4 exceptions are the points beyond the left edge of w12 (σ right, no class negative, Φ > 0).
- **Effect state (H9, 452/452):** (σ, 0, 0, 0, 0) with σ from the direct formula and the closed form; no cause value below −1e-12.
- **Class signs (H10, 452/452 points, 6,780 classes):** φ_e(K, ∅) < −1e-9 exactly when G_K > 1e-9; the measured negative classes equal the predicted lists at every point.
- **Complement pairs (H11, 226/226):** σ opposite, class signs equal, quad-only status equal.
- **Φ and class signs (reported, not predicted):** the all-cuts minimum Φ is negative at all 400 points with at least one negative class and positive at all 52 with none, so Φ < 0 exactly when some voter set pushes toward σ, at all 452 points.

**`sia` next to the true minimum (reported, not studied).** The minimum is the smallest Φ/E over all partitions, ties to the larger Φ, as in #1543 and #1545.
- `sia` equals it at 216 of 452 points: all 130 inside and middle points (H12), all 52 points with Φ > 0, 18 of the 34 negative-Φ points just outside a reachable part, and 16 of the 76 negative-Φ "out" points of unreachable windows.
- `sia` is above it (less negative) at 236 points (16 just outside reachable parts, 220 in unreachable windows: 80 inside, 80 middle, 60 outside), |sia|/|min| from 0.012 to 0.80, and never below it.
- The sign of `sia` Φ matches at 452 of 452, including the 52 points with Φ > 0.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the window, edge and point tables | 496/496 rows — SUPPORTED |
| H2 | exact scan: 22 windows, none missed by the grid; 770 points, 385 per sign, 260 tables, 73 classes | exact — SUPPORTED |
| H3 | identity at 65,536 tables; every left edge is τ0 = f | 65,536/65,536, 22/22 — SUPPORTED |
| H4 | 12 of 22 windows reachable, 324 points; 7 end at ρ_sup, 5 at a smaller set; largest η 1/3; 446 = 282 + 36 + 128 | exact — SUPPORTED |
| H5 | float scan at 1,000 off-grid η equals the windows | 14,954 = 14,954, same sets — SUPPORTED |
| H6 | reachable inside and middle points are quad-only with the needed σ | 130/130 — SUPPORTED |
| H7 | reachable outside points are not quad-only | 82/82 — SUPPORTED |
| H8 | unreachable-window points are not quad-only | 240/240 — SUPPORTED |
| H9 | effect state (σ, 0, 0, 0, 0), no negative cause value | 452/452 — SUPPORTED |
| H10 | φ_e(K, ∅) < 0 iff G_K > 0, every class | 452/452 points (6,780 classes) — SUPPORTED |
| H11 | complement pairs agree | 226/226 — SUPPORTED |
| H12 | inside and middle points: minimum Φ < 0, sia negative and equal to the minimum | 130/130 — SUPPORTED |

## Limits and disclosures

- Four voters, η in (0, ½), state 0 0 0 0 0, p < ½, q < ½, one hub, equally reliable voters, the tables and signs of #1538. Isolated single η values where a gain touches 0 without changing sign are not searched; the float scan checks that no window was missed between roots.
- The 452 PyPhi points sit at window edges and middles. They test the windows, not a random sample of η or (p, q). The reachable part is stated in η only; its (p, q) region shrinks toward p → ½, q → 0 at a ρ_sup end and is not mapped here (at the 14 ρ_sup-end points p = 0.495).
- "σ = 0 iff ρ < ρ_sup" uses the supremum proved in #1544; it was not studied here.
- The "Φ < 0 iff a class is negative" statement is an observation at 452 points near window edges, not a theorem; #1540 found tables where Φ > 0 although a voter set pushes toward σ.
- `study.py` was written after the pre-registration, with #1545's code as the model and a re-implementation of #1538's four-voter scan (nothing is imported from either PR). H1, H2 and H5 check that it agrees with the registered tables and counts.
- No reliability ε vectors, dummy tables, six voters, κ or fifth-voter threshold; no ρθ study, two-voter scan or X/Y three-voter region; no study of the `sia` early stop.

Reproduce: `python -m org_frontier.studies.four_voter_eta_windows.study --quick` (about 15 s plus four PyPhi points); `--compute --jobs 2` for all 452 points and the float scan (about 12 minutes cold); `--formulas` for the exact-scan facts and the float scan (about 90 s).
