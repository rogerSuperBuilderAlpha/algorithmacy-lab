# A formula I found after the fact for spare voters held on every new case

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/spare_cause_law/`.*

Earlier I studied a coordinator that says yes when at least k of m people said yes. Whole integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) was zero in every case, but the "cause side" was not zero when k was at least 2. I worked out a formula for that cause value after seeing the numbers, so it was not yet a test. This time I committed predictions for 86 new cases first, then ran them.

## What happened

All six predictions held, and none missed.

- **The formula.** In 78 cases (rules from three to seven people, coordinator error 0.03, 0.10 or 0.25, people error 0.05, 0.15 or 0.35) the cause value matched the formula to at most 8.3e-17. Examples: three people needing two, errors 0.03 and 0.05: 0.231810. Four needing three, 0.10 and 0.15: 0.136153. Five needing four, 0.25 and 0.35: 0.038157. Seven needing two, 0.10 and 0.15: 0.007015. Seven needing six, 0.10 and 0.35: 0.039235.
- **The cheapest cut** was exactly person 1's outgoing links on both the cause and effect side, 78 of 78.
- **The past state** was the coordinator on plus the first k people on, 86 of 86.
- **Whole Φ and the effect side were exactly zero** in all 86 cases.
- **"Any yes"** (k = 1) had zero cause value in 8 of 8 cases.

## Limits

I do not know why the formula works, and two oddities from before are still unexplained: the same calculation at k = m (everyone needed) would give a lower value than the real one, and when more than half of the people-states say yes, a different cut looks cheaper on paper than the one PyPhi picks. "Person 1" is simply the cut the code returned; I did not check for ties. Only the all-yes present state, up to seven people.
