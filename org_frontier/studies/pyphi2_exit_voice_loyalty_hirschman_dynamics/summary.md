# PyPhi 2.0 Study: Exit, Voice, and Loyalty

Suppose a member of an online community disagrees with a decision. The member can complain, stay quiet, or leave. Albert Hirschman called the first and last choices voice and exit, and he examined how loyalty keeps people inside an organization while they wait for it to improve (Hirschman, 1970). A complaint may change the organization only if other members listen and answer. This study compares these responses in binary networks of 6, 16, and 20 units.

## How the networks were built

Each unit stores 0 or 1. A unit updates from the units it reads, and its output flips independently with probability 0.05. A deliberative unit outputs the parity of its inputs, which is 1 when an odd number of inputs are 1. Changing any one input therefore changes the intended output. A conformist unit follows the majority of its inputs, so one changed input often has no effect.

In a deliberative ring, each unit reads itself, the next unit, and the unit halfway around the ring. The laboratory calls this arrangement a Möbius ring. Information travels around its cycles and returns, although a unit does not always receive information directly from every unit it reads. A ring of three units has no distinct opposite member, so each of its members reads all three members.

The full voice network uses this deliberative rule for every unit. Silent loyalty uses the same connections with majority voting. A second loyalty condition has one controller, and every other unit copies the controller.

Two further conditions restrict voice. In both, the last two units retain their own opinions and send messages upward, and neither receives a message from the hierarchy. Under upward only reporting, officials pass parity messages toward the controller, who receives reports from the two speakers and from one official. The controller can change in response to those reports, but no reply reaches the speakers. Under majority override, the controller takes a majority vote of three governing members and the two speakers. If the three governing members agree, the two speakers cannot change that vote.

When members exit, the last k units leave the main ring. The remaining members form a new deliberative ring. Individual leavers retain their own state and have no connection to anyone else. Members who leave together form a separate deliberative ring, which we call a counterpublic enclave: a group that maintains its own discussion apart from the main organization. The unbridged condition has no connection between the two rings. The bridged condition adds one reciprocal connection between unit 0 in the main ring and the first unit of the enclave, leaving every internal connection in place. These are fixed snapshots of alternative arrangements. The study does not simulate members choosing when to leave.

The individual exit counts are k = 1 and 2 at n = 6, and k = 1, 2, 4, and 8 at n = 16 and 20. Enclaves contain 3 units at n = 6, 4 or 8 units at n = 16, and 4 or 10 units at n = 20.

In consensus, every unit is 1 (d = 0). A dissenter has state 0. The single dissenter is either main unit 0 or the last unit, which is an exiting member in every exit condition (d = 1). Paired dissent sets both of those units to 0 (d = 2). The same four states are used for networks without exit, so each regime is compared at identical states.

## What was measured

Integrated information theory measures how much a system specifies its own causes and effects as a whole. The system value phi_s is zero when the system can be divided without losing that information. The partition score divides phi by a normalizing factor based on the connections a partition cuts, and PyPhi minimizes this score when choosing a partition. Tables show null when PyPhi returns no partition. This usually occurs when the system is already reducible.

A complex is a group of units that is integrated and is not excluded by an overlapping group with greater integration. The complex size and units reported here belong to the complex with the largest phi_s. Size zero means that no positive complex was found. Every coexisting complex is stored in the JSON results.

The six unit networks use EXACT partition search under IIT_4_0_2026 and IIT_4_0_2023. At this size PyPhi searches all candidate subsets for complexes. The 16 and 20 unit networks use UPPER_BOUND search under IIT_4_0_2026. Their complex searches consider a limited set of candidates: the whole system, the main and exiting groups, two selected single units, and, for loyalty and suppressed voice, every single unit and the three governing members. These larger complex results apply only to those candidates. The local values of each group are also recorded separately. Disconnected groups are evaluated as standalone networks, and bridged groups are evaluated as subsets of the full network.

