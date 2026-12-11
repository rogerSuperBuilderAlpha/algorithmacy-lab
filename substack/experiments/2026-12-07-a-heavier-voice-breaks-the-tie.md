# A heavier voice removes the inflated score

*Earlier today we found that "anyone says yes" and "everyone says yes" groups get a score three
times larger than their cheapest cut, because of how the software breaks ties. Here we gave one
member's vote double weight. Whenever that changed the voting rule, the inflation went away.*

## The question

A coordinator listens to three people and sometimes mishears them. Our score measures how much
the group holds together. The software tries every way of cutting the group and reports the
cheapest. When several cuts tie, it reports the biggest number among them.

We gave the first person a vote worth two. Then we tried four rules:

- "anyone says yes";
- "the first person, or both of the others";
- "the first person and at least one of the others";
- "everyone says yes".

With a heavy first vote, the first and last rules are the same as before. The middle two are new.

We predicted that:

- the two new rules would show no inflation;
- for those rules, the tie would be between the two lighter people;
- the two new rules would score the same.

## What we found

**All three predictions held.**

The "anyone" and "everyone" rules behaved exactly as before: seven tied cuts, and a reported score
of 1.85 (or 1.04 with more noise), three times the cheapest cut.

The two new rules had just two tied cuts: splitting off one of the lighter people. Both give the
same number, so nothing is inflated. The scores were small, 0.018 (or 0.024), and the same for both
rules.

## Why it matters

The inflated scores belong to rules where everyone counts the same and one voice is enough, or
every voice is needed. Change the rule and the inflation goes away. Comparisons between these
groups and the even ones need to account for this.

## Limits

One weight pattern, three people, two noise levels, one state each.

*Study: [`org_frontier/studies/weighted_hub_tie_split/`](../../org_frontier/studies/weighted_hub_tie_split/). Numbers come from `results/run_output.txt` there.*
