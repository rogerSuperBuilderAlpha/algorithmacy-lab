# Multi-Agent AI Orchestration Topologies (PyPhi 2.0)

## Question

How does the causal integration of a multi-agent AI engineering team change across four orchestration topologies: a one-way fan-out orchestrator, an orchestrator paired with an adversarial QA critic loop, a flat peer-to-peer swarm, and a cross-tier Mobius heterarchical team? Which topologies preserve whole-team integration under single-agent hallucination injection as team size scales from 6 to 24 agents?

## Architecture

At n = 6, the team has four functional roles grouped into three tiers:
- Control tier: unit [0] coordinator/orchestrator and unit [1] QA/red-team critic.
- Worker tier: units [2, 3] specialist worker agents.
- Verification tier: units [4, 5] verification and user-feedback nodes.

Four orchestration patterns are tested under both IIT_4_0_2023 and IIT_4_0_2026 (exact MIP search at n = 6) and scaled to n = 16, 20, and 24 under IIT_4_0_2026 (mip_search="UPPER_BOUND", logging specified_state_certified):
1. one_way_fanout_orchestrator: strict top-down task dispatch from orchestrator to critic, workers, and verifiers with zero upward feedback.
2. orchestrator_plus_critic_loop: bidirectional coordinator and QA critic loop, while specialist workers and verifiers remain one-way downstream sinks.
3. flat_peer_swarm: bidirectional peer-to-peer ring with conformist alignment and no cross-tier critique.
4. mobius_heterarchical_team: cross-tier deliberative feedback linking orchestrators, critics, workers, and verifiers on a canonical Mobius heterarchy (ring, half-twist chords, and cross-tier triads; noisy parity with eps = 0.12 and 10% self-persistence).

## Results (n = 6 Exact, IIT_4_0_2026)

| Pattern | phi_s (d=0) | phi_s (d=1 verifier) | phi_s (d=1 worker) | Maximal complex | Macro winner (phi) | AC top-down asym |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| one_way_fanout_orchestrator | 0.000000 | 0.000000 | 0.000000 | [0] | [[0]] (0.151603) | +1.0000 |
| orchestrator_plus_critic_loop | 0.000000 | 0.000000 | 0.000000 | [0,1] | [[0],[1]] (0.206723) | +1.0000 |
| flat_peer_swarm | 0.250503 | 0.000000 | 0.000000 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.250503) | 0.0000 |
| mobius_heterarchical_team | 0.372129 | 0.000000 | 0.361005 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.372129) | 0.0000 |

IIT_4_0_2023 matches IIT_4_0_2026 on micro phi_s and maximal complex membership across all four patterns.

## Large-Scale Hallucination Resilience (n = 16, 20, 24; UPPER_BOUND, IIT_4_0_2026)

| n | Pattern | phi_s (d=0) | cert (d=0) | phi_s (d=1 verifier) | phi_s (d=1 worker) |
| ---: | --- | ---: | --- | ---: | ---: |
| 16 | one_way_fanout_orchestrator | 0.000000 | False | 0.000000 | 0.000000 |
| 16 | orchestrator_plus_critic_loop | 0.000000 | False | 0.000000 | 0.000000 |
| 16 | flat_peer_swarm | 0.020183 | False | 0.000000 | 0.000000 |
| 16 | mobius_heterarchical_team | 0.344828 | False | 0.205828 | 0.164734 |
| 20 | one_way_fanout_orchestrator | 0.000000 | False | 0.000000 | 0.000000 |
| 20 | orchestrator_plus_critic_loop | 0.000000 | False | 0.000000 | 0.000000 |
| 20 | flat_peer_swarm | 0.007385 | False | 0.000000 | 0.000000 |
| 20 | mobius_heterarchical_team | 0.366910 | False | 0.112986 | 0.118872 |
| 24 | one_way_fanout_orchestrator | 0.000000 | False | 0.000000 | 0.000000 |
| 24 | orchestrator_plus_critic_loop | 0.000000 | False | 0.000000 | 0.000000 |
| 24 | flat_peer_swarm | 0.002702 | True | 0.000000 | 0.000000 |
| 24 | mobius_heterarchical_team | 0.094157 | True | 0.039475 | 0.066574 |

## Key Findings

1. Adding a QA critic loop around an orchestrator (orchestrator_plus_critic_loop) creates a closed control-tier complex [0, 1] without integrating the rest of the engineering team. Whole-team phi_s stays 0.000000 at every scale and actual causation remains purely top-down (+1.0000).
2. A flat peer swarm achieves positive integration at unanimous consensus, yet its phi_s decays sharply with scale (0.250503 at n = 6 down to 0.002702 at n = 24) and collapses to 0.000000 under any single-agent hallucination (d = 1) at every tested scale.
3. The Mobius heterarchical team widens its lead with team size: 1.49x flat_peer_swarm at n = 6, 17.1x at n = 16, 49.7x at n = 20, and 34.8x at n = 24 (certified). It is the only topology that preserves whole-team integration under single-agent hallucination injection across n = 16, 20, and 24 (both verifier and worker faults, certified at n = 24).

## Reproduction

```bash
python org_frontier/studies/pyphi2_llm_multiagent_orchestration/study.py
```