The installed PyPhi, commit 404a74b81, provides presets for IIT 4.0 (2026), IIT 4.0 (2023), and IIT 3.0. It has no IIT_4_0_2022 preset. This study reports the two available IIT 4.0 versions and does not substitute another formalism under the 2022 name. The run completed 176 of 176 whole system evaluations.

## What happened in each regime

Full reciprocal voice integrates the whole network in every tested state. Under IIT_4_0_2026, its phi_s is 0.4440 at n = 6, 1.1840 at n = 16, and 1.3278 at n = 20. The corresponding partition scores are 0.0972, 0.0113, and 0.0058. Adding one or two dissenters leaves these values unchanged in this model.

Loyalty gives zero whole system integration in all 32 evaluations, and suppressed voice does so in all 32. In these conditions the largest reported complex contains at most one unit. Under obedience, that single complex is the controller. Sending messages upward without receiving replies gives the same whole system result as obedient loyalty. Receiving a report is therefore insufficient for integration when no information returns to the speaker in the networks tested here.

Individual exit also makes the integration of all n units zero, because the leavers are disconnected. The remaining members continue to deliberate. At n = 6, the remaining ring has phi_s = 0.3700 after one departure and 0.2960 after two, compared with 0.4440 before anyone left. Each isolated leaver has phi_s = 0.0740. There is an exception to the decline at n = 20. When one or two members leave, the remaining ring has phi_s = 1.3977 or 1.3320, respectively, above the original 1.3278. After eight members leave, the remaining 12 have phi_s = 0.8880.

Collective exit can preserve deliberation among the people who leave. At n = 16, four collective leavers form an enclave with phi_s = 0.2960, while the remaining 12 retain 0.8880. Eight leavers at that size form two equal rings, each with phi_s = 0.5920. At n = 20, an enclave of ten has phi_s = 0.7400. Each of these enclaves integrates its members in every tested state.

A reciprocal bridge reconnects the two groups. With four members in the enclave, the whole system phi_s rises from zero to 0.4076 at n = 16 and to 0.3320 at n = 20. These values are 34.4 percent and 25.0 percent of full reciprocal voice at the same sizes. The bridge restores some integration across the whole population, but gives less integration than the full ring.

Positive whole system integration does not mean that the whole system is selected as a complex. In every bridged case at n = 16 and 20, PyPhi selects the separate main group and enclave from the restricted candidate set, because each of those groups has a higher phi_s than the combined system. For example, at n = 16 with four enclave members, the separate groups have 0.8880 and 0.2960, compared with 0.4076 for all units.

The six unit enclaves depend on where dissent occurs. Each unbridged triad has phi_s = 0.2220 when its own members agree, and zero when one of its own members dissents. If both groups contain a dissenter, PyPhi finds no complex. Adding the bridge gives whole system phi_s = 0.2078 at consensus and when the main member dissents. The value falls to zero when the enclave member dissents, alone or together with the main member. At consensus, the bridged six unit network forms one complex of all six units under IIT_4_0_2026, but its phi_s is still below the 0.4440 of full reciprocal voice.

## Do the two formalisms agree?

At n = 6, IIT_4_0_2026 and IIT_4_0_2023 agree on whether whole system phi_s is positive in 36 of 36 comparisons. Their partition scores agree in 36 of 36. The magnitudes of phi_s can differ because the 2026 formalism adds an intrinsic information limit. For full voice, IIT_4_0_2023 gives 2.0421, compared with 0.4440 under IIT_4_0_2026. Under IIT_4_0_2023, individual exit raises the phi_s of the remaining ring, to 2.1496 after one departure and 2.2627 after two.

The units of the selected complex differ between formalisms in 12 of 36 comparisons. Two of these differences arise in the bridged six unit network, at consensus and with main dissent: IIT_4_0_2023 selects pairs, while IIT_4_0_2026 selects a larger group. Some other differences occur among equally valued single units.

