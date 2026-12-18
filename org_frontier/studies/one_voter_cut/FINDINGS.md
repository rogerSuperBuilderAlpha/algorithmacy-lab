# one_voter_cut — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition` (cause φ, effect φ, class, cut edges), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi value cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`2ad1ec949`), before any study code on this branch or any PyPhi evaluation of the 180 grid points; they were not amended.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 180 rows), `results/results.json`.

**Scores: H1, H2, H3, H4, H8, H9, H10 SUPPORTED; H5, H6, H7 REFUTED (7 of 10).**

## The answer

**The cost of each cut is an exact formula, and the cause side is usually the limiting side.** For a cut that severs the voter→S edges of the voters in K and the S→voter edges of the voters in M, the hypotheses.md formulas for φ_c and φ_e match PyPhi's value for the one-voter classes (K = {j}, every j) and the hub class (K = all voters) at 180 of 180 points, on both sides (H4); φ depends on (K, M) only (H2, 180/180); the specified states are as derived (H3, 180/180). The cut that isolates voter j makes S read that voter as a fair coin, so the table seen by S is the average of its two sub-tables with voter j fixed to 0 and to 1; the hub cut makes S read all voters as fair coins (τ = f). With σ = 0 and x* = 0…0 the cause side is ρ times the effect side for every cut, ρ = 1 / [2ⁿ(1−F)((1−q)ⁿ + qⁿ)]: φ_c = ρ·φ_e at 88 of 88 such points (H8 i), ρ < 1 at all 180 points, and at the 84 positive ones with |ρ − 1| > 1e-3 the minimising partition has the cause side smaller (84/84, H8 ii). Over all 155 positive points the all-cuts minimum partition has φ_c ≤ φ_e at 153; the two exceptions are NOR2 (p = 0.05, η = 0.3) at q = 0.49 and q = 0.499, where the effect side is smaller (φ_c = 0.008903 against φ_e = 0.007297 at q = 0.49). #1512 used the effect side only, which is why its predicted Φ was too large.

**"Smaller of the one-voter cut and the hub cut" (Φ_A) is right at 123 of the 155 points where Φ is positive, and wrong at exactly the 32 predicted ones.** Φ is positive at 155 points and not positive at 25. Φ_A fails at the 3 ALLSAME4, η = 0.22 points, where a cut of two voters wins (k = 2), and at 29 of the 36 near-half points (q = 0.49, 0.499), where cutting the S→voter edges wins (k = 0, m ≥ 2). The pre-registered Φ_fam (all classes, edge count = most edges) matches the all-cuts minimum at 155 of 155 positive points, but at 165 of 180 points overall (H7 refuted, below).

**Which cut wins, positive points with q < 0.49 (123 points).** The hub cut wins at parity-like tables: XOR2, XNOR2, W02OF3 and XOR4 at 12 of 12 points each, because averaging over one voter's reading already gives τ_j = f, so φ_iso = φ_hub and the hub's edge discount (n² against n edges) decides. The one-voter cut wins at AND2, AND3, ATMOST1OF3 (12 of 12 each) and NOR2 (9 of 9); EXACT2OF3 is split (hub 6, one-voter 6) and EXACT2OF4 mostly hub (hub 9, one-voter 3). Per-rule table below.

**`sia` next to the true minimum.** `sia` Φ equals the all-cuts minimum (tie rule) at 180 of 180 points, including the 25 where it is not positive; no point shows the early stop making `sia` larger than the minimum in this grid (H9: positive points 155/155 within the near-minimum set, 123/123 equal at q < 0.49). My plain-float re-computation of PyPhi's key (m_exact) differs from the tie-rule minimum at 17 points, all with q ≥ 0.49, where φ/E is the same for every |M| to rounding; there PyPhi returns the larger φ, as the tie rule does. Smallest positive minimum: 1.70e-06; largest: 0.2812.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | decimal formulas reproduce the hypotheses.md table | 180/180 — SUPPORTED |
| H2 | φ_c, φ_e depend on the class (K, M) only | 180/180 — SUPPORTED |
| H3 | effect state (σ, 0…0), cause state (0, x*) | 180/180 — SUPPORTED |
| H4 | closed forms for the one-voter and hub classes, both sides | 180/180 — SUPPORTED |
| H5 | Φ_A equals the all-cuts minimum exactly where the table says Φ_A = Φ_fam, and is larger than it at the 32 flagged points | 164/180 — REFUTED (15 non-positive points where Φ_A ≠ minimum, and AND3 at p = 0.05, q = 0.499, η = 0.12, where Φ_A = 5.348e-4 is below the minimum 6.157e-4) |
| H6 | near-half probe: Φ_fam equals the minimum at 36 points; at the 29 flagged ones the class has k = 0, m ≥ 2 and Φ_A is larger | 35/36 — REFUTED (the AND3 point above: Φ_A is wrong, but below the minimum) |
| H7 | Φ_fam equals the all-cuts minimum at all 180 points | 165/180 — REFUTED (15 points, all with Φ not positive: NOR2 η = 0.46 at 3 cells; W03OF3 η = 0.36, 0.46 at 3 cells; ALLSAME4 η = 0.36, 0.46 at 3 cells) |
| H8 | (i) φ_c = ρ·φ_e at the 88 points with σ = 0, x* = 0…0; (ii) the minimum is cause-limited iff ρ < 1 | (i) 88/88, (ii) 84/84 — SUPPORTED |
| H9 | positive points: `sia` Φ is a near-minimum value; at q < 0.49 it equals the minimum | 155/155; 123/123 — SUPPORTED |
| H10 | the predicted class sizes (k, m) are those of a near-minimum partition | 155/155 — SUPPORTED |

