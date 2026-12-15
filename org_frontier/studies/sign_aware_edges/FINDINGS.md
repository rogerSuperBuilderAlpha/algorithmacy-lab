# sign_aware_edges — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition` (cause φ, effect φ, class, cut edges), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi value cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`807ff9e7b`), before any study code on this branch or any PyPhi evaluation of the 351 grid points; they were not amended after that commit.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 351 rows), `results/results.json`.

**Scores: H1, H2, H3, H4, H5, H6, H7, H8, H10 SUPPORTED; H9 REFUTED (9 of 10).**

## The answer

**The sign-aware rule is right at every point: 351 of 351.** For each class (K, M) the closed form gives φ = min(φ_c, φ_e); PyPhi chooses the cut with the smallest φ divided by the number of cut edges, and a class with φ > 0 is cheapest per edge with its most edges (E_hi) while a class with φ < 0 is cheapest with its fewest (E_lo). Taking the minimum of φ/E over all classes with that choice, and the larger φ on ties, gives the all-cuts minimum at all 154 positive points and all 197 non-positive points (H5). No point is null. The minimum is positive at 154 points (smallest 4.02e-06, largest 0.1211) and negative at 197 (most negative −0.0903).

**The all-class closed form holds for every class, not just the one-voter and hub classes.** At every point, for every class in PyPhi's list (13 classes at n = 2, 45 at n = 3, 145 at n = 4; 33,187 class checks over the 351 points), PyPhi's φ_c and φ_e equal the formulas (H4, 351/351 points); φ depends on (K, M) only (H2, 351/351); the specified states are as derived (H3, 351/351). The rule for the cut edges also holds as observed: the partition PyPhi's tie rule selects has E_hi edges of its class when φ > 0 and E_lo edges when φ < 0 at 351/351 (H10).

**Non-symmetric tables and tables with t(0) = 1 follow the same rule.** On the 13 non-symmetric tables (223 points, 53 positive) Φ_sa equals the minimum and the predicted class with its voter sets is among the near-minimum partitions at 223/223 (H7). On the 13 tables with t(0) = 1 (215 points, 92 positive, 123 not positive) Φ_sa equals the minimum at 215/215 (H8).

