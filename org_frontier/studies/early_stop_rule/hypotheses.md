# Hypotheses (committed before the PyPhi run): a closed form for where PyPhi's walk over cuts stops

Open item 3 of `system_phi_any_state` (PR #1101). PyPhi walks its cuts in a fixed order and stops at the first cut whose phi is not positive
(`new_big_phi/__init__.py` 380-392, `shortcircuit_func=utils.is_falsy`; exact lines in FINDINGS). `laws.py` gives a closed form for the stop
position for threshold hubs: it needs no likelihood tables, only counts of agreeing and disagreeing people and a binomial count for the hub link.
For a cut that severs the hub's output to the people in Eh and the people's output to the hub for the people in S, the cause side and the
effect side each have a sign given by a short sum (formula in `laws.py`), and the walk stops at the first cut where either side is not positive.

What was seen before writing this: the closed form was checked against the earlier link formulas of `system_phi_any_state/laws.py` on the 384
cells of `specified_state_ties`, with agreement on the stop position in 384 of 384. That check used no PyPhi. The earlier PyPhi runs
(`system_phi_any_state`, #1101) showed the walk's stop through the cut and phi it reports, but I never read the stop position out of PyPhi.

Test grid (fresh noise settings, none used in an earlier study; 640 cells, all present states): m=2 (k=1,2; four (p,q) pairs: (.03,.25), (.10,.30),
(.20,.10), (.15,.45)); m=3 (k=1..3; the same four pairs); m=4 (k=1..4; (.03,.25), (.20,.10)); m=5 (k=2,4; (.10,.30)). Exact cells in `laws.cells()`,
predictions in `predictions.json`.

The stop position is read out of PyPhi directly: `new_big_phi.sia` is given the list of cuts as a generator that counts how many cuts PyPhi
pulls from it before it stops (PyPhi's walk is sequential in this setup, PARALLEL false). A walk that pulled s+1 cuts stopped at position s
(positions count from 0); a walk that pulled all of them never stopped.

Predicted by the closed form: never stops in 20 cells; stops at position 0 in 96, 2 in 148, 3 in 56, 4 in 126, 5 in 46, 6 in 34, 7 in 12, 8 in 88,
22 in 4, 23 in 5, 26 in 2, 152 in 2, 173 in 1; position 1 in none; no cell goes through PyPhi's short circuit for a missing cause or effect.

- **H1.** The stop position PyPhi shows (or "never") equals the closed form's in at least 99% of the 640 cells.
- **H2.** PyPhi never stops at position 1 (the cut that severs only the people-to-hub links): 100% of the cells. (This came from seeing the earlier grid's predictions; it has no derivation behind it.)
- **H3.** PyPhi reports phi > 0 in exactly the cells where the closed form says the walk never stops: 100%.
- **H4.** PyPhi stops within the first nine cuts (position 8 or earlier) in at least 90% of the 640 cells.

Refutation: any cell off counts against the hypothesis; the post says so and gives the count.
