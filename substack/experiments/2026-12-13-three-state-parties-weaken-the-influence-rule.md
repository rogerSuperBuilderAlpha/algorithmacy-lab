# When people have three settings instead of two, the influence rule gets weaker

*13 December 2026 · study: `org_frontier/studies/ternary_two_condition/`*

The lab has a two-part rule for who ends up inside the tightly bound core of a coordination setup. First,
a party has to both respond to the setup and affect it. Second, the more a party can change what the
system in the middle does next, the more likely it is to be in the core. That rule was checked on parties
with two settings, on and off. Real people have more than two: idle, engaged, overloaded. So we asked
whether the rule still holds when every party has three settings.

## What we did

We built 1,200 random three-party setups where each party has three settings: 600 where every party
responds to the other two, and 600 where a worker and a counterpart reach each other only through a system
in the middle. For each setup we computed exactly which parties form the core, and how much each party can
change the others. We wrote down what we expected before running anything.

## What we found

- More influence still means a better chance of being in the core. In the first set the chance climbs
  from 40% to 87% as influence rises; in the second, from 0% to 63%.
- But the rule is weaker than with two settings. Our score for how well influence predicts membership
  was 0.603 and 0.588, against 0.695 with two settings (and our bar of 0.60).
- Full influence no longer guarantees a place. With two settings, a party that could always change the
  outcome was always in the core. With three settings, in the middle-system setups, that happened in only
  254 of 404 cases (63%).
- The middle system rarely holds both people at once: both were in the core in 49 of 600 setups (8%).

## What we could not test

Random three-setting rules almost never ignore an input, so none of our 1,200 setups had a party that
failed the first part of the rule. That part is untested here. That was a design mistake, and the next run
plants such parties on purpose.

## What this does not show

These are small, made-up setups with three parties and fixed rules. Nothing here is about real workplaces yet.

*Every number above is in `org_frontier/studies/ternary_two_condition/results/analyze_output.txt` or
`FINDINGS.md`.*
