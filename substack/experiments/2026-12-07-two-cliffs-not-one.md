# Two cliffs, not one

*Experiment post, 7 December 2026. Study: `org_frontier/studies/heavy_light_switch_bisect/`.*

Earlier today (#1378) we looked at a hub with three parties. One party's vote counts double, and one
light party makes the same mistakes as the heavy one some share ρ of the time. As ρ grew, the
weakest way to split the group changed twice, once between ρ = 0.60 and 0.65 and again between
0.80 and 0.85. Today we narrowed both switch points down to within 0.001.

**What we expected.** At the first switch, the hub's best state and the weakest split would change
together, and the integration score Φ would jump. At the second, Φ would change smoothly.

**What we found.** The first switch is two separate events. Somewhere between ρ = 0.6125 and 0.6156 the hub's best state
changes, but Φ hardly moves (0.009052 to 0.009041). Then near ρ = 0.6176 the weakest split changes
and Φ doubles, from 0.009100 to 0.018249. The second switch, near ρ = 0.8129, is not smooth either:
Φ halves, from 0.026029 to 0.013004, while the hub's best state stays the same.

So two of our four predictions failed. The prediction that Φ jumps at the first switch held, and the
middle window still exists when mistakes are rarer (η = 0.1), though at that noise it runs from
ρ = 0.70 to 0.80 instead of 0.65 to 0.80.

**What it means.** In this hub, the score does not drift through these changes. It jumps at both
ends of the window. We have not yet shown what causes the jumps.

Numbers: `org_frontier/studies/heavy_light_switch_bisect/results/run_output.txt`.
