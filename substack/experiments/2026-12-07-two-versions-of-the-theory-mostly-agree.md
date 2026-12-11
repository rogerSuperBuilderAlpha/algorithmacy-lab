# Two versions of the theory mostly agree on which setups bind three parties together

*7 December 2026 · study: `org_frontier/studies/iit3_vs_iit4_verdict/`*

The lab sorts small coordination setups into two kinds. In a "dyadic" setup the people and the system in
the middle can be pulled apart without losing anything. In a "triadic" setup they work as one unit that
cannot be split. The test comes from a mathematical theory of integration, and that theory has two
published versions, 3.0 (2014) and 4.0 (2023). Every result in the lab so far used version 4.0. The open
question was simple: would version 3.0 sort the same setups the same way?

## What we did

We took the lab's standard set of 256 three-party setups: a worker and a counterpart who reach each other
only through a system in the middle. We ran every setup through both versions, using the official
software for each one (PyPhi 1.2.0 for version 3.0, the lab's usual PyPhi build for version 4.0), and
compared the labels. We wrote down what we expected before running anything.

## What we found

- The two versions gave the same label to 240 of the 256 setups (94%).
- Every setup that version 4.0 calls triadic, version 3.0 also calls triadic: 24 out of 24.
- All 16 disagreements go the same way. Version 3.0 calls them triadic and version 4.0 does not.

So the lab's triadic results do not depend on using the newer version. Version 4.0 is the stricter of
the two.

## Where they split

Version 3.0 calls a setup triadic whenever every connection is in use: both people respond to the system,
and the system responds to both people. Forty setups meet that bar, and version 3.0 labels all forty
triadic.

Version 4.0 adds a second requirement. Take the setups where both people simply follow the system's
signal. If the system combines the two people in the same way (for example "act only if both are ready",
or "act if either is ready"), version 4.0 calls the setup triadic. If the system treats them differently
(for example "act if the worker is ready and the counterpart is not"), version 4.0 calls it dyadic, while
version 3.0 still calls it triadic. Those are the 16 splits.

## What this does not show

This is one set of 256 small, made-up setups. We compared only the whole-setup score, not which smaller
group is the most tightly bound. We used version 3.0's default settings only. None of this says anything
yet about real workplaces.

*Every number above is in `org_frontier/studies/iit3_vs_iit4_verdict/results/analyze_output.txt`.*
