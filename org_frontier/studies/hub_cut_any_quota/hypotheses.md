# Hypotheses: the hub-to-people cut does not depend on the quota

Pre-registered before the official run.

Exploratory probes (not official cases) at several (m, k) pairs with both even and uneven rates found that the forward-looking cost of cutting the hub's outgoing links to people matched the `asymmetric_hub_cut` effect formula in the all-on state for every quota tried, and matched the rate-flipped formula in the all-off state for every quota tried. A two-link cut was twice a one-link cut. In those probes the whole-network score was zero whenever the case was not the already-studied pair (all-on with k = m, or all-off with k = 1), and the backward-looking cost did not match the earlier cause formula. Those probe rates are not in the official grid. This study claims the effect formula at every quota. It claims the cause formula only in the two already-confirmed regimes.

The official grid uses eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, and both the all-on and all-off states. That is 224 networks. Each is tested at e = 1 and e = 2.

Bars: 1e-9 for every numeric comparison.

## Controls

C1. On the two even-rate 4-tuples, the predicted all-on effect equals `cause_effect_link_cuts.value` for a hub-to-people cut of e links at k = m, and the predicted all-off effect equals the same number (the rates are even, so the flip does not change it). This is a formula-to-formula check and does not use PyPhi. 1e-9.

C2. In the 64 networks that sit in the already-confirmed regimes (all-on with k = m, or all-off with k = 1), the backward-looking cost equals `asymmetric_hub_cut` at e = 1 and at e = 2. 1e-9.

## Hypotheses

H1. In all 112 all-on networks, the forward-looking cost of cutting e = 1 or e = 2 of the hub's outgoing links to people equals `asymmetric_hub_cut.predict_effect_on`, regardless of the quota k. 1e-9.

H2. In all 112 all-off networks, the forward-looking cost of cutting e = 1 or e = 2 of those links equals `asymmetric_hub_cut.predict_effect_off` (the rate flip), regardless of the quota k. 1e-9.

H3. In all 224 networks, the two-link effect is exactly twice the one-link effect. 1e-9.

## Deviations to disclose

- The official runner, including process-pool ordering, will be written after this pre-registration and will not be changed after the official run begins.
- The 224 official networks are the only official cases. The exploratory probes are disclosed above and are not official cases.
- No cause formula is claimed outside the two regimes in C2.
