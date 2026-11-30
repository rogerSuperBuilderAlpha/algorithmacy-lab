# The leftover score follows the number of off-listeners

Two predictions held and one failed. The failure is part of the result.

An earlier post found that when all three listeners use a Family B rule and are off, the score is 3 × log2(16/15), about 0.279328, and the cheapest cut isolates the three platforms. That study could not tell whether the 3 was the number of platforms or the number of off-listeners, because those two counts were the same. This post separates them.

I wrote the predictions down before scoring any system with fewer than three listeners, or with only two platforms, in this state. A platform with its own off-listener is forced off next, no matter what the others are doing, because its next value is the AND of those inputs and the off-listener. A platform with no listener is not forced off that way: the others are all on in this state, so it stays on. So the cheapest cut should isolate only the platforms that have a listener, and the score should be one copy of log2(16/15) for each such platform.

With three platforms and two XOR listeners, the score was 2 × log2(16/15), about 0.186219, and the cheapest cut isolated the two platforms that had a listener, not the one that did not. With three platforms and one XOR listener, the score was log2(16/15), about 0.093109, and the cheapest cut isolated only that one platform. Those two predictions held.

With two platforms and two XOR listeners, the cheapest cut still isolated both platforms, as predicted. The score did not match. I had predicted 2 × log2(16/15), about 0.186219. The actual score was about 0.385290. That prediction failed.

After the run, that larger score equals 2 × log2(8/7). In every three-platform case here, the leftover group after isolating the listener-platforms had four people (16 possible states). In the two-platform case it had three (8 possible states). I did not predict that.

This is still the listeners-off state, XOR listeners, and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
