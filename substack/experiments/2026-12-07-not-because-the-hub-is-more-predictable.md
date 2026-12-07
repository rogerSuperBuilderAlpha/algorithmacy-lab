# Not because the hub gets more predictable

*Experiment post, 7 December 2026. Study: `org_frontier/studies/light_pair_why/`.*

In #1376 we found an odd result. A hub decides by a weighted vote: two light parties count once each,
and one heavy party counts twice. When the two light parties' votes are misread together instead of
separately, the hub's integration score Φ goes up, from 0.023836 to 0.040534. In an ordinary
majority, the same kind of shared mistake drives Φ down to zero.

We tested one explanation. The light pair only matters as a pair. If their votes are misread
together or not at all, the hub should more often get the pair right, so its next move should be
easier to predict. We measured how predictable the hub's next move is, averaged over all vote
patterns.

**The weighted hub did become more predictable as shared mistakes grew.** But so did the majority
hub, where Φ fell to zero. A measure that moves the same way in both hubs cannot explain why Φ goes
up in one and down in the other. We also predicted that the information the whole system has about
its next state would rise in the weighted hub. It fell slightly, from 1.562278 to 1.554411.

So the explanation fails. One lead to test next: the information the system has about its *past*
state rises in the weighted hub (0.520759 to 0.558163) and falls in the majority hub (0.412512 to
0.335614). We noticed this after the run, so it is a lead, not a finding.

Numbers: `org_frontier/studies/light_pair_why/results/run_output.txt`.
