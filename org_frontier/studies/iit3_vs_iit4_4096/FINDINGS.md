# IIT 3.0 versus IIT 4.0 across all 4,096 three-node wiring forms — findings

**Verdict: VERSION_ROBUST_MOSTLY (whole-system verdict); VERSION_DEPENDENT (magnitude rank and major complex).**
Across all 4,096 deterministic three-node Boolean wiring forms (112 symmetry orbits under `S_3 × Z_2^3`), IIT 3.0 and IIT 4.0 agree on the whole-system triadic/dyadic verdict on **3,808 of 4,096 forms (92.97%)**. Every disagreement is one-sided: IIT 3.0 calls a form whole-system triadic if and only if its reads graph is strongly connected (**2,576 / 4,096**, 68 / 112 orbits), whereas IIT 4.0 keeps **2,288 / 4,096** (61 / 112 orbits) and rejects **288** strongly connected forms (7 orbits, all built from AND-type and one-input rules with no XOR-type node).

However, two stronger tests break version robustness:
1. **Magnitude ranking weakens:** Among the 2,288 forms both versions call whole-system triadic, Spearman ρ between `max Φ_3` and `max Φ_4` drops from 1.000 (on the 24 strict-mediation forms) to **0.3311**.
2. **Major-complex selection flips in both directions:** Requiring the whole 3-node system to be the strict major complex drops agreement to **2,792 / 4,096 (68.16%)** (weak/tied major complex: **2,936 / 4,096 = 71.68%**), with disagreements on both sides (1,184 forms 3.0-only, **120 forms 4.0-only**). On the 40 all-links-live strict-mediation forms, the strict 3-node major complexes of IIT 3.0 (16 aligned AND/OR forms) and IIT 4.0 (8 XOR/XNOR forms) are **completely disjoint (0 / 40 overlap)**.

Hypotheses were locked in `hypotheses.md` (commit `154dbe57e`) before any run script existed. Addresses `org_frontier/studies/iit3_vs_iit4_verdict/BACKLOG.md` items #1 and #2.

## Instrument

| side | software | scope & rule |
|---|---|---|
| IIT 4.0 | repo pin `b78d0e342` (`feature/iit-4.0`, stub `graphillion` disclosed), `/workspace/obgs-venv/bin/python` | all 4,096 forms evaluated directly; whole-system `sia`, plus all reachable nonempty subsets via `new_big_phi.all_complexes` |
| IIT 3.0 | PyPhi 1.2.0 (PyPI), Python 3.9, default EMD config, `/workspace/iit3-venv/bin/python` | 559 forms evaluated directly (all 112 orbit reps + 2nd and last member of every orbit + all 256 strict-mediation forms); whole-system `compute.phi` + `compute.complexes` (cross-checked against `major_complex`) |

Threshold: `Φ > 1e-9` in at least one reachable state. Both versions showed **0 orbit mismatches** across all audited orbit members (and 0 across all 4,096 forms directly in IIT 4.0), so orbit-size multiplicities recover exact counts over all 4,096 forms.

## Controls

| control | result | detail |
|---|---|---|
| C1 IIT 4.0 baseline match | **PASS** | 2,288 / 4,096 triadic (61 / 112 orbits); 24 / 256 strict-mediation, 256/256 match `population.csv` |
| C2 IIT 3.0 strict-mediation match | **PASS** | 40 / 256 triadic; matches `iit3_vs_iit4_verdict/results/iit3_phi.csv` on all 256 forms (`max_diff = 0.00e+00`) |
| C3 Orbit invariance | **PASS** | 0 mismatches in IIT 3.0 (559 audited forms across all 112 orbits); 0 mismatches in IIT 4.0 (all 4,096 forms direct) |

## Results

### 1. Whole-system verdict across all 4,096 forms

| | 3.0 triadic | 3.0 dyadic |
|---|---:|---:|
| **4.0 triadic** | 2,288 | 0 |
| **4.0 dyadic** | 288 | 1,520 |

- **IIT 3.0 triadic:** 2,576 / 4,096 (68 / 112 orbits) — **exact match** to strongly connected reads graphs (0 strongly connected forms with `Φ_3 = 0`, 0 non-strongly-connected forms with `Φ_3 > 0`).
- **IIT 4.0 triadic:** 2,288 / 4,096 (61 / 112 orbits).
- **Disagreements (288 forms, 7 orbits, all 3.0-only):** Orbits 41 (size 24, `and+and+and`), 52 (48, `and+and+and`), 62 (48, `and+one-input+one-input`), 63 (48, `and+and+one-input`), 64 (48, `and+and+one-input`), 72 (48, `and+and+and`), and 88 (24, `and+and+and`). None contains an XOR-type node.

### 2. Major-complex comparison on the 40 all-links-live strict-mediation forms

| subgroup (n) | whole-system (3.0 / 4.0) | strict 3-node MC (3.0 / 4.0) | weak 3-node MC (3.0 / 4.0) | max Φ_3 (whole / MC) | max Φ_4 (whole / MC) |
|---|---|---|---|---|---|
| aligned AND/OR (16) | triadic / triadic | **yes / no** (4.0 ties 2-node) | yes / yes | 0.4375 / 1.0 | 2.0 / 2.0 |
| misaligned AND/OR (16) | triadic / dyadic | no / no | no / no | 0.4375 / 1.0 | 0.0 / 2.0 |
| XOR / XNOR (8) | triadic / triadic | **no / yes** (3.0 2-node wins) | **no / yes** | 0.25 / 1.0 | 0.5 / 0.5 |

