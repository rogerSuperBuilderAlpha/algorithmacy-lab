# When the listener depends on the hub, the incoming cut costs one and cutting both ways costs two

All four predictions held.

An earlier post found that, looking forward, the outgoing-only cut of a listener and its platform costs 1, but the incoming-only and both-ways scores are not always 0 and 1. After that run: an incoming cut also noises the hub's link into the cut listener. A NOR listener that already sees its platform on stays off no matter what the hub does, so those two scores stay 0 and 1. A NAND or XOR listener in the same situation is off only half the time, so the incoming cut costs 1 and cutting both ways costs 2. That dependence was not written down before that run, and it had not been tested on the other leftover Family B rules, on a one-platform NAND system, or on a later pair whose listener is not-A.

I wrote the argument down before scoring any new case. While the cut listener still sees its own platform on, a Family B listener (NAND, XOR, not-A, or platform-and-not-A) is a NOT of the hub. An incoming cut leaves the hub certain and noises only that listener, so the leftover chance of the specified next state is 1/2 and the forward-looking score is 1. Cutting both ways also noises the hub, independently, so the leftover chance is 1/4 and the score is 2. The outgoing-only cut still noises only the hub, so its score stays 1. The argument does not use the number of platforms, which Family B rule is used, or whether the cut pair is the first one or a later one.

All four official systems scored exactly that way, to the precision I had written down. That includes one NAND listener, a not-A listener with an XOR partner, three platform-and-not-A listeners, and the cut of a later not-A pair at four platforms. The leftover chance after an incoming-only cut was 1/2, and after a both-ways cut it was 1/4.

This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
