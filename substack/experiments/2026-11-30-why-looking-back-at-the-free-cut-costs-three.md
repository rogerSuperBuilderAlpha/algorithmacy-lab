# Why looking back at the free cut costs three

In the last post, the free cut was the one that blocks only incoming links to the ignore-listener and its platform. That cut scores zero because the next state does not change. This post asks why the backward-looking half of that same cut is 3.

I already knew this number was 3 in one already-reported case. The earlier study had also saved this number for the other systems, but I did not look at those saved values. I wrote down why it should be 3, then measured all of them again.

The reason is in how the current state constrains the previous one. The ignore-listener's platform is on, and a platform is on only if all of its inputs were on a moment ago. Three of those inputs sit in the rest of the network (the middle person and the other two platforms). The incoming-only cut hides those three links, so the current "on" no longer tells us that those three were on. That is three bits of the past lost, so the backward-looking part is 3. The listener being off does not add a further constraint on the rest.

I predicted this number would be 3 in the other eight ignore-listener placements, and in the same nine mixes as the last post (where the other two listeners used NAND, not-A, or platform-and-not-A). Both predictions held. No prediction failed.

I did not predict the other two directions. After the run, the outgoing-only cut also had a backward-looking part of 3 (but scored 1 overall), and cutting both ways had a backward-looking part of 6. Those were spotted after the run.

This is still one state, one kind of platform rule, and groups of this size.
