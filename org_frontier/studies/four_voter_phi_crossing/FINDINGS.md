# four_voter_phi_crossing — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0 0 0 0 0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`b89c93b9a`), before the study code (`52926f193`, pushed while the full run was going, unchanged afterwards) and before any PyPhi evaluation of this study's points; not amended. The exact windows, the closed form for σ, the bracket cells and the scan points were made with exact arithmetic and formula code before registering (hypotheses.md says so). The bracket end points of the orientation-a cells at p = 0.05 and 0.3 coincide with #1549's left-edge points, whose Φ signs were already known from that study. The first PyPhi numbers of this study were the seven points of `--quick`, run after the commit.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (36 cell rows and 144 scan rows), `results/results.json`.

**Scores: H1–H6 all SUPPORTED (6 of 6). No hypothesis was refuted.**

## The answer

**In all 12 reachable windows, the all-cuts minimum Φ changes sign at the window's left edge, the root of τ0 = f.** For each window I bisected η (16 steps, 18 PyPhi evaluations per cell: the two end points and 16 midpoints) at 3 cells: orientation a at p = 0.05 and p = 0.3, and orientation b at p = 0.05 (36 cells, 648 points). Φ was positive with no class negative at every low end (36 of 36) and negative with exactly {0 1 2 3} negative at every high end (36 of 36), at the left edge ∓ one tenth of the reachable width (H2). The final bracket, at most 1.516e-7 wide, contains the exact left edge a at all 36 cells, and the middle of the bracket is within 4.177e-8 of a at the worst cell (H3, 36/36).

| window | left edge a | crossing (middle of final bracket, p = 0.05) | crossing − a |
|---|---:|---:|---:|
| w01 | 0.080356622393 | 0.080356620895 | −1.50e-09 |
| w02 | 0.106283922564 | 0.106283960694 | +3.81e-08 |
| w03 | 0.110627172969 | 0.110627131196 | −4.18e-08 |
| w04 | 0.111224748748 | 0.111224775543 | +2.68e-08 |
| w05 | 0.133974596216 | 0.133974635986 | +3.98e-08 |
| w06, w07 | 0.162570102097 | 0.162570082398 | −1.97e-08 |
| w08, w09 | 0.173684731720 | 0.173684762558 | +3.08e-08 |
| w10 | 0.176505006295 | 0.176505036987 | +3.07e-08 |
| w11 | 0.188794490928 | 0.188794509751 | +1.88e-08 |
| w21 | 0.319079469903 | 0.319079456619 | −1.33e-08 |

(The full 36-row table, with Φ and `sia` at both ends, is in `results/run_output.txt`.) The offsets are the size of the last bracket, so "exactly the left edge" means "to about 1e-7".

**The crossing does not depend on p or orientation (H4, 24/24).** For every window the bisections at (a, p = 0.3) and (b, p = 0.05) took the same sign at all 16 steps as the one at (a, p = 0.05), so the three final brackets are identical (largest difference of the crossings 0.0). The size of Φ does depend on p: at the low end the p = 0.3 value is 0.443 to 0.444 times the p = 0.05 value (the size of Φ at the low ends runs from 4.06e-5 to 1.45e-3). Orientation b is the complement of the table with the sign flipped; its Φ equals orientation a's to 3.8e-17 at every end point, so b checks the symmetry of the model, not a second case.

**Φ and the formula agree on the whole scan, far from the edges (H5, 144/144).** 12 η values from 0.04 to 0.48 per window at p = 0.05 and one q per window. At every point the negative classes PyPhi found equal the formula's list, and min Φ < −1e-9 exactly when the list is not empty:
- min Φ negative (all below −1e-9; the one closest to zero is −5.82e-5) at 66 points: 48 with σ = 1 (1 to 14 negative classes) and 18 with σ = 0 (13 with all 15 classes negative, 5 with only {0 1 2 3});
- min Φ positive (the smallest is +3.05e-6) at 78 points: 42 with σ = 0 and 36 with σ = 1, with no class negative.
So at all 144 off-window points Φ < 0 exactly when some voter set pushes toward σ; the #1540 case (Φ > 0 although a set pushes) did not occur in this family. This is a statement about 12 windows × 12 η at one (p, q) each, not a theorem.

**`sia` next to the true minimum (reported, not studied).** The minimum is the smallest Φ/E over all partitions, ties to the larger Φ, as in #1543, #1545 and #1549.
- Over all 792 points `sia` equals it at 760, is above it (less negative) at 30 and **below it at 2**. All 648 bisection points are equal, so the differences are all in the scan (112 of 144 equal).
- The 2 below are in w11 (η = 0.28 and 0.32): `sia` Φ = −4.611e-3 against the minimum's −3.128e-3, and −1.521e-3 against −1.224e-3. `sia`'s partition (two tied partitions, both with a cut involving voters 2 and 3) has E = 6 or 8; the minimum's partition has E = 4. Its Φ/E, −7.68e-4 (E = 6), is less negative than the minimum's −7.82e-4, so the minimum rule is consistent; `sia` chose a different one. In #1545 and #1549 `sia` was never below.
- The sign of `sia` Φ matches the sign of the minimum at 792 of 792 points (H6).

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the 36-cell and 144-scan tables and re-derives the 12 windows | 180/180 rows, windows 12, every left edge a τ0 = f root — SUPPORTED |
| H2 | bracket holds: low end Φ > 0 and no class negative, high end Φ < 0 with {0 1 2 3} | 36/36 cells (72/72 end points) — SUPPORTED |
| H3 | crossing within 1e-6 of the left edge | 36/36, largest 4.18e-08 — SUPPORTED |
| H4 | same crossing for p = 0.05, 0.3 and orientation b | 24/24 — SUPPORTED |
| H5 | scan: Φ < 0 iff the formula lists a negative class; classes equal | 144/144 — SUPPORTED |
| H6 | sign of `sia` Φ = sign of the minimum | 792/792 — SUPPORTED |

## Limits and disclosures

- Four voters, the 12 reachable windows of #1549, one q per (window, p) (0.9 q*, so σ is the needed one at the high end), p = 0.05 and 0.3, state 0 0 0 0 0. The dependence of the crossing on q was not tested.
- Bisection assumes one sign change inside each bracket (left edge ± a tenth of the reachable width); it does not show there is no other sign change inside. The scan, 12 η per window, shows other sign changes exist further from the window (for example w02 at η = 0.12 and w01 at η = 0.44, both with σ = 0 and Φ negative), not where they are.
- The crossing is located to about 1e-7 (16 steps), not to machine precision; the final brackets are identical for the three cells of a window because the signs agree at every step.
- Orientation b is a symmetry copy of orientation a (Φ equal to 3.8e-17).
- `study.py` was written after the pre-registration, with #1549's code as the model (nothing is imported from it). H1 checks that it agrees with the registered tables and the window facts.
- No reliability ε vectors, dummy tables, six voters, κ or fifth-voter threshold; no study of the `sia` early stop.

Reproduce: `python -m org_frontier.studies.four_voter_phi_crossing.study --quick` (about 25 s); `--compute --jobs 2` for all 792 points (about 25 minutes cold); `--formulas` for the window facts.
