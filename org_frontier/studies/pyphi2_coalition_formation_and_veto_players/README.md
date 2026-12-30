# PyPhi 2.0 Study: Coalition Formation and Veto Players

Suppose a committee hears everyone's objections before adopting a proposal. If one member can stop any proposal by itself, the other members may continue to debate, but their debate cannot change the outcome once that member objects. Tsebelis (2002) calls an actor whose agreement is required to change the status quo a veto player. When several such actors prevent a decision from proceeding, the result is gridlock.

This study examines how different veto rules affect integrated information in simulated organizations. It uses PyPhi 2.0.0rc5.dev1374+g404a74b81 at commit 404a74b810f2932712740ac0c82c6d6b4fb93b7a. Unilateral vetoes reduced the integration of the whole system to zero in 60 of 60 evaluations. A limited veto requiring a co-signer preserved positive integration in 37 of 60 evaluations, and reciprocal links between two equal coalitions preserved it in 20 of 20.

## How is integration measured?

Each unit is a member that holds either 0 or 1, and all members update together. Unless a veto blocks it, a unit calculates the parity of its inputs. The output is 1 if an odd number of inputs are 1, and 0 otherwise, so changing any one input reverses the output. Each output then flips independently with probability 0.05.

The value phi_s measures how strongly the whole organization operates as one causal system. A value of zero means that the whole system is reducible. The partition_score is the normalized score of the partition PyPhi selects; PyPhi chooses the partition with the smallest such score among those it examines. A null partition_score means that PyPhi returned no partition. The study records a collapse when whole-system phi_s is at most 0.000000001.

A subgroup can remain integrated even when the whole system collapses. The field complex_size records the number of members in the complex with the highest integration, as returned by maximal_complex(). A single unit can form a complex, and the size is recorded as 0 if no positive complex exists.

## Which veto rules were compared?

