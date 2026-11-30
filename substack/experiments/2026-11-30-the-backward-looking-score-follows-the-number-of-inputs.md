# The backward-looking score follows the number of inputs

In the last post, the backward-looking half of the free cut was 3, and I said that 3 was the number of inputs to the platform that sit in the rest of the network. Every system in that study had three platforms, so the claim was not tested at another size. This post tests it with two platforms and with four.

I wrote the predictions down before building any of those systems. With two platforms there are two remaining inputs, so the backward-looking part should be 2. With four platforms there are four, so it should be 4. In both cases the cut should still be free. With two platforms, where every possible cut can be checked, the whole score should still be 0 and the cheapest cut should still peel the ignore-listener off with its platform.

All three predictions held, in all three ignore-listener rules tested at each size. No prediction failed.

After the run, the other two directions followed the same pattern as in the three-platform case: the outgoing-only cut had a backward-looking part equal to the number of platforms, and cutting both ways had twice that. Those were not predicted.

This is still the listeners-off state and the same kind of platform rule.
