# Hypotheses: named-cut cost formulas at a hub with six people

Pre-registered before the official run. An exploratory probe at one even-rate all-on network with six people (p10 = p01 = 0.15, q10 = q01 = 0.13), not used as an official case, found that the whole-network score, the one-person outgoing cut, the one-link hub-to-people cut, and the mixed (1, 1) cut all matched the formulas already confirmed at two to five people. That probe also timed the full-network calculation at about 109 seconds; named-cut values after that were effectively free. Those probe rates are not in the official grid below.

The official grid uses eight fresh 4-tuples, m = 6 only, the all-on case where the hub needs everyone (k = 6) and the all-off twin where the hub needs one person (k = 1). The all-off twin is the rate flip. A seven-person network is not part of the official grid; if one is timed later it will be reported only as exploration.

Bars: 1e-9 for every numeric comparison, except exact 0.0 for the people-to-people cells.

## Controls

C1. On the two even-rate 4-tuples, the predicted whole-network score and the predicted effect and cause of the people-outgoing, hub-to-people, and mixed cuts equal the even-rate formulas already on the repo (including `cause_effect_link_cuts.value` where that applies). 1e-9.

C2. In all 16 official networks, the whole-network score equals `asymmetric_noise_law` at m = 6. 1e-9.

## Hypotheses

H1. A people-outgoing cut of s = 1 or s = 2 people has effect and cause equal to `asymmetric_cut_value` / `asymmetric_cut_cause` at m = 6, in all 16 networks. 1e-9.

H2. A hub-to-people cut of e = 1 or e = 2 links has effect and cause equal to `asymmetric_hub_cut` at m = 6, in all 16 networks. The two-link values are exactly twice the one-link values. 1e-9.

H3. A mixed cut of e = 1 hub-to-people link and s = 1 people-outgoing cut has effect and cause equal to `asymmetric_both_families_cut` at m = 6, in all 16 networks. 1e-9.

H4. Adding or removing the people-to-people cells does not change the people-outgoing or mixed-cut values (the two versions differ by exact 0.0) in all 16 networks, on both sides.

## Deviations to disclose

- The official runner, including caching and process-pool ordering, will be written after this pre-registration and will not be changed after the official run begins.
- The 16 official networks are the only official cases. The exploratory six-person probe is disclosed above and is not an official case.