**The control fails where predicted.** Φ_max (the rule registered in #1517: most edges for every class) differs from Φ_sa at 39 points, all with φ < 0, and PyPhi agrees with Φ_sa at all 39 and not with Φ_max; Φ_max is right at the other 312 (H6, 351/351). At the 39 it is off by up to 70% of the minimum.

**`sia` next to the true minimum (H9 refuted).** `sia` Φ equals the all-cuts minimum (tie rule) at 293 of 351 points: all 154 positive points, and 139 of the 197 non-positive ones. At the other 58 points, all with a negative minimum, `sia` is larger than the minimum (never smaller), by 4% to 94% of the minimum in relative terms and by up to 0.0307 in absolute terms (post hoc: computed from results.json after scoring). By table size: n = 2: 4 of 19 points; n = 3: 18 of 152; n = 4: 36 of 180; near-half (q = 0.49, 0.499): 16 of 36. By t(0): 40 points on tables with t(0) = 1, 18 on tables with t(0) = 0. This study did not look at why (the early stop itself is out of scope). My plain-float re-computation of PyPhi's key (m_exact) differs from the tie-rule minimum at 6 points, all positive and near-half (EVEN3, NS3A, NS3B at q = 0.49, 0.499); `sia` equals the tie-rule value at all 6, as the tie rule says.

**The one-voter-or-hub rule (Φ_A) is a poor predictor here.** Φ_A equals the minimum at 270 of 351 points. The 81 misses: 43 at positive points (30 at q < 0.49, 13 at q = 0.49, 0.499) and 38 at non-positive points, and at 35 of them Φ_A is below the minimum. Three tables account for 49 of the 81 (NS3A 19, NS4A 15, NS4B 15): a two-voter cut wins at all 15 points of NS4A and of NS4B and at the 15 points of NS3A that are not near-half (at its 4 near-half points an S→voter cut wins). Winning classes (|K|, |M|): (1, 0) at 225 points, (2, 0) at 57, (3, 0) at 32, (4, 0) at 24, and (0, 3) at 13 near-half points (n = 3, all positive).

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | decimal formulas reproduce the hypotheses.md table | 351/351 — SUPPORTED |
| H2 | φ_c, φ_e depend on the class (K, M) only | 351/351 — SUPPORTED |
| H3 | effect state (σ, 0…0), cause state (0, x) with T(x) minimal | 351/351 — SUPPORTED |
| H4 | closed forms for every class, both sides | 351/351 — SUPPORTED |
| H5 | Φ_sa equals the all-cuts minimum and the class sizes are those of a near-minimum partition | 351/351 — SUPPORTED |
| H6 | control Φ_max equals the minimum where Φ_max = Φ_sa and differs at the 39 flagged points | 351/351 — SUPPORTED |
| H7 | non-symmetric tables: Φ_sa equals the minimum and the exact voter sets are those of a near-minimum partition | 223/223 — SUPPORTED |
| H8 | tables with t(0) = 1: Φ_sa equals the minimum | 215/215 — SUPPORTED |
| H9 | `sia` Φ equals the all-cuts minimum | 293/351 — REFUTED (58 points, all with negative minimum; `sia` above the minimum) |
| H10 | the selected partition has E_hi edges of its class if φ > 0 and E_lo if φ < 0 | 351/351 — SUPPORTED |

## Per-table summary

Points by table; positive / not positive minimum; winning class sizes (|K|, |M|); Φ_A misses; points where Φ_max ≠ Φ_sa; points where `sia` ≠ minimum.

| table | n | t(0) | symmetric | points | positive | not positive | winning classes (K,M) | Φ_A misses | Φ_max wrong | sia ≠ min |
|---|---:|---:|---|---:|---:|---:|---|---:|---:|---:|
| NS2A | 2 | 0 | no | 19 | 0 | 19 | (1,0) 19 | 0 | 0 | 4 |
| NOR3 | 3 | 1 | yes | 19 | 16 | 3 | (0,3) 3, (1,0) 13, (3,0) 3 | 3 | 3 | 0 |
| EVEN3 | 3 | 1 | yes | 19 | 19 | 0 | (0,3) 3, (3,0) 16 | 3 | 0 | 0 |
| NS3A | 3 | 0 | no | 19 | 19 | 0 | (0,3) 4, (2,0) 15 | 19 | 0 | 0 |
| NS3B | 3 | 0 | no | 19 | 19 | 0 | (0,3) 3, (1,0) 16 | 3 | 0 | 0 |
| NS3C | 3 | 0 | no | 19 | 0 | 19 | (1,0) 19 | 0 | 0 | 2 |
| NS3D | 3 | 1 | no | 19 | 0 | 19 | (1,0) 16, (2,0) 3 | 3 | 3 | 6 |
| NS3E | 3 | 1 | no | 19 | 0 | 19 | (1,0) 16, (2,0) 3 | 3 | 3 | 6 |
| NS3F | 3 | 1 | no | 19 | 0 | 19 | (1,0) 17, (3,0) 2 | 0 | 2 | 4 |
| NOR4 | 4 | 1 | yes | 15 | 9 | 6 | (1,0) 9, (4,0) 6 | 0 | 6 | 0 |
| ATMOST1OF4 | 4 | 1 | yes | 15 | 15 | 0 | (1,0) 15 | 0 | 0 | 0 |
| W03OF4 | 4 | 1 | yes | 15 | 9 | 6 | (1,0) 15 | 0 | 0 | 6 |
| EVEN4 | 4 | 1 | yes | 15 | 15 | 0 | (4,0) 15 | 0 | 0 | 0 |
| W034OF4 | 4 | 1 | yes | 15 | 9 | 6 | (1,0) 15 | 0 | 0 | 3 |
| EXACT1OF4 | 4 | 0 | yes | 15 | 9 | 6 | (1,0) 12, (4,0) 3 | 0 | 2 | 0 |
| NS4A | 4 | 0 | no | 15 | 15 | 0 | (2,0) 15 | 15 | 0 | 0 |
| NS4B | 4 | 1 | no | 15 | 0 | 15 | (2,0) 15 | 15 | 3 | 3 |
| NS4C | 4 | 0 | no | 15 | 0 | 15 | (1,0) 10, (3,0) 5 | 5 | 5 | 9 |
| NS4D | 4 | 1 | no | 15 | 0 | 15 | (1,0) 9, (2,0) 3, (3,0) 3 | 6 | 6 | 9 |
| NS4E | 4 | 1 | no | 15 | 0 | 15 | (1,0) 12, (3,0) 3 | 3 | 3 | 3 |
| NS4F | 4 | 0 | no | 15 | 0 | 15 | (1,0) 12, (2,0) 3 | 3 | 3 | 3 |

The n ≤ 3 tables have 19 points each (15 main + 4 near-half); the n = 4 tables 15.

## Limits and disclosures

- State 0…0 only, n ≤ 4 (the near-half probe, q = 0.49 and 0.499, only for n ≤ 3), 21 tables with f ≤ ½; no unequal voter reliabilities, dummy tables, six voters, or study of the `sia` early stop itself.
- The sign-aware rule was found post hoc on #1517's points and registered here before any evaluation of these 351 points. The closed forms were fitted on #1512 and #1517; none of the 351 points was used there. I did not evaluate any of the 351 points with PyPhi before the pre-registration commit; the formula table in hypotheses.md was generated by scratch scripts (not committed) that use PyPhi only to list the partitions of n+1 nodes.
- Table choice: seven non-symmetric tables are hand-written formulas, six are random (seed 20261213), kept only if they had no dummy input, were not symmetric, had f ≤ ½ and a unique minimiser of T at every grid point. Three formula tables I tried first had ties in that minimiser and were replaced before registering. Those NS3E, NS4C, NS4D random tables are the replacements.
- Code written after the pre-registration: all of study.py, and the post hoc breakdown of the `sia` differences (relative and absolute gaps, by table size and t(0)) and of Φ_A misses, which I computed from results.json after scoring. The scored H1–H10 code was not changed after the first run.
- H6 "disagrees" is read as: Φ_sa and Φ_max differ by more than relative 1e-9 and Φ_max does not agree with the minimum within the stated tolerance.
- The tables in hypotheses.md were generated by scratch scripts that are not committed; they use the same formulas as `study.py`, which H1 checks.
- `m_tie` is the all-cuts minimum under the stated tie rule; `m_exact` (plain floats) is also in results.json.
- The stub: `graphillion` is a one-file import stub in `/workspace/obgs-venv`; the system Φ code path used here does not call it.

Reproduce: `python -m org_frontier.studies.sign_aware_edges.study --quick` (formula table and three PyPhi points);
`--compute --jobs 2` for all 351 points (cached).
