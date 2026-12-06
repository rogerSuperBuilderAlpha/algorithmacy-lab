# The two equal min-triad scores are exact matches

Exact IIT 4.0 Φ on the multivalued overlay `third_party/pyphi_iit4_mv` (stock pin `b78d0e342`
underneath). Hypotheses were fixed in [hypotheses.md](hypotheses.md) and pushed in commit
`514c56637` before any of the four cells was recomputed. The runner was added after that
commit. Controls passed: the four cells match `min_triad_core_loss` to 1e-6 in whole Φ and in the
full-core flag (uniform 0.40 = 0.610558 yes; ordinal 0.75 = 0.610558 yes; uniform 0.50 = 0.292481
yes; uniform 1.00 = 0.292481 yes).

`run.py` was not changed after the official `--quick --write` run. The official cache is a new
path, `/workspace/gaps-notes/stream-f/exact_matches_cache`, not the earlier `min_cache`.

## Setup

Same three-valued min triad and the same two noise shapes as `min_triad_core_loss`. The four cells
are (uniform, 0.40), (ordinal, 0.75), (uniform, 0.50) and (uniform, 1.00). Whole Φ is the largest
full-system φ over reachable states. "Full core" means the whole system is the maximal complex at
every whole-Φ state. The identity threshold is 1e-12.

## Results

PyPhi `1.2.1.dev1470+gb78d0e342`. Elapsed 1 s.

| shape | r | whole Φ | full core | peak states | best cores |
|---|---:|---:|---|---|---|
| uniform | 0.40 | 0.610557772719564 | yes | 222 | {W,S,C} |
| ordinal | 0.75 | 0.610557772719564 | yes | 222 | {W,S,C} |
| uniform | 0.50 | 0.2924812503605781 | yes | 222 | {W,S,C} |
| uniform | 1.00 | 0.2924812503605781 | yes | 010, 020 | {W,S,C} |

- H1 SUPPORTED: |Φ_uniform(0.40) − Φ_ordinal(0.75)| = 0.0, which is under 1e-12.
- H2 SUPPORTED: |Φ_uniform(0.50) − Φ_uniform(1.00)| = 0.0, which is under 1e-12.
- H3 SUPPORTED: all four cells have a full core.
- H4 SUPPORTED: both sides of H1 have best-core set {{W,S,C}}, and both sides of H2 have
  best-core set {{W,S,C}}.

The two published six-digit equalities are exact identities in this tool's returned value, not
near-matches that only agree after rounding. The peak-state lists on the second pair are not the
same (222 versus 010 and 020); that comparison was not pre-registered. I have not derived why the
two pairs are identical.

## Backlog

1. Derive, or at least explain, why uniform r = 0.40 and ordinal r = 0.75 return the same Φ, and
   why uniform r = 0.50 and uniform r = 1.00 do.
2. Check whether other six-digit ties in the earlier min-triad grids are also exact.
