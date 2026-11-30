# Two ignore listeners still leave the later ignore cut free

All four predictions held.

An earlier post found that a later ignore listener — one that stays off whenever its platform is on, no matter what the hub does — is free to cut incoming, even when the other two listeners use different partner rules, and that swapping those partner rules still costs 1 incoming, 1 outgoing, and 2 both ways. Every official case in that post had only one ignore listener.

I wrote the argument down before scoring any new case. The earlier reasoning did not use how many of the other listeners are ignore listeners. So with two ignore listeners present, a later ignore pair should still cost 0 to cut incoming, and 1 to cut outgoing or both ways. A partner-rule pair among two ignore listeners should still cost 1 incoming, 1 outgoing, and 2 both ways.

All four official systems scored exactly that way, to the precision I had written down. A later not-platform ignore listener next to a NOR ignore listener and an XOR listener, and a last-place NOR ignore listener next to a NAND listener and an A-and-not-platform ignore listener, each had incoming cost 0 and the other two cuts cost 1. A later XOR pair between two ignore listeners, and a first-pair not-hub listener with two later ignore listeners, each had costs 1, 1, and 2. The leftover chance after a free incoming cut was 1, and after a 1-1-2 incoming cut it was 1/2, or 1/4 when cutting both ways.

This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
