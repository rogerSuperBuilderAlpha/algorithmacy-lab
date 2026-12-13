# negative_phi_cause_vs_effect (FS-32) — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia` on all nodes), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`),
`--jobs 2`, 216 s for the full run on a quiet box (the final write-out run took 475 s under shared load). **Disclosure:** the run used `/workspace/obgs-venv`, where `graphillion` is a
one-file stub (exposing only `setset`). System Φ does not use Graphillion's relation enumeration, and controls C1–C5
reproduce published values exactly. Hypotheses committed first (`d3d0f171`); `study.py` pushed before the full run
(`02a963a5`). **Second disclosure:** the first full run stopped at C5 because the script required "≥ 6" dual pairs, a number
written without counting; the design fixed in `hypotheses.md` yields exactly 4 directly computed dual pairs, and duality held
(max difference 4.4e-15). The check was changed to count the expected pairs (`28d3df3a`) before any hypothesis was scored.
Later reruns only fixed the PyPhi version lookup and made `results.json` compact (column lists); every printed number was identical across the completed full runs. Output: `results/run_output.txt`; data: `results/results.json`.

**Scores: H1 SUPPORTED, H2 SUPPORTED, H3 SUPPORTED, H4 REFUTED, H5 SUPPORTED, H6 REFUTED, H7 SUPPORTED.** C1–C5 PASS.

## The double law holds on every system tested

| part | systems | states scored | negative | cause-side | effect-side | both-side | noiseless-reachable negatives | min Φ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1a hubs, output noise | 18 tables, n = 2–4 parties | 1792 | 1162 | 1162 | 0 | 0 | 0 | −1.020470 |
| 1b hubs, input noise | 18 tables | 288 | 0 | — | — | — | — | — |
| 2 four-node forms | 15 forms | 960 | 373 | 373 | 0 | 0 | 0 | −1.293923 |
| **total (1a + 2)** | | 2752 | **1535** | **1535** | **0** | **0** | **0** | |

All 1535 negatives satisfy `phi == cause.phi` = selectivity × log2(p_uncut / p_cut) with p_cut > p_uncut (within 1e-9).
The effect side is never negative (smallest effect.phi among negatives: 0.081586 in Part 1a, exactly 0 in Part 2).

Examples. Part 1a, 1-of-3 hub, η = 0.05, state (S,P1,P2,P3) = (0,1,1,0), cut {S} | {P1,P2,P3}: p_uncut 0.042869,
p_cut 0.118750, selectivity 0.694231 → Φ = −1.020470 (effect.phi 2.262697). Part 2, W2 S+I+K AND, η = 0.05, state
(A,P,C,W2) = (1,1,0,1), same cut shape (first node | rest): p_uncut 0.042869, p_cut 0.118750, selectivity 0.880262 → Φ = −1.293923.

Hubs with 5 nodes: 1-of-4, 4-of-4, 2-of-4, (2,1,1,1) q = 2, 3 and (3,2,1,1) q = 2, 3 were computed directly; 3-of-4,
(2,1,1,1) q = 4, (3,2,1,1) q = 5, 6 were filled in by the exact bit-flip duality (C5). Same-table names: 1-of-3 = (2,1,1) q1,
3-of-3 = (2,1,1) q4, 1-of-4 = (2,1,1,1) q1 = (3,2,1,1) q1, 4-of-4 = (2,1,1,1) q5 = (3,2,1,1) q7, (2,1,1,1) q3 = (3,2,1,1) q4.

## What separates negative, zero and positive states

| sign | Part 1a states | noiseless predecessors = 0 | flips to nearest noiseless image | hub parties all agree |
|---|---:|---:|---|---:|
| negative | 1162 | 1162 | 1: 634, 2: 528 | 0 |
| zero | 606 | 342 | 0: 264, 1: 342 | 264 |
| positive | 24 | 0 | 0: 24 | 24 |

| sign | Part 2 states | noiseless predecessors = 0 | flips to nearest noiseless image |
|---|---:|---:|---|
| negative | 373 | 373 | 1: 373 |
| zero | 299 | 107 | 0: 192, 1: 107 |
| positive | 288 | 0 | 0: 288 |

- **Positive Φ needs a noiseless predecessor.** All 312 positive states (1a + 2) are noiselessly reachable.
- **Negative Φ never has one.** All 1535 negative states are unreachable.
- **Unreachable states are never positive** (this is why H4 failed). They split into negative (1535) and exactly zero (449).
  On hubs, every state two flips from any noiseless image is negative (528 of 528); one-flip states split 634 negative, 342 zero.
- **On hubs the visible marker is party disagreement:** parties copy S, so a noiseless image always has all parties equal.
  Every negative hub state has parties that disagree; every positive hub state has parties that agree.
- Forms with no unreachable states (all-XOR, the copy ring, the ring with one NOT) have no negatives. The chain has
  8 unreachable states at each η, all exactly 0, and max Φ 0.

Under output noise only the unanimous hubs (1-of-n, n-of-n) have any positive state (4 each); 2-of-3, 2-of-4, 3-of-4 and every
mixed weighted hub have max Φ 0 at all four η. Under input noise (Part 1b, the lab's standard quorum model) all 288 analysable
states are positive (max 3.016929), and none is negative.

## Hypotheses

- **H1 SUPPORTED.** 1535 of 1535 negatives are cause-side; 0 effect-side, 0 both-side.
- **H2 SUPPORTED.** 1535 of 1535 match selectivity × log2(p_uncut / p_cut) with p_cut > p_uncut.
- **H3 SUPPORTED.** 0 of 1535 negatives have a noiseless predecessor.
- **H4 REFUTED.** No unreachable state has Φ > 0. Unreachability is not sufficient for a negative (449 unreachable states
  are exactly 0), but it rules out a positive value.
- **H5 SUPPORTED.** Input-noise hubs: 0 negatives in 288 states at η ≤ 0.30.
- **H6 REFUTED.** Counts fall with noise for most hubs and several four-node forms (1-of-4: 28/22/13/13 at
  η = 0.05/0.10/0.20/0.30; Part 1a total 376/334/226/226; Part 2 total 102/99/88/84), and MAJ is not monotone (7/4/4/6).
  The flat count in #1449 (35 at each η) was specific to its triads.
- **H7 SUPPORTED.** Clamping negatives to 0 changes no form's max-over-states Φ, no max-Φ state and no max-Φ ranking in
  either part at any η. It changes mean-over-states Φ in 72 (1a) + 44 (2) form-noise cells and changes the mean-Φ ranking
  (e.g. 4-node all-AND at η = 0.05: 0.150721 raw vs 0.518736 clamped).

## What this means for lab conclusions

The #1449 rule holds for every whole system tested here: a negative whole-system Φ is always cause-side and appears only in
a state the noise-free rule can never produce. The earlier effect-side negatives (`negative_phi_source`, `negative_phi_anatomy`)
come from sub-systems or from shared input noise, not from whole systems under independent output noise. Max-Φ results are
safe; any mean-over-states Φ must say whether negatives were kept.

Not tested: input-noise hubs above η = 0.30, systems above 5 nodes, sub-systems, IIT 3.0.
