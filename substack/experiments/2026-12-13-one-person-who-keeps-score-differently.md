# One person who keeps score differently

*Two people follow an app. Some people simply copy the app's last answer. Others also remember
their own last answer: they hold on to a yes, hold on to a no, or flip. An earlier test gave both
people the same habit. We gave them different habits. When the app says yes only if both say yes,
a person who flips their answer breaks the group, unless the other person flips too.*

## The question

Take two people who reach each other through an app. Each person updates from the app's last
answer in one of four ways:

- **copy**: take the app's answer;
- **hold a no**: say yes only if the app says yes and they already said yes;
- **hold a yes**: say yes if the app says yes or they already said yes;
- **flip**: flip their own last answer whenever the app says yes.

We tried all 16 combinations of habits, with an app that says yes only if both say yes (AND), and
with an app that says yes if either says yes (OR). Each ran with no errors and with 10% errors.

We predicted that swapping the two people changes nothing; that one person with the habit known
to break the group (hold a yes under AND, hold a no under OR) is enough to break it; that one
flipping person, with the other copying or using the harmless habit, keeps the group together;
that harmless habits keep the usual score; and that errors do not repair a broken group.

## What we found

**Three predictions held. Two failed, both about flipping.**

**Under AND, flipping works only in pairs.** If both people flip, the group holds together
(score 2.0). If only one flips, the score is 0, whether the other copies or holds a no.

**Under OR, flipping never breaks the group.** One or both flipping people give 2.0.

**One person with the breaking habit is enough.** Under AND, any person who holds a yes gives 0.
Under OR, any person who holds a no gives 0.

**Errors do not repair anything.** 18 setups score 0 with no errors, and all 18 still score 0 with
10% errors.

We also noticed that in a few setups the whole group scores 2.0, but the tightest part the
software reports is the app plus one person, also at 2.0. The group can hang together without being
the tightest unit.

## Why it matters

Habits that look harmless when everyone shares them can split a group when only one person has
them. Under a rule that needs both people to agree, two people who each flip stay in step, but one
who flips drifts out of step with the other.

## Limits

Three-party setups, AND and OR apps only, four habits, one error level.

*Study: [`org_frontier/studies/asymmetric_party_memory/`](../../org_frontier/studies/asymmetric_party_memory/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
