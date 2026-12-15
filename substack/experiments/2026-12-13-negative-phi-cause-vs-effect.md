# A negative Φ only shows up where the rules say "this can't happen"

*Study: [`org_frontier/studies/negative_phi_cause_vs_effect`](../../org_frontier/studies/negative_phi_cause_vs_effect/) (FS-32). Every number below comes from `study.py` in that folder.*

Last time we found that PyPhi's negative Φ values on three-person setups had two things in common. The minus sign always
came from the "where did this come from?" side of the calculation (the cause side), never from the "where does this go
next?" side. And it only appeared in states the setup's own rules could never produce without noise. Three people is a
small sample, so we tried many more setups.

**What we tested.** First, hubs: one coordinator who listens to two, three or four people and decides by a vote rule
(anyone, everyone, a majority, or weighted votes where one person counts double or triple), while everyone else copies the
coordinator. Second, fifteen four-person setups: everyone-must-agree, anyone-will-do, majority, odd-one-out, last week's
platform setups with a second worker or a second client, and simple rings and chains. We scored every state of every setup
at four noise levels: 2,752 states in all.

**The rule held everywhere.** 1,535 states came out negative. Every one was cause-side. Not one was effect-side or negative
on both sides. And every one sat in a state the noise-free rules cannot reach. In a hub this is easy to see: everyone copies
the coordinator, so in a reachable state everyone agrees. Every negative hub state had people who disagreed.

**One prediction failed, in a useful way.** We guessed that some "impossible" states would still score positive. None did.
All 312 positive states were reachable. Impossible states were either negative (1,535) or exactly zero (449). So the sign
of Φ tracks a simple question: can the rules produce this state at all?

**A second prediction failed too.** Last time the number of negative states did not change with noise. Here it usually
falls as noise rises (for the four-person "anyone" hub: 28, 22, 13, 13 states).

**Does it matter for our results?** Not for the headline numbers. Replacing negatives with zero never changed any setup's
best score, the state where the best score occurs, or how setups rank by best score. It did change averages over states,
and how setups rank by average. Any result that averages Φ over states should say how it treats negatives.

**What we take from it.** A negative Φ does not mean a group is "less than its parts" in some real situation. It means
you asked about a situation the group's own rules never create.
