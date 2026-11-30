# Why the score is zero when the mediator and all three parties are on

The last study found that, in a seven-person chain with two people relaying the mediator's bit, some states where the learner is already on have a whole-group score of exactly 0. In the loose networks, those states are exactly the four where the mediator and all three parties are also on; the two relays can be on or off. In the tight networks those four states also score 0, along with six others. This study asks why those four states score 0.

I already knew, from earlier five-person work, that cutting only the links into the learner costs nothing when the learner is already on, because the learner then stays on no matter what the others do. That kind of free cut can hold the whole-group score at 0, but it does not explain why some learner-on states have a cheaper cut, with a negative score, and these four do not.

I registered six predictions before the run. All six held, in all 24 cases (the four states in each of the six networks).

First, a fresh run confirmed that the whole-group score is exactly 0 at all four states, in every network.

Second, cutting only the links into the learner also scores exactly 0 at all four states.

Third, that same cut is the cheapest cut the tool reports at all four states.

Fourth, after that cut, the before-and-after probability lists match exactly, looking both backward and forward. The difference is 0.

Fifth, when the learner is already on, its next state is on for sure, no matter what the other six people are doing. That is the latch rule, recorded here as a check: it held in all 64 learner-on inputs, in every network.

Sixth, this is not true of every learner-on state. In the tight network with vote-counts 2 and 1, at the state where only the learner is on, cutting only the links into the learner still scores 0, but the cheapest cut is the two-way cut that also blocks the learner's outgoing links, and the whole-group score is −0.1313205008749592, matching the published figure.

So when the mediator and all three parties are already on, the free cut into the learner is available, and the tool finds no cheaper cut, which is why the whole-group score is 0. When only the learner is on, a cheaper cut still exists.

I did not try to name the six other tight-network states that also score 0, and I did not ask whether some other cut also costs nothing at the four states.
