# When the learner can forget

In the usual setup, a learner turns on when the mediator and all three parties are on, and then stays on forever. Once that happens, cutting only the links into the learner scores 0, and the whole group's score at that on-state goes below zero. This study asks what changes if the learner can decay back to off.

The network is the same five-person one as in the published study. The learner now stays on, or turns on, only with some chance: 90% in one set of runs, 50% in the other. I tested the same six networks as before, at both chances. I registered four predictions before the run. Three held, and one failed.

First, once the learner is already on, cutting only the links into it still scores 0. That held in every on-state of all twelve runs. The learner's next step no longer depends on those links once it is on, even though it might later forget.

Second, I predicted that the whole-group score at the usual learner-on starting state would change, because the learner's rule is no longer a perfect latch. That held in the three tight networks, where the parties turn on only if the learner is already on: the score moved closer to zero than the published latch value. It failed in all three loose networks. There the usual on-state score matched the published latch value exactly, at both forgetting rates. I had predicted a change in every network, so that prediction failed.

Third, in each loose network the path that starts from everyone off does reach an on-state, and from at least one of those on-states the learner can turn back off. That held at both forgetting rates.

Fourth, in each tight network that same path never turns the learner on at all, because the parties still cannot turn on unless the learner is already on. Forgetting does not create a new way for it to turn on. That held too.

An after-the-run check, not a prediction: in the tight networks, a higher forgetting rate moved the on-state score further toward zero in two of the three vote-count pairs, but not in the remaining pair, where both rates gave the same score. In the loose networks, the all-off score did change with the forgetting rate in some cells, even though the usual on-state score did not.