Across all sizes, states, and formalisms, positive whole system integration occurred in 16/16 evaluations of full reciprocal voice and 20/24 evaluations of bridged enclaves. Loyalty, suppressed voice, and every unbridged form of exit each gave zero in every evaluation. For unbridged exit, this follows from removing all connections between groups, so the local values of the surviving groups are needed to distinguish individual exit from collective exit. These calculations describe the chosen binary rules and four states. They leave open how human members decide to speak, remain loyal, or leave.

## Results

### n = 6, IIT_4_0_2026

| Condition | State | phi_s | partition_score | complex_size | complex_units | Group phi_s (partition_score) |
|---|---|---:|---:|---:|---|---|
| Full reciprocal voice | all four states | 0.4440 | 0.0972 | 6 | [0, 1, 2, 3, 4, 5] | main 0.4440 (0.0972) |
| Loyalty, majority | d = 0, consensus | 0.0000 | 0.0000 | 0 | [] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 1, main dissenter | 0.0000 | 0.0000 | 1 | [3] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 1, last unit dissents | 0.0000 | 0.0000 | 1 | [2] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 2, paired dissent | 0.0000 | 0.0000 | 1 | [2] | main 0.0000 (0.0000) |
| Loyalty, obedience | all four states | 0.0000 | null | 1 | [0] | main 0.0000 (null) |
| Suppressed voice, upward only | all four states | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 0, consensus | 0.0000 | null | 1 | [4] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 1, main dissenter | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 1, last unit dissents | 0.0000 | null | 1 | [4] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 2, paired dissent | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Isolated exit, k = 1 | all four states | 0.0000 | null | 5 | [0, 1, 2, 3, 4] | main 0.3700 (0.1535) |
| Isolated exit, k = 2 | all four states | 0.0000 | null | 4 | [0, 1, 2, 3] | main 0.2960 (0.2263) |
| Counterpublic exit, unbridged, k = 3 | d = 0, consensus | 0.0000 | null | 3 | [0, 1, 2] | main 0.2220 (0.1157); enclave 0.2220 (0.1157) |
| Counterpublic exit, unbridged, k = 3 | d = 1, main dissenter | 0.0000 | null | 3 | [3, 4, 5] | main 0.0000 (0.0000); enclave 0.2220 (0.1157) |
| Counterpublic exit, unbridged, k = 3 | d = 1, last unit dissents | 0.0000 | null | 3 | [0, 1, 2] | main 0.2220 (0.1157); enclave 0.0000 (0.0000) |
| Counterpublic exit, unbridged, k = 3 | d = 2, paired dissent | 0.0000 | null | 0 | [] | main 0.0000 (0.0000); enclave 0.0000 (0.0000) |
| Counterpublic exit, bridged, k = 3 | d = 0, consensus | 0.2078 | 0.0122 | 6 | [0, 1, 2, 3, 4, 5] | main 0.0000 (null); enclave 0.0000 (null) |
| Counterpublic exit, bridged, k = 3 | d = 1, main dissenter | 0.2078 | 0.0122 | 4 | [0, 3, 4, 5] | main 0.2130 (0.1065); enclave 0.2130 (0.1065) |
| Counterpublic exit, bridged, k = 3 | d = 1, last unit dissents | 0.0000 | 0.0000 | 1 | [3] | main 0.0000 (null); enclave 0.0000 (null) |
| Counterpublic exit, bridged, k = 3 | d = 2, paired dissent | 0.0000 | 0.0000 | 3 | [0, 1, 2] | main 0.2130 (0.1065); enclave 0.0000 (null) |

### n = 6, IIT_4_0_2023

