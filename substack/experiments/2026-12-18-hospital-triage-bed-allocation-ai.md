# When the ER fills up, the bed board and the triage algorithm become the system

*Experiment note, 2026-12-18. Study: `org_frontier/studies/hospital_triage_bed_allocation_ai_n4/`. Every number here comes from that study's results files.*

An emergency department under surge has to ration beds. We modeled four parts of that decision as one small system: the Patient `P`, the ER Clinician `C`, the Triage/Acuity Algorithm `A`, and the Bed-Capacity Manager `B`. We asked two questions. When capacity pressure is high and the algorithm and the bed manager start setting each other (acuity follows bed availability, bed release follows the acuity pipeline), do the patient and the clinician drop out of the system's core? And if the clinician can override the algorithm and talk directly with the patient at the bedside, does the whole ER become one integrated system again, or does it split into a bedside pair and a throughput pair?

We measured this with exact Integrated Information Theory 4.0, using PyPhi 4.0. For every state of the system we computed which subset is the most integrated whole, the maximal complex. We swept capacity pressure `k` and clinician override `o` over {0, 0.25, 0.5, 0.75, 1}, for three update rules (`AND`, `XOR`, `MAJ`), plus a noise sweep and controls. In total: 153 cells and 25,817 exact calculations. The hypotheses were registered before any run.

## What we found

**High pressure without override hands the core to the algorithm and the bed manager.** At `o = 0` and `k >= 0.75`, the pair `{A, B}` is the core on 16 of 16 states in all three rules, and neither the patient nor the clinician is in it. Across all nine cells with `o = 0` and `k >= 0.5`, `{A, B}` is the only core on 133 of 140 positive states (95.0%). The patient is never in a core when there is no bedside feedback. Our stricter prediction, that neither patient nor clinician is ever included in that region, failed: at `k = 0.5`, the clinician is still in on 6 of 16 XOR states and 1 of 16 AND states.

**The clinician drops out at a threshold.** With no override, clinician inclusion falls to zero at `k = 0.75` for `AND` and `XOR`, and at `k = 0.5` for `MAJ`, and stays at zero after that.

**Full override brings the bedside back, but not as one ER.** At full pressure (`k = 1`), full override (`o = 1`) raises patient-or-clinician inclusion from 0% to 100% in all three rules. But the four-part ER never wins. On all 16 states in every rule, the bedside pair `{P, C}` and the throughput pair `{A, B}` tie exactly as the core, and the four-part system scores zero. Partial override does not help at full pressure: for `o <= 0.75` at `k = 1`, `{A, B}` still wins every state.

**The whole ER almost never wins.** Across the 75 main cells, the four-part system is the unique core on only 2 states, both `XOR` at `o = 0.5`.

**Rules and noise.** Average four-part integration ordered `XOR` (0.013372 bits) > `AND` (0.006332) > `MAJ` (0.004795), as predicted. As noise rose, four-part integration never increased in any of the 15 rule-and-corner sweeps.

**Controls** all passed: a patient cut off from the system never enters a core; renumbering the parts leaves positive scores unchanged (largest difference 2.78e-17); and at noise 0.50 nothing is integrated.

## PyPhi notes

Following our standing rule, we logged 9 reproducible PyPhi 4.0 issues with file and line references in `results/pyphi_audit.json`. The two most serious: negative `sia.phi` on 12.02% of calls, which changes when the parts are renumbered on 16 of 28 negative states; and a TPM format round trip that adds tiny floating-point drift, after which `infer_cm()` changed the connectivity of all 75 main networks and added 338 false edges.

## What it means

When surge pressure makes the triage algorithm and the bed manager depend on each other, they become the integrated core of the ER, and the patient is outside it. Giving the clinician full override and a direct bedside link brings the patient and clinician back together, but as a second core beside the throughput pair, not as one system that includes everyone. In this model, override restores the bedside relationship; it does not restore ER-wide integration under full surge.

Limits: four binary parts, straight-line mixing between regimes, three symmetric rules, and a small set of noise levels.
