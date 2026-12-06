# The cost formulas still hold for a group of six people

Earlier we had exact costs for a few kinds of split in a hub-and-people group of two to five people: the cost of the whole group, the cost of cutting some people's outgoing links, the cost of cutting some of the hub's links to its people, and the cost of a split that uses both kinds of cut. This experiment asks whether those same formulas still hold when there are six people.

They do. In all 16 official networks, the whole-group score and every one of those named cuts matched the formula, on both the forward-looking and backward-looking sides. Cutting two of the hub's links always cost exactly twice as much as cutting one. Adding or removing the links among the people themselves did not change the people-outgoing or mixed-cut scores at all.

That held under even and uneven noise, in the all-on case where the hub needs everyone, and in the all-off case where the hub needs just one person. Eight fresh settings were used. No prediction failed. A seven-person group was not part of the official test.

A worked even-noise example, with six people and rates 0.11 and 0.15: the whole group scores 0.326025, on or off. Cutting one person's outgoing links costs 0.279230 looking forward and 0.094674 looking backward. Cutting one of the hub's links to its people costs 0.256962 looking forward and 0.087123 looking backward. Cutting two of those hub links costs twice as much. A mixed cut of one hub link and one person's outgoing links costs 0.536192 looking forward.

A worked uneven-noise example, with six people and rates 0.06/0.24 for the hub and 0.07/0.28 for the people: when everyone is on, the whole group scores 0.111437, the one-person outgoing cut costs 0.408658, and the one-link hub cut costs 0.377246. When everyone is off, those three numbers are 0.362251, 0.094272, and 0.091706.

The smallest whole-group score in the grid was 0.057459 (even rates 0.27 and 0.22). The largest was 0.572731 (rates 0.24/0.06 for the hub and 0.14/0.14 for the people, everyone on).

The hypotheses were posted at [02a5118b](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/02a5118b00f79fda25f8214173ad51e36bf56d5e) before the official run. The official runner was written after that commit and was not changed after the run, except for one later fix: the default cache directory was changed so the published check can run on GitHub Actions. The official results were not changed. One earlier six-person probe, using other rates, is described in the study notes and was not counted as an official case.

Study files: [`org_frontier/studies/asymmetric_large_hub/`](../../org_frontier/studies/asymmetric_large_hub/).
