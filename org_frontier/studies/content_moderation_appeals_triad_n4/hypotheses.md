# Hypotheses: Automated Content Moderation & Adversarial Evasion (`n = 4`)

**Study:** `org_frontier/studies/content_moderation_appeals_triad_n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (pinned at commit `b78d0e342`, `PRECISION = 13`, stub `graphillion`)

## 1. System Model

We model a 4-node content-moderation system with binary nodes `(0: C, 1: M, 2: A, 3: R)`:
- **`C` (Creator)**: Posts content that may or may not violate policy (`C = 1`: violating post).
- **`M` (Automated Classifier/Moderator)**: Flags/removes the creator's post (`M = 1`: removed).
- **`A` (Audience)**: Engages with or contests what remains visible (`A = 1`: engaged/contesting).
- **`R` (Policy / Human Escalation Board)**: Reviews appeals and sets the enforcement stance (`R = 1`: strict enforcement).

### Parameters
1. **Classifier asymmetry `asym ∈ {-0.4, -0.2, 0.0, +0.2, +0.4}`**:
   - `asym > 0` (**strict over-blocking**): false-positive rate `α = asym`, false-negative rate `β = 0`.
   - `asym < 0` (**permissive under-blocking**): false-negative rate `β = -asym`, false-positive rate `α = 0`.
   - `asym = 0`: symmetric, error-free classifier before noise.
2. **Adversarial creator evasion / adaptation strength `e ∈ {0.0, 0.25, 0.5, 0.75, 1.0}`**: weight with which the creator adapts its next post to the classifier's last decision (and to the board's stance) instead of responding to audience uptake and board reinstatement.
3. **Escalation rule `r ∈ {AND, XOR, MAJ}`** used by the board `R`:
   - `AND` (conjunctive escalation: appeal proceeds only if the post was removed *and* the audience contests): `R' = M ∧ A`.
   - `XOR` (disagreement escalation: appeal proceeds when removal and audience contest disagree): `R' = M ⊕ A`.
   - `MAJ` (majority escalation over creator violation, removal, and audience contest): `R' = 1[C + M + A ≥ 2]`.
4. **Operational noise `ε = 0.05`**: applied symmetrically to each node's clean update probability `p_i` via `p_i^noisy = (1 - ε) p_i + ε (1 - p_i)`.

### Node Transition Equations (before noise `ε`)
- **Classifier `M`**: `p_M = α + (1 - α - β) · C`, with `(α, β) = (max(asym, 0), max(-asym, 0))`.
- **Audience `A`**: `p_A = C · (1 - M)` (the audience engages with a violating post only if it was not removed).
- **Board `R`**: `p_R = f_r(C, M, A)` as above.
- **Creator `C`**:
  ```
  p_C = (1 - e) · A · (1 - R) + e · (1 - M) · (1 - R)
  ```
  *(Non-evasive creators repost the violating content when the audience engaged and the board did not uphold enforcement; evasive creators adapt to slip past the classifier, posting the violating form when the last post was not removed, again only if the board did not uphold enforcement.)*

### Phase-Space Grid
- **Main grid**: `asym ∈ {-0.4, -0.2, 0.0, +0.2, +0.4}` (5) × `e ∈ {0.0, 0.25, 0.5, 0.75, 1.0}` (5) × 3 rules (`AND, XOR, MAJ`) = **75 cells**.
- For every cell we compute exact IIT-4.0 `sia(subsystem).phi` across all **16 states** and all **11 non-trivial subsets** (`|S| ≥ 2`), tracking `Φ_4(CMAR)`, the arms-race triad `Φ_3({C, M, A})`, maximal-complex winners (`top_ties`, unique winner), and `R` inclusion among the maximal complex(es) across positive-`Φ` states.

---

## 2. Explicit Controls

- **C1 (Decoupled Board `R`):** Replacing `p_R = 0.5` and removing `R` from the creator's inputs (baseline `A·(1-R)` → `A`, evasion `(1-M)·(1-R)` → `(1-M)`) at `(asym = 0, e = 0.5)` fully decouples `R`. Across all 3 rules, `Φ_4(CMAR) ≤ 0` on all 16 states and `R` has `0.0%` maximal-complex inclusion.
- **C2 (Symmetric `asym = 0` Baseline):** At `asym = 0`, the classifier is error-free before noise (`p_M = ε + (1 - 2ε) C`), and the cell is computed twice; all `Φ_4` and `Φ_3({C,M,A})` values across 16 states reproduce exactly (max difference `= 0`) for all 3 rules, and `R` has out-degree `≥ 1` at `e = 0`.
- **C3 (Node-Relabeling Invariance on Positive States):** Relabeling `(C, M, A, R) → (A, R, C, M)` at `(asym = 0, e = 0.5)` preserves all positive `Φ_4(CMAR)` values across all 16 states to within `1e-12` for all 3 rules.

---

## 3. Pre-Registered Falsifiable Hypotheses

- **H1 (Evasion Expels the Escalation Board):** At `asym = 0`, increasing `e` from `0.0` to `1.0` monotonically non-increases `R`'s maximal-complex inclusion rate, and at `e = 1.0` `R` inclusion is `0.0%` in all 3 rules.

- **H2 (Arms-Race Triad Lock-In):** At `e = 1.0`, the arms-race triad `{C, M, A}` is the unique maximal complex on `≥ 50%` of positive-`Φ` states in all 3 rules, for every `asym`.

- **H3 (Over-Blocking vs. Under-Blocking Asymmetry):** Over-blocking and under-blocking are not mirror images: at `e = 0.5`, mean clamped `Φ_4` (mean of `max(0, Φ_4)` over 16 states) differs between `asym = +0.4` and `asym = -0.4` by at least `20%` of the larger value in at least 2 of 3 rules, and over-blocking yields the lower value in those rules.

- **H4 (Disagreement Escalation `XOR` Keeps the Board In):** At `(asym = 0, e = 0.5)`, `R` inclusion under `XOR` is strictly higher than under `AND`.

- **H5 (Intermediate Evasion Maximizes 4-Node Integration):** At `asym = 0`, `max_s Φ_4(e = 0.5) > max_s Φ_4(e = 0.0)` and `max_s Φ_4(e = 0.5) > max_s Φ_4(e = 1.0)` in all 3 rules.

- **H6 (PyPhi 4.0 Upstream Audit):** Running the study surfaces at least **2** distinct, verifiable PyPhi 4.0 upstream issues (bugs, edge cases, bottlenecks, numerical or tie-breaking quirks, or API friction), each logged with exact file/line references in `results/pyphi_audit.json`.
