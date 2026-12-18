# negative_phi_triads (FS-31) — findings

Exact IIT 4.0 system Φ (`new_big_phi.sia`), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`),
single process (`--jobs 1`, about 13 s for the full run). **Disclosure:** the run used `/workspace/obgs-venv`,
where `graphillion` is a one-file stub (`graphillion.py` exposing only `setset`); the planned venv with real
Graphillion 1.9 was lost in a box restart before any scoring. 3-node system Φ does not use Graphillion's
relation enumeration, and both controls reproduce the published values exactly.
Hypotheses committed first (`6f3d6e00`). Output: `results/run_output.txt`; data: `results/results.json`.

**Scores: H1 REFUTED, H2 REFUTED, H3 REFUTED, H4 REFUTED, H5 SUPPORTED, H6 SUPPORTED.** C1 and C2 PASS.

## Mechanism (Part 1)

Every negative Φ in #1444 and #1448 is **cause-side**, not effect-side as the earlier threshold-hub studies
(`negative_phi_source`, `negative_phi_anatomy`) found. In all 104 negative control states
(96 from #1444 at e = 0.05/0.10/0.20, 8 from the #1448 AND triad at η = 0.1):

- `phi == cause.phi < 0`; `effect.phi > 0` (smallest 0.264314). System Φ is min(cause, effect), so the cause side sets it.
- `cause.phi = selectivity × log2(p_uncut / p_cut)` exactly (within 1e-9), with **p_cut > p_uncut**: the
  minimum-information cut makes the specified past state *more* likely than the intact system does. PyPhi's
  generalized intrinsic difference keeps the sign, and nothing floors it at 0.
- Example (#1448, `S+I` AND, state (A,P,C) = (1,1,0), cut {A} | {P,C}): specified cause (0,1,1),
  p_uncut 0.081, p_cut 0.225, selectivity 0.375 → Φ = −0.552724.
  Example (#1444, net (2,2,6), e = 0.05, state 100): p_uncut 0.045125, p_cut 0.2375 → Φ = −0.569033.
- **Every negative state is unreachable under the noiseless rule** (0 of 104 control negatives, 0 of 140 census
  negatives have a noiseless predecessor). The noise makes them reachable with small probability; the intact
  system says "this state is very unlikely given any past", and cutting it makes the best-guess past less
  surprising, so the system looks *less* integrated than its parts.
- Note: the #1448 `S+I` AND triad also has negative states (min −0.552724); its max over states (1.155438) hides them.

## Census (Part 2)

13 forms (symmetric AND, OR, MAJ, XOR, XNOR; platform triad memory rules S+I, K_AND, K_OR, K_XOR × AND/XOR gates)
× η ∈ {0.01, 0.05, 0.10, 0.20} × 8 states = 416 form-states.

| η | negative states | min Φ |
|---|---:|---:|
| 0.01 | 35 | −1.397191 |
| 0.05 | 35 | −0.624275 |
| 0.10 | 35 | −0.596942 |
| 0.20 | 35 | −0.218944 |

Negatives per form (of 32): AND 12, OR 12, MAJ 16, XOR 16, XNOR 16, S+I AND 16, S+I XOR 16, K_AND AND 10,
K_AND XOR 6, K_OR AND 6, K_OR XOR 6, K_XOR AND 8, K_XOR XOR 0. All 140 are cause-side with the formula match;
all 140 sit in noiselessly unreachable states. The count does not depend on noise; the size shrinks as noise grows.

## Hypotheses

- **H1 REFUTED.** The minus sign is effect-side in 0 of 104 control negatives; it is cause-side in all 104, by the
  same signed-GID formula (p_cut > p_uncut).
- **H2 REFUTED.** Negative Φ is not a non-monotone effect: monotone symmetric AND, OR and MAJ all have it.
- **H3 REFUTED.** Every negative (140/140 census, 104/104 control) is in a state with no noiseless predecessor.
  This ties directly to `reachability_holdout` (#1446): the states that do not integrate there are the states
  that go negative here.
- **H4 REFUTED.** 140 of 140 census negatives have `cause.phi < 0` driving them; none is effect-side.
- **H5 SUPPORTED.** Counts are flat (35 at each η), so they do not fall as noise rises.
- **H6 SUPPORTED.** Clamping to 0 changes no form's max-over-states Φ, no max-Φ ranking and no core (`max_subset`);
  it changes mean-over-states Φ in 48 form-noise cells (e.g. AND at η = 0.01: 0.315285 raw vs 0.712053 clamped)
  and changes the mean-Φ ranking.

## What this means for lab conclusions

Results that use max-over-states Φ or the core are unaffected by negative values. Results that average Φ over
all states are sensitive to whether negatives are kept, and should state which rule they use. A negative state Φ
is not "anti-integration" of a real situation: it appears only in states the noiseless form never produces.

Not tested: four or more nodes, effect-side cases at higher noise, IIT 3.0, other distance measures.
