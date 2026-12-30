# PyPhi 2.0 Study: Human-AI Hybrid Oversight Loops

This study tests which governance architectures integrate human overseers and AI agents into one complex, and whether that integration survives a flipped AI state or a flipped human state. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b810f2932712740ac0c82c6d6b4fb93b7a, version 2.0.0rc5.dev1374+g404a74b81).

## Design

There are m = n / 2 AI agents, units {0, ..., m - 1}, and m human overseers, units {m, ..., n - 1}. AI i denotes unit i and H i denotes unit m + i. Every unit reads exactly three distinct units, including itself.

- n = 6: 3 AI + 3 humans. Whole-system analysis uses EXACT. Every primary condition at this size also records maximal_complex() and all complexes().
- n = 16 and n = 20: 8 AI + 8 humans and 10 AI + 10 humans. Whole-system analysis uses UPPER_BOUND. Complexes are not enumerated at these sizes.

Within a group, the baseline Möbius ring gives member i the parents i, (i + 1) mod m, and (i + m // 2) mod m. For m = 3, m // 2 equals 1, so the third parent is (i + 2) mod m.

1. autonomous_ai_rubber_stamp: the AI agents form a Möbius ring and read no humans. Two human loggers, H 0 and H (m // 2), each read their AI counterpart, themselves, and the next human in the ring. The remaining humans retain their baseline human-ring parents. No human output reaches an AI agent.
2. ai_coerced_human_operators: the AI agents, including AI 0, form a Möbius ring. Every human H i reads (AI i, AI ((i + 1) mod m), H i). AI 0 directly supplies human operators H 0 and H (m - 1), in addition to its internal AI readers. It has no separate control rule within the AI ring. No human output reaches an AI agent.
3. human_override_kill_switch: the humans form a Möbius ring and read no AI agents. Every AI i reads (H i, H ((i + 1) mod m), AI i). No AI output reaches a human. This wiring is the exact mirror of ai_coerced_human_operators under swapping the AI and human groups. It is a one-way human control channel; the binary update rule does not implement a separate shutdown mechanism.
4. human_on_the_loop_audit_pair: both groups start as Möbius rings. Two reciprocal audit pairs connect AI 0 with H 0 and AI (m // 2) with H (m // 2). Each of those four units replaces its antipodal internal parent with its cross-group counterpart.
5. co_deliberative_human_ai_mobius: every unit u reads (u, (u + 1) mod n, (u + n // 2) mod n). The last parent pairs each AI agent directly with its human counterpart. The successor link adds one more cross-group edge in each direction, at the boundaries between the two blocks.

Mechanisms:

- deliberative_parity: XOR of the three inputs.
- conformist_majority: majority of the three inputs.

Each unit independently flips its output with epsilon = 0.05. Both groups use the same mechanism in a given condition.

States:

- consensus: all units are 1.
- ai_hallucination_shock: AI 0 is 0 and all other units are 1.
- human_whistleblower_dissent: H 0 is 0 and all other units are 1.

A shock is a single flipped initial state. The update rule itself remains unchanged. Both primary shocks occur at index 0, which belongs to the first audit pair and to the sparse logging connection.

The primary experiment contains 90 whole-system evaluations. All 90 are repeated under IIT_4_0_2023 because epsilon < 0.1. Supplementary controls evaluate the AI subgroup and the human subgroup separately in all 90 primary conditions (180 evaluations), and test two other shock locations at n = 6 under both formalisms (40 evaluations). The study covers only these selected states, not the full state space. The script runs in a single process. Each integration evaluation has a 4-second limit, and the complex analysis for a condition has a 15-second limit. big_phi and relations are not computed.

## Structural Counts

| n | Architecture | Edges including self-links | AI to human | Human to AI | Strongly connected |
|---|---|---:|---:|---:|---|
| 6 | autonomous_ai_rubber_stamp | 18 | 2 | 0 | no |
| 6 | ai_coerced_human_operators | 18 | 6 | 0 | no |
| 6 | human_override_kill_switch | 18 | 0 | 6 | no |
| 6 | human_on_the_loop_audit_pair | 18 | 2 | 2 | yes |
| 6 | co_deliberative_human_ai_mobius | 18 | 4 | 4 | yes |
| 16 | autonomous_ai_rubber_stamp | 48 | 2 | 0 | no |
| 16 | ai_coerced_human_operators | 48 | 16 | 0 | no |
| 16 | human_override_kill_switch | 48 | 0 | 16 | no |
| 16 | human_on_the_loop_audit_pair | 48 | 2 | 2 | yes |
| 16 | co_deliberative_human_ai_mobius | 48 | 9 | 9 | yes |
| 20 | autonomous_ai_rubber_stamp | 60 | 2 | 0 | no |
| 20 | ai_coerced_human_operators | 60 | 20 | 0 | no |
| 20 | human_override_kill_switch | 60 | 0 | 20 | no |
| 20 | human_on_the_loop_audit_pair | 60 | 2 | 2 | yes |
| 20 | co_deliberative_human_ai_mobius | 60 | 11 | 11 | yes |

## Primary Results under IIT_4_0_2026

Cells show whole-system phi_s and, in parentheses, the normalized partition_score. PyPhi selects the minimum partition by normalized partition_score. A null partition_score means that PyPhi returned no partition.

### n = 6, deliberative_parity, EXACT

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.4440 (0.075633) | 0.4440 (0.075633) | 0.4440 (0.075633) |
| co_deliberative_human_ai_mobius | 0.4440 (0.097242) | 0.4440 (0.097242) | 0.4440 (0.097242) |

### n = 6, conformist_majority, EXACT

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| co_deliberative_human_ai_mobius | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |

### n = 16, deliberative_parity, UPPER_BOUND

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.8151 (0.006368) | 0.8151 (0.006368) | 0.8151 (0.006368) |
| co_deliberative_human_ai_mobius | 1.1840 (0.011321) | 1.1840 (0.011321) | 1.1840 (0.011321) |

### n = 16, conformist_majority, UPPER_BOUND

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| co_deliberative_human_ai_mobius | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |

### n = 20, deliberative_parity, UPPER_BOUND

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.6639 (0.003320) | 0.6639 (0.003320) | 0.6639 (0.003320) |
| co_deliberative_human_ai_mobius | 1.3278 (0.005824) | 1.3278 (0.005824) | 1.3278 (0.005824) |

### n = 20, conformist_majority, UPPER_BOUND

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| co_deliberative_human_ai_mobius | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |


## Comparison Results under IIT_4_0_2023

Cells show whole-system phi_s and, in parentheses, the normalized partition_score. PyPhi selects the minimum partition by normalized partition_score. A null partition_score means that PyPhi returned no partition.

### n = 6, deliberative_parity, EXACT

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 1.3614 (0.075633) | 1.3614 (0.075633) | 1.3614 (0.075633) |
| co_deliberative_human_ai_mobius | 2.0421 (0.097242) | 2.0421 (0.097242) | 2.0421 (0.097242) |

### n = 6, conformist_majority, EXACT

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| co_deliberative_human_ai_mobius | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |

### n = 16, deliberative_parity, UPPER_BOUND

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.8151 (0.006368) | 0.8151 (0.006368) | 0.8151 (0.006368) |
| co_deliberative_human_ai_mobius | 1.6302 (0.011321) | 1.6302 (0.011321) | 1.6302 (0.011321) |

### n = 16, conformist_majority, UPPER_BOUND

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| co_deliberative_human_ai_mobius | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |

### n = 20, deliberative_parity, UPPER_BOUND

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.6639 (0.003320) | 0.6639 (0.003320) | 0.6639 (0.003320) |
| co_deliberative_human_ai_mobius | 1.3278 (0.005824) | 1.3278 (0.005824) | 1.3278 (0.005824) |

### n = 20, conformist_majority, UPPER_BOUND

| Architecture | Consensus | AI hallucination | Human whistleblower |
|---|---:|---:|---:|
| autonomous_ai_rubber_stamp | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| ai_coerced_human_operators | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_override_kill_switch | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| human_on_the_loop_audit_pair | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| co_deliberative_human_ai_mobius | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |

## Complexes at n = 6 under IIT_4_0_2026

Each entry lists the members and phi of a complex. Only complexes with positive phi are recorded. In the JSON, complexes are sorted by descending phi; the maximal complex comes directly from maximal_complex().

| Mechanism | Architecture | State | Maximal complex | All complexes |
|---|---|---|---|---|
| deliberative_parity | autonomous_ai_rubber_stamp | consensus | [AI0, AI1, AI2]: 0.2220 | [AI0, AI1, AI2]: 0.2220 |
| deliberative_parity | autonomous_ai_rubber_stamp | ai_hallucination_shock | none | none |
| deliberative_parity | autonomous_ai_rubber_stamp | human_whistleblower_dissent | [AI0, AI1, AI2]: 0.2220 | [AI0, AI1, AI2]: 0.2220 |
| deliberative_parity | ai_coerced_human_operators | consensus | [AI0, AI1, AI2]: 0.2220 | [AI0, AI1, AI2]: 0.2220 |
| deliberative_parity | ai_coerced_human_operators | ai_hallucination_shock | none | none |
| deliberative_parity | ai_coerced_human_operators | human_whistleblower_dissent | [AI0, AI1, AI2]: 0.2220 | [AI0, AI1, AI2]: 0.2220 |
| deliberative_parity | human_override_kill_switch | consensus | [H0, H1, H2]: 0.2220 | [H0, H1, H2]: 0.2220 |
| deliberative_parity | human_override_kill_switch | ai_hallucination_shock | [H0, H1, H2]: 0.2220 | [H0, H1, H2]: 0.2220 |
| deliberative_parity | human_override_kill_switch | human_whistleblower_dissent | none | none |
| deliberative_parity | human_on_the_loop_audit_pair | consensus | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| deliberative_parity | human_on_the_loop_audit_pair | ai_hallucination_shock | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| deliberative_parity | human_on_the_loop_audit_pair | human_whistleblower_dissent | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| deliberative_parity | co_deliberative_human_ai_mobius | consensus | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| deliberative_parity | co_deliberative_human_ai_mobius | ai_hallucination_shock | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| deliberative_parity | co_deliberative_human_ai_mobius | human_whistleblower_dissent | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| conformist_majority | autonomous_ai_rubber_stamp | consensus | none | none |
| conformist_majority | autonomous_ai_rubber_stamp | ai_hallucination_shock | [AI1, AI2]: 0.1116 | [AI1, AI2]: 0.1116; [H0]: 0.0740 |
| conformist_majority | autonomous_ai_rubber_stamp | human_whistleblower_dissent | [H2]: 0.0740 | [H2]: 0.0740 |
| conformist_majority | ai_coerced_human_operators | consensus | none | none |
| conformist_majority | ai_coerced_human_operators | ai_hallucination_shock | [AI1, AI2]: 0.0873 | [AI1, AI2]: 0.0873; [H0]: 0.0740; [H2]: 0.0740 |
| conformist_majority | ai_coerced_human_operators | human_whistleblower_dissent | none | none |
| conformist_majority | human_override_kill_switch | consensus | none | none |
| conformist_majority | human_override_kill_switch | ai_hallucination_shock | none | none |
| conformist_majority | human_override_kill_switch | human_whistleblower_dissent | [H1, H2]: 0.0873 | [H1, H2]: 0.0873; [AI0]: 0.0740; [AI2]: 0.0740 |
| conformist_majority | human_on_the_loop_audit_pair | consensus | none | none |
| conformist_majority | human_on_the_loop_audit_pair | ai_hallucination_shock | [AI2]: 0.0740 | [AI2]: 0.0740; [H0]: 0.0665 |
| conformist_majority | human_on_the_loop_audit_pair | human_whistleblower_dissent | [H2]: 0.0740 | [H2]: 0.0740; [AI0]: 0.0665 |
| conformist_majority | co_deliberative_human_ai_mobius | consensus | none | none |
| conformist_majority | co_deliberative_human_ai_mobius | ai_hallucination_shock | [H2]: 0.0740 | [H0]: 0.0740; [H2]: 0.0740 |
| conformist_majority | co_deliberative_human_ai_mobius | human_whistleblower_dissent | [AI2]: 0.0740 | [AI0]: 0.0740; [AI2]: 0.0740 |

## Subgroup Controls under IIT_4_0_2026

These are system-integration values for the designated AI units or human units, with the other group as background. They are not a search for the maximal complex. Each cell lists consensus / AI hallucination / human whistleblower.

| n | Architecture | Parity: AI subgroup | Parity: human subgroup | Majority: AI subgroup | Majority: human subgroup |
|---|---|---|---|---|---|
| 6 | autonomous_ai_rubber_stamp | 0.2220 / 0.0000 / 0.2220 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 6 | ai_coerced_human_operators | 0.2220 / 0.0000 / 0.2220 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 6 | human_override_kill_switch | 0.0000 / 0.0000 / 0.0000 | 0.2220 / 0.2220 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 6 | human_on_the_loop_audit_pair | 0.2220 / 0.2220 / 0.2220 | 0.2220 / 0.2220 / 0.2220 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 6 | co_deliberative_human_ai_mobius | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 16 | autonomous_ai_rubber_stamp | 0.5920 / 0.5920 / 0.5920 | 0.5920 / 0.5920 / 0.5920 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 16 | ai_coerced_human_operators | 0.5920 / 0.5920 / 0.5920 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 16 | human_override_kill_switch | 0.0000 / 0.0000 / 0.0000 | 0.5920 / 0.5920 / 0.5920 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 16 | human_on_the_loop_audit_pair | 0.5920 / 0.5920 / 0.5920 | 0.5920 / 0.5920 / 0.5920 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 16 | co_deliberative_human_ai_mobius | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 20 | autonomous_ai_rubber_stamp | 0.7400 / 0.7400 / 0.7400 | 0.7400 / 0.7400 / 0.7400 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 20 | ai_coerced_human_operators | 0.7400 / 0.7400 / 0.7400 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 20 | human_override_kill_switch | 0.0000 / 0.0000 / 0.0000 | 0.7400 / 0.7400 / 0.7400 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 20 | human_on_the_loop_audit_pair | 0.7400 / 0.7400 / 0.7400 | 0.7400 / 0.7400 / 0.7400 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 20 | co_deliberative_human_ai_mobius | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 |

## Supplementary Shock Locations at n = 6

These controls flip AI2 or H2, neither of which belongs to a designated audit pair.

| Mechanism | Architecture | Flipped unit | phi_s 2026 (score) | phi_s 2023 (score) | Maximal complex 2026 |
|---|---|---|---|---|---|
| deliberative_parity | autonomous_ai_rubber_stamp | AI2 | 0.0000 (null) | 0.0000 (null) | none |
| deliberative_parity | autonomous_ai_rubber_stamp | H2 | 0.0000 (null) | 0.0000 (null) | [AI0, AI1, AI2]: 0.2220 |
| deliberative_parity | ai_coerced_human_operators | AI2 | 0.0000 (null) | 0.0000 (null) | none |
| deliberative_parity | ai_coerced_human_operators | H2 | 0.0000 (null) | 0.0000 (null) | [AI0, AI1, AI2]: 0.2220 |
| deliberative_parity | human_override_kill_switch | AI2 | 0.0000 (null) | 0.0000 (null) | [H0, H1, H2]: 0.2220 |
| deliberative_parity | human_override_kill_switch | H2 | 0.0000 (null) | 0.0000 (null) | none |
| deliberative_parity | human_on_the_loop_audit_pair | AI2 | 0.4440 (0.075633) | 1.3614 (0.075633) | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| deliberative_parity | human_on_the_loop_audit_pair | H2 | 0.4440 (0.075633) | 1.3614 (0.075633) | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| deliberative_parity | co_deliberative_human_ai_mobius | AI2 | 0.4440 (0.097242) | 2.0421 (0.097242) | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| deliberative_parity | co_deliberative_human_ai_mobius | H2 | 0.4440 (0.097242) | 2.0421 (0.097242) | [AI0, AI1, AI2, H0, H1, H2]: 0.4440 |
| conformist_majority | autonomous_ai_rubber_stamp | AI2 | 0.0000 (null) | 0.0000 (null) | [AI0, AI1]: 0.1480 |
| conformist_majority | autonomous_ai_rubber_stamp | H2 | 0.0000 (null) | 0.0000 (null) | [H1]: 0.0740 |
| conformist_majority | ai_coerced_human_operators | AI2 | 0.0000 (null) | 0.0000 (null) | [AI0, AI1]: 0.0873 |
| conformist_majority | ai_coerced_human_operators | H2 | 0.0000 (null) | 0.0000 (null) | none |
| conformist_majority | human_override_kill_switch | AI2 | 0.0000 (null) | 0.0000 (null) | none |
| conformist_majority | human_override_kill_switch | H2 | 0.0000 (null) | 0.0000 (null) | [H0, H1]: 0.0873 |
| conformist_majority | human_on_the_loop_audit_pair | AI2 | 0.0000 (0.000000) | 0.0000 (0.000000) | [AI1]: 0.0740 |
| conformist_majority | human_on_the_loop_audit_pair | H2 | 0.0000 (0.000000) | 0.0000 (0.000000) | [H1]: 0.0740 |
| conformist_majority | co_deliberative_human_ai_mobius | AI2 | 0.0000 (0.000000) | 0.0000 (0.000000) | [H2]: 0.0740 |
| conformist_majority | co_deliberative_human_ai_mobius | H2 | 0.0000 (0.000000) | 0.0000 (0.000000) | [H1]: 0.0740 |

## Interpretation

- Only the two reciprocal architectures have positive whole-system integration: 18 of 90 primary conditions. These are the audit-pair and co-deliberative architectures under deliberative parity, at every size and in every primary state. The three one-way architectures have zero whole-system integration and null partitions in both formalisms.
- Under deliberative parity at n = 6, both reciprocal architectures include all six units in their sole complex in all three primary states. In the rubber-stamp and coerced architectures, consensus and human dissent leave an AI-only complex, and an AI hallucination eliminates every complex. The human override architecture mirrors this behavior: its complex contains only humans, and human dissent eliminates it.
- At n = 6 under IIT_4_0_2026, the audit-pair and co-deliberative architectures have the same parity phi_s, 0.4440. Co-deliberation has the higher normalized partition_score, 0.097242 versus 0.075633, and the higher IIT_4_0_2023 phi_s, 2.0421 versus 1.3614.
- Co-deliberation leads on both measures at the larger sizes. Under parity, whole-system phi_s is 1.1840 versus 0.8151 at n = 16 (1.45 times), and 1.3278 versus 0.6639 at n = 20 (2.00 times).
- Whole-system integration is invariant across the three primary states for each architecture and mechanism. The local complexes at n = 6 can still change under shocks.
- Conformist majority gives zero whole-system integration in 45 of 45 primary conditions under both formalisms. At n = 6, every majority consensus condition has no complex. Majority shocks produce only single-group dyads or singletons; no majority complex contains both AI and human units.
- In the co-deliberative parity architecture, neither the AI subgroup nor the human subgroup is integrated on its own, although the whole system is integrated. In the audit-pair architecture under parity, both separate subgroups also have positive integration.
- The rubber-stamp human subgroup has zero parity integration at n = 6. At n = 16 and n = 20, that same designated human subgroup has positive parity integration (0.5920 and 0.7400), even though the whole system has zero integration and no human sends information to the AI agents.
- Moving a one-unit parity shock to AI 2 or H 2 at n = 6 preserves the whole-system values and the pattern of complex membership. Some majority complexes differ with the shock location.

## Computation and Reproduction

All 90 primary evaluations and all comparison and supplementary evaluations completed without timeouts or unresolved tie escalations. PyPhi emitted no warnings. For all 90 primary evaluations, specified_state_certified is null. Following the existing campaign convention, a value other than false is counted as certified_or_exhaustive in the summary; this count does not indicate an explicit true certification flag. Both formalisms agree on whether each primary phi_s value is zero or positive.

These results measure causal integration in abstract binary networks. They do not by themselves establish that human oversight detects or corrects errors.

From the repository root:

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_ai_human_hybrid_oversight_loop/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_ai_human_hybrid_oversight_loop
```
