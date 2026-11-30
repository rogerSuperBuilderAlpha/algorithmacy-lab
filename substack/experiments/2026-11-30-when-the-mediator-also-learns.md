# When the mediator also learns

In the usual setup, only one person has memory: a learner who turns on when the mediator and all three parties are on, and then stays on. The mediator itself has no memory. This study gives the mediator its own memory, keeps the original learner, and asks whether the whole group can then outscore every pair and every single person.

The new network has six people. The original learner still turns on only when the mediator and all three parties are on, and then stays on. The mediator's memory turns on whenever the mediator is on, and then stays on. The mediator uses the first vote-count when both memories are off, and the second when either is on. The parties still read only the original learner. I tested the same six networks as in the published study.

I registered five predictions before the run. All five held.

First, starting from everyone off, you never reach a state where the original learner is on and the mediator's memory is off. That is because the original learner can turn on only when the mediator is already on, which also turns the mediator's memory on, and neither memory forgets. That held in all six networks.

Second, there are states where the mediator's memory is on and the original learner is off, because the mediator can be on without all three parties. That held too.

Third and fourth, once a memory is already on, cutting only the links into that memory scores 0. That held for the original learner in every state where it is on, and for the mediator's memory in every state where it is on.

Fifth, the whole group never outscores its strongest pair or its strongest single person. Across the 222 states we scored, the gap was at least 0.0057823642090458855 and at most 1.550312989077169.

An after-the-run check, not a prediction: the tool will still analyse some states where only the original learner is on — 2 of 10 in each tight cell, and 16 of 64 in each loose cell. None of those states can be reached from everyone off. In each tight cell, the path from everyone off never turns the original learner on at all.
