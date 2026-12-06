# Two different partner rules still score zero

In the last few posts, a triangle with one ignore-listener scored zero in the "listeners off" state, and the free cut peeled that ignore-listener off with its platform. The other two listeners always shared a single rule. This post asks whether that still holds when those two partners use different rules.

I wrote the predictions down before building any mixed system. The reason the cut is free, and the reason its backward-looking half is 3, talk only about the ignore-listener and the platforms. They do not use the fact that the other two listeners share a rule. So a mix should still score zero, the cheapest cut should still peel the ignore-listener off with its platform, and the backward-looking half of that cut should still be 3.

I tested nine mixes: the ignore-listener was one of the three ignore-rules, and the other two listeners were one of (XOR and NAND), (XOR and not-A), or (NAND and not-A). Both predictions held in all nine. No prediction failed.

This is still one state, one kind of platform rule, and groups of this size.
