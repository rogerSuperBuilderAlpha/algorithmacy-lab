# Equally unreliable is better than unevenly reliable

*Two people work through an app, and one of them makes more mistakes than the other. We expected
the group to hold together less as either person got sloppier. Instead, it holds together best
when both make mistakes at the same rate. A careful person paired with a careless one splits the
group more than two equally careless people do.*

## The question

Take our simplest three-way setup: the app says yes only when both people say yes, and both
people follow the app. Now let each person get it wrong some share of the time: 0%, 5%, 10%, 15%,
20%, 30%, 40% or 50%. That is 64 pairings. We ran all of them with an error-free app, and again
with an app that is wrong 10% of the time.

We predicted that:

- swapping the two people would change nothing;
- a person who is wrong half the time, which is the same as random, would break the group;
- spreading a fixed amount of error evenly would be better than piling it on one person;
- more error would never help;
- with one careful and one careless person, the careless one would drop out of the tightest part.

## What we found

**Four predictions held. "More error never helps" failed.**

With no errors at all, the group scores 2.0. Make one person wrong just 5% of the time and the
score falls to 0.88. Make **both** wrong 5% of the time and it is 1.67, almost twice as high.

That pattern runs across the whole table. The best score in any row is where both people are
equally error-prone. We found 12 places where adding errors to the more careful person raised the
score, and every one of them was a step that made the two equal.

Away from that line, the three no longer form the tightest unit. The app and the more careful
person hold together on their own, and the careless person drops out.

When the app itself is wrong 10% of the time, small differences between the people stop
mattering: any pair of people both at 10% or below stays one unit, with scores from 1.16 to 1.19.
Once one person is sloppier than the app and the two are unequal, the score halves.

## Why it matters

A platform that pairs a reliable user with an unreliable one does not get the average of the two.
It gets a pair, the platform and the reliable user, with the other person on the outside.
Matching people by reliability does more to keep the three-way relationship intact than making
either person more reliable on their own.

## Limits

One setup ("yes only if both say yes"), one kind of error, two app error levels.

*Study: [`org_frontier/studies/asymmetric_party_noise/`](../../org_frontier/studies/asymmetric_party_noise/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