The baseline condition, no_veto_mobius, appears as baseline in the tables. Each unit u reads itself, unit (u + 1) mod n, and unit (u + n // 2) mod n. Previous campaign studies call this arrangement a Möbius ring.

- single_unilateral_veto (v = 1): when unit 0 is 1, every other unit is set to 0. When unit 0 is 0, every other unit follows its baseline parity rule. Unit 0 retains its own state and receives no information from its peers.
- multi_veto_gridlock (v = 2 or 3): two veto players occupy units 0 and n // 2. Three occupy units 0, n // 3, and 2 * n // 3. Any veto player in state 1 sets every non-veto unit to 0. Each veto player retains its own state.
- reciprocal_suspensive_veto (v = 1, 2, or 3): each veto player p occupies the same position as in the unilateral conditions and has a co-signer at unit (p - 1) mod n. A veto occurs only if both are 1. The veto player adds the co-signer to its parity inputs, while the co-signer already reads the veto player. A triggered veto sets both members of that pair to 0 for one step, and the remaining units continue to calculate parity.
- symmetric_coalition_veto_blocks: the first and second halves of the system form separate internal rings. In a coalition of three, each member reads all three members. Unit 0 is linked reciprocally to unit n // 2, and unit (n // 2 - 1) is linked reciprocally to unit n - 1. Each of these four boundary representatives includes its counterpart in its parity calculation. This primary condition is named coalition_parity.

The primary suspensive veto thus affects fewer units than a unilateral veto. Three controls, evaluated only at n = 6, examine the consequences of these choices. In suspensive_v1_global, a single co-signed veto sets every unit to 0. In coalition_unbridged, the two coalitions have no links between them. In coalition_agreement, the coalitions retain their links, but when two corresponding boundary representatives disagree, both are set to 0.

## Which states were evaluated?

Consensus here means that every unit is 0, so no veto is active. The number d counts the units switched to 1. Every condition uses the same positions, including the baseline and coalition conditions.

| State | d | Units set to 1 | Purpose |
|---|---|---|---|
| consensus | 0 | none | no active veto |
| veto_active | 1 | 0 | activate unit 0 without its co-signer |
| peer_dissent | 1 | 1 | dissent by a unit that never holds a veto |
| paired_veto_cosigner | 2 | 0 and last unit | jointly trigger the first suspensive veto |
| paired_peers | 2 | 1 and last unit | dissent by two units that never hold a veto |

At n = 6, the study uses EXACT partition search under IIT_4_0_2026 and IIT_4_0_2023. At n = 16 and n = 20, it uses UPPER_BOUND under IIT_4_0_2026. An upper-bound search can select a partition whose normalized score is higher than the minimum over all partitions.

Under IIT_4_0_2026 at n = 6, the complex search examines every subset. Under IIT_4_0_2023 and at larger sizes, it examines only the whole system, its two halves, each veto player, and units 0 and 1. Restricting the search saves time, but it can miss a more integrated subgroup.

There are 160 primary evaluations and 30 control evaluations. All 190 whole-system calculations and all 190 complex calculations completed. The script uses one process and single-threaded numerical libraries. If a calculation exceeds its time limit, or if a large calculation reaches a tie between specified states, the script records null. Time limits for small systems are 6 seconds for the whole system and 4 seconds for complexes; large systems have a limit of 2 seconds per calculation.

## Results

Each cell lists phi_s / partition_score / complex_size. The formalism column gives 2026 for IIT_4_0_2026 and 2023 for IIT_4_0_2023.

### Primary conditions

| n | Formalism | Condition | Consensus (d=0) | Unit 0 (d=1) | Peer unit 1 (d=1) | Units 0 and last (d=2) | Units 1 and last (d=2) |
|---|---|---|---|---|---|---|---|
| 6 | 2026 | baseline | 0.4440 / 0.0972 / 6 | 0.4440 / 0.0972 / 6 | 0.4440 / 0.0972 / 6 | 0.4440 / 0.0972 / 6 | 0.4440 / 0.0972 / 6 |
| 6 | 2026 | unilateral_v1 | 0.0000 / null / 2 | 0.0000 / null / 1 | 0.0000 / null / 2 | 0.0000 / null / 1 | 0.0000 / null / 5 |
| 6 | 2026 | unilateral_v2 | 0.0000 / null / 2 | 0.0000 / null / 1 | 0.0000 / null / 2 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 6 | 2026 | unilateral_v3 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 6 | 2026 | suspensive_v1 | 0.4440 / 0.0382 / 6 | 0.0000 / 0.0000 / 5 | 0.1547 / 0.0309 / 5 | 0.0000 / 0.0000 / 2 | 0.4440 / 0.0575 / 6 |
| 6 | 2026 | suspensive_v2 | 0.4440 / 0.0237 / 6 | 0.0000 / 0.0000 / 2 | 0.0000 / 0.0000 / 2 | 0.0000 / 0.0000 / 2 | 0.1679 / 0.0336 / 5 |
| 6 | 2026 | suspensive_v3 | 0.3202 / 0.0152 / 6 | 0.0000 / 0.0000 / 2 | 0.0000 / 0.0000 / 2 | 0.0000 / 0.0000 / 2 | 0.4440 / 0.0570 / 6 |
| 6 | 2026 | coalition_parity | 0.4440 / 0.0756 / 6 | 0.4440 / 0.0756 / 6 | 0.4440 / 0.0756 / 6 | 0.4440 / 0.0756 / 6 | 0.4440 / 0.0756 / 6 |
| 16 | 2026 | baseline | 1.1840 / 0.0113 / 16 | 1.1840 / 0.0113 / 16 | 1.1840 / 0.0113 / 16 | 1.1840 / 0.0113 / 16 | 1.1840 / 0.0113 / 16 |
| 16 | 2026 | unilateral_v1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 16 | 2026 | unilateral_v2 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 16 | 2026 | unilateral_v3 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 16 | 2026 | suspensive_v1 | 1.1840 / 0.0095 / 16 | 1.1301 / 0.0113 / 16 | 1.1840 / 0.0095 / 16 | 0.0000 / 0.0000 / 1 | 1.0745 / 0.0106 / 16 |
| 16 | 2026 | suspensive_v2 | 0.9814 / 0.0068 / 16 | 1.1840 / 0.0097 / 16 | 0.9814 / 0.0068 / 16 | 0.0000 / 0.0000 / 1 | 1.1694 / 0.0099 / 16 |
| 16 | 2026 | suspensive_v3 | 0.3163 / 0.0022 / 16 | 0.8400 / 0.0059 / 16 | 0.3163 / 0.0022 / 16 | 0.0000 / 0.0000 / 1 | 0.0000 / 0.0000 / 1 |
| 16 | 2026 | coalition_parity | 0.8151 / 0.0064 / 16 | 0.8151 / 0.0064 / 16 | 0.8151 / 0.0064 / 16 | 0.8151 / 0.0064 / 16 | 0.8151 / 0.0064 / 16 |
| 20 | 2026 | baseline | 1.3278 / 0.0058 / 20 | 1.3278 / 0.0058 / 20 | 1.3278 / 0.0058 / 20 | 1.3278 / 0.0058 / 20 | 1.3278 / 0.0058 / 20 |
| 20 | 2026 | unilateral_v1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 20 | 2026 | unilateral_v2 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 20 | 2026 | unilateral_v3 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 20 | 2026 | suspensive_v1 | 1.1111 / 0.0050 / 20 | 1.3278 / 0.0059 / 20 | 1.1111 / 0.0050 / 20 | 0.0000 / 0.0000 / 1 | 1.2252 / 0.0057 / 20 |
| 20 | 2026 | suspensive_v2 | 0.7993 / 0.0036 / 20 | 1.1394 / 0.0051 / 20 | 0.7993 / 0.0036 / 20 | 0.0000 / 0.0000 / 1 | 1.1472 / 0.0054 / 20 |
| 20 | 2026 | suspensive_v3 | 0.4912 / 0.0022 / 20 | 0.0743 / 0.0007 / 20 | 0.5031 / 0.0023 / 20 | 0.0000 / 0.0000 / 1 | 0.5977 / 0.0030 / 20 |
| 20 | 2026 | coalition_parity | 0.6639 / 0.0033 / 10 | 0.6639 / 0.0033 / 10 | 0.6639 / 0.0033 / 10 | 0.6639 / 0.0033 / 10 | 0.6639 / 0.0033 / 10 |
| 6 | 2023 | baseline | 2.0421 / 0.0972 / 6 | 2.0421 / 0.0972 / 6 | 2.0421 / 0.0972 / 6 | 2.0421 / 0.0972 / 6 | 2.0421 / 0.0972 / 6 |
| 6 | 2023 | unilateral_v1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 6 | 2023 | unilateral_v2 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 6 | 2023 | unilateral_v3 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 | 0.0000 / null / 1 |
| 6 | 2023 | suspensive_v1 | 0.8022 / 0.0382 / 6 | 0.0000 / 0.0000 / 1 | 0.1547 / 0.0309 / 1 | 0.0000 / 0.0000 / 1 | 1.2080 / 0.0575 / 6 |
| 6 | 2023 | suspensive_v2 | 0.4982 / 0.0237 / 6 | 0.0000 / 0.0000 / 1 | 0.0000 / 0.0000 / 1 | 0.0000 / 0.0000 / 1 | 0.1679 / 0.0336 / 1 |
| 6 | 2023 | suspensive_v3 | 0.3202 / 0.0152 / 6 | 0.0000 / 0.0000 / 1 | 0.0000 / 0.0000 / 1 | 0.0000 / 0.0000 / 1 | 1.1977 / 0.0570 / 6 |
| 6 | 2023 | coalition_parity | 1.3614 / 0.0756 / 6 | 1.3614 / 0.0756 / 6 | 1.3614 / 0.0756 / 6 | 1.3614 / 0.0756 / 6 | 1.3614 / 0.0756 / 6 |

### Controls at n = 6

| n | Formalism | Condition | Consensus (d=0) | Unit 0 (d=1) | Peer unit 1 (d=1) | Units 0 and last (d=2) | Units 1 and last (d=2) |
|---|---|---|---|---|---|---|---|
| 6 | 2026 | coalition_agreement | 0.0000 / 0.0000 / 3 | 0.0000 / 0.0000 / 1 | 0.0000 / 0.0000 / 3 | 0.0000 / 0.0000 / 1 | 0.0000 / 0.0000 / 2 |
| 6 | 2026 | suspensive_v1_global | 0.0908 / 0.0057 / 2 | 0.0000 / 0.0000 / 3 | 0.1826 / 0.0365 / 4 | 0.0000 / 0.0000 / 2 | 0.4440 / 0.0458 / 6 |
| 6 | 2026 | coalition_unbridged | 0.0000 / null / 3 | 0.0000 / null / 3 | 0.0000 / null / 3 | 0.0000 / null / 0 | 0.0000 / null / 0 |
| 6 | 2023 | coalition_agreement | 0.0000 / 0.0000 / 3 | 0.0000 / 0.0000 / 0 | 0.0000 / 0.0000 / 3 | 0.0000 / 0.0000 / 1 | 0.0000 / 0.0000 / 1 |
| 6 | 2023 | suspensive_v1_global | 0.0908 / 0.0057 / 1 | 0.0000 / 0.0000 / 1 | 0.1826 / 0.0365 / 1 | 0.0000 / 0.0000 / 1 | 0.9618 / 0.0458 / 6 |
| 6 | 2023 | coalition_unbridged | 0.0000 / null / 3 | 0.0000 / null / 3 | 0.0000 / null / 3 | 0.0000 / null / 0 | 0.0000 / null / 0 |

## What happens under a unilateral veto?

One unilateral veto was enough to reduce whole-system integration to zero at every size. Two or three unilateral veto players gave the same zero value. Of the 60 unilateral evaluations, 36 took place without an active veto, and the whole system collapsed in those 36 as well. At n = 6 consensus, for example, phi_s was 0.4440 in the baseline and 0 in every unilateral condition.

The direction of influence explains why exercising the veto was unnecessary for collapse. The other units respond to the veto player, and the veto player ignores them, whether or not it is currently blocking a decision.

Some subgroups survived the collapse. At n = 6 under IIT_4_0_2026 with one unilateral veto player, dissent by units 1 and 5 left a complex of five units.

## Does requiring a co-signer preserve integration?

Limited co-signed vetoes preserved positive integration at consensus for every size and every tested number of veto players. At n = 20, consensus phi_s was 1.3278 without a veto, 1.1111 with one suspensive veto, 0.7993 with two, and 0.4912 with three. At n = 6 consensus, one suspensive veto retained the baseline phi_s of 0.4440, while partition_score decreased from 0.0972 to 0.0382.

Exercising a joint veto still caused collapse. Whole-system phi_s was zero in all 12 primary suspensive evaluations in which unit 0 and the last unit were both 1. Eleven other primary suspensive evaluations collapsed even though no veto was triggered. At n = 6, activating unit 0 alone produced zero phi_s for one, two, and three suspensive veto players.

The reach of the veto also affected the outcome. At n = 6 consensus under IIT_4_0_2026, extending one co-signed veto to every unit reduced phi_s from 0.4440 to 0.0908, and complex size fell from six units to two. The difference between the primary unilateral and suspensive conditions therefore reflects both the co-signature requirement and the number of units affected.

## What happens between two coalitions?

The parity-coupled coalitions had positive whole-system integration in all 20 evaluations. Removing their cross links at n = 6 reduced whole-system phi_s to zero in all 10 control evaluations across both formalisms. At n = 6 under IIT_4_0_2026, linked coalitions matched the baseline value of 0.4440. At larger sizes their integration was lower than the baseline: 0.8151 compared with 1.1840 at n = 16, and 0.6639 compared with 1.3278 at n = 20.

Positive integration across the whole system did not always make the whole system the strongest complex. At n = 20, each coalition state had a maximal complex of 10 units within the searched candidates. That coalition had phi_s of 0.7400, compared with 0.6639 for all 20 units.

In the agreement control at n = 6, where disagreeing boundary representatives reset to zero, whole-system integration was zero in all five states under both formalisms. The same boundary connections therefore supported different outcomes depending on how the representatives used the signals.

## What are the limits of this study?

The two formalisms agreed on whether whole-system phi_s was zero in all 55 matched comparisons at n = 6. Their positive values often differed: baseline phi_s at n = 6 was 0.4440 under IIT_4_0_2026 and 2.0421 under IIT_4_0_2023. The larger systems were evaluated only under IIT_4_0_2026 to limit runtime.

The five states cover only a small part of the possible configurations. Membership in each coalition is fixed, so the experiment does not simulate people choosing a coalition or negotiating a supermajority. The calculations also describe a single update under independent noise. The findings apply to the decision rules specified here, in which unilateral vetoes collapsed the whole system in 60 of 60 evaluations and parity-coupled coalitions maintained positive whole-system integration in 20 of 20.

## Reproduction

Run the following commands from the repository root:

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_coalition_formation_and_veto_players/study.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies pyphi2_coalition_formation_and_veto_players
```

The first command writes results/summary.json. Passing an output path to study.py writes the results to that path instead.

## Reference

Tsebelis, G. (2002). Veto players: How political institutions work. Princeton University Press.
