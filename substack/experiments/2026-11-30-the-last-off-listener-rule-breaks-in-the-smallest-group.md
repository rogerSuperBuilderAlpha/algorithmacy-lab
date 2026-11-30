# The last off-listener rule breaks in the smallest group

One prediction held and one failed. The failure is part of the result.

The last post found that NAND and not-A listeners use the same leftover unit as XOR. This post tests the remaining Family B rule, the one that is on only when its platform is on and the hub is off.

I wrote the predictions down before scoring any such system for this question. In the listeners-off state this listener is off, just like the others, so I predicted the same unit and the same cut: isolate only the platform that has the listener, and score m × log2(2^r / (2^r − 1)).

With four platforms and one such listener, that held. The leftover group has five people, the score was log2(32/31), about 0.045804, and the cheapest cut isolated only the platform that had a listener.

With one platform and one such listener, the prediction failed. I had predicted log2(4/3), about 0.415037, with the hub and the listener left together. The cheapest cut isolated all three people, and the score was about 0.830075. After the run, that number equals 2 × log2(4/3). I did not predict the cut or the doubled score.

This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
