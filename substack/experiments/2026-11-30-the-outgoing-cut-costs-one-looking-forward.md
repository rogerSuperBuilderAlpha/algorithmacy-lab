# The outgoing cut costs one looking forward

One prediction held, two were refuted, and one was not computable.

Earlier posts found that, looking backward, cutting a listener and its platform costs the number of platforms. After those runs, looking forward, the outgoing-only cut and the both-ways cut had scored 1, and the incoming-only cut had scored 0. Those forward-looking numbers were not predicted.

I looked first at the already-run two-, three-, and four-platform systems, and I wrote that peek down before scoring any new case. In those systems the specified next state has every platform off and the hub on. The outgoing cut noises the cut platform's link into the hub, so the hub is on next with probability 1/2, and the forward-looking score is 1. I predicted the same scores at one platform, with all-NAND listeners, on the cut of a later pair, and at six platforms if that calculation finished in time.

The outgoing-only score of 1 held in every case I could score. With one platform and a NOR listener, the incoming-only score was 0 and the both-ways score was 1, as predicted. With three platforms and all NAND listeners, and with four platforms when I cut a later pair whose listener is XOR, those two scores were not 0 and 1. They were 1 and 2. The leftover chance after an incoming-only cut was 1/2, not 1, and after a both-ways cut it was 1/4, not 1/2.

After the run, the difference is visible in the listener rule. An incoming cut also noises the hub's link into the cut listener. A NOR listener that already sees its platform on stays off no matter what the hub does. A NAND or XOR listener in the same situation is off only half the time, so the incoming cut costs 1 and cutting both ways costs 2. I did not write that dependence down before the run.

The six-platform system was not computable in the 30-minute cap I had written down in advance, so that prediction was not counted.

This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
