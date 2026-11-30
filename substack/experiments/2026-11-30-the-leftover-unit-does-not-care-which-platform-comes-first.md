# The leftover unit does not care which platform comes first

All three predictions held.

Every earlier leftover-unit test put the off listeners on the first platforms in the label list: one listener on the first platform, or two listeners on the first two. The leftover-unit argument never used that order. It says the cheapest cut isolates each platform that has an off listener, and that the leftover group has one more person than there are platforms.

I wrote that down before scoring any system whose listeners skip the first platform, or skip a platform in between. With three platforms and one XOR listener on the second platform, the leftover group has four people and the score was log2(16/15), about 0.093109. The cheapest cut isolated only the second platform. With four platforms and one XOR listener on the third platform, the leftover group has five people and the score was log2(32/31), about 0.045804. The cheapest cut isolated only the third platform. With four platforms and XOR listeners on the second and fourth platforms, the score was 2 × log2(32/31), about 0.091607, and the cheapest cut isolated those two platforms, leaving the first and third in the leftover group.

This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
