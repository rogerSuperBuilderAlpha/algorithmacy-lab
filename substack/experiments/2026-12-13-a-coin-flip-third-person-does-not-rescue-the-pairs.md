# Make the third person a coin flip and the pairs still miss the either-or link

*Experiment post, 13 December 2026. Study: `org_frontier/studies/pair_profile_followups/`. Follows the earlier post, "The pairs miss one kind of three-way link".*

Last time we found that for three parties (two people and a platform), the pairs inside the group predict how tightly the whole group hangs together, except when the platform responds to whether the two people agree. In that case every pair scored 0 and the whole scored 0.5. Two objections came up. Maybe holding the left-out person at one fixed value is what hides the link. And maybe real systems are noisy. We tested both with the same measure of integration (Φ).

**Treating the left-out person as a coin flip.** For each pair, we replaced the third party with a fair coin instead of a fixed value. A check came first: where the platform ignores the second person, this gives the same answer as before in all 64 cases.

- **The either-or link is still invisible.** In all 16 cases, every pair scored 0 while the whole scored 0.5.
- **The AND/OR ties break.** In all 8 cases where the whole and its best pair both scored 2.0 before, the best pair now scores 1.0. The whole is strictly higher.
- **The two people alone still score 0**, in all 320 cases.

**Adding noise.** Each party's next state is flipped with a probability e. A check came first: the standard AND platform with copying people scored 1.533412, 1.155438 and 0.610634 at e = 0.05, 0.10 and 0.20, the values the lab has published.

- **The AND/OR ties split upward.** At 10% noise, the whole scores 1.155438 and the best pair 0.655332, in all 8 cases.
- **The either-or gap holds in half the states.** At 10% noise, every pair still scores 0. In four of the eight states of each either-or system, the whole scores +0.376945. In the other four it scores -0.331635. The prediction that the whole beats its pairs in every state failed: it held in 32 of 64 cases, and again in 32 of 64 at 5% and at 20%.
- **The two people alone still score 0**, in all 2,048 cases.

The negative numbers are what the software returned. We did not clamp them and have not yet worked out what they mean, so that is the first thing to chase next.

**A correction.** The earlier post said 320 reachable cases. That number counted only the cases where the software accepted the whole group and all three pairs. The software accepts the whole group in 840 cases. In the other 520 it rejected at least one pair, even though the whole group's state was reachable. Counting all 840, the integrated cases are 48 rather than 24 (32 either-or, 16 AND/OR-like). The conclusions are the same: in every either-or case the accepted pairs score 0, and in every AND/OR case they score 2.0.

*Limits:* one network shape, three parties, one kind of noise on every node, and an unexplained sign. Every number here comes from the study's committed run.
