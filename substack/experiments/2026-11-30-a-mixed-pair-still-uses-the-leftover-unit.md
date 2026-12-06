# A mixed pair still uses the leftover unit

All four predictions held.

Earlier leftover-unit posts tested one listener rule at a time. This post asks whether the same unit still holds when two listeners use different rules, and one of them is the rule that is on only when its platform is on and the hub is off.

I wrote the predictions down before scoring any such mixed system. The leftover-unit argument does not need the two listeners to share a rule. It only needs each listened platform, in this state, to be specified off, and each listener to stay off when it still sees its platform on and the hub on. So I predicted the same unit, m × log2(2^r / (2^r − 1)), and a cheapest cut that isolates only the listened platforms.

With two platforms, one such listener and one XOR listener, the leftover group has three people and the score was 2 × log2(8/7), about 0.385290. The cheapest cut isolated both platforms that had a listener.

With three platforms, and the second listener XOR, NAND, or not-A, the leftover group has four people and the score was 2 × log2(16/15), about 0.186219, in all three cases. The cheapest cut isolated the two listened platforms and left the unread platform in the leftover group.

This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
