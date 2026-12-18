# Ternary two-condition account on a population — pre-registered hypotheses

Locked 13 Dec 2026 before any run script for this study exists. Same design as the 7 Dec lock on branch
`study/dec7-ternary-state-sweep` (commit 2e1079c3), which never ran to completion; this lock replaces its
wall-clock amendment with a fixed N.

## Why this is still open

`OPEN_QUESTIONS.md` O04 is marked answered on `ternary_pivotality` (four hand-built ternary triads at two
states) and `mixed_radix_mediator`. Neither tested the account's second condition (P(in core) rises with
influence) or tested either condition on a population of ternary forms. The binary account was validated
on populations (probes 11 and 12). This study runs the ternary analogues of those two probes.

## Protocol (mirrors binary probes 11 and 12)

- Exact multivalued IIT-4.0 Φ from the vendored overlay `third_party/pyphi_iit4_mv`.
- Major complex of a form = the maximal complex with the highest Φ over all reachable states (states with
  at least one predecessor), first strict maximum in state order, as in `org_frontier/probes/lib.py`.
- **Panel F (full family, ternary Probe 12).** 3 nodes, each in {0,1,2}. Node i's update is a uniformly
  random function of the other two nodes, {0,1,2}^2 → {0,1,2}. N = 600 forms, seed 11.
- **Panel M (mediated, ternary Probe 11).** W' = S, C' = S, S' = g(W,S,C), g uniformly random
  {0,1,2}^3 → {0,1,2}. N = 600 forms, seed 12. Observations: W and C.
- Influence of X on a function f (primary; the definition in WAVE10 #5): the fraction of the other inputs'
  configurations at which some change of X's value changes f. Secondary: the fraction of (configuration,
  alternative value of X) pairs at which the change alters f.
- Panel F: out-influence of X = mean influence of X on the two other nodes' functions. X is bidirectional
  when its own function is non-constant and its out-influence is > 0.
- Panel M: W and C are always fed by S, so they are bidirectional exactly when g's influence from them is > 0.
- Binary control: rerun binary Probe 12 unchanged (N = 800, seed 11); it must reproduce 0/435 and AUC 0.695.

## Hypotheses

- **H1 (coupling is necessary).** Panel F: zero non-bidirectional nodes in the core.
- **H2 (zero influence excludes).** Panel M: zero observations with influence 0 in the core.
- **H3 (pivotality is graded).** Among bidirectional observations in each panel, rank-AUC of primary
  influence for in-core ≥ 0.60, and P(in core) in the top influence bin exceeds P(in core) in the bottom
  non-zero bin. Refuted if either panel fails either part.
- **H4 (full influence guarantees inclusion).** Panel M: every observation with primary influence 1.0 is
  in the core. Refuted if P(in core | influence 1.0) < 1.

## Verdict rule

- `TWO_CONDITION_HOLDS_TERNARY` if H1, H2 and H3 hold (H4 reported either way).
- `COUPLING_ONLY` if H1 and H2 hold but H3 fails.
- `TWO_CONDITION_FAILS_TERNARY` if H1 or H2 fails.

The O04 row is updated with the verdict and the study path in the same pull request.
