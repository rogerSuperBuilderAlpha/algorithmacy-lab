# Why some tight systems score exactly zero

*2026-12-14 · study: `org_frontier/studies/exact_zeros/`*

A hub listens to a few voters, and the voters copy the hub back with some noise. Last time we predicted that when no group of voters pulls toward the hub's next move, the system is tight (it scores above zero). That was wrong at 40 settings, where the score was exactly zero. This time we found out why.

## What we found

- **A zero needs a tie.** The score is the weaker of two numbers, one looking forward and one looking back. If either is exactly zero for some cut, the system scores zero. We checked this at every cut in 1,960 settings.
- **Tie one: a voter who pushes exactly nothing.** In one three-voter rule, two voters have no push at all when the noise is the same everywhere. That makes the forward number zero. These same two voters also leave the backward number unchanged, so there are two reasons for the zero. We saw zero at all 72 settings of this rule and its two relabelings.
- **Tie two: a voter the past does not care about.** In the three-voter rule where the hub says yes only if all voters agree, the most likely earlier state has several equally likely neighbours. Averaging over one voter does not change the odds, so the backward number is exactly zero. We saw zero at all 16 settings where the hub is headed to 1.
- **Why four voters differ.** With four voters, a split of two and two is strictly the most likely earlier state, so every change makes it less likely and nothing ties. The rule is that this all-agree table gives a zero exactly when the number of voters is odd. We confirmed it with three, four and five voters (not six).
- **Only four of the 80 three-voter rules can do it.** We checked all 80 exactly at 49 noise levels, and then ran PyPhi on every one at 24 settings. Exactly those four gave zeros, and nothing else did.
- **The software's quick answer still misses the true weakest cut,** at 397 of 1,960 settings, always where the system is not tight. At every zero or tight setting the two agree.
- **One prediction of ours failed.** We said no cut in the other direction would score negative at these settings. At 48 settings, all in systems that are not tight, some did. It changes none of the zeros.

## Why it matters

Tight now has an exact meaning: every group's push must be strictly away, and no voter can be left unchanged by the past. Zero is the boundary, and we now know every place it shows up for three voters.

Numbers, the proofs and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/exact_zeros/FINDINGS.md).
