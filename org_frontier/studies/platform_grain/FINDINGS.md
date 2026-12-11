# platform_grain — findings

Pre-registered in `hypotheses.md` (commit 93ed54d9 on the study branch, pushed before `run.py` was
written). Exact IIT-4.0 (PyPhi `new_big_phi`). Controls: C1 AND triad whole Φ 2.000000; C2 the same
triad through the grouping code with the identity map, 2.000000. PASS.

## Part T — looking at the form every 2 or 3 steps

64 mediator forms (`S' = f(W, C)`, all 16 f; each party reads S straight or inverted), η ∈ {0, 0.1}.

| H | Claim | Verdict | Numbers |
|---|---|---|---|
| T-H1 | whole Φ = 0 at k = 2 in all 128 cases | SUPPORTED | 0/128 above zero |
| T-H2 | every form integrated at k = 1 is integrated at k = 3 | REFUTED | 48 integrated at k = 1; 16 of them are 0 at k = 3 |
| T-H3 | nothing integrated only at the slower scale | SUPPORTED | 0 forms zero at k = 1 and above zero at k = 2 or 3 |
| T-H4 | with noise, Φ at k = 3 is lower than at k = 1 | SUPPORTED | 24/24 lower |

Value classes (forms per class):

| η | (k=1, k=2, k=3) | forms |
|---|---|---|
| 0 | (2.000000, 0, 2.000000) | 16 (the 8 AND-type gates, matched readouts) |
| 0 | (0.500000, 0, 0) | 8 (XOR and XNOR gates, all readouts) |
| 0 | (0, 0, 0) | 40 |
| 0.1 | (1.155438, 0, 0.396697) | 8 |
| 0.1 | (1.155438, 0, 0.363106) | 8 |
| 0.1 | (0.376945, 0, 0) | 8 (XOR and XNOR) |
| 0.1 | (0, 0, 0) | 40 |

Reading. Every two steps the form splits into the two parties and the platform, as predicted from its
wiring. At three steps the AND-type triads come back at full strength without noise. The XOR-type
triads (Φ 0.5) do not come back: H2 is refuted by these 16 cases (8 forms × 2 noise levels). With noise,
the 3-step triad keeps about a third of its 1-step Φ (0.397 or 0.363 of 1.155). No form that is split
at one step becomes integrated at two or three steps.

## Part M — a platform made of two nodes, grouped into one party

| form | η | map | micro whole Φ (4 nodes) | macro whole Φ (3 nodes) |
|---|---|---|---|---|
| M1 twin servers | 0 | AND | 4.000000 | 2.000000 |
| M1 twin servers | 0.1 | AND | 2.079788 | 1.112742 |
| M2 split intake | 0 | AND | 2.000000 | 2.000000 |
| M2 split intake | 0.1 | AND | 1.112742 | 1.112742 |
| M3 relay | 0 | AND / OR | 2.000000 | 1.052933 |
| M3 relay | 0.1 | AND / OR | 1.112742 | 0.665233 |

| H | Claim | Verdict |
|---|---|---|
| M-H1 | M1 and M2 macro Φ = 2.0 at η = 0 | SUPPORTED |
| M-H2 | grouping a redundant platform raises Φ (macro > micro) | REFUTED: M1 micro 4.0 > macro 2.0; M2 macro equals micro (2.0, 1.112742) |
| M-H3 | grouping a relay lowers Φ | SUPPORTED: 2.0 → 1.052933, 1.112742 → 0.665233, same under AND and OR maps |

Reading. Grouping never raised Φ in these three forms. Where the grouping is exact (M1, M2) the macro
triad is the plain AND triad (2.0). M1's four micro nodes score twice that, so treating the two
servers as one party halves the score. M2 loses nothing. The relay loses about half.

## Answer to the lane question

In these forms no triad is integrated only at the slower scale or only at the grouped scale. Slower
looks and coarser groupings keep Φ, lower it, or remove it; they never create it here.

## Method notes and limits

- k-step and grouped TPMs are converted to state-by-node form by per-node marginals. With noise this
  drops correlations between nodes in the k-step and grouped maps (stated in the pre-registration).
- Grouping uses uniform weights over micro states (Hoel-style). Other weightings were not tried.
- Only whole-system Φ was computed, not the maximal complex.
- Small families: 64 three-node forms, 3 four-node platforms.

Numbers trace to `results/results_T.json`, `results/results_M.json`, `results/analysis_output.txt`.
