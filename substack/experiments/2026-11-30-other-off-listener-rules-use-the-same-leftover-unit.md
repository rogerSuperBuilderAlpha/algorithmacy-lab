# Other off-listener rules use the same leftover unit

The last post derived the leftover score as m × log2(2^r / (2^r − 1)), where r is how many people are left together after the cheapest cut isolates the platforms that have an off-listener. Every test of that unit used XOR listeners. This post asks whether the same unit holds for two other Family B rules, NAND and not-A.

I wrote the predictions down before scoring any NAND or not-A system for this question. The derivation does not use the other cells of XOR. It uses only that the listener is currently off, so its platform is specified to go off, and that a Family B listener which still sees its platform on and the hub on stays off. NAND and not-A are also Family B, so the score and the cut should be the same as for XOR.

With one platform and one NAND listener, and with one platform and one not-A listener, the leftover group has two people. In both cases the score was log2(4/3), about 0.415037, and the cheapest cut isolated only that platform. With four platforms and one NAND listener, and with four platforms and one not-A listener, the leftover group has five people. In both cases the score was log2(32/31), about 0.045804, and the cheapest cut isolated only the platform that had a listener. All four predictions held. No prediction failed.

This is still the listeners-off state, one listener at a time, and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
