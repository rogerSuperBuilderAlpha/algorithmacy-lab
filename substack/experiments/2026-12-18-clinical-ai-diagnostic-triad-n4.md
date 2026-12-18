# Physician override cannot save bedside care once AI alerts saturate the chart

*Study*: [`org_frontier/studies/clinical_ai_diagnostic_triad_n4/`](../../org_frontier/studies/clinical_ai_diagnostic_triad_n4/) · *Engine*: IIT 4.0 / PyPhi 4.0 (`b78d0e342`, `PRECISION = 13`) · *Date*: 2026-12-18

Hospitals rely on a reassuring governance story about clinical AI: keep the physician in the loop with full override authority, and the patient stays at the center of care. We tested that claim in an exact 4-node Integrated Information Theory (IIT 4.0) model of clinical coordination—Patient (`Pt`), Clinician (`Cl`), Diagnostic AI (`AI`), and Electronic Health Record (`EHR`)—sweeping AI alert fatigue (`f_alert` from `0.0` to `1.0`) against clinician override authority (`omega` from `0.0` to `1.0`) across three clinical decision rules (`AND` dual confirmation, `XOR` diagnostic-disagreement trigger, and `MAJ` triangulated committee) at `5%` noise (`75` cells, `13,200` exact `sia` evaluations).

**The headline surprise.** Before running the sweep, we predicted (H2) that even at maximum alert fatigue (`f_alert = 1.0`), giving the clinician full override authority (`omega = 1.0`) would rescue bedside `{Pt, Cl}` participation in at least two of the three rules. **That prediction was completely refuted.** At `f_alert = 1.0, omega = 1.0`, `Pt` and `Cl` inclusion both stayed at **`0.0%`** across all three rules (`AND`, `XOR`, and `MAJ`), while the automated `{AI, EHR}` loop captured **`100.0%`** of states.

Why? Once automated AI alerts crowd out bedside labs and notes from writing back into the EHR (`f_alert = 1.0`), `{AI, EHR}` becomes a closed, undiluted 2-node feedback loop. Meanwhile, the clinician's decision node still reads external chart and AI signals, which dilutes the bedside `{Pt, Cl}` dyad. Giving the physician a bigger override button does not reconnect the patient to the record.

**What actually rescues the patient and clinician.** Bedside write-back into the EHR does. As soon as `f_alert` drops from `1.0` to `0.75` (meaning just `25%` of EHR updates reflect bedside patient labs and clinician notes), full clinician override (`omega = 1.0`) lifts `Pt` and `Cl` inclusion from `0.0%` to **`43.8%`** under `XOR`, **`31.3%`** under `MAJ`, and **`12.5%`** under `AND`. At `f_alert = 0.0, omega = 1.0`, `Cl` is included in `100.0%` of positive states across all rules, and `Pt` reaches `87.5%` (`XOR`), `80.0%` (`MAJ`), and `100.0%` (`AND`).

**Diagnostic disagreement beats consensus.** Across the 16 strongly-connected interior cells (`f_alert <= 0.75, omega >= 0.25`), the diagnostic-disagreement rule (`XOR`) outperformed both committee care (`MAJ`) and dual confirmation (`AND`):

- Mean 4-node integration `max(0, Phi_4)`: **`0.1173` bits (`XOR`)** vs. `0.0338` (`MAJ`, `3.47x` lower) and `0.0295` (`AND`, `3.98x` lower).
- Unique 4-node core survival: **`16.57%` (`XOR`)** vs. `7.12%` (`MAJ`) and `6.00%` (`AND`).
- At full override (`omega = 1.0`), `Phi_4` fell strictly monotonically with rising alert fatigue in every rule (`XOR`: `0.3470 -> 0.2252 -> 0.0726 -> 0.0351 -> 0.0000`).

We also expected half-override (`omega = 0.5`) at zero alert fatigue to produce a mid-override integration trough in at least two rules (H4). That held **only in `XOR`** (`0.2266 -> 0.1569 -> 0.3470`). Under `AND` and `MAJ`, raising override authority monotonically *reduced* 4-node integration because monotone gates compress inputs and lose sensitivity to single-channel changes.

**What it means for clinical AI design.** Two design rules follow directly from the math:

1. **Protect bedside write-back before polishing override UI.** Override authority cannot keep the physician and patient inside the system's causal core if automated alerts dominate the EHR feedback loop.
2. **Design alerts around disagreement, not confirmation.** Requiring dual confirmation (`AND`) or simple majority (`MAJ`) collapses 4-node integration far faster under alert fatigue than triggering clinical review when patient presentation, AI alert, and EHR disagree (`XOR`).

**Controls, limits, and PyPhi 4.0 audit.** All three controls passed: decoupling `AI` (`C1`) and decoupling `Pt` (`C2`) yielded `Phi_4 = 0.0` and `0.0%` inclusion for the isolated node, and node relabeling (`C3`) held to `3.05e-16` on all positive states. Four of six pre-registered hypotheses were supported (`H1, H3, H5, H6`) and two were refuted (`H2, H4`). Running this sweep also surfaced four reproducible PyPhi 4.0 upstream issues logged in `results/pyphi_audit.json`, including a `20.65x` slowdown from `Network(tpm, cm=None)`, `19/35` relabeling-invariance breaks on negative-`Phi` states (up to `0.588` bits), `18/96` `NullPhiStructure` returns from `maximal_complex()` missing `.node_indices`, a `40x–145x` ghost-edge slowdown from exact `!=` in `infer_edge()`, and a dead-code branch at `pyphi/new_big_phi/__init__.py:350-352`.
