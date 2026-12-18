# Hypotheses: Algorithmic Pretrial Risk Assessment, Judge, Defendant & Defense Counsel (`n = 4`)

**Study:** `org_frontier/studies/algorithmic_bail_pretrial_judicial_n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (pinned at commit `b78d0e342`, `PRECISION = 13`, stub `graphillion`)

Pre-registered before any experiment was run.

## 1. System Model

We model a 4-node pretrial decision system with binary nodes `(0: D, 1: C, 2: J, 3: R)`:
- **`D` (Defendant)**: Presents mitigating evidence / contests detention (`D = 1`: contesting).
- **`C` (Defense Counsel)**: Actively advocates and challenges the case against release (`C = 1`: challenging).
- **`J` (Judge)**: Makes the pretrial detention decision (`J = 1`: detention ordered).
- **`R` (Pretrial Risk Score)**: Algorithmic risk assessment (`R = 1`: high-risk flag). The score is partly a readout of the defendant's case and partly fed by prior judicial detention outcomes (institutional feedback, `J → R`).

### Parameters
1. **Judicial deference to the risk score `δ ∈ {0.0, 0.25, 0.5, 0.75, 1.0}`**: weight with which the judge rubber-stamps the score `R` instead of adjudicating the defendant's and counsel's submissions.
2. **Adversarial evidentiary contestation / score auditability `a ∈ {0.0, 0.25, 0.5, 0.75, 1.0}`**: weight that (i) opens `C ↔ R` score audit/challenge (counsel reads and contests the score; the score is revised when counsel challenges), (ii) opens `D ↔ J` direct hearing (the defendant responds to the judge's decision), and (iii) weakens rubber-stamping: the effective rubber-stamp weight is `δ (1 − a)`.
3. **Adjudication rule `r ∈ {AND, XOR, MAJ}`** used by a non-deferential judge:
   - `AND` (conjunctive detention: detain only if neither defendant nor counsel contests): `J_adj = (1 − D) ∧ (1 − C)`.
   - `XOR` (disagreement detention: detain when defendant and counsel disagree): `J_adj = D ⊕ C`.
   - `MAJ` (persistent majority over "defendant does not contest", "counsel does not contest", and the judge's own prior decision): `J_adj = 1[(1 − D) + (1 − C) + J ≥ 2]`.
4. **Operational noise `ε`** (default `ε = 0.05`; noise sweep `ε ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`): applied symmetrically to each node's clean update probability `p_i` via `p_i^noisy = (1 − ε) p_i + ε (1 − p_i)`.

### Node Transition Equations (before noise `ε`)
```
p_D = (1 − a) · C + a · J                                   (defendant follows counsel; under a direct hearing, responds to the judge)
p_C = (1 − a) · D + a · R                                   (counsel follows the defendant; under auditability, responds to the score)
p_R = 0.5 · [(1 − a) · D + a · D · (1 − C)] + 0.5 · J        (score reads defendant features, is revised by counsel challenge, and is fed by prior detention)
p_J = (1 − δ(1 − a)) · J_adj + δ(1 − a) · R                  (judge mixes adjudication and rubber-stamping of the score)
```

### Phase-Space Grids
- **Main grid**: `δ ∈ {0, 0.25, 0.5, 0.75, 1}` (5) × `a ∈ {0, 0.25, 0.5, 0.75, 1}` (5) × 3 rules = **75 cells** at `ε = 0.05`.
- **Noise sweep**: `ε ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` × 3 rules × 3 points `{(δ, a) = (1, 0), (0.5, 0.5), (1, 1)}` = **45 cells** (`ε = 0.05` cells reuse the main grid).
- For every cell we compute exact IIT-4.0 `sia(subsystem).phi` across all **16 states** and all **11 non-trivial subsets** (`|S| ≥ 2`), tracking `Φ_4`, the maximal-complex winners (unique winner or tie) among positive-system states (states where at least one subset has `Φ > 0`), and inclusion of each node (a node is included if it belongs to at least one maximal complex of that state).

---

## 2. Explicit Controls

- **C1 (`{D, C}`-decoupled rubber-stamp control):** At `(δ = 1, a = 0)`, set `p_D = p_C = 0.5` and `p_R = 0.5 · 0.5 + 0.5 · J` (no `D`/`C` input to `R`), so `D` and `C` are causally isolated. Across all 3 rules, `Φ_4 ≤ 0` on all 16 states and both `D` and `C` have `0.0%` maximal-complex inclusion, while `{J, R}` is the maximal complex on the positive states.
- **C2 (Node-relabeling invariance on untied positive states):** Relabeling `(D, C, J, R) → (J, R, D, C)` at `(δ = 0.5, a = 0.5)` preserves `Φ_4` within `1e-9` on every state with `Φ_4 > 0` whose system cause state is untied (no tied cause states reported by PyPhi). Tied positive states are reported separately.
- **C3 (High-noise collapse at `ε = 0.50`):** At `ε = 0.50` every node is an independent fair coin. Across all 3 rules and the 3 noise-sweep points, `Φ ≤ 0` for every subset on every state (0 positive-system states).

---

## 3. Pre-Registered Falsifiable Hypotheses

- **H1 (Full deference locks `{J, R}` and expels `{D, C}`):** At `(δ = 1, a = 0)`, `{J, R}` is the unique maximal complex on `≥ 50%` of positive-system states, and both `D` inclusion and `C` inclusion are `0.0%`, in all 3 rules.

- **H2 (Critical deference threshold `δ*`):** At `a = 0`, `D` inclusion is `≥ 50%` at `δ = 0` and strictly lower at `δ = 1`, and the smallest grid `δ` at which `D` inclusion first falls below `50%` lies strictly inside `(0, 1)`, in all 3 rules. That grid value is reported as `δ*`.

- **H3 (Auditability rescues `D` and `C` and restores `{D, C, J, R}`):** At `δ = 1`, raising `a` from `0` to `1` strictly increases both `D` inclusion and `C` inclusion in all 3 rules, and the unique-winner rate of the whole `{D, C, J, R}` at `(1, 1)` exceeds its rate at `(1, 0)` in all 3 rules and is `≥ 25%` in at least 2 of 3 rules.

- **H4 (Disagreement adjudication `XOR` integrates most):** At `(δ = 0.5, a = 0.5)`, mean clamped `Φ_4` (mean of `max(0, Φ_4)` over 16 states) under `XOR` is strictly greater than under both `AND` and `MAJ`.

- **H5 (Noise robustness):** At `(δ = 1, a = 0)`, `D` and `C` inclusion stay `0.0%` and the `{J, R}` unique-winner rate stays `≥ 50%` for every `ε ∈ {0.01, 0.05, 0.15, 0.30}`, in all 3 rules.

- **H6 (PyPhi 4.0 upstream audit):** Running the study surfaces at least **2** distinct, verifiable PyPhi 4.0 upstream issues (bugs, edge cases, bottlenecks, numerical or tie-breaking quirks, or API friction), each logged with exact file/line references in `results/pyphi_audit.json`.
