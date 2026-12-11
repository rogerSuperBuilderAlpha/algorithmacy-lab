# quorum_correlated_errors — findings

**Shared reading errors pull the majority hub's Φ down in a straight slide to zero; the weighted
rules lose their two-party core only when every error is shared.** Six of seven hypotheses held;
H7 is refuted.

Hypotheses committed alone in `81a1844a` before `run.py` existed. Exact IIT-4.0 (PyPhi pin
`b78d0e342`). 50 cases, 3 min 56 s, one process. All controls passed: Probe 457's gate (C1); at
ρ = 0 the TPM equals Probe 464's entrywise and reproduces its numbers (C2); at ρ = 1 the majority
TPM equals commit noise entrywise (C3).

## Prior work this overlaps

`org_frontier/studies/quorum_correlated_noise/` on `main` (not on `contrib`, and not checked before
this pre-registration) already tested fully shared errors (`common`) and one 50/50 mixture (`mix`)
on OR, majority and AND. It found majority Φ = 0 under fully shared errors and positive under the
mixture. H1, H2, H4, H5 and H6 here agree with it; the OR value under fully shared errors at 0.1 is
2.563197 in both. What is new here: a five-step sweep of the shared share ρ at a fixed per-input error
rate (H3), and the two weighted four-party rules under correlated errors (H7).

## Whole-system Φ by shared share ρ

| form | η | ρ = 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| majority | 0.1 | 0.026981 | 0.020049 | 0.013241 | 0.006557 | 0 |
| majority | 0.2 | 0.036624 | 0.027104 | 0.017822 | 0.008785 | 0 |
| OR = AND | 0.1 | 1.854569 | 2.026774 | 2.202397 | 2.381259 | 2.563197 |
| OR = AND | 0.2 | 1.041518 | 1.298840 | 1.569000 | 1.850584 | 2.142458 |
| weighted-2 = weighted-5 | 0.1 | 0.015905 | 0.011861 | 0.007866 | 0.003913 | 0 |
| weighted-2 = weighted-5 | 0.2 | 0.022686 | 0.014161 | 0.009361 | 0.004646 | 0 |

## Selected cores

- OR and AND: {S, P1, P2, P3} in all 20 cells.
- Majority: {S, P3} or {S, P2, P3} while ρ < 1 (core φ 0.026226 to 0.146495); no core at ρ = 1.
- Weighted-2 and weighted-5: {S, P3, P4} for ρ ≤ 0.75, with core φ rising as ρ rises
  (η = 0.1: 1.360017 → 1.654788); at ρ = 1 the core is {S, P4} with φ 1.800000 (η = 0.1) and
  1.600000 (η = 0.2).

## Hypotheses

| hypothesis | result |
|---|---|
| H1 majority Φ = 0 at ρ = 1 | **SUPPORTED** |
| H2 majority Φ > 0 for every ρ < 1 | **SUPPORTED** |
| H3 majority Φ strictly falls as ρ rises | **SUPPORTED** |
| H4 OR and AND keep the full group | **SUPPORTED** |
| H5 OR and AND equal | **SUPPORTED** |
| H6 majority never binds the full group | **SUPPORTED** |
| H7 weighted rules keep {S, P3, P4} at every cell | **REFUTED** (at ρ = 1 the core is {S, P4}, both η, both rules) |

## Reading

Majority Φ falls almost linearly in ρ (at η = 0.1: 0.026981, 0.020049, 0.013241, 0.006557, 0),
so the independent part of the error carries the effect in proportion to its share. The extreme
rules move the other way: more shared error means a higher Φ. The weighted rules behave like
majority for the whole system (Φ falls to zero) but their heavy-pair core gets tighter as errors
are shared, until at full sharing it drops one heavy party and keeps a single pair {S, P4}.

The {S, P4} result at ρ = 1 should be read with care: P3 and P4 are symmetric in these rules, and
the maximal-complex call returns one complex per state, so {S, P3} may tie. This study does not
enumerate ties. Post hoc observation: in every majority cell with positive Φ, the largest core φ is
four times the whole-system Φ to 6 decimals (e.g. ρ = 0.25, η = 0.1: 0.080197 vs 0.020049), the
same ratio the main-branch study reported.

## Limits

One correlation structure (a common shock), two error rates, five ρ values. Parties never err.
Ties between symmetric complexes are not enumerated. No organization is measured.

## Reproduce

```sh
python -m org_frontier.studies.quorum_correlated_errors.run          # about 4 min, prints only
python -m org_frontier.studies.quorum_correlated_errors.run --write  # also rewrites results.json
```

Output of the run: `results/run_output.txt`; all rows in `results.json`. The first launch failed at
import before computing anything (the worktree was a sparse checkout without `foundations/`); the
script was not changed between that launch and the run reported here.
