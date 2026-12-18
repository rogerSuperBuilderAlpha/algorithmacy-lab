# tie_rule_rescore — hypotheses

Does the tie rule of PyPhi (normalized φ values within 1e-13 count as ties, and among the tied cuts the larger φ is preferred) change any scored minimum-over-cuts result of the other onset studies? Follow-up to #1510, where the scoring script compared plain floats and picked a different cut from PyPhi in 7 below-onset evaluations. This study re-scores with PyPhi's own comparison and reports the true minimum over all cuts next to `sia`. It does not study the early stop of `sia`; where `sia` differs from the true minimum, the difference is reported as a number only.
Committed before any code of this study and before any new Φ was computed.

**What was read before this commit (disclosed).** The stored result files of #1510 (`onset_all_cuts/results/exploratory_pyphi_key.json`, which already holds the PyPhi-key all-cuts minimum of its 198 evaluations), #1500 (`dummy_min_cut/fresh_sets.json`, `results/exploratory_allcuts.json`), #1495, #1502 and #1506 (their `results/results.json` and the `cutpt` code of #1506). No PyPhi run was made for this study. Copies of these files are kept in `src/` for provenance.

## Definitions

For a system, every cut of PyPhi's `SET_UNI/BI` list is evaluated (`evaluate_partition`).
- **Φ_sia** — the Φ returned by `new_big_phi.sia`.
- **Φ_plain** — φ of the cut with the smallest plain tuple (normalized φ, −φ) over all cuts (plain float comparison; the rule used by the scoring scripts of #1500 and #1510).
- **Φ_key** — the same over all cuts, but with PyPhi's comparison: keys are compared as `PyPhiFloat` (equal when `math.isclose` holds with relative and absolute tolerance 1e-13), ties go to the larger φ, and the first such cut in list order is returned. This is what `sia` would report if it evaluated every cut.
- **Tie issue** — Φ_plain differs from Φ_key by more than 1e-9. It happens when cuts tied on normalized φ (within 1e-13) have different φ.

## Sets (state as named)

1. **S0 — #1510 (state 0…0, 55 non-dummy tables, 198 evaluations).** Re-analysis of the stored file only; nothing recomputed.
2. **D — dummy tables of #1500, set E:** 12 tables (4 voters, one dummy), 4 states (0…0, 10…0, 01…1, 11…1), η = 0.45; the dummy table T (connectivity short circuit forced off, as in #1500) and its dummy-deleted table R: 96 systems, each scanned over all cuts. Sets R and F of #1500 are not re-run (compute).
3. **O — other states of #1495:** the 8 rules with n ≤ 4 (1of2, 1of3, 1of4, 2of4, w211q2, w2111q2, w3211q2, w3211q3), states A = 1…1, B = (1, 0…0), C = (0, 1…1), at the 5 η values of #1495 (η\*−5e-6, η\*+5e-6, 0.15, 0.25, 0.45): 120 systems.
4. **N — noisy-voter states of #1506:** its 302 cut-check points (248 disagreeing-state and 54 agreeing-state points; n ≤ 4; ε = 1e-6, 0.05, 0.25, 0.4).
5. **#1502 (disagreeing states at ε = 0):** PyPhi refuses these states (`StateUnreachableError`, 564 of 564), so there is no PyPhi minimum to re-score without the labelled patch of #1502. **Not re-scored**; reported as not feasible.

Total new scans: 96 + 120 + 302 = 518 systems, `--jobs 2`.

## Hypotheses

PyPhi `1.2.1.dev1470+gb78d0e342`, `/workspace/obgs-venv`, stub `graphillion` (disclosed in FINDINGS), tolerance 1e-9.

- **H1 (S0, #1510).** In the stored file, Φ_key = Φ_sia in 198 of 198; Φ_plain differs from Φ_key in exactly 7, all below the onset and all in the 1-of-n tables; ties on the minimum normalized φ occur only below the onset (38 of 66 below, 0 of 132 above). *Predicted: as stated (a re-reading of stored numbers, so a check of the file, not a new measurement).*
- **H2 (D, dummy tables).** (a) In all 96 systems Φ_key = Φ_plain (the tie issue does not occur), so #1500's post-hoc statement "min over all cuts of T = min(0, min over all cuts of R)" is unchanged: 48 of 48 (table, state) pairs. (b) Where Φ_sia > 0, Φ_key = Φ_sia. *Predicted: (a) holds; (b) holds.*
- **H3 (O, other states).** (a) Φ_key = Φ_sia at every point where Φ_sia > 0. (b) The tie issue (Φ_plain ≠ Φ_key) occurs at no more than 10% of the 120 points, and only where Φ_key > 0. *Predicted: both hold.*
- **H4 (N, noisy-voter states).** #1506 computed its true minimum as: smallest normalized φ, all cuts within 1e-12 of it tied, then the largest φ. Predicted: Φ_key equals the stored `phi_true` of #1506 in 302 of 302 points, and the tie issue changes no stored value.
- **H5 (reporting).** For every scanned system, Φ_key and Φ_sia are both reported; the count of systems where they differ is reported per set, without analysis of why.
- **Overall:** SUPPORTED if H1–H4 hold.

## Where the predictions might fail (noted in advance)

1. Dummy tables have zero-φ cuts, and ties between a zero cut and others are possible; a tie between cuts with different φ below or at zero would change Φ_plain.
2. Other states A and C have positive Φ and, by #1490, ties among weakest cuts below the onset at state 0…0; the same ties may exist at A, B and C.
3. #1506's tolerance 1e-12 (absolute, on normalized φ) is wider than PyPhi's 1e-13; two cuts whose normalized φ differ by between 1e-13 and 1e-12 would be tied for #1506 and not for PyPhi.
4. #1502 cannot be re-scored without its patch.

Venv `/workspace/obgs-venv/bin/python`, `--jobs 2`, every scan cached.
