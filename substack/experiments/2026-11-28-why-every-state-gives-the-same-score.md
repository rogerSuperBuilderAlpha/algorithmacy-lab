# Why a ring scores the same in every state

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/ring_gauge/`.*

In the last study I ran 168 rings (each unit copies its neighbour, with a bit of noise) and found that the whole-group score was exactly the same whichever state the ring happened to be in. I had no reason for it. This time I worked out a reason first, wrote it down, and tested it on 46 networks I had not run before.

## The reason

Suppose each unit's next state is a noisy sum-mod-two of some of the units' current states (a ring is the simplest case: each unit copies one neighbour), possibly flipped for some units. The evidence for a given present state is a product of "agree" or "disagree" chances, one per unit. If every present state can be matched exactly by some past state, then swapping zeros and ones in the right places on the past side turns the evidence for any state into the evidence for the all-off state. A cut replaces a severed input by a fair coin, and a fair coin does not care about swapping zeros and ones. So every cut is worth exactly the same, and the score does not depend on the state.

That is true for every network of this kind whose wiring can reach every state (the maths calls it invertible), not just rings. It also tells you which state PyPhi picks as the best cause and the best effect: a shifted copy of the present state. The argument says nothing about majority or threshold rules, so those should not behave this way; I used them as the control and said that if they did, I would stop.

## What happened

- **The reason held.** In 30 of 30 networks with wiring that reaches every state (rings of 3 to 6 units, rings with some inverting links, random networks of the same kind, noise different for each unit), the score was identical in all the states I tested, to nine decimal places. PyPhi's chosen best states were exactly the predicted ones in all 312 cases, and the whole list of cut values was identical across states in all 20 networks of 3 or 4 units. Seven of the 30 have a score of 0 in every state, so those only match trivially; the other 23 have positive scores.
- **The other side was refuted as written.** For 16 networks whose wiring cannot reach every state, the states it can reach share one score in 16 of 16. I also predicted that the states it cannot reach would change the score in at least 90% of those networks. It did in only 8 of 16. The other 8 are networks where the score is 0 in every state anyway. After the run I saw that, where the group does score something positive, the unreachable states did score lower (negative) in all 5 cases; that is a description of 16 networks, not a test.
- **Control passed:** in all 8 majority-style networks I tried, the score changed with the state (for example from -0.24 to 0.78 for two units).

## Limits

Noisy sum-mod-two networks of 3 to 6 units; 6-unit rings only with four states each. I looked at two earlier cases before writing the predictions (a three-unit ring, and the 168 rings from the last study); both are disclosed.
