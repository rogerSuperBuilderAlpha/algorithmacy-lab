# Twin nodes do not create effect-side ties; only a fair coin did

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), tie-aware, tolerance 1e-9. Hypotheses (`hypotheses.md`, first pushed as commit
`c57438aa` on `study/twin-effect-ties`) were fixed before the run; `run.py` was pushed in the same commit and not edited
afterwards. Disclosure: I knew the `effect_side_ties` results; no pilot of this design was run.

## Setup

Three nodes A, B, C. A and B are noisy copies of C's current value. C follows one of all 256 Boolean rules of (A, B, C).
Every node flips its output with probability e in {0.1, 0.25, 0.4}. 256 networks per level, all 8 states reachable
at every level (2,048 states per level).

## Results

| Level | states | cause-tied | effect-tied |
|---|---:|---:|---:|
| e = 0.1 | 2,048 | 1,528 (74.6%) | 0 |
| e = 0.25 | 2,048 | 1,760 (85.9%) | 0 |
| e = 0.4 | 2,048 | 1,760 (85.9%) | 0 |

| Prediction | Result |
|---|---|
| H1 at e = 0.25, at least 13 of 256 networks have an effect-tied state | **refuted**: 0 |
| H2 at least one effect-tied state with a Φ spread | **refuted**: no effect-tied state exists |
| H3 fewer than 50% of effect-tied states have a Φ spread | **untestable** (0 effect-tied states) |
| H4 every effect-tied state has exactly 2 tied effect states | **untestable** |
| H5 every tied pair is a mirror pair | **untestable** |
| H6 cause-tied share at least 30% at each level | **held**: 74.6%, 85.9%, 85.9% |

## After the fact (post hoc, not pre-registered)

- A state-dependent coin: node A is a fair coin whenever C = 1 and a noisy copy of C otherwise (flip 0.1), same 256 rules
  (`posthoc_conditional.py`). Effect-tied states: 0 of 2,048. I chose this after seeing the empty result, to test
  whether any partial symmetry is enough; it is not.
- Interpretation (not tested): effect-side ties seem to need an exact symmetry in both the transition probabilities and
  the unconstrained distribution, which a state-independent fair coin gives and noisy copies or a conditional coin do not.
