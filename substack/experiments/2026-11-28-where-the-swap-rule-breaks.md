# The swap rule for two kinds of noise breaks when the strongest state changes. One formula with the roles reversed fits all 27 cases.

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/swap_state_switch/`.*

Last time we tested a swap rule for two kinds of noise in "any one" and "all must agree" votes. The first kind is reading noise η:
the coordinator misreads the parties. The second is the flip rate ε: each party flips the copy it takes from the coordinator.
The rule said the lower noise costs (1 − noise)^n, with n the number of voters, and the higher noise sets the starting
Φ. It held when reading noise was the larger one, and it failed at the widest gaps when the flip rate was larger, always on the
low side. This time we asked what takes over where it fails. Our guess was a change of which state of the group gives the largest
Φ. We wrote down the guess, said what we had peeked at, and tested it on 62 new runs. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- **The rule fails when the largest-Φ state of the reading-noise-only group changes.** With only reading noise, the largest
  Φ comes from the all-off state until the noise reaches a switch point, then from the state with the coordinator off and
  every party on. At the switch the group's Φ drops sharply: from 0.311846 to 0.025598 for three voters (0.35 to 0.375), from 0.466204
  to 0.008693 for four (0.30 to 0.325), and from 0.536868 to 0.002339 for five (0.275 to 0.30).
- **That explains every hit and miss.** At 27 of 27 new cases with the flip rate above the reading noise, the swap rule matched
  exactly when the flip rate was below the measured switch point, and in all 27 the all-off state gave the largest Φ.
  It matched at 7 and missed at 20.
- **The "all must agree" versions are mirror images.** For three and four voters the "all must agree" Φ equalled the "any one"
  Φ to nine decimals at all 8 cases.
- **Our predictions of the switch points mostly missed.** We predicted 0.400, 0.325 and 0.275 for three, four and five voters.
  We measured 0.375, 0.325 and 0.300, so one of three was exact and the other two were one grid step (0.025) off. That
  prediction is refuted.
- **The rule was always a lower bound, but not by a fixed margin.** Real Φ was at least the rule's value at all 27 cases. We had said
  it would be more than 4 times larger at every miss, and that failed: three voters at flip rate 0.475 gave 3.743 times.
  Other misses ran from 5.526 to 174.398 times.

Two of six predictions were refuted and four were supported.

## What we saw only after the run (post-hoc)

The size of the miss was the same at every reading noise for a given flip rate. That suggested the same formula with the roles
reversed: whole Φ = (1 − η)^n times the Φ you get with no reading noise and flip rate ε. We then ran those no-reading-noise cases.
The reversed formula matched all 27 new cases to nine decimals. It also matched all 5 earlier misses, for example 0.042148287
for three voters at (0.15, 0.45) and 0.169915906 for five voters at (0.05, 0.35). We found it after seeing the data, and it has no
fresh holdout test yet.

## What it means

When the flip rate is the larger noise, the reading noise costs (1 − η)^n and the flip rate sets the starting Φ. When the
reading noise is the larger one, it is the other way around. We still don't know why the switch happens where it does, or why the
all-off state's Φ turns negative past it. Those are the next things to find.

*Reproduce:* `python org_frontier/studies/swap_state_switch/run.py --write`, then
`python org_frontier/studies/swap_state_switch/posthoc.py --write`