## Why H5, H6 and H7 failed, and the repair (post hoc)

PyPhi chooses the cut with the smallest φ divided by the number of cut edges. For φ > 0 the cut with more edges has the smaller φ/E, so I registered E = the most edges in the class. For φ < 0 it is the other way round: fewer edges make φ/E more negative. At the 15 failing points the all-cuts minimum is the hub class cut with the fewest edges (for example NOR2, p = 0.05, q = 0.15, η = 0.46: formula Φ_fam = −0.01998, minimum −0.03800, the hub class with 2 cut edges instead of 4); the per-cut φ values were right throughout (H4). The failing points all have t(0) = 1 (NOR2, W03OF3, ALLSAME4) and are all at η ≥ 0.36.
Post hoc (not pre-registered): with E = most edges when φ > 0 and fewest edges when φ < 0, Φ_fam equals the all-cuts minimum at **180/180** points (155/155 positive, 25/25 not positive), and Φ_A at 148/180 (123/155 positive, 25/25 not positive; the 32 misses are the flagged ones). This repair was fitted to these points and needs a fresh test (BACKLOG item 1). The AND3 near-half point is not a formula error: Φ_A is the φ of the best of its two candidate cuts, which is lower than the larger-φ cut that wins the tie.

## Per-rule summary

Positive points with q < 0.49 by winning class; "near-half" is the number of positive points at q = 0.49, 0.499 (where S→voter cuts win at 29 of 36); Φ_A misses among positive points; Φ_fam (pre-registered) agreements.

| rule | W | points | positive | winning class at q < 0.49 | near-half positive | Φ_A misses | Φ_fam agrees |
|---|---|---:|---:|---|---:|---:|---|
| NOR2 | {0} | 16 | 13 | one-voter 9 | 4 | 4 | 13/16 |
| AND2 | {2} | 16 | 16 | one-voter 12 | 4 | 4 | 16/16 |
| XOR2 | {1} | 16 | 16 | hub 12 | 4 | 4 | 16/16 |
| XNOR2 | {0,2} | 16 | 16 | hub 12 | 4 | 4 | 16/16 |
| EXACT2OF3 | {2} | 16 | 16 | hub 6, one-voter 6 | 4 | 4 | 16/16 |
| AND3 | {3} | 16 | 16 | one-voter 12 | 4 | 2 | 16/16 |
| ATMOST1OF3 | {0,1} | 16 | 16 | one-voter 12 | 4 | 4 | 16/16 |
| W02OF3 | {0,2} | 16 | 16 | hub 12 | 4 | 3 | 16/16 |
| W03OF3 | {0,3} | 16 | 0 | - | 0 | 0 | 10/16 |
| EXACT2OF4 | {2} | 12 | 12 | hub 9, one-voter 3 | 0 | 0 | 12/12 |
| XOR4 | {1,3} | 12 | 12 | hub 12 | 0 | 0 | 12/12 |
| ALLSAME4 | {0,4} | 12 | 6 | k2m0 6 | 0 | 3 | 6/12 |

## Limits and disclosures

- State 0…0 only, n ≤ 4, 12 symmetric tables with f ≤ ½; no unequal voter reliabilities, dummy tables, six voters, or study of the `sia` early stop itself.
- The derivation was fitted on #1512's cached 222 evaluations (Φ_fam 159/159, Φ_A 158/159 there), and I ran four single PyPhi points outside the grid before registering, as disclosed in hypotheses.md. The 180 grid points were evaluated for the first time after the commit.
- Tolerance change in H1: the table prints ρ to 4 decimals, so H1 compares ρ to 6e-5 absolute (hypotheses.md said relative 2e-6); σ, x*, class sizes, Φ_A and Φ_fam were compared as registered.
- Code added after the pre-registration, after seeing H5 and H7 fail: `edges_min`, `choose_sign_aware` and `posthoc` in study.py, which produce the post hoc section; `results.json` is written in compact form. The scored H1–H10 code was not changed.
- The tables in hypotheses.md were generated by scratch scripts that are not committed; they use the same formulas as `study.py`, which H1 checks.
- `m_tie` is the all-cuts minimum under the stated tie rule; `m_exact` (plain floats) is also in results.json.

Reproduce: `python -m org_frontier.studies.one_voter_cut.study --quick` (formula table and three PyPhi points);
`--compute --jobs 2` for all 180 points (cached).
