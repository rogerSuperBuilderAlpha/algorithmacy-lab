# Does the sign change of tightness move with the voters' copying noise?

*2026-12-14 · study: `org_frontier/studies/four_voter_phi_q_dependence/`*

A hub listens to four voters through a rule, and the voters copy the hub back, with some noise q. We measure how tightly the setup holds together with one number, Φ (tightness). Tightness turns negative when cutting some voters off would move the hub's own reading towards its next move. Last time we found that, in each range of hearing noise where only all four voters together do that, tightness changes sign exactly at the start of the range. We had tested one value of q per range. This time we ask whether that start moves when q changes.

## What we found

- **It does not move.** In three ranges we tried six values of q each, from 0.05 up to 0.4996 (just under the largest possible, one half). For each we narrowed the noise to a window under 0.0000007 wide with the exact PyPhi software. At all six values of q, tightness changes sign at the same place, and the start of the range lies in that window every time (18 of 18).
- **Tightness changes in size, not in place.** In two of the three ranges it is about 11 times smaller at q = 0.475 than at q = 0.05; the sign change stays put.
- **Even when the hub's own reading flips, it does not move.** For q very close to one half, the hub's reading flips from 0 to 1 partway through the range. We checked 54 settings across the flip. Just after the start of the range tightness is already negative, and it stays negative after the flip. What changes is which groups of voters move the hub's reading: only all four before the flip, the other 14 groups after it. The formula named the groups correctly at all 54 settings.
- **The software's quick answer is not always the weakest cut.** At 322 of 342 settings it matched the weakest cut, and at 20 it was less negative, never more negative. All 20 are settings where the hub's reading is 1; where the reading is 0 it matched every time. We report this but did not study why.

## Why it matters

The place where tightness turns negative is set by the rule and the hearing noise alone, and not by how noisy the voters' copying is. That makes the start of each range a number we can compute exactly, whatever q is.

Numbers, the formula and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/four_voter_phi_q_dependence/FINDINGS.md).