| Condition | State | phi_s | partition_score | complex_size | complex_units | Group phi_s (partition_score) |
|---|---|---:|---:|---:|---|---|
| Full reciprocal voice | all four states | 2.0421 | 0.0972 | 6 | [0, 1, 2, 3, 4, 5] | main 2.0421 (0.0972) |
| Loyalty, majority | d = 0, consensus | 0.0000 | 0.0000 | 0 | [] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 1, main dissenter | 0.0000 | 0.0000 | 1 | [5] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 1, last unit dissents | 0.0000 | 0.0000 | 1 | [4] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 2, paired dissent | 0.0000 | 0.0000 | 1 | [3] | main 0.0000 (0.0000) |
| Loyalty, obedience | all four states | 0.0000 | null | 1 | [0] | main 0.0000 (null) |
| Suppressed voice, upward only | all four states | 0.0000 | null | 1 | [4] | main 0.0000 (null) |
| Suppressed voice, majority override | all four states | 0.0000 | null | 1 | [4] | main 0.0000 (null) |
| Isolated exit, k = 1 | all four states | 0.0000 | null | 5 | [0, 1, 2, 3, 4] | main 2.1496 (0.1535) |
| Isolated exit, k = 2 | all four states | 0.0000 | null | 4 | [0, 1, 2, 3] | main 2.2627 (0.2263) |
| Counterpublic exit, unbridged, k = 3 | d = 0, consensus | 0.0000 | null | 3 | [0, 1, 2] | main 0.6944 (0.1157); enclave 0.6944 (0.1157) |
| Counterpublic exit, unbridged, k = 3 | d = 1, main dissenter | 0.0000 | null | 3 | [3, 4, 5] | main 0.0000 (0.0000); enclave 0.6944 (0.1157) |
| Counterpublic exit, unbridged, k = 3 | d = 1, last unit dissents | 0.0000 | null | 3 | [0, 1, 2] | main 0.6944 (0.1157); enclave 0.0000 (0.0000) |
| Counterpublic exit, unbridged, k = 3 | d = 2, paired dissent | 0.0000 | null | 0 | [] | main 0.0000 (0.0000); enclave 0.0000 (0.0000) |
| Counterpublic exit, bridged, k = 3 | d = 0, consensus | 0.2078 | 0.0122 | 2 | [1, 2] | main 0.0000 (null); enclave 0.0000 (null) |
| Counterpublic exit, bridged, k = 3 | d = 1, main dissenter | 0.2078 | 0.0122 | 2 | [1, 2] | main 0.2130 (0.1065); enclave 0.2130 (0.1065) |
| Counterpublic exit, bridged, k = 3 | d = 1, last unit dissents | 0.0000 | 0.0000 | 1 | [3] | main 0.0000 (null); enclave 0.0000 (null) |
| Counterpublic exit, bridged, k = 3 | d = 2, paired dissent | 0.0000 | 0.0000 | 1 | [3] | main 0.2130 (0.1065); enclave 0.0000 (null) |

### n = 16, IIT_4_0_2026

| Condition | State | phi_s | partition_score | complex_size | complex_units | Group phi_s (partition_score) |
|---|---|---:|---:|---:|---|---|
| Full reciprocal voice | all four states | 1.1840 | 0.0113 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | main 1.1840 (0.0113) |
| Loyalty, majority | d = 0, consensus | 0.0000 | 0.0000 | 0 | [] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 1, main dissenter | 0.0000 | 0.0000 | 1 | [8] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 1, last unit dissents | 0.0000 | 0.0000 | 1 | [7] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 2, paired dissent | 0.0000 | 0.0000 | 1 | [7] | main 0.0000 (0.0000) |
| Loyalty, obedience | all four states | 0.0000 | null | 1 | [0] | main 0.0000 (null) |
| Suppressed voice, upward only | all four states | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 0, consensus | 0.0000 | null | 1 | [14] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 1, main dissenter | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 1, last unit dissents | 0.0000 | null | 1 | [14] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 2, paired dissent | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Isolated exit, k = 1 | all four states | 0.0000 | null | 15 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14] | main 1.1100 (0.0148) |
| Isolated exit, k = 2 | all four states | 0.0000 | null | 14 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13] | main 1.0360 (0.0164) |
| Isolated exit, k = 4 | all four states | 0.0000 | null | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | main 0.8880 (0.0244) |
| Isolated exit, k = 8 | all four states | 0.0000 | null | 8 | [0, 1, 2, 3, 4, 5, 6, 7] | main 0.5920 (0.0636) |
| Counterpublic exit, unbridged, k = 4 | all four states | 0.0000 | null | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | main 0.8880 (0.0244); enclave 0.2960 (0.2263) |
| Counterpublic exit, bridged, k = 4 | all four states | 0.4076 | 0.0040 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | main 0.8880 (0.0171); enclave 0.2960 (0.1722) |
| Counterpublic exit, unbridged, k = 8 | all four states | 0.0000 | null | 8 | [0, 1, 2, 3, 4, 5, 6, 7] | main 0.5920 (0.0636); enclave 0.5920 (0.0636) |
| Counterpublic exit, bridged, k = 8 | all four states | 0.4076 | 0.0032 | 8 | [0, 1, 2, 3, 4, 5, 6, 7] | main 0.5920 (0.0514); enclave 0.5920 (0.0514) |

