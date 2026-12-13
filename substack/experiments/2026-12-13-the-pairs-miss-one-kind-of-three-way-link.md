# The pairs miss one kind of three-way link

*Experiment post, 13 December 2026. Study: `org_frontier/studies/pair_profile_reduction/`.*

An old question about three-way relations is whether they are really just bundles of two-way ones. If they
were, then knowing how tightly each pair in a group hangs together would tell you how tightly the whole group
hangs together. We tested that directly, with the same measure of integration (Φ) the lab uses elsewhere.

The setup is the lab's platform triad: two people who only hear the platform, and a platform that only hears
the two people. We tried every simple version of it: each person can ignore the platform, copy it, or do the
opposite, and the platform can use any of the 16 rules that combine two yes/no inputs. That gives 256 systems.
For each one, in every state it can actually reach (320 in all), we measured the integration of the whole
three-way exchange and of each of its three pairs.

What we found:

- **For most rules, the pairs tell you everything.** When the platform acts like an AND or an OR (it responds to
  one particular combination of inputs), the whole exchange scored 2.0 and so did each person-platform pair. The
  three-way exchange added nothing above its best pair. This held in all 8 such cases.
- **For the either-or rule, the pairs see nothing.** When the platform responds to the two people disagreeing
  (or to them agreeing), every pair scored 0, but the three-way exchange scored 0.5. This held in all 16 such
  cases. Judged by its pairs, this system looks exactly like 192 others that have no integration at all.
- **The two people alone never hang together.** Their pair scored 0 in all 320 cases, as expected when they
  only reach each other through the platform.
- **No pair ever beat the whole.** In none of the 24 integrated cases did a pair score higher than the
  three-way exchange.

All five of our advance predictions held. A check came first: the standard AND platform with two copying
people scored 2.0, the value the lab has published for it.

The short version: in this setup, a three-way exchange reduces to its pairs except when the platform's rule is
about the relation between the two people (same or different). That relation lives only in the three-way
whole, and no two-way view can see it.

*Correction, 13 December 2026:* the "320 reachable cases" above are the cases where the software accepted the whole group and all three of its pairs. It accepts the whole group in 840 cases and rejected at least one pair in the other 520. Counting all 840, there are 48 integrated cases rather than 24, and the conclusions are the same. Details are in the follow-up study, `org_frontier/studies/pair_profile_followups/`.

*Limits:* no noise, one network shape, three parties. Every number here comes from the study's committed run.
