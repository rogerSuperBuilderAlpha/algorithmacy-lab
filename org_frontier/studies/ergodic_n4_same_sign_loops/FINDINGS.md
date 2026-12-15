# ergodic_n4_same_sign_loops — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1491. Hypotheses:
[`hypotheses.md`](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`, a couple of minutes; no timing printed).
Statistic, design and bootstrap as #1491 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## Controls (all PASS)

Gate; CSV counts; attractor count and basin entropy recomputed from spec equal the CSV; fixed points = K − cycles; P2 + L3 = C1; F13 = F9 + F11 + F12 and F14 = SSP + P3L + P4L for every form;
F9 equals #1491's; no duplicate specs; #1491's per-seed M0, M3, M4 reproduced exactly (M4: +0.0869, +0.0253, +0.0566, +0.0388); meta ρ(PMP, L3) −0.1134 and ρ(MMP, L3) −0.1346 reproduced.
**Offline check (not part of CI, since #1464's script is not on contrib):** the recomputed F2, F7, F9, F11, F12, F13 and F14 were compared with #1464's `features()` for all 5,780 forms: 0 mismatches.

## Part (a). Why do same-sign mutual pairs run against long cycles?

Same-sign pairs (SSP = PMP + MMP) are positive two-node loops. Within F4 (meta):

| Quantity | Meta ρ [95% CI] |
|---|---|
| ρ(SSP, fixed points F6) | **+0.2098 [+0.1809, +0.2386]** (PMP +0.1495 [+0.1198, +0.1793]; MMP +0.1369 [+0.1073, +0.1665]) |
| ρ(F6, long cycles L3) | −0.3524 [−0.3792, −0.3256] |
| ρ(SSP, L3) | −0.1885 [−0.2180, −0.1590] (PMP −0.1134; MMP −0.1346) |
| ρ(SSP, L3 \| F6) | **−0.1185 [−0.1489, −0.0882]**; change +0.0673 [+0.0550, +0.0796] (36% of the link) |
| ρ(Φ, SSP) | +0.1381 [+0.1089, +0.1672] |
| ρ(Φ, F6) | +0.0704 [+0.0399, +0.1008] |
| ρ(Φ, F6 \| SSP) | +0.0432 [+0.0126, +0.0737]; drop +0.0272 [+0.0189, +0.0354] (39%) |

Calls: FIXED_POINT_LINK; **PARTLY_EXPLAINED** (F6 removes 36% of the negative link; the rest stays, upper bound −0.088); same-sign pairs **CARRY** part of Φ's link to fixed points.

**Reading.** Same-sign pairs hold states still: systems with more of them have more fixed points, systems with more fixed points have fewer long cycles, and togetherness rises with same-sign pairs.
Fixed points account for about a third of why these pairs run against long cycles. Two cautions: fixed points and long cycles compete for the same 16 states, so part of ρ(F6, L3) = −0.35 is bookkeeping
rather than mechanism; and the F6-controlled value varies across seeds (Cochran Q p = 0.045; seed 107 shrinks from −0.135 to −0.061, seed 131 from −0.222 to −0.180).

## Part (b). Do negative 3-loops and 4-loops carry the remaining +0.040?

| Model (outcome L3) | Meta partial ρ(Φ, L3) | Drop vs M4 (K + H + F9, +0.0464) | Call |
|---|---|---|---|
| B1: M4 + F11 (negative 3-loops) | +0.0552 [+0.0245, +0.0858] | −0.0085 [−0.0141, −0.0029] | NOT_CARRY |
| B2: M4 + F12 (negative 4-loops) | +0.0521 [+0.0217, +0.0826] | −0.0050 [−0.0099, −0.0002] | NOT_CARRY |
| B3: M4 + F11 + F12 | +0.0590 [+0.0283, +0.0896] | −0.0125 [−0.0198, −0.0052] | NOT_CARRY |
| B4: M4 + F14 (positive loops, all lengths) | +0.0677 [+0.0371, +0.0982] | −0.0200 [−0.0279, −0.0120] | NOT_CARRY |
| B5: K + H + F9 + F11 + F12 + F14 + F2 + F3 + F7 | **+0.0536 [+0.0219, +0.0852]** | −0.0079 [−0.0256, +0.0097] | REMAINS |

Descriptive within F4: ρ(Φ, F11) +0.1463 [+0.1173, +0.1753] and ρ(F11, L3) +0.0160 [−0.0138, +0.0458]; ρ(Φ, F12) +0.1270 [+0.1007, +0.1532] and ρ(F12, L3) +0.0038 [−0.0253, +0.0330].

**Reading.** Negative 3- and 4-loops rise with Φ but have no link to long cycles, so controlling for them makes the Φ link slightly **larger** (they act like the same-sign pairs in #1491, as suppressors),
and the same holds for positive loops. The remaining link is not explained by loop counts: with every structural feature scored so far in the model it is +0.0536 [+0.0219, +0.0852]
(+0.0397 in #1491 before the loop counts were added).

## Hypotheses

H1 TRUE; H2 TRUE; H3 TRUE; H4 TRUE; H5 TRUE; H6 **FALSE** (F11 does not carry; it raises the link); H7 TRUE; H8 TRUE; H9 **FALSE** (ρ(F11, L3) +0.0160, interval includes 0). **7 of 9 true.**
Predictions that missed in size: ρ(SSP, F6) predicted +0.15 (got +0.21); ρ(SSP, L3 | F6) predicted −0.08 (got −0.1185); the same-sign drop for Φ's fixed-point link predicted +0.01 (got +0.0272);
F11's drop predicted about +0.01 (got −0.0085); final link predicted +0.03 (got +0.0536).

## Caveats

Four random-form streams, four-node 3-input family only; seed 131 is short of its 1,500 target (completion deferred). SSP, F9, F11, F12 and F14 are counts of overlapping structures, so control models share variation;
these are partial correlations, not causal paths. K counts attractors including the long cycles, so controls with K already take part of the link mechanically (#1487 caveat). F6 and L3 compete for the same 16
states. The call rules test whether a control lowers the link; because the loop controls raise it, "NOT_CARRY" here means they are suppressors or irrelevant, not that they are unimportant.
PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` module (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