- **Weak 3-node major complex:** both = 16, 3.0-only = 0, **4.0-only = 8**, neither = 16 (agree 32 / 40 = 80.0%).
- **Strict 3-node major complex:** both = **0**, 3.0-only = 16, **4.0-only = 8**, neither = 16 (agree 16 / 40 = 40.0%).

### 3. Major-complex comparison across all 4,096 wiring forms

| criterion | 3.0 count | 4.0 count | both | 3.0-only | 4.0-only | neither | agreement |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Strict 3-node major complex** | 2,264 | 1,200 | 1,080 | 1,184 | **120** | 1,712 | 2,792 / 4,096 (68.16%) |
| **Weak (tied-or-strict) 3-node MC** | 2,264 | 1,440 | 1,272 | 992 | **168** | 1,664 | 2,936 / 4,096 (71.68%) |

In IIT 3.0, the 3-node whole never ties a 2-node subset (strict = weak = 2,264). In IIT 4.0, 240 forms tie a 2-node subset at `Φ_4 = 2.0` (strict = 1,200, weak = 1,440). The **120 forms** that are 4.0-only strict 3-node major complexes fall into exactly 3 XOR-containing orbits: orbit 74 (size 48, `and+one-input+xor`), orbit 76 (size 48, `and+one-input+xor`), and orbit 106 (size 24, `one-input+one-input+xor`, which contains the 8 strict-mediation XOR/XNOR forms). In all three orbits, IIT 3.0 assigns a 2-node subset `Φ_3 = 1.0` (beating the 3-node whole at 0.6875 or 0.25), while IIT 4.0 makes the 3-node whole the unique strict winner in at least one reachable state.

### 4. Hypothesis scorecard

| hypothesis | result | exact number |
|---|---|---|
| H1 whole-system agreement ≥ 90% | **SUPPORTED** | 3,808 / 4,096 = 0.9297 |
| H2 every whole-system disagreement is 3.0-only | **SUPPORTED** | 0 forms 4.0-only, 288 forms 3.0-only |
| H3 strong connectivity iff IIT 3.0 whole-system triadic | **SUPPORTED** | 2,576 / 2,576 SC triadic; 0 / 1,520 non-SC triadic |
| H4 Spearman ρ among both-triadic ≥ 0.5 | **REFUTED** | ρ = 0.3311 (n = 2,288) |
| H5 40-form weak MC agree ≥ 24 and 0 forms 4.0-only | **REFUTED** | agree = 32 / 40, but 8 forms are 4.0-only (all 8 XOR/XNOR forms) |
| H6 strict MC reduces both counts and agree ≥ 85% | **REFUTED** | counts drop (3.0: 2,576→2,264; 4.0: 2,288→1,200), but agree = 68.16% (< 85%) |

## PyPhi 4.0 upstream issues observed during the run

While running `new_big_phi.maximal_complex` and `new_big_phi.all_complexes` across all 4,096 forms on PyPhi pin `b78d0e342`, we observed two concrete upstream issues in `pyphi/new_big_phi/__init__.py` (lines 578–582):

1. **Return-type mismatch / `AttributeError` in `maximal_complex()` on reducible states:** `irreducible_complexes()` yields `SystemIrreducibilityAnalysis` objects (which have `.node_indices`, `.partition`, `.phi`), but `maximal_complex()` passes `default=NullPhiStructure()`. On any state with no irreducible subsystem (e.g., constant network `code=0`, state `(0, 0, 0)`), `maximal_complex()` returns a `NullPhiStructure`, and accessing `.node_indices` or `.subsystem` raises `AttributeError`. Using `default=NullSystemIrreducibilityAnalysis()` fixes the return type.
2. **Silent order-dependent tie-breaking in `maximal_complex()`:** `max(irreducible_complexes(...))` silently returns the first maximal complex in `reachable_subsystems()` iteration order without flagging ties. Across this 4,096-form corpus, ties between distinct 2-node complexes (e.g. `code=307`, state `(0, 0, 0)`, where `(1, 2)` and `(0, 2)` tie at `Φ_s = 0.157821`) and ties between 2-node and 3-node complexes (240 forms at `Φ_s = 2.0`) are common, so node relabeling can change which complex `maximal_complex()` returns. In `analyze.py`, we bypassed `maximal_complex()` and enumerated `all_complexes()` directly to record all tied winners.

## Limits

- Deterministic three-node Boolean networks only; stochastic/noisy forms and `n ≥ 4` networks are not tested here.
- IIT 3.0 uses PyPhi 1.2.0 default EMD distance; alternative 3.0 distance metrics remain in the backlog.
- IIT 3.0 evaluated 559 forms directly (covering all 112 orbits with 3 distinct members per non-trivial orbit plus all 256 strict-mediation forms, 0 orbit mismatches); IIT 4.0 evaluated all 4,096 forms directly (0 orbit mismatches).

## Reproduce

```sh
# Fast check (~13s, repo venv; reads committed results/iit3_results.json and recomputes IIT 4.0 on all 112 orbits + 256 strict-mediation)
PYPHI_WELCOME_OFF=true PYTHONPATH=. python org_frontier/studies/iit3_vs_iit4_4096/analyze.py --quick --jobs 2

# Full 4,096 direct IIT 4.0 recomputation (~5 min, repo venv)
PYPHI_WELCOME_OFF=true PYTHONPATH=. python org_frontier/studies/iit3_vs_iit4_4096/analyze.py --full --write --jobs 2

# IIT 3.0 side (separate Python 3.9 venv with PyPhi 1.2.0; ~2.5 min)
PYPHI_WELCOME_OFF=yes /workspace/iit3-venv/bin/python org_frontier/studies/iit3_vs_iit4_4096/run_iit3.py --orbits --jobs 2
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the scripts and this report; every number is printed by the scripts or stored in `results/`. No human review is claimed.
