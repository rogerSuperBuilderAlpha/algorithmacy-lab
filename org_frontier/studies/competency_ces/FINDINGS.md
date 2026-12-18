# competency_ces — findings

**Headline.** In the platform competency triad, the cause-effect structure and Φ move independently.
Keeping Track leaves Φ unchanged under the AND arbiter but grows the structure (Σφ_d 3.352154 → 4.350888,
relations 8 → 39). Under the XOR arbiter it raises Φ (0.376945 → 0.618190) but slightly shrinks the
structure (Σφ_d 1.144796 → 1.128205). The full three-party distinction {A, P, C} appears in exactly one of
16 forms: all three competencies under AND.

Pre-registered in `hypotheses.md` (commit 11c1b5d1, pushed before `run.py` existed). All numbers from
`python -m org_frontier.studies.competency_ces.run --write` (`results/results.json`). Exact IIT 4.0, PyPhi
`new_big_phi` (pin b78d0e342 in requirements.txt). Model identical to `platform_competency_triad`
(noise 0.1); each form read at its Φ-maximizing state (ties: first state, so (0,0,0) for every Φ = 0 form).
Control C1 (gate-irrelevant forms give identical structures under AND and XOR): PASS.

## Results (three-node CES at the best state)

| form | gate | state (A,P,C) | Φ | distinctions | Σφ_d | relations | Σφ_r | {A,P,C} |
|---|---|---|---|---|---|---|---|---|
| bare | both | 000 | 0 | 2 (A, C) | 1.526394 | 2 | 1.526394 | no |
| K | both | 000 | 0 | 3 (A, P, C) | 2.289592 | 3 | 2.289592 | no |
| I | both | 000 | 0 | 2 (A, C) | 1.526394 | 2 | 1.144796 | no |
| I+K | both | 000 | 0 | 3 (A, P, C) | 1.759475 | 4 | 1.377877 | no |
| S | AND | 000 | 0 | 2 (A, C) | 0.559394 | 1 | 0.326313 | no |
| S | XOR | 000 | 0 | 1 (A) | 0.381599 | 1 | 0.190799 | no |
| S+K | AND | 000 | 0 | 3 (A, P, C) | 1.322591 | 4 | 1.150765 | no |
| S+K | XOR | 000 | 0 | 2 (A, P) | 1.144796 | 3 | 1.144796 | no |
| S+I | AND | 111 | 1.155438 | 4 (A, P, C, PC) | 3.352154 | 8 | 4.826085 | no |
| S+I | XOR | 000 | 0.376945 | 2 (A, PC) | 1.144796 | 2 | 1.144796 | no |
| S+I+K | AND | 111 | 1.155438 | 6 (A, P, C, AP, PC, APC) | 4.350888 | 39 | 12.769433 | **yes** |
| S+I+K | XOR | 011 | 0.618190 | 2 (A, PC) | 1.128205 | 1 | 0.095400 | no |

Worker–arbiter pair {A, P} (C as background) at the same state:

| form | gate | pair Φ | pair distinctions | pair Σφ_d | pair relations | pair Σφ_r |
|---|---|---|---|---|---|---|
| S+I | AND | 0.655332 | 2 (A, P) | 1.491344 | 2 | 1.491344 |
| S+I | XOR | 0 | 1 (P) | 0.763197 | 1 | 0.763197 |
| S+I+K | AND | 1.373755 | 3 (A, P, AP) | 1.862945 | 7 | 2.946727 |
| S+I+K | XOR | 0.494339 | 2 (A, P) | 1.089510 | 1 | 0.163157 |

## Verdicts

| H | prediction | verdict |
|---|---|---|
| H1 | every Φ = 0 form still has distinctions (Σφ_d > 0) | **SUPPORTED** (12/12; Σφ_d from 0.381599 to 2.289592) |
| H2 | {A, P, C} distinction in S+I and S+I+K under both gates, nowhere else | **REFUTED** (only S+I+K under AND) |
| H3 | K leaves Σφ_d unchanged under AND, raises it under XOR | **REFUTED** both halves (AND +0.998734; XOR −0.016591) |
| H4 | S+I under AND: triad has more Σφ_d and Σφ_r than the pair | **SUPPORTED** (3.352154 vs 1.491344; 4.826085 vs 1.491344) |
| H5 | some form has higher Φ but lower Σφ_d than another | **SUPPORTED** (e.g. S+I XOR Φ 0.376945, Σφ_d 1.144796 vs K Φ 0, Σφ_d 2.289592) |

## What it says

1. **A system can be absent while its parts still make distinctions.** All twelve Φ = 0 forms keep
   first-order distinctions. The structure is not a sign that the three parties form one system; only Φ
   says that.
2. **Memory changes the shape, not the score, under AND.** With all three competencies under AND, Φ is
   the same as without memory (1.155438), but the structure gains the A·P and A·P·C distinctions and
   relations jump from 8 to 39 (Σφ_r 4.826085 → 12.769433). This is the only form with a distinction
   that needs all three parties at once.
3. **Under XOR it is the reverse.** Memory raises Φ by 0.241245 while the structure gets a little smaller
   and its relations nearly vanish (Σφ_r 1.144796 → 0.095400).
4. **Premise check on H4 (not pre-registered).** H4 assumed that the pair beats the triad in Φ for S+I under
   AND. In this run it does not (pair 0.655332 vs triad 1.155438). The pair beats the triad only with
   Keeping Track added (S+I+K, pair 1.373755 vs triad 1.155438), the case PR #1421 reported. There, too,
   the triad carries far more structure than the pair (Σφ_d 4.350888 vs 1.862945; Σφ_r 12.769433 vs
   2.946727). So in the one form where Φ hands the main complex to the worker–arbiter pair, the
   three-party structure is the richest in the whole set.

## Limits

- Three binary nodes, one noise level (0.1), two arbiter rules; each form at one state.
- Φ = 0 forms are read at (0,0,0) by the tie rule; their distinctions are not congruence-filtered because
  the system has no defined state.
- Relations come from PyPhi `compute_relations` on the pinned branch (it prints a deprecation warning).
