# Smart-City Algorithmic Governance vs Participatory Budgeting (PyPhi 2.0)

## Question

Does non-binding consultative public comment meaningfully change the causal integration of an algorithmically managed municipality, or does whole-city integration require binding participatory budgeting that feeds citizen decisions back into both municipal agencies and city-hall allocation controllers?

## Architecture

At n = 6, the municipal system is organized into three tiers:
- City-hall / algorithmic-allocation controllers: units [0, 1].
- Municipal agencies / sensor networks: units [2, 3].
- Citizen assemblies: units [4, 5].

Three governance regimes are evaluated under both IIT_4_0_2023 and IIT_4_0_2026 (exact MIP search at n = 6) and scaled to n = 16 and 20 under IIT_4_0_2026 (mip_search="UPPER_BOUND"):
1. technocratic_sensor_control: city-hall controllers optimize bidirectionally over agency sensor telemetry while citizen assemblies receive downstream policy with zero upward feedback.
2. consultative_public_comment: agencies hold non-binding public hearings (weak advisory weight 0.15 dominated by city-hall directives at 2.1) while city-hall allocation rules remain decoupled from citizen input.
3. participatory_budgeting_binding: binding citizen allocation and veto decisions feed back across agencies and city hall on a canonical cross-tier Mobius deliberative heterarchy (noisy parity with eps = 0.12 and 10% self-persistence).

## Results (n = 6 Exact, IIT_4_0_2026)

| Regime | phi_s (d=0) | phi_s (d=1 citizen) | Maximal complex | Macro winner (phi) | AC hall-citizen asym | AC top-down asym |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| technocratic_sensor_control | 0.000000 | 0.000000 | [0,1,2,3] | [[0,2],[1,3]] (0.585628) | +1.0000 | +0.4363 |
| consultative_public_comment | 0.003084 | 0.000000 | [0,1,2,3] | [[0,2],[1,3]] (0.585628) | +1.0000 | +0.3248 |
| participatory_budgeting_binding | 0.372129 | 0.000000 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.372129) | 0.0000 | 0.0000 |

IIT_4_0_2023 matches IIT_4_0_2026 on whole-city micro phi_s across all three regimes; on technocratic_sensor_control and consultative_public_comment, maximal_complex() selects [0, 1] under IIT_4_0_2023 and [0, 1, 2, 3] under IIT_4_0_2026, excluding citizen assemblies [4, 5] under both formalisms.

## Large-Scale Scaling (n = 16, 20; UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (d=0) | cert (d=0) | phi_s (d=1 citizen) | cert (d=1) |
| ---: | --- | ---: | --- | ---: | --- |
| 16 | technocratic_sensor_control | 0.000000 | False | 0.000000 | False |
| 16 | consultative_public_comment | 0.000486 | False | 0.000000 | False |
| 16 | participatory_budgeting_binding | 0.344828 | False | 0.205828 | False |
| 20 | technocratic_sensor_control | 0.000000 | False | 0.000000 | False |
| 20 | consultative_public_comment | 0.000178 | False | 0.000000 | False |
| 20 | participatory_budgeting_binding | 0.366910 | False | 0.112986 | False |

## Key Findings

1. Under technocratic_sensor_control, whole-city phi_s is 0.000000 at every scale. Macro coarse-graining consolidates city hall and municipal sensor agencies into a closed technocratic complex [[0, 2], [1, 3]] that excludes citizen assemblies [4, 5], and city-hall-to-citizen actual causation is strictly one-way (+1.0000).
2. Adding consultative_public_comment without binding allocation updates fails to break technocratic macro capture: the winning macro complex remains identical ([[0, 2], [1, 3]]), city-hall-to-citizen actual causation stays +1.0000, and whole-city micro phi_s is negligible (falling toward zero at n = 16 and 20, and 0.000000 under d = 1 dissent).
3. Binding participatory_budgeting_binding raises whole-city integration by two to three orders of magnitude over consultative public comment across n = 6, 16, and 20, unifies all three municipal tiers in both maximal_complex() and macro.complexes(), restores symmetric actual causation (0.0000), and is the only regime that survives single-assembly citizen dissent (d = 1) at scale.

## Reproduction

```bash
python org_frontier/studies/pyphi2_smart_city_participatory_governance/study.py
```
