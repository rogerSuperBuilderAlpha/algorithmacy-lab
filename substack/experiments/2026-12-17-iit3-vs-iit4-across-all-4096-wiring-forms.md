# IIT 3.0 and IIT 4.0 agree on 93% of all 4,096 three-node wirings, but split sharply on the major complex

*2026-12-17 · study: `org_frontier/studies/iit3_vs_iit4_4096/`*

Earlier we compared IIT 3.0 (PyPhi 1.2.0) and IIT 4.0 (PyPhi `b78d0e342`) on the 256 strict-mediation forms and found 93.75% agreement, with IIT 4.0 strictly more conservative. That left two open questions: does that agreement hold when parties can talk directly to each other (all 4,096 three-node Boolean wiring forms), and do the two versions agree on which subset is the system's major complex?

## What we found

- **Whole-system verdicts stay 93% aligned.** Across all 4,096 wiring forms (112 symmetry orbits), IIT 3.0 and IIT 4.0 agree on **3,808 / 4,096 forms (92.97%)**. Every disagreement goes one way: **0 forms** are triadic in 4.0 only, and **288 forms** (7 orbits) are triadic in 3.0 only.
- **IIT 3.0 matches strong connectivity exactly.** Across all 4,096 forms, IIT 3.0 calls a form whole-system triadic if and only if its reads graph is strongly connected (**2,576 / 4,096**, 68 / 112 orbits). IIT 4.0 keeps **2,288 / 4,096** (61 / 112 orbits) and rejects 288 strongly connected forms made of AND-type and one-input rules (never XOR).
- **Magnitude rankings do not hold up.** Among the 2,288 forms both versions call triadic, Spearman rank correlation between max Φ in 3.0 and max Φ in 4.0 drops to **0.3311** (refuting our pre-registered ≥ 0.5 threshold).
- **Major-complex selection splits in both directions.** Requiring the whole 3-node system to be the strict major complex cuts agreement to **2,792 / 4,096 (68.16%)** (weak/tied major complex: **2,936 / 4,096 = 71.68%**), with 1,184 forms 3.0-only and **120 forms 4.0-only** (3 XOR-containing orbits).
- **Zero overlap on strict-mediation major complexes.** On the 40 all-links-live strict-mediation forms, IIT 3.0 gives a strict 3-node major complex to the **16 aligned AND/OR forms** and never to XOR/XNOR; IIT 4.0 gives a strict 3-node major complex to the **8 XOR/XNOR forms** and ties a 2-node subset on the 16 aligned AND/OR forms. The two strict sets have **0 / 40 overlap**.

## Why it matters

If your question is simply whether a three-node coordination form is irreducible as a whole (`Φ > 0`), the verdict barely depends on whether you use IIT 3.0 or IIT 4.0—and IIT 4.0 is strictly the harder bar. If your question is how strongly forms rank or whether the whole triad outcompetes every two-party sub-loop as the major complex, the two versions give materially different answers, especially on XOR-based mediation.

Full tables, controls, and pre-registered hypotheses: [`FINDINGS.md`](../../org_frontier/studies/iit3_vs_iit4_4096/FINDINGS.md).
