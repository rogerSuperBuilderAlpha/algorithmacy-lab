# Why five voters count as one bit

*13 December 2026 · from the lab's study [`onset_derivation`](../../org_frontier/studies/onset_derivation/)*

In our voting setups, one coordinator reads every voter's vote, sometimes misreading it, and the voters then copy
whatever the coordinator decided. Push the misreading rate high enough and the lab's measure of how bound
together the group is (Φ) turns negative. Earlier today a study found an equation for exactly when that
happens. But the equation was found by adjusting it until it matched known answers. Its key piece, a "+1", had no
explanation.

## What we did

We worked the equation out from scratch, from the voting rule and the definitions in integrated information
theory, using exact fractions and without taking any numbers from PyPhi. Then we checked every piece against PyPhi.

## What we found

- **The equation comes out exactly.** Our derived version gives the same tipping point as the earlier one for all
  13 voting rules, matching it to the last digit our root finder keeps, and within 5 in 10 billion of the
  published values.
- **The "+1" is the voters acting as one.** Every voter copies the coordinator, so they always move together.
  Averaged over everything the group could be doing, "all voters say no next" happens half the time, whether there
  are two voters or five. Together they carry one bit, not one bit each. Treating them as independent gives
  "+ the number of voters", which is the version that failed earlier today.
- **Every piece matches PyPhi** to within one part in a trillion, in 52 checks across the 13 rules.

## Why it matters

A number that only matches known answers is a description. A number that follows from the definitions explains
something: here, that how many voters a group has matters much less than the fact that they all follow one leader.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`.*
