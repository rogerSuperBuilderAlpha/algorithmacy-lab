# Under noise, a parity coordinator loses half its value with every added person, and an all-yes coordinator stops gaining at a rate we could predict

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/hub_noise_laws/`.*

Two simple coordinators sit at the centre of a group. One reports "yes" only when every person said yes (the all-yes coordinator). The other reports whether an odd number of people said yes (the parity coordinator). An earlier study swept both under noise, where the coordinator's report is flipped with some probability, for groups of three and four people. It found that both lose their integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) at the same noise level, but it gave no formula for the curves. This study found formulas, wrote down predictions from them, and tested those predictions on group sizes and noise levels that had never been computed.

## The formulas

For the parity coordinator, with noise p and n nodes in total, Φ = 2^(2−n) × (1 − p)(1 + log2(1 − p)). The second factor depends only on the noise. It is the same factor the "any yes" study found for a single person. That means each added person halves the parity coordinator's Φ at every noise rate, and the share of Φ lost to noise is the same for every group size.

For the all-yes coordinator the formula has two parts, one looking backward from the result and one looking forward. The smaller of the two sets Φ, and in every case I ran, the backward part was the smaller. The full formulas are in the study's FINDINGS file.

I fitted these formulas by hand to three points of earlier output (and checked one more stored number), then tested them. The all-yes backward and forward parts matched in 73 of 73 new cases, and the parity backward and forward parts matched in 33 of 33. The groups ran from two to seven nodes and the noise from 0.005 to 0.49. All nine written-down predictions held, including a re-run of the earlier numbers (8 of 8) and the all-yes coordinator beating the parity coordinator in all 32 comparisons.

## Does one more person help?

For parity, no: the value halves exactly (25 of 25 comparisons).

For the all-yes coordinator, it depends on the noise. At no noise, each added person adds exactly one. Under noise, an added person helps only below a rate that falls as the group grows. The formulas gave these rates before any run: 0.321876 for going from two to three nodes, 0.109728 for three to four, 0.039424 for four to five, 0.015089 for five to six, and 0.006070 for six to seven. On both sides of each rate the sign of the change came out as predicted, in 10 of 10 checks. For example, going from three to four nodes changed Φ by +0.031861 at a noise rate of 0.10 and by −0.028007 at 0.12.

## Limits

The formulas fit PyPhi's output but are not derived from its definitions. They cover two hub families at the all-ones state with noise on the coordinator only. I did not test noise on the people, or other states.

*Reproduce:* `python org_frontier/studies/hub_noise_laws/run.py --write`
