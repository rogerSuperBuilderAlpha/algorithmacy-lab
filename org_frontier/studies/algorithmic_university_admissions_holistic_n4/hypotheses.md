# Pre-Registered Hypotheses: Algorithmic University Admissions & Holistic Review Triad (n = 4)

- **Study directory:** `org_frontier/studies/algorithmic_university_admissions_holistic_n4/`
- **Date:** 2026-12-18
- **Status:** Pre-registered prior to running any PyPhi code
- **Environment:** `/workspace/obgs-venv/bin/python`, pinned PyPhi `b78d0e342` (pre-run SHA-256 across 77 `site-packages/pyphi/**/*.py` files: `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471`).

## 1. System Architecture (n = 4)

We model a 4-node binary (`{0, 1}`) university admissions and holistic review system:
- `0: S` — **Applicant** (portfolio / holistic context signal)
- `1: O` — **Admissions Officer** (first-reader dossier evaluation)
- `2: A` — **Automated Application Scorer** (ML rubric / GPA-test predictor)
- `3: F` — **Faculty Committee** (holistic review, pull-up overrides, rubric calibration)

### Parameters
- `a in {0.0, 0.25, 0.5, 0.75, 1.0}` — **Automated filtering weight**
- `h in {0.0, 0.25, 0.5, 0.75, 1.0}` — **Holistic committee pull-up weight**
- `rule in {AND, XOR, MAJ}` — **Combinatorial aggregation rule** for two incoming signals `(x, y)` with self-state `self`:
  - `AND(x, y, self) = 1` iff `x == 1 and y == 1`
  - `XOR(x, y, self) = 1` iff `x != y`
  - `MAJ(x, y, self) = 1` iff `x + y + self >= 2`
- `eps` — **Symmetric channel noise** (`P(X_i' = 1 | state) = (1 - eps) * p_i(state) + eps * (1 - p_i(state))`).

### Clean Bilinear Transition Functions `p_i(S, O, A, F)`
- `p_S = (1 - a)*(1 - h)*O + a*(1 - h)*S + (1 - a)*h*rule(O, F, S) + a*h*F`
- `p_O = (1 - a)*(1 - h)*S + a*(1 - h)*A + (1 - a)*h*rule(S, F, O) + a*h*rule(A, F, O)`
- `p_A = (1 - a)*A + a*(1 - h)*O + a*h*rule(O, S, A)`
- `p_F = (1 - h)*F + h*rule(S, O, F)`

Connectivity matrix `CM` is computed analytically from exact bit-flip dependence on the clean TPM (zero ghost edges).

## 2. Sweep Design

1. **Main grid (75 cells):** `a in {0.0, 0.25, 0.5, 0.75, 1.0}` × `h in {0.0, 0.25, 0.5, 0.75, 1.0}` × `rule in {AND, XOR, MAJ}` at `eps = 0.05`.
2. **Noise sweep (36 additional cells; 45 total with `eps = 0.05` overlap):** 3 key anchors `(1.0, 0.0)`, `(0.0, 1.0)`, `(1.0, 1.0)` × 3 rules × `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`.
3. **Deterministic corners (12 cells):** 4 corners `(0.0, 0.0)`, `(1.0, 0.0)`, `(0.0, 1.0)`, `(1.0, 1.0)` × 3 rules at `eps = 0.0`.
- **Total unique sweep cells:** `123` systems × `11` multi-node subsystems × `16` states = `21,648` exact `pyphi.new_big_phi.sia()` evaluations (plus controls and audit probes).

Clamped integrated information is `phi_clamped = max(0.0, float(sia.phi))` (raw negative `sia.phi` values are logged separately for the PyPhi 4.0 upstream audit). For each state with max clamped `Phi > 0`, winning complex(es) are the multi-node subsystem(s) achieving `max_phi` within `1e-9` (tie-breaking by exact set equality; unique wins require a single winner). Node inclusion is the fraction of positive-`Phi` states in which the node belongs to a winning complex (weighted equally across tied winners when ties occur).

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Algorithmic Lock-In Expels Applicant and Faculty Committee):** At `(a = 1.0, h = 0.0, eps = 0.05)`, the algorithmic dyad `{O, A}` uniquely wins `100.0%` (`16/16`) of states across all three rules (`AND`, `XOR`, `MAJ`), with `S` inclusion = `0.0%`, `F` inclusion = `0.0%`, and mean clamped `Phi_4 = 0.0` bits.
- **H2 (Full Holistic Pull-Up Restores Applicant and Faculty Committee Under Full Automation):** At `(a = 1.0, h = 1.0, eps = 0.05)`, both Applicant `S` and Faculty Committee `F` achieve `>= 50.0%` inclusion across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Pure Human Holistic Triad & Rule-Dependent 4-Node Integration):**
  - (a) At `(a = 0.0, h = 1.0, eps = 0.05)`, Automated Scorer `A` inclusion is `0.0%` across all three rules, and `{S, O, F}` uniquely wins `>= 80.0%` of positive-`Phi` states under `XOR`.
  - (b) At `(a = 1.0, h = 1.0, eps = 0.05)`, unique 4-node `{S, O, A, F}` wins under `XOR` are `>= 50.0%` and strictly exceed both `AND` and `MAJ`.
- **H4 (Strict Rule Ordering of Whole-System Integration):** Across the 75-cell main grid (`eps = 0.05`), mean clamped 4-node `Phi_4` strictly orders `XOR > AND > MAJ`, with `XOR / MAJ >= 3.0` (or `MAJ == 0` and `XOR > 0`).
- **H5 (Monotonic Noise Decay to Zero):** Across all 9 noise-sweep curves (`3 anchors × 3 rules`), mean clamped maximal-complex `Phi` decays monotonically (non-increasing within `1e-9`) across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` and equals `0.0` bits at `eps = 0.50`.
- **H6 (PyPhi 4.0 Upstream Audit Reproducibility):** Systematic probing during and after the experiment reproduces at least `6` distinct upstream PyPhi 4.0 (`b78d0e342`) issues/ergonomics defects logged in `results/pyphi_audit.json` with exact `file:line` references and minimal reproducers, while all 77 `site-packages/pyphi/**/*.py` files remain byte-for-byte unchanged on disk.

## 4. Controls (C1–C3)

- **C1 (Decoupled Null Control):** 4 independent noisy self-loops (`p_i = x_i`, `eps = 0.05`) produce exact `0.0` clamped `Phi` across all `176` subsystem-state evaluations.
- **C2 (Node-Relabeling Invariance Control):** Reversing node labels `(0,1,2,3) -> (3,2,1,0)` at `(a = 1.0, h = 1.0, eps = 0.05)` across `AND`, `XOR`, `MAJ` (`48` states × `11` subsystems) preserves clamped maximal-complex `Phi` within `1e-9` and equivariant winning complex sets; any raw `sia.phi` relabeling asymmetry or tie-break flip is logged as a PyPhi 4.0 defect.
- **C3 (Maximal-Noise Collapse Control):** At `eps = 0.50`, all 9 anchor × rule cells produce exact `0.0` clamped `Phi` across all `11 × 16 = 176` subsystem-state evaluations.
