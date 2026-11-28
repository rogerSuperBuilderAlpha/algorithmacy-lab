# Four parties: tie choices in one orbit always agree, but nearly all ties are between inequivalent states

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable state, every (cause state, effect state) tie choice scored with
`new_big_phi.sia`, threshold 1e-9. Hypotheses (`hypotheses.md`, first pushed as commit `40b97586` on
`study/tie-symmetry-orbits`) were fixed before the full run. Disclosure: one debug run on the class of four-party AND
(rep 1) before the predictions; the full run was done once.

## Setup

Four parties copy S, S' = h(P1..P4). One commit per renaming class among the 676 that bind under some tie choice (114 under
every tie choice, 562 under some but not every). The renamings that leave h unchanged act on states by permuting the party
coordinates; tie choices are grouped into orbits under them. A violation is two choices in one orbit whose Φ differ by more
than 1e-9.

## Results

| | classes | tie choices | orbits | violations |
|---|---:|---:|---:|---:|
| bind under every tie choice | 114 | 3,648 | 1,888 | 0 |
| bind under some, not every | 562 | 17,984 | 13,328 | 0 |
| **all** | **676** | **21,632** | **15,216** | **0** |

| hypothesis | verdict |
|---|---|
| H1: counts 676, 114, 562 | SUPPORTED |
| H2: 0 violations | SUPPORTED (0 of 21,632 choices) |
| H3: 562 of 562 some-not-every classes have ties across >= 2 orbits at some state | SUPPORTED (562 of 562) |
| H4: >= 60% of the 114 every-tie classes have symmetric ties | **REFUTED** (0 of 114) |
| H5: orbit reduction >= 30% | **REFUTED** (29.66%: 21,632 -> 15,216) |

## Post hoc (found after H1-H5 were scored; descriptions, not tests)

From `posthoc.py` and `results/posthoc.json`:

- At the best state of the 114 every-tie classes, the tied choices span 1 orbit in 8 classes, 2 in 47, 3 in 49, 4 in 8 and 5
  in 2; yet in 86 of the 114 every Φ value at the best state is identical. So in most every-tie classes the tied states are
  not equivalent under any renaming but give the same Φ anyway.
- In the other 28 every-tie classes the best state's tied choices give two different Φ values.
- In the 562 some-not-every classes the best state has 3 to 8 orbits and always at least two different Φ values (2 in 450
  classes, 3 in 112).
- Only 4 of the 114 every-tie classes have an untied reachable state; none of the 562 does.
- Renaming-group order (all 676 classes): 1: 128, 2: 324, 4: 88, 6: 88, 8: 24, 24: 24.

## What it means

The suspected reason ties do not matter for the every-tie classes (tied states being renamings of each other) is
confirmed as a safe rule, since equal-orbit choices never disagreed, but it is not the reason: almost all tied choices
are between states no renaming relates, and for the every-tie classes they still give equal Φ in 86 of 114 classes. The
condition for binding under every tie choice is therefore not "all ties are symmetric". Scoring one choice per orbit is
safe and saves about 30%, not more.
