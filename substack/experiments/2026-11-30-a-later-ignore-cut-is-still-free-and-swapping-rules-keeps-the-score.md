# A later ignore cut is still free, and swapping the other rules keeps the score

All four predictions held.

An earlier post found that, looking forward, a listener that depends on the hub costs 1 to cut incoming and 2 to cut both ways. Those official cases did not swap the order of two such rules, and they did not cut a later listener that stays off whenever its platform is on, no matter what the hub does (an ignore listener). A still earlier post had already found that an ignore listener is free to cut incoming when the other two listeners share one rule. It had not scored a later ignore listener sitting between two *different* partner rules.

I wrote the argument down before scoring any new case. An ignore listener that still sees its own platform on stays off no matter what the hub does, so an incoming-only cut of that later pair noises nobody and costs 0. The outgoing-only cut and the both-ways cut each noise only the hub, so each costs 1. For a listener that does depend on the hub, the earlier argument already said the scores should not depend on which of those rules is used, or on whether the cut pair is the first one or a later one, so swapping the two rules, or cutting a later pair among two other different rules, should still cost 1 incoming, 1 outgoing, and 2 both ways.

All four official systems scored exactly that way, to the precision I had written down. A later NOR listener between an XOR listener and a NAND listener, and a last-place not-platform listener between a NAND listener and a not-hub listener, each had incoming cost 0 and the other two cuts cost 1. Swapping the two-platform XOR and not-hub rules, and cutting a later XOR pair between a not-hub listener and a NAND listener, each had costs 1, 1, and 2. The leftover chance after a free incoming cut was 1, and after a 1-1-2 incoming cut it was 1/2, or 1/4 when cutting both ways.

This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
