# four_voter_phi_q_dependence — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0 0 0 0 0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`085b19db4`), before the study code (`df706c013`, pushed while the full run was going, unchanged afterwards) and before any PyPhi evaluation of this study's points; not amended after the push. The exact windows, the closed form for σ, the choice of q values and the formula's predicted crossings were made with exact arithmetic and formula code before registering (hypotheses.md says so). The tables, p and bracket ends are the same as #1556's orientation-a, p = 0.05 cells for these three windows, at different q. The first PyPhi numbers of this study were the six points of `--quick`, run after the commit.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (18 cell rows, 54 inner rows), `results/results.json`.

**Scores: H1–H6 all SUPPORTED (6 of 6). No hypothesis was refuted.**

## The answer

**The sign change of the all-cuts minimum Φ does not depend on q: at every q it is at the window's left edge a, the root of τ0 = f.** Three windows (w01, w05, w21 of #1549), p = 0.05, orientation a, six q each (18 cells). For each cell a 14-step PyPhi bisection of η between a − δ and a + δ (δ = a tenth of the reachable width, as in #1556) gave:
- **Same crossing at all six q of a window, to every printed digit** (the bisections took the same sign at every step). The middle of the final bracket is at a + 7.4e-8 (w01), a + 1.96e-7 (w05) and a − 3.5e-8 (w21); the final brackets are at most 6.07e-7 wide and contain the exact a at 18 of 18 cells (H3: 12/12 cells with q = 0.05, 0.2, 0.35, 0.475; H4: 18/18 within 2e-6 of the formula's crossing, the largest difference 1.95e-7).
- **Low end Φ > 0 and no class negative, high end Φ < 0**, as predicted, with σ and negative classes equal to the formula's at both ends of all 18 cells (36 end points; H2). At the four σ = 0 values of q the only negative class at the high end is {0 1 2 3}.
- **Φ changes in size with q, not in place.** At the high end of w01, min Φ is −1.174e-2 at q = 0.05, −5.90e-3 at 0.2, −2.57e-3 at 0.35 and −1.095e-3 at 0.475; at the low end it is +7.3e-4, +7.3e-4, +6.7e-4 and +1.16e-3. For w05 and w21 the size at both ends shrinks about 10.7-fold from q = 0.05 to q = 0.475 (e.g. w21 low end +8.06e-4 to +7.5e-5); w01 is not monotone at the low end.

**Just past the point where σ flips (q within 0.0063 of ½).** At q = q*(p, a + δ/4) and q*(p, a + 3δ/4), σ is 0 up to a point inside the bracket and 1 beyond it (6 cells, q = 0.495369 to 0.499622). The crossing is still at a (the same brackets as at the other q). The 54 inner points (9 per cell, η from a − 4δ/5 to a + 4δ/5 in steps of δ/5) show why: just right of a, σ is still 0 and {0 1 2 3} is negative (min Φ is only −7.1e-8 at the inner point next to a in w01, and −1.2e-5 one step further right in w21, where the point next to a is +2.0e-8, just left of a); after the flip σ = 1, the negative classes are the other 14 sets, and min Φ is −3.5e-3 to −1.4e-2, so Φ stays negative across the flip. PyPhi's σ, negative classes and the sign of min Φ equal the formula's at 54 of 54 points (H5). No sign change appears at the flip.

**`sia` next to the true minimum (reported, not studied).** The minimum is the smallest Φ/E over all partitions, ties to the larger Φ.
- Over the 342 points (336 distinct PyPhi evaluations; 6 inner points coincide with the first bisection midpoint) `sia` equals it at 322, is above it (less negative) at 20 and **never below it**.
- The 20 are exactly the points where PyPhi's σ is 1 (20 of 20; at the 316 distinct σ = 0 points it equals the minimum at 316 of 316): 6 high ends, 2 more bisection midpoints and 12 inner points of the flip cells. There `sia` Φ is 0.41 to 0.58 times the minimum.
- The sign of `sia` Φ matches the sign of the minimum at 342 of 342 points (H6).

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the 18-cell and 54-inner tables and the window facts | 72/72 rows, every left edge a τ0 = f root — SUPPORTED |
| H2 | σ, negative classes and sign of min Φ equal the formula's at both ends | 18/18 cells (36/36 ends) — SUPPORTED |
| H3 | crossing within 2e-6 of a at q = 0.05, 0.2, 0.35, 0.475 | 12/12 — SUPPORTED |
| H4 | crossing within 2e-6 of the predicted crossing, all q including flip cells | 18/18, largest 1.95e-7 — SUPPORTED |
| H5 | inner points across the σ flip: sign, classes and σ as predicted | 54/54 — SUPPORTED |
| H6 | sign of `sia` Φ = sign of the minimum | 342/342 — SUPPORTED |

## Limits and disclosures

- Four voters, three of the 12 windows, p = 0.05, orientation a (p = 0.3 and orientation b gave the same crossing in #1556), state 0 0 0 0 0. The effect of q on the crossing is shown for q from 0.05 to ½ − 0.000378; q does not enter τ0 or the gains, only σ, which is why the crossing is expected not to move; this study confirms that at 18 cells and does not prove it for all tables.
- The flip q lie within 0.0063 of ½: at η = a, q* = ½ and it falls slowly as η grows, so "past the flip" is only reachable that close to ½.
- The crossing is located to about 1e-6 (14 steps); the final brackets are identical across the six q of a window because the signs agree at every step.
- The bisection assumes one sign change per bracket; only the 6 flip cells have inner points (9 each), and the inner points next to a lie 4e-7 to 5e-7 from it, where min Φ is as small as 2e-8 in size.
- `study.py` was written after the pre-registration, with #1556's code as the model (nothing is imported from it). H1 checks that it agrees with the registered tables and window facts.
- No reliability ε vectors, dummy tables, six voters, κ or fifth-voter threshold; no study of the `sia` early stop.

Reproduce: `python -m org_frontier.studies.four_voter_phi_q_dependence.study --quick` (about 25 s); `--compute --jobs 2` for all 342 points (about 9 minutes cold); `--formulas` for the window facts.
