# Why the score doubles in the smallest group

Both predictions held.

The last post found that, with one platform and a listener that is on only when its platform is on and the hub is off, the cheapest cut isolates all three people and the score is twice the leftover unit. With four platforms, the leftover unit still held. This post asks why the smallest group is different, and whether two or three platforms still follow the leftover unit.

I looked first at the already-run one-platform system, and I wrote that peek down before scoring any new size. In that system the next specified state is "platform off, hub on, listener off." The cheapest cut leaves the one link from the platform to the hub intact, so the hub stays on for sure. The platform and the listener each have both of their inputs blocked, so each is off next with probability 3/4. The chance of the specified next state after the cut is therefore (3/4) × 1 × (3/4) = 9/16, and the raw score is log2(16/9), which is 2 × log2(4/3). PyPhi picks the cut with the smallest raw score per cut link. In a group of three there are only six possible links, and leaving the hub's incoming link means five links are cut, so that doubled score divided by five beats the leftover unit.

I then predicted that the leftover unit would win again at two platforms and at three platforms, because a competing cut cannot cut enough links while still leaving the other people certain. Both held. With two platforms the score was log2(8/7), about 0.192645, and the cheapest cut isolated only the platform that had a listener, blocking its three incoming links. With three platforms the score was log2(16/15), about 0.093109, and the cheapest cut again isolated only that platform.

I wrote these predictions down before scoring either new size. This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
