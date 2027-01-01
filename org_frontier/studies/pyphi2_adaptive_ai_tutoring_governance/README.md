# Adaptive AI Tutoring and Classroom Governance (PyPhi 2.0)

## Question

How does whole-classroom causal integration differ across three AI tutoring architectures: a one-way automated drill LMS, an instructor-AI dashboard loop that excludes learners from curriculum adaptation, and Socratic adaptive co-learning with reciprocal learner-instructor-AI feedback?

## Architecture

At n = 6, the learning ecosystem consists of three tiers:
- Curriculum and AI-tutor engines: units [0, 1].
- Instructors and coaches: units [2, 3].
- Learners: units [4, 5].

Three regimes are evaluated under both IIT_4_0_2023 and IIT_4_0_2026 (exact MIP search at n = 6) and scaled to n = 16 and 20 under IIT_4_0_2026 (mip_search="UPPER_BOUND"):
1. automated_drill_lms: one-way content push from AI engines through instructors to learners with zero upward feedback.
2. instructor_dashboard_only: bidirectional feedback between AI engines and instructors while learners remain passive downstream recipients.
3. socratic_adaptive_colearning: reciprocal deliberative feedback across learners, instructors, and AI engines on a canonical cross-tier Mobius heterarchy (noisy parity with eps = 0.12 and 10% self-persistence).

## Results (n = 6 Exact, IIT_4_0_2026)

| Regime | phi_s (d=0) | phi_s (d=1 learner) | Maximal complex | Macro winner (phi) | AC engine-learner asym | AC top-down asym |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| automated_drill_lms | 0.000000 | 0.000000 | [0,1] | [[0],[1]] (0.206723) | +1.0000 | +1.0000 |
| instructor_dashboard_only | 0.000000 | 0.000000 | [0,1,2,3] | [[0,2],[1,3]] (0.585628) | +1.0000 | +0.4363 |
| socratic_adaptive_colearning | 0.372129 | 0.000000 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.372129) | 0.0000 | 0.0000 |

IIT_4_0_2023 matches IIT_4_0_2026 on whole-classroom micro phi_s across all three regimes; on instructor_dashboard_only, maximal_complex() selects [0, 1] under IIT_4_0_2023 and [0, 1, 2, 3] under IIT_4_0_2026, excluding learners [4, 5] under both formalisms.

## Large-Scale Scaling (n = 16, 20; UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (d=0) | cert (d=0) | phi_s (d=1 learner) | cert (d=1) |
| ---: | --- | ---: | --- | ---: | --- |
| 16 | automated_drill_lms | 0.000000 | False | 0.000000 | False |
| 16 | instructor_dashboard_only | 0.000000 | False | 0.000000 | False |
| 16 | socratic_adaptive_colearning | 0.344828 | False | 0.205828 | False |
| 20 | automated_drill_lms | 0.000000 | False | 0.000000 | False |
| 20 | instructor_dashboard_only | 0.000000 | False | 0.000000 | False |
| 20 | socratic_adaptive_colearning | 0.366910 | False | 0.112986 | False |

## Key Findings

1. Under automated_drill_lms, whole-classroom phi_s is 0.000000 at every scale. Only the AI engines [0, 1] form a complex, and actual causation is strictly top-down (+1.0000).
2. Adding instructor_dashboard_only links instructors and AI engines into a stronger closed macro complex [[0, 2], [1, 3]] (phi = 0.585628), yet whole-classroom phi_s remains 0.000000 at n = 6, 16, and 20 because learners [4, 5] stay excluded and engine-to-learner causation remains strictly one-way (+1.0000).
3. Only socratic_adaptive_colearning integrates the full classroom (0.372129 at n = 6, 0.344828 at n = 16, 0.366910 at n = 20), unifies all three tiers in maximal_complex() and macro.complexes(), restores symmetric actual causation (0.0000), and survives single-learner dissent (d = 1) at scale (0.205828 at n = 16, 0.112986 at n = 20).

## Reproduction

```bash
python org_frontier/studies/pyphi2_adaptive_ai_tutoring_governance/study.py
```
