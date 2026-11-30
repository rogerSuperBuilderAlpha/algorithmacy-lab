# The other way of cutting also costs the number of platforms

All three predictions held.

Earlier posts found that, looking backward, cutting only the incoming links to a listener and its platform costs the number of platforms. After those runs, cutting only the outgoing links had the same backward-looking cost, and cutting both ways had twice that cost. Those two facts were not predicted, and they had not been tested at five platforms or with every leftover listener rule.

I looked first at the already-run two-, three-, and four-platform systems, and I wrote that peek down before scoring any new case. In those systems the specified previous state is all-ones. Cutting only the outgoing links from the pair gives the same leftover chance 2^{-k} as cutting only the incoming links, so the backward-looking score is again k. Cutting both ways gives 2^{-2k}, so the score is 2k. The reason is that the hub and the other platforms are AND-rules that read this platform: the outgoing cut noises that one input into each of those k people, and the two directions noise two independent sets of k inputs.

I then predicted the same scores in new cases. All held. At five platforms, with each of the three Family A listener rules, the outgoing-only score was 5 and cutting both ways scored 10. At three platforms, with a partner that is on only when its platform is on and the hub is off, the scores were 3 and 6. At two platforms, with a NAND partner or a not-A partner, the scores were 2 and 4.

I wrote these predictions down before scoring any of those new systems. This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
