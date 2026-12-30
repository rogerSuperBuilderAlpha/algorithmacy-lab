# PyPhi 2.0 Study: Algorithmic Platform Intermediation, Federated Co-governance & Peer Commons

This study tests how a central platform affects whole-system integration, which units survive as complexes, and how the system responds when the platform state changes. It uses IIT 4.0 (2026) on PyPhi PR #187 (404a74b81). Node 0 is the platform P; nodes 1 through m = n - 1 are peers.

## Design

- n = 5 and 6 use mip_search = "EXACT". n = 17 and 21 use mip_search = "UPPER_BOUND".
- Every unit includes itself among its parents, and fan-in is at most 3. Fan-in differs between architectures.
- A Mobius ring over k >= 3 units gives local position i the parents {i, (i + 1) mod k, (i + k // 2) mod k}. A pod with two units is a reciprocal pair.
- The gatekeeper, walled garden and federated architectures use the same delegates, 1 and 1 + m // 2. Their platform depends on (0, 1, 1 + m // 2).

1. extractive_hub_platform: P depends only on itself. Every peer u depends on (0, u). There are no peer-to-peer links and no feedback to P.
2. algorithmic_gatekeeper_two_way: P aggregates the two delegates and itself. Every peer depends only on (0, u). Peers other than the two delegates receive platform output but have no path back to P, so the whole graph is not strongly connected.
3. walled_garden_siloed_pods: Pod A = {1, ..., m // 2} and Pod B = {m // 2 + 1, ..., m} are separate internal Mobius rings. Each pod delegate replaces its antipodal pod parent with P, or adds P if its pod has only two members. No peer links cross between pods.
4. federated_protocol_co_governance: all peers form one Mobius ring. Each delegate replaces its antipodal peer parent with P, retaining fan-in 3.
5. peer_commons_no_platform: P is isolated, and the peers form an autonomous Mobius ring.

The pods at n = 5 are {1, 2} and {3, 4}; at n = 6 they are {1, 2} and {3, 4, 5}. At n = 17 each pod has 8 peers, and at n = 21 each has 10.

Both mechanisms flip the deterministic output with probability epsilon = 0.05:

- deliberative_parity: noisy parity (XOR) of the parents.
- conformist_majority: noisy majority of the parents; ties retain the unit's own state.

The primary analysis applies this tie rule uniformly. In the two star architectures each peer has parents (0, u), so a conformist peer always retains its own state and is unaffected by P. A supplementary control makes these star peers copy P directly; it covers the platform-imitation interpretation of the extractive hub.

States:

- consensus: all units are 1.
- peer_dissent_1: peer 1 is 0; P and every other peer are 1.
- platform_capture_shock: P is 0 and all peers are 1. This changes only the current state; it does not model a persistent adversary that alters the platform's update rule.

The primary analysis has 4 x 5 x 2 x 3 = 120 whole-system evaluations. All 60 primary evaluations at n = 5 and 6 also record maximal_complex() and complexes(). There are 108 supplementary evaluations: 60 IIT_4_0_2023 comparisons at n = 5 and 6, 24 platform-copying controls, and 24 analyses of the autonomous peer subset. The study evaluates three selected states, not the full state space.

Each record stores whole-system phi_s, normalized partition_score, cut connections, partition parts and specified_state_certified. IIT 4.0 minimizes normalized partition_score. The study does not compute big_phi or relation counts.

## Whole-system results

Each entry lists phi_s for consensus / peer_dissent_1 / platform_capture_shock.

### deliberative_parity

| Architecture | n = 5 (EXACT) | n = 6 (EXACT) | n = 17 (UPPER_BOUND) | n = 21 (UPPER_BOUND) |
| --- | --- | --- | --- | --- |
| extractive_hub_platform | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |
| algorithmic_gatekeeper_two_way | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |
| walled_garden_siloed_pods | 0.370003 / 0.000000 / 0.370003 | 0.376074 / 0.376074 / 0.376074 | 0.387179 / 0.387179 / 0.387179 | 0.315360 / 0.315360 / 0.315360 |
| federated_protocol_co_governance | 0.370003 / 0.370003 / 0.370003 | 0.444003 / 0.444003 / 0.444003 | 0.774358 / 0.774358 / 0.774358 | 0.630720 / 0.630720 / 0.630720 |
| peer_commons_no_platform | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |

### conformist_majority

| Architecture | n = 5 (EXACT) | n = 6 (EXACT) | n = 17 (UPPER_BOUND) | n = 21 (UPPER_BOUND) |
| --- | --- | --- | --- | --- |
| extractive_hub_platform | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |
| algorithmic_gatekeeper_two_way | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |
| walled_garden_siloed_pods | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |
| federated_protocol_co_governance | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |
| peer_commons_no_platform | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |

### Normalized partition scores

Each entry lists consensus / peer_dissent_1 / platform_capture_shock. null means PyPhi returned no partition score.

| Architecture | Mechanism | n = 5 | n = 6 | n = 17 | n = 21 |
| --- | --- | --- | --- | --- | --- |
| walled_garden_siloed_pods | deliberative_parity | 0.03605462 / 0.00000000 / 0.03605462 | 0.02212202 / 0.02212202 / 0.02212202 | 0.00268874 / 0.00268874 / 0.00268874 | 0.00143345 / 0.00143345 / 0.00143345 |
| walled_garden_siloed_pods | conformist_majority | null / null / null | null / null / null | 0.00000000 / 0.00000000 / 0.00000000 | 0.00000000 / 0.00000000 / 0.00000000 |
| federated_protocol_co_governance | deliberative_parity | 0.11942012 / 0.11942012 / 0.11942012 | 0.08508683 / 0.08508683 / 0.08508683 | 0.00879953 / 0.00879953 / 0.00879953 | 0.00485169 / 0.00485169 / 0.00485169 |
| federated_protocol_co_governance | conformist_majority | 0.00000000 / 0.00000000 / 0.00000000 | 0.00000000 / 0.00000000 / 0.00000000 | 0.00000000 / 0.00000000 / 0.00000000 | 0.00000000 / 0.00000000 / 0.00000000 |

The extractive hub, gatekeeper and whole-system peer commons return null partition scores in every primary condition.

## Headline Findings

1. Federated parity has positive whole-system phi_s in all 12 conditions. It has the highest whole-system phi_s among the five architectures, tying the walled garden at n = 5 in consensus and platform capture. At n = 17 and 21, federated phi_s is twice the walled-garden phi_s. Both architectures have the same four links between the platform and peers; federated peers can also communicate directly across pods.
2. Changing the platform state leaves whole-system phi_s unchanged relative to consensus in all 40 architecture, mechanism and size combinations. Both federated and walled-garden parity systems remain integrated after this platform-state shock.
3. Peer dissent reduces the walled garden to zero at n = 5 under parity because that state is outside the image of its deterministic parity map. The federated system at n = 5 survives the same dissent. Across all 60 primary parity evaluations, phi_s > 0 exactly when the graph is strongly connected and the state is in the image of the deterministic GF(2) map.
4. The extractive hub and two-way gatekeeper have zero whole-system phi_s in every condition. Under parity, the gatekeeper forms a complex consisting of P and its two representatives. The other peers remain separate singletons.
5. The peer commons has zero whole-system phi_s because P is disconnected. Under parity, all peers themselves form an autonomous complex that is unaffected by the platform.
6. Conformist majority gives zero whole-system phi_s in all 60 primary conditions. Every small conformist complex is a singleton.
7. All 60/60 primary large-system evaluations and all 228 primary and supplementary evaluations are certified or exhaustive. A raw specified_state_certified value of None means exhaustive comparison or an early null analysis on PR #187. No Python warnings were recorded.

## Complexes at n = 5 and 6

C, D and K denote consensus, peer_dissent_1 and platform_capture_shock. When singleton complexes tie, the maximal complex selected by PyPhi is a tie-break; the last column lists every complex.

### deliberative_parity

| n | Architecture | Maximal complex C / D / K | All complexes C; D; K |
| --- | --- | --- | --- |
| 5 | extractive_hub_platform | [4] / [4] / [4] | [0] [1] [2] [3] [4]; [0] [1] [2] [3] [4]; [0] [1] [2] [3] [4] |
| 5 | algorithmic_gatekeeper_two_way | [0,1,3] / [0,1,3] / [0,1,3] | [0,1,3] [2] [4]; [0,1,3] [2] [4]; [0,1,3] [2] [4] |
| 5 | walled_garden_siloed_pods | [0,1,2,3,4] / [] / [0,1,2,3,4] | [0,1,2,3,4]; none; [0,1,2,3,4] |
| 5 | federated_protocol_co_governance | [0,1,2,3,4] / [0,1,2,3,4] / [0,1,2,3,4] | [0,1,2,3,4]; [0,1,2,3,4]; [0,1,2,3,4] |
| 5 | peer_commons_no_platform | [1,2,3,4] / [1,2,3,4] / [1,2,3,4] | [1,2,3,4] [0]; [1,2,3,4] [0]; [1,2,3,4] [0] |
| 6 | extractive_hub_platform | [5] / [5] / [5] | [0] [1] [2] [3] [4] [5]; [0] [1] [2] [3] [4] [5]; [0] [1] [2] [3] [4] [5] |
| 6 | algorithmic_gatekeeper_two_way | [0,1,3] / [0,1,3] / [0,1,3] | [0,1,3] [2] [4] [5]; [0,1,3] [2] [4] [5]; [0,1,3] [2] [4] [5] |
| 6 | walled_garden_siloed_pods | [0,1,2,3,4,5] / [0,1,2,3,4,5] / [0,1,2,3,4,5] | [0,1,2,3,4,5]; [0,1,2,3,4,5]; [0,1,2,3,4,5] |
| 6 | federated_protocol_co_governance | [0,1,2,3,4,5] / [0,1,2,3,4,5] / [0,1,2,3,4,5] | [0,1,2,3,4,5]; [0,1,2,3,4,5]; [0,1,2,3,4,5] |
| 6 | peer_commons_no_platform | [1,2,3,4,5] / [1,2,3,4,5] / [1,2,3,4,5] | [1,2,3,4,5] [0]; [1,2,3,4,5] [0]; [1,2,3,4,5] [0] |

### conformist_majority

| n | Architecture | Maximal complex C / D / K | All complexes C; D; K |
| --- | --- | --- | --- |
| 5 | extractive_hub_platform | [4] / [4] / [4] | [0] [1] [2] [3] [4]; [0] [1] [2] [3] [4]; [0] [1] [2] [3] [4] |
| 5 | algorithmic_gatekeeper_two_way | [4] / [4] / [4] | [1] [2] [3] [4]; [0] [1] [2] [3] [4]; [1] [2] [3] [4] |
| 5 | walled_garden_siloed_pods | [4] / [4] / [4] | [2] [4]; [0] [2] [4]; [2] [4] [1] [3] |
| 5 | federated_protocol_co_governance | [] / [4] / [3] | none; [4] [0]; [1] [3] |
| 5 | peer_commons_no_platform | [0] / [4] / [0] | [0]; [0] [3] [4]; [0] |
| 6 | extractive_hub_platform | [5] / [5] / [5] | [0] [1] [2] [3] [4] [5]; [0] [1] [2] [3] [4] [5]; [0] [1] [2] [3] [4] [5] |
| 6 | algorithmic_gatekeeper_two_way | [5] / [5] / [5] | [1] [2] [3] [4] [5]; [0] [1] [2] [3] [4] [5]; [1] [2] [3] [4] [5] |
| 6 | walled_garden_siloed_pods | [2] / [2] / [3] | [2]; [0] [2]; [2] [3] [1] |
| 6 | federated_protocol_co_governance | [] / [5] / [3] | none; [4] [5] [0]; [1] [3] |
| 6 | peer_commons_no_platform | [0] / [5] / [0] | [0]; [0] [4] [5]; [0] |

Under both primary mechanisms, the extractive platform leaves every unit as a separate singleton complex; it does not leave only [0]. Under parity, the peer commons makes all peers its maximal complex, with P remaining a separate singleton, in all 6 small conditions. Federated parity unifies all units in all 6 small conditions, including both platform-capture shocks. Under conformist majority, these commons and federation patterns do not occur.

## Supplementary Controls

### Autonomous peer subset

The peer subset {1, ..., m} of peer_commons_no_platform was evaluated separately. Values are identical across the three states.

| n | deliberative_parity | conformist_majority |
| --- | --- | --- |
| 5 | 0.296002 | 0.000000 |
| 6 | 0.370003 | 0.000000 |
| 17 | 1.184009 | 0.000000 |
| 21 | 1.327831 | 0.000000 |

At n = 17 and 21, the autonomous parity commons has higher integration within its peer group than the federated system has over all units. The two measurements cover different sets of units.

### Peers copy the platform

Whole-system phi_s is zero in all 24 copying-control evaluations across the two stars and four sizes.

| n | Architecture | Maximal complex C / D / K | Complex phi C / D / K |
| --- | --- | --- | --- |
| 5 | extractive_hub_platform | [0] / [0] / [0] | 0.07400058 / 0.07400058 / 0.07400058 |
| 5 | algorithmic_gatekeeper_two_way | [] / [0,3] / [0,1,3] | 0.00000000 / 0.14800116 / 0.22200174 |
| 6 | extractive_hub_platform | [0] / [0] / [0] | 0.07400058 / 0.07400058 / 0.07400058 |
| 6 | algorithmic_gatekeeper_two_way | [] / [0,3] / [0,1,3] | 0.00000000 / 0.14800116 / 0.22200174 |

When peers directly copy the extractive platform, [0] is the only complex in all 6 small conditions. Platform-only exclusion therefore occurs under direct imitation.

### IIT 4.0 (2023) comparison

At n = 5 and 6, IIT_4_0_2023 and IIT_4_0_2026 agree on whether whole-system phi_s is positive or zero in all 60 conditions. All 30 conformist conditions also give zero under 2023. The 2023 parity values below are listed as C / D / K. To limit runtime, this supplementary comparison covers only n = 5 and 6.

| Architecture | n = 5 | n = 6 |
| --- | --- | --- |
| extractive_hub_platform | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |
| algorithmic_gatekeeper_two_way | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |
| walled_garden_siloed_pods | 0.432655 / 0.000000 / 0.432655 | 0.376074 / 0.376074 / 0.376074 |
| federated_protocol_co_governance | 1.433041 / 1.433041 / 1.433041 | 1.361389 / 1.361389 / 1.361389 |
| peer_commons_no_platform | 0.000000 / 0.000000 / 0.000000 | 0.000000 / 0.000000 / 0.000000 |

Under 2023, federation has higher phi_s than the walled garden at both small sizes, including the n = 5 consensus and platform-capture states where the 2026 values tie.

## Reproduction

```bash
python org_frontier/studies/pyphi2_algorithmic_platform_intermediation/study.py
python ci/run_pyphi2_campaign.py --pattern pyphi2_algorithmic_platform_intermediation
```
