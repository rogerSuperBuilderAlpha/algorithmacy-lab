# When AI screens patients for clinical trials, an appeal button rescues the doctor—but often by routing around the AI

**Study:** [`org_frontier/studies/algorithmic_clinical_trial_patient_matching_n4/`](../../org_frontier/studies/algorithmic_clinical_trial_patient_matching_n4/)  
**Date:** 2026-12-18

Hospitals and trial sponsors increasingly deploy AI eligibility matchers to scan electronic health records and decide which oncology patients qualify for clinical trials. The standard governance fix for automated screening is a human-in-the-loop waiver: let the oncologist appeal an AI exclusion back to the trial sponsor or IRB.

We modeled this four-party coordination system—Patient (`P`), Oncologist (`D`), AI Eligibility Matcher (`A`), and Trial Sponsor/IRB (`S`)—using exact Integrated Information Theory 4.0 (`pyphi.new_big_phi.sia()`) across `148` unique networks and `24,914` exact `sia` evaluations. We swept automated pre-screening weight `a` from `0` to `1`, investigator waiver weight `w` from `0` to `1`, and three decision rules: strict conjunction (`AND`), discrepancy-sensitive adjudication (`XOR`), and linear majority averaging (`MAJ`).

## What happened

1. **Automation expels patient and physician abruptly, not gradually.** Without an investigator waiver (`w = 0`), the clinical dyad `{P, D}` holds `100.0%` (`16/16` states) of maximal complexes at `a = 0.0` and `a = 0.25`. At `a = 0.50`, the winning complex snaps completely to the algorithmic-protocol dyad `{A, S}` (`16/16`, `100.0%`), pushing both Patient `P` and Oncologist `D` to `0.0%` across all three rules.

2. **An appeal channel brings the patient and doctor back—but splits by decision rule.** Under full pre-screening plus full investigator waiver (`a = 1.0, w = 1.0, eps = 0.05`), both `P` and `D` recover above `50%` under every rule: `100.0%` under `XOR`, `75.0%` under `AND` (across `10` positive-`Phi` states), and `62.5%` under `MAJ`.

3. **Only discrepancy-sensitive review integrates all four parties.** Under `XOR`, the full four-party system `{P, D, A, S}` uniquely wins `16/16` (`100.0%`) states with `mean Phi_4 = 1.508465` bits. Under `AND` (`0.067970` bits) and `MAJ` (`0.020984` bits), the four-party complex wins **`0/16` (`0.0%`)** states. Instead, the waiver rescues the patient and physician by forming a three-party human-sponsor loop `{P, D, S}` (`7/16` under `AND`, `10/16` under `MAJ`) that bypasses the AI matcher `A`, competing against `{A, S}` (`2/16` under `AND`, `6/16` under `MAJ`).

4. **Rule ordering and noise decay hold cleanly.** Across the full 75-cell main grid, mean whole-system `Phi_4` orders `XOR (0.105181) > AND (0.012314) > MAJ (0.007490)` bits. All `12/12` anchor noise curves decay monotonically to `0.0` at `eps = 0.50`, and all three controls (null network, node relabeling, and `eps = 0.50` collapse) pass.

## Why it matters for AI governance

Adding an "appeal to the sponsor" workflow is not automatically human-AI integration. When institutional gates rely on conjunctive checkboxes (`AND`) or blended averages (`MAJ`), appeals work by carving out a parallel human channel (`{P, D, S}`) that routes around the model rather than binding patient, clinician, AI, and sponsor into a single accountable unit. Genuine four-party integration requires adjudication rules that actively respond to disagreement between clinical judgment and algorithmic screening.

## Upstream PyPhi 4.0 audit

Running this study also reproduced `9/10` read-only upstream PyPhi 4.0 issues (logged in `results/pyphi_audit.json` with exact `file:line` references, with all `77` PyPhi files verified untouched on disk), including `2,601` negative raw `sia.phi` calls (min `-1.808289` bits), `sbn2sbs -> sbs2sbn` drift mutating `75/75` networks in `infer_cm()` (`571` false edges), a `12.81x` `cm=None` slowdown, `42/2,112` raw relabeling asymmetries up to `0.433332` bits, `NullPhiStructure` missing `.node_indices`, and `_cut_matrices(4, symmetric=True)` returning `32/63` asymmetric matrices.
