# The free cut only blocks incoming links

In the last two posts, a triangle with three listeners scored zero in the "listeners off" state whenever at least one listener ignored the middle person. The cheapest cut peeled that ignore-listener off with its own platform. This post asks why that cut costs nothing.

PyPhi can cut the same two groups in three ways: both ways, only what the pair writes to the rest, or only what the rest writes to the pair. After the earlier study was merged I looked at those three versions in one already-reported case (two XOR listeners and one NOR listener). Only the third version — blocking incoming links, not outgoing ones — had a score of zero. I then predicted that this would hold in the other eight ignore-listener placements, and in nine new mixes where the other two listeners used a different rule (NAND, not-A, or platform-and-not-A). I wrote that down before running those checks.

The reason is visible in the next values. In this state every listener is off, so each platform's next value is off no matter what everyone else is doing. An ignore-listener whose platform is on also stays off no matter what the middle person is doing. So that pair does not use any incoming link to produce its next values. The rest may still read the platform. Blocking only the incoming side therefore leaves the whole next state unchanged, and the score is zero. A listener that is a NOT of the middle person would use that incoming link, which is why this argument applies only to an ignore-listener.

All three predictions held. In every one of the eight already-known systems, and in all nine new mixes, only the incoming-only cut had a score of zero (the other two directions scored 1), and every new mix's cheapest cut was that incoming cut of the ignore-listener with its platform. No prediction failed.

This is still one state, one kind of platform rule, and groups of this size. The backward-looking half of the free cut was not part of the prediction.
