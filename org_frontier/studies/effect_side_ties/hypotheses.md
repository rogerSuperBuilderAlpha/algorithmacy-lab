# Hypotheses: effect_side_ties (written before any run of run.py)

Background: in the four-party family no tie ever occurred on the effect side (0 of 2,704 states) while cause-side ties
occurred in 2,696. Backlog item: find a family where effect-side ties occur.

Derivation I am relying on (not a measured result): in a deterministic network the effect-side intrinsic information of a
current state is positive only for its single successor, so the effect state is never tied.

Design: 200 random 3-node networks (seed 2815). Each node's rule is a random truth table over all three nodes' current
states (8 bits each). Each node is then made noisy: its next value equals the rule's output with probability 1 - e. Three
noise levels e = 0, 0.1, 0.25, same 200 rules at each level. For every reachable state record the number of tied cause
states, the number of tied effect states, and the Φ of every (cause, effect) tie choice; threshold on Φ differences 1e-9.
Pinned PyPhi b78d0e342.

Disclosure of earlier peeks: I know effect ties were absent in the deterministic four-party family. A timing pilot on network 0 at e = 0.1 (0.02 s, 8 states) was run and its first state printed (1 cause state, 1 effect state, Φ 0); nothing else was looked at.

H1. At e = 0: zero effect-tied states among all reachable states of the 200 networks (derived above).
H2. At e = 0.1: the share of networks (out of 200) with at least one effect-tied state is between 2% and 30% (point guess 10%).
H3. At e = 0.25: that share is between 2% and 30% (point guess 10%).
H4. The share of reachable states with a cause-side tie at e = 0 is between 30% and 70%; and it is strictly lower at
    e = 0.1 than at e = 0, and strictly lower at e = 0.25 than at e = 0.1.
H5. At each of the two noisy levels the share of states with a cause-side tie exceeds the share with an effect-side tie.
H6. Pooling the two noisy levels: if there are at least 10 effect-tied states, at least 20% of them have a Φ spread
    larger than 1e-9 across their (cause, effect) tie choices; if fewer than 10, H6 is reported as untestable.

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these six is post hoc.
