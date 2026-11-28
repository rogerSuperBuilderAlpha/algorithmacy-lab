# One formula for the whole system's score, and the noise level where its weakest cut changes sides

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/system_phi_closed_form/`.*

For a coordinator that says yes only when everyone said yes, the last study showed that PyPhi (the exact IIT 4.0 code the lab uses) reports one of two cuts as the system's weakest point: either it removes every line from the people to the coordinator, or every line from the coordinator to the people. Which one depends on how noisy the people are. This time I turned that into a formula for the system's integrated information (Φ), and predicted the exact noise level where the answer flips.

The formula comes from the costs of cutting links (the earlier studies) plus one fact about PyPhi: it divides each cut's cost by the number of connections the cut removes, and a cut can also remove all the person-to-person connections, which don't exist here but still get counted. With that, the two families have the same count, so the one with the smaller cost wins. I committed the formula and the switch points first, then ran PyPhi on 35 new cases: two to five people, two settings of the coordinator's error rate, and four settings of the people's error rate placed just below and just above each predicted switch point.

## What happened

All seven predictions held.

- **The formula matched PyPhi in all 32 all-yes cases**, to rounding (1e-15). Example: five people, coordinator error 0.20, people error 0.322, 0.208752; at 0.382, 0.110222.
- **The switch point was right in all 16 checks.** Below it PyPhi reports the people-to-coordinator family, above it the coordinator-to-people family. The switch points are 0.0707 and 0.2441 for two people, 0.0993 and 0.2862 for three, 0.1354 and 0.3226 for four, 0.1759 and 0.3520 for five (coordinator error 0.05 and 0.20). They rise with both the coordinator's error and the group size.
- **Which side of the score binds** (what happens if you look back versus ahead) also followed the formula in all 32 cases. It flips at a different point than the family does: for two people at coordinator error 0.05, with people error 0.0407 the look-back side is smaller (1.541835 against 1.5636), and at 0.05 the look-ahead side is smaller (1.533412 against 1.5403), while the cut stays the same.
- **With a spare voter** the system's Φ is exactly 0 in all 3 new cases, as before.
- **PyPhi's list of cuts** was again the one I wrote down: 22 for three nodes and 7,896 for six.

## Limits

Only the coordinator that needs every yes, the all-yes present state, two to five people. I checked the formula one case at a time; I have not proved that no mixed cut could ever beat the two families.
