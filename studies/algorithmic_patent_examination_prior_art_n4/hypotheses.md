# Pre-Registered Hypotheses: AI-Assisted Patent Examination & Prior-Art Triad (n = 4)

**Study directory:** `studies/algorithmic_patent_examination_prior_art_n4/`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi (`b78d0e342`), `pyphi.new_big_phi.sia`, Python 3.13 (`/workspace/obgs-venv/bin/python`). Unused `graphillion` stub present in environment and not called by this study.  
**Pre-commitment status:** Committed alone prior to executing any PyPhi runs.

---

## 1. System Definition

We model an AI-assisted patent examination and administrative appeal system as a 4-node binary Markov network `X = (I, E, A, B)` with state space `{0, 1}^4` (16 states; `1` = advance/allow/substantively contest, `0` = reject/block/uphold rejection):

- **Node 0 — `I` (Inventor / Applicant):** files claims, submits technical arguments, and enters claim amendments or appeals.
- **Node 1 — `E` (Patent Examiner):** evaluates patentability, issues office actions, and weighs applicant arguments against AI prior-art flags and Board precedent.
- **Node 2 — `A` (AI Prior-Art Screener):** automated prior-art retrieval and novelty/obviousness screening engine.
- **Node 3 — `B` (Appeal Board):** administrative review body (PTAB-style) that reviews contested office actions and sets binding guidance.

### Control Parameters
- **`s ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` (AI screening deference):** extent to which the Examiner (`E`) and the AI Screener's institutional calibration (`A`) rely on the internal office-AI-Board loop rather than direct substantive engagement with the Inventor (`I`).
- **`r ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` (Applicant appeal / amendment channel):** extent to which the Inventor (`I`) receives binding office/Board feedback and can substantively enter the Appeal Board's decision rule.
- **Coordination rule `rule ∈ {AND, XOR, MAJ}`:**
  - `AND(u, v) = u & v` (conjunctive agreement required)
  - `XOR(u, v) = u ^ v` (adversarial/parity contrast)
  - `MAJ(u, v; self) = 1 if (u + v + self) >= 2 else 0` (3-input majority with self-persistence)
- **Channel noise `eps`:** symmetric binary flip noise `P(X_i^{t+1} = 1 | x^t) = (1 - eps) * p_i(x^t) + eps * (1 - p_i(x^t))`.

### Node Transition Probabilities (before noise `eps`)
- **`p_I(x)`:** `(1 - r) * x_I + r * g(x_E, x_B; self=x_I)`
- **`p_E(x)`:** `(1 - s) * g(x_I, x_B; self=x_E) + s * g(x_A, x_B; self=x_E)`
- **`p_A(x)`:** `(1 - s) * g(x_E, x_I; self=x_A) + s * g(x_E, x_B; self=x_A)`
- **`p_B(x)`:** `(1 - r) * g(x_E, x_A; self=x_B) + r * g(x_I, x_E; self=x_B)`

At the four architectural corners:
- `(s = 1.0, r = 0.0)`: `I` is causally decoupled (self-loop only); `{E, A, B}` forms a closed institutional triad.
- `(s = 0.0, r = 1.0)`: `A` is a pure downstream observer (no outgoing edges to `{I, E, B}`); `{I, E, B}` forms a closed human examination-and-appeal triad.
- `(s = 0.0, r = 0.0)`: `I` is a one-way exogenous source into `E` and `A` with no return channel.
- `(s = 1.0, r = 1.0)`: all four nodes `{I, E, A, B}` form a single strongly connected 4-node network.

The connectivity matrix `cm` is derived explicitly from exact structural dependence (`cm[src, dst] = 1` iff `p_dst` varies with `x_src`), eliminating ghost edges.

---

## 2. Experimental Sweep & Controls