### n = 20, IIT_4_0_2026

| Condition | State | phi_s | partition_score | complex_size | complex_units | Group phi_s (partition_score) |
|---|---|---:|---:|---:|---|---|
| Full reciprocal voice | all four states | 1.3278 | 0.0058 | 20 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19] | main 1.3278 (0.0058) |
| Loyalty, majority | d = 0, consensus | 0.0000 | 0.0000 | 0 | [] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 1, main dissenter | 0.0000 | 0.0000 | 1 | [10] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 1, last unit dissents | 0.0000 | 0.0000 | 1 | [9] | main 0.0000 (0.0000) |
| Loyalty, majority | d = 2, paired dissent | 0.0000 | 0.0000 | 1 | [9] | main 0.0000 (0.0000) |
| Loyalty, obedience | all four states | 0.0000 | null | 1 | [0] | main 0.0000 (null) |
| Suppressed voice, upward only | all four states | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 0, consensus | 0.0000 | null | 1 | [18] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 1, main dissenter | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 1, last unit dissents | 0.0000 | null | 1 | [18] | main 0.0000 (null) |
| Suppressed voice, majority override | d = 2, paired dissent | 0.0000 | null | 1 | [1] | main 0.0000 (null) |
| Isolated exit, k = 1 | all four states | 0.0000 | null | 19 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18] | main 1.3977 (0.0076) |
| Isolated exit, k = 2 | all four states | 0.0000 | null | 18 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17] | main 1.3320 (0.0083) |
| Isolated exit, k = 4 | all four states | 0.0000 | null | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | main 1.1840 (0.0113) |
| Isolated exit, k = 8 | all four states | 0.0000 | null | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | main 0.8880 (0.0244) |
| Counterpublic exit, unbridged, k = 4 | all four states | 0.0000 | null | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | main 1.1840 (0.0113); enclave 0.2960 (0.2263) |
| Counterpublic exit, bridged, k = 4 | all four states | 0.3320 | 0.0024 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | main 0.5102 (0.0080); enclave 0.2960 (0.1722) |
| Counterpublic exit, unbridged, k = 10 | all four states | 0.0000 | null | 10 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] | main 0.7400 (0.0382); enclave 0.7400 (0.0382) |
| Counterpublic exit, bridged, k = 10 | all four states | 0.3320 | 0.0017 | 10 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] | main 0.7400 (0.0315); enclave 0.7400 (0.0315) |

## Reproduction

Run from the repository root:

~~~bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_exit_voice_loyalty_hirschman_dynamics/run.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_exit_voice_loyalty_hirschman_dynamics
~~~

The campaign runner discovers study.py, and run.py executes that same script. The results are saved as results.json and results/summary.json, and this report is saved as summary.md and README.md.

## Reference

Hirschman, A. O. (1970). *Exit, voice, and loyalty: Responses to decline in firms, organizations, and states*. Harvard University Press.
