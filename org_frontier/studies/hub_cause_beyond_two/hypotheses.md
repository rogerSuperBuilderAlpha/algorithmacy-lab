# Hypotheses: the earlier backward-looking hub-cut formula outside the two already-studied cases

Pre-registered before the official run.

The cause-side cost of cutting the hub's outgoing links to people was already confirmed in two regimes: the all-on state when the hub needs everyone (k = m), and the all-off state when the hub needs one person (k = 1). In those two cases it equals the earlier `asymmetric_hub_cut` formula, and a two-link cut costs twice a one-link cut. After `hub_cut_any_quota` landed, a post-hoc look at those already-official rows found that the same formula missed in every other official cell (the smallest absolute miss on that grid was about 0.0086, and the smallest relative miss was about 18%), and that a two-link cause value was twice the one-link cause value in all 224 official cells, including the cells outside those two regimes. Those rows, rates, and the post-hoc look are not official cases for this study. This study tests both claims on a fresh official grid. It does not offer a replacement cause formula for the other cells.

The official grid uses eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, and both the all-on and all-off states. That is 224 networks. Each is tested at e = 1 and e = 2.

Bars: 1e-9 for every match comparison. For H1, the earlier formula is counted as a miss only when the absolute difference is strictly greater than 0.001.

## Controls

C1. On the two even-rate 4-tuples, the predicted all-on cause equals `cause_effect_link_cuts.value` for a hub-to-people cut of e links at k = m, and the predicted all-off cause equals the same number (the rates are even, so the flip does not change it). This is a formula-to-formula check and does not use PyPhi. 1e-9.

C2. In the 64 networks that sit in the already-confirmed regimes (all-on with k = m, or all-off with k = 1), the backward-looking cost equals `asymmetric_hub_cut` at e = 1 and at e = 2. 1e-9.

## Hypotheses

H1. In all 160 official networks that are not in those two regimes, the earlier `asymmetric_hub_cut` cause formula misses at e = 1 and at e = 2: the absolute difference between the measured cause and the formula is strictly greater than 0.001.

H2. In all 224 official networks, the two-link cause is exactly twice the one-link cause. 1e-9.

## Deviations to disclose

- The official runner, including process-pool ordering, will be written after this pre-registration and will not be changed after the official run begins.
- The 224 official networks are the only official cases. The post-hoc look at the already-landed `hub_cut_any_quota` rows is disclosed above and is not an official case.
- No replacement cause formula is claimed for the 160 networks in H1.
