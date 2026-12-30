# DAO Token Plutocracy vs Bicameral Quadratic Governance (PyPhi 2.0)

## Question

How does protocol-level causal integration compare across four DAO governance designs: whale token plutocracy, passive non-binding Snapshot signaling, flat 1-person-1-vote ferromagnetic majority, and bicameral quadratic cross-checking between a token house and a citizen house?

## Architecture

At n = 6, the protocol DAO has three tiers:
- Whale token holders / core multisig: units [0, 1].
- Protocol delegates / validators: units [2, 3].
- Community / citizen-house members: units [4, 5].

Four regimes are evaluated under both IIT_4_0_2023 and IIT_4_0_2026 (exact MIP search at n = 6) and scaled to n = 16, 20, and 24 under IIT_4_0_2026 (mip_search="UPPER_BOUND", logging specified_state_certified):
1. whale_token_plutocracy: whales hold decisive override with zero upward citizen or delegate feedback.
2. passive_snapshot_signaling: non-binding community Snapshot polls weakly logged by delegates (0.15 weight vs 2.1 whale directive) with zero binding whale override.
3. flat_conformist_vote: bidirectional peer-to-peer ring using ferromagnetic majority alignment.
4. bicameral_quadratic_crosscheck: reciprocal deliberative cross-check linking token house, delegates, and citizen house on a canonical cross-tier Mobius heterarchy (noisy parity with eps = 0.12 and 10% self-persistence).

## Results (n = 6 Exact, IIT_4_0_2026)

| Regime | phi_s (d=0) | phi_s (d=1 citizen) | Maximal complex | Macro winner (phi) | AC whale-citizen asym | AC top-down asym |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| whale_token_plutocracy | 0.000000 | 0.000000 | [0,1] | [[0],[1]] (0.206723) | +1.0000 | +1.0000 |
| passive_snapshot_signaling | 0.003084 | 0.000000 | [0,1,2,3] | [[0,2],[1,3]] (0.585628) | +1.0000 | +0.3248 |
| flat_conformist_vote | 0.250503 | 0.000000 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.250503) | 0.0000 | 0.0000 |
| bicameral_quadratic_crosscheck | 0.372129 | 0.000000 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.372129) | 0.0000 | 0.0000 |

IIT_4_0_2023 matches IIT_4_0_2026 on whole-DAO micro phi_s across all four regimes; on passive_snapshot_signaling, maximal_complex() selects [0, 1] under IIT_4_0_2023 and [0, 1, 2, 3] under IIT_4_0_2026, excluding citizen-house members [4, 5] under both formalisms.

## Large-Scale Scaling (n = 16, 20, 24; UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (d=0) | cert (d=0) | phi_s (d=1 citizen) | cert (d=1) |
| ---: | --- | ---: | --- | ---: | --- |
| 16 | whale_token_plutocracy | 0.000000 | False | 0.000000 | False |
| 16 | passive_snapshot_signaling | 0.000486 | False | 0.000000 | False |
| 16 | flat_conformist_vote | 0.020183 | False | 0.000000 | False |
| 16 | bicameral_quadratic_crosscheck | 0.344828 | False | 0.205828 | False |
| 20 | whale_token_plutocracy | 0.000000 | False | 0.000000 | False |
| 20 | passive_snapshot_signaling | 0.000178 | False | 0.000000 | False |
| 20 | flat_conformist_vote | 0.007385 | False | 0.000000 | False |
| 20 | bicameral_quadratic_crosscheck | 0.366910 | False | 0.112986 | False |
| 24 | whale_token_plutocracy | 0.000000 | False | 0.000000 | False |
| 24 | passive_snapshot_signaling | 0.000063 | True | 0.000000 | True |
| 24 | flat_conformist_vote | 0.002702 | True | 0.000000 | True |
| 24 | bicameral_quadratic_crosscheck | 0.094157 | True | 0.039475 | True |

## Key Findings

1. Under whale_token_plutocracy, whole-DAO phi_s is 0.000000 at every scale, macro consolidates strictly onto whales [[0], [1]], and actual causation is purely top-down (+1.0000).
2. Adding passive_snapshot_signaling fails to break plutocratic capture: macro consolidates onto whales and delegates [[0, 2], [1, 3]] excluding citizens [4, 5], whale-to-citizen actual causation stays +1.0000, and whole-DAO phi_s is negligible (0.003084 at n = 6, decaying to 0.000063 at n = 24, certified).
3. A flat_conformist_vote unifies the DAO at unanimous consensus (0.250503 at n = 6), yet decays to 0.002702 at n = 24 (certified) and collapses to 0.000000 on single-citizen dissent (d = 1) at every tested scale.
4. Only bicameral_quadratic_crosscheck sustains high whole-DAO integration across scale (0.372129 at n = 6, 0.344828 at n = 16, 0.366910 at n = 20, and 0.094157 at n = 24 certified: 34.8x flat_conformist_vote and 1495x passive_snapshot_signaling). It is the only regime surviving d = 1 citizen-house dissent at scale (0.205828 at n = 16, 0.112986 at n = 20, and 0.039475 at n = 24 certified).

## Reproduction

```bash
python org_frontier/studies/pyphi2_dao_plutocracy_vs_bicameral/study.py
```