1. **Main 5×5 grid (`eps = 0.05`):** `5 (s) × 5 (r) × 3 (rules) = 75` systems, evaluated across all 16 states and all 11 subsets of size `>= 2` (`13,200` exact `sia` calls).
2. **Noise sweep (`eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`):** evaluated at two anchor regimes — full-deference/full-appeal `(s = 1.0, r = 1.0)` and hybrid interior `(s = 0.50, r = 0.50)` — across all 3 rules (`30` cells; `24` non-overlapping with main grid).
3. **Deterministic anchors (`eps = 0.0`):** four corners `(s, r) ∈ {(0, 0), (1, 0), (0, 1), (1, 1)}` across all 3 rules (`12` cells).
4. **Controls:**
   - **C1 (Uniform noise null):** At `eps = 0.50`, `max |sia.phi| <= 1e-9` across all 11 subsets, 16 states, and 3 rules.
   - **C2 (Node-relabeling invariance):** Permuting node indices `(0, 1, 2, 3) -> (2, 0, 3, 1)` preserves `mean_phi4_clamped` and the sorted set of winning subset labels (within `1e-6`) on exact `sia()`.
   - **C3 (Deterministic TPM & CM exactness):** At `eps = 0.0` on all four corners, every TPM entry is strictly in `{0.0, 1.0}`, structural `cm` matches `infer_cm(tpm)` identically, and corner causal isolations (`I` at `(1,0)`, `A` at `(0,1)`) hold exactly.

---

## 3. Metrics & Scoring Definitions

- **Positive state:** state `x` with `max_{|S| >= 2} sia(S, x).phi > 1e-6`.
- **Winning subsets at a positive state `x`:** all `S` (`|S| >= 2`) within `1e-6` of `max_{|S'| >= 2} sia(S', x).phi`.
- **Unique winner:** `|winners(x)| == 1`.
- **Any-winner inclusion of node `u`:** fraction of positive states where `u` is in at least one winning subset.
- **Clamped 4-node integration (`mean_phi4_clamped`):** `mean_x max(0.0, sia({I, E, A, B}, x).phi)` over all 16 states.

---

## 4. Falsifiable Hypotheses (H1–H6)

- **H1 (Full AI deference without appeal excludes the Inventor and locks in `{E, A, B}`):**  
  At `(s = 1.0, r = 0.0, eps = 0.05)`, Inventor `I` has `0.0%` any-winner inclusion across all three rules (`AND`, `XOR`, `MAJ`), and `{E, A, B}` is the unique maximal complex on `>= 75%` of positive states for all three rules.

- **H2 (Zero AI deference with full appeal excludes the AI Screener and forms the human `{I, E, B}` triad):**  
  At `(s = 0.0, r = 1.0, eps = 0.05)`, AI Screener `A` has `0.0%` any-winner inclusion across all three rules, and `{I, E, B}` is the unique maximal complex on `>= 75%` of positive states for all three rules.

- **H3 (Full appeal under full AI deference restores Inventor inclusion but splits 4-node binding by rule):**  
  At `(s = 1.0, r = 1.0, eps = 0.05)`, Inventor `I` any-winner inclusion recovers to `>= 50%` across all three rules, at least one rule achieves `>= 50%` unique 4-node `{I, E, A, B}` wins, and `MAJ` remains below `25%` unique 4-node wins.

- **H4 (Rule ordering of 4-node integration across the main grid):**  
  Averaged across all 25 `(s, r)` cells at `eps = 0.05`, mean clamped `Φ_4` strictly orders `XOR > AND > MAJ`.

- **H5 (Monotonic noise decay of 4-node integration):**  
  Across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` at both `(s = 1.0, r = 1.0)` and `(s = 0.50, r = 0.50)`, `mean_phi4_clamped` is monotonically non-increasing (within `1e-6`) and reaches `0.0` at `eps = 0.50` for all three rules (6/6 curves).

- **H6 (PyPhi 4.0 upstream issue audit):**  
  Running this exact IIT 4.0 study and targeted diagnostic probes on unmodified pinned PyPhi (`b78d0e342`) will reproduce and document at least 6 distinct upstream PyPhi 4.0 issues (with exact `file:line` citations and minimal reproducers) in `results/pyphi_audit.json`.
