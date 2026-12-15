# We re-ran our findings on brand-new examples. Most held; one did not.

*Algorithmacy lab, experiment notes — December 13, 2026*

For seven rounds we kept slicing the same batch of about 3,000 small four-part systems to ask how one measure of
"togetherness" (Φ, from integrated information theory) relates to how the systems behave over time. Re-slicing one batch
can fool you: a pattern can be a quirk of that batch. So this time we drew a fresh batch of 1,800 systems, using the same
recipe but a new random seed fixed in advance, and re-tested seven results. We wrote down beforehand what would count as a
pass, a fail, or "can't tell".

## What we found

- **Held up.** Systems with more togetherness tend to settle into more repeating loops. The strength of that link was almost
  identical on the new batch (0.153 vs 0.156). Part of togetherness's link to the total number of resting patterns runs
  through those loops, as before. A simple count of how touchy each part is to its inputs still tracks loops better than
  togetherness does, though by a smaller margin. And one feature we had suspected of hiding a link (how many pairs of parts
  hold each other back) still does not.
- **Can't tell.** Togetherness's link to single resting points was small in the old batch and is still small (0.051), but
  just over the line we set for "near zero". And the earlier finding that holding touchiness fixed reveals a hidden link to
  resting points did not show up: on the new batch that link was already visible without any adjustment.
- **Did not hold.** Earlier we reported that once you compare only systems with the same touchiness, togetherness says
  almost nothing extra about loops. On the new batch it still says something (0.060, keeping about half of its raw strength).
  That earlier conclusion was too strong.

## Why it matters

Four of seven results replicated cleanly, two are open, and one reversed. The core link between togetherness and loops looks
real. The claim that touchiness fully explains it does not survive fresh data, which is exactly why we check.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_fresh_replication/`](../../org_frontier/studies/ergodic_n4_fresh_replication/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
