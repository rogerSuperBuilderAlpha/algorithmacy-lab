# A longer chain with a learner

In the usual setup, the parties hear the mediator directly. A learner turns on when the mediator and all three parties are on, and then stays on. In the tight networks, starting from everyone off, that learner never turns on. In the loose networks, it can. This study asks whether those two facts still hold when the parties hear the mediator only through a chain of two people, each of whom sometimes flips the bit they pass along.

The new network has seven people: the mediator, three parties, two relays, and the learner. The first relay copies the mediator and flips it with a 10% chance. The second relay copies the first and flips it with the same chance. The parties hear the second relay, not the mediator. The learner's rule is unchanged: it turns on when the mediator and all three parties are on, and then stays on. The mediator still uses one vote-count when the learner is off and another when the learner is on. I tested the same six networks as in the published study, and scored only the whole group, not every pair.

I registered four predictions before the run. All four held.

First, in each tight network the path that starts from everyone off never turns the learner on. The parties still turn on only if the learner is already on, so the learner cannot get its first on-signal along that path. That path has eight states in each of the three tight networks, and the learner is off in all of them.

Second, in each loose network that same path does reach states where the learner is on. The parties can turn on from the relay even when the learner is off, so the mediator and all three parties can be on together. In each of the three loose networks, 64 of the 128 states on that path have the learner on.

Third, in all six networks the tool can still analyse some states where the learner is on. In the tight networks those 16 states sit off the path from everyone off. In the loose networks they sit on that path.

Fourth, I predicted that the whole-group score would be at most zero at every on-state the tool can analyse, because the published five-person on-state scores were all below zero. That held in all six networks. No on-state score was above zero. The lowest was −0.34445004691946096, in the loose network with vote-counts 2 and 1. Some on-state scores were exactly 0: 10 of 16 in each tight network, and 4 of 64 in each loose network.

An after-the-run check, not a prediction: I did not test whether a known score-step from the earlier two-relay study, which had no learner, still appears here. This study also does not ask whether the whole group outscores every pair.
