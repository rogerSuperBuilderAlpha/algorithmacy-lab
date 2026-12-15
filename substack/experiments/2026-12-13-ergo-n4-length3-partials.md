# Is the link between togetherness and long loops just about how many resting patterns a system has? No.

*Algorithmacy lab, experiment notes — December 13, 2026*

Last round we found that togetherness (Φ) tracks repeating loops of three steps or longer, and not two-step loops. This round asks why. One idea is that togetherness
really tracks the total number of resting patterns (loops and fixed points together), and long loops just ride along. Another is that it tracks how evenly the system
spreads across its patterns ("basin entropy"). We tested both on the four batches we already have (5,780 systems, no new calculations), comparing systems with the same
touchiness within each batch.

## What we found

- **Neither idea holds.** Holding the number of resting patterns fixed leaves 92% of the link (0.068 against 0.073). Holding the spread fixed leaves 96%. Holding both fixed leaves all of it
  (0.074). Holding the number of two-step loops fixed as well changes nothing.
- **One feature does carry part of it.** The number of pairs of parts that hold each other back ("negative mutual pairs") accounts for about 37% of the link. With that added, the
  link falls to 0.046 (range 0.016 to 0.077), still above zero. This says the link is partly shared with how the rules hold each other back, not that one causes the other.
- **It is mostly about having any long loop.** A simple yes-or-no for "has a long loop" keeps 89% of the link, so what matters most is whether a long loop exists, with a small extra
  for having more.
- **The four batches agree** on all of this.

## A caution

The count of resting patterns includes the long loops themselves, so holding it fixed removes a little of the link automatically. That makes the "92% left" figure, if anything,
an underestimate of how little the count explains.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_length3_partials/`](../../org_frontier/studies/ergodic_n4_length3_partials/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
