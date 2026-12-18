# Pre-Registered Hypotheses: Pure Feedforward Pipeline vs. Closed Global & Local Recurrent Loops (n = 4)

**Study path:** `org_frontier/studies/feedforward_vs_recurrent_loop_n4/`  
**Branch:** `study/dec18-feedforward-vs-recurrent-n4`  
**Date:** 2026-12-18  
**Status:** Pre-registered before running any PyPhi computation (Commit 1).

---

## 1. Research Question

IIT 4.0 holds that integration requires recurrence: a strictly feedforward system has `Phi = 0`, and only closed loops can form an integrated complex. In a human–algorithm pipeline — an **Input Sensor `I`** feeds an **Algorithm `A`**, which feeds a **Human Reviewer `H`**, which produces an **Outcome `O`** — two different loops can close the pipeline:

1. a **global closing feedback edge `O → I`** (the outcome feeds back into the next input, e.g. outcome-driven re-sensing, logged outputs reused as features), with strength `fb`; and
2. a **local internal feedback edge `H → A`** (the human reviewer's judgement feeds back into the algorithm, e.g. reviewer corrections retraining or overriding the model), with strength `sc`.

Does the IIT 4.0 feedforward theorem hold exactly in PyPhi 4.0 for this 4-stage pipeline? When only the local loop is closed, is integration confined to the `{A, H}` reviewer–algorithm dyad? Where is the phase transition as the global loop turns on, and does adding the local loop on top of a closed global loop strengthen or break 4-node integration?

---

## 2. Exact Causal Model

Nodes in canonical order: `(I, A, H, O) = (0, 1, 2, 3)`

- **`I` (Input Sensor):** exogenous when `fb = 0` (its next state is unbiased, `P = 0.5`, independent of every node, so it has no incoming edge); receives the global feedback `O → I` with weight `fb`.
- **`A` (Algorithm):** reads `I` (pipeline edge `I → A`) and, with weight `sc`, the local feedback `H → A`.
- **`H` (Human Reviewer):** reads `A` (pipeline edge `A → H`) and `I` (skip-forward link `I → H`).
- **`O` (Outcome):** reads `H` (pipeline edge `H → O`) and `A` (skip-forward link `A → O`).

### Parameters
- Global closing feedback `O → I`: `fb in {0.0, 0.25, 0.50, 0.75, 1.0}`
- Local internal feedback `H → A`: `sc in {0.0, 0.50, 1.0}`
- Gate rule: `rule in {AND, XOR, MAJ}`
- Bit-flip noise: `eps = 0.05` on the 45-cell main grid (`5 x 3 x 3`), plus noise sweep `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` on 4 corners `(fb, sc) in {(0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0)}` x 3 rules = 12 curves (60 additional unique networks; **105 unique 4-node networks** total).

### Gate Definitions (two inputs)
- `AND(x, y) = x & y`
- `XOR(x, y) = x ^ y`
- `MAJ(x, y) = x | y` (the 2-input majority with ties broken toward 1, i.e. inclusive OR; no self-loops are introduced, so `MAJ` stays feedforward when `fb = sc = 0`).

### Exact Node Transition Equations
For each binary state `(I, A, H, O) in {0, 1}^4`, define deterministic base probabilities `p_X^det`:

- `p_I^det = (1 - fb) * 0.5 + fb * O`
- `p_A^det = (1 - sc) * I + sc * rule(I, H)`
- `p_H^det = rule(A, I)`
- `p_O^det = rule(H, A)`

Bit-flip noise `eps` is applied symmetrically to every node:
```
P(X(t+1) = 1 | I, A, H, O) = (1 - 2 * eps) * p_X^det + eps
```

### Exact Structural Connectivity Matrix (`cm`, `cm[i, j] = 1` iff node `i` sends to node `j`)
- `I` receives from: `O` (iff `fb > 0`).
- `A` receives from: `I` (always); `H` (iff `sc > 0`).
- `H` receives from: `A`, `I` (always).
- `O` receives from: `H`, `A` (always).
- No self-loops for any rule. At `(fb = 0, sc = 0)` the graph is the DAG `I → A → H → O` + `I → H` + `A → O`.

### IIT 4.0 Measurement Protocol
For every network and every binary state `x in {0, 1}^4` (16 states), evaluate exact IIT 4.0 `pyphi.new_big_phi.sia(Subsystem(net, state, subset))` across all **11 multi-node subsets** (6 pairs, 4 triads, 1 full 4-node system).
- Raw `sia.phi` is recorded as returned by PyPhi 4.0 (negative values are logged as an upstream defect).
- Clamped integrated information is `phi_clamped = max(0.0, float(sia.phi))`.
- A state is **positive-`Phi`** if at least one multi-node subset has `phi_clamped > 1e-12`. The **winning complex** in a state is the subset(s) attaining the maximum `phi_clamped`; ties split inclusion weight equally.
- `StateUnreachableError` is recorded as `phi = 0` and counted.

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Feedforward theorem):** At the pure feedforward pipeline `(fb = 0.0, sc = 0.0, eps = 0.05)`, clamped `Phi = 0.000000` (`<= 1e-12`) for **every** multi-node subset and **every** state, for all three rules `AND`, `XOR`, `MAJ` (528 `sia()` calls).
- **H2 (Local recurrence confines the complex to `{A, H}`):** At `(fb = 0.0, sc = 1.0, eps = 0.05)`, the dyad `{A, H}` is the unique winning complex on `100%` of positive-`Phi` states, with `I` and `O` inclusion both `0.0%` and `mean clamped Phi_4 = 0.000000`, for all three rules.
- **H3 (Global-recurrence phase transition):** At `sc = 0.0`, `eps = 0.05`: (a) `mean clamped Phi_4 = 0.000000` at `fb = 0.0` for all rules; (b) the transition is graded — `mean clamped Phi_4` is monotonically non-decreasing in `fb` over `{0.0, 0.25, 0.50, 0.75, 1.0}` for all rules; (c) at full global closure `(fb = 1.0, sc = 0.0)`, the full 4-node system `{I, A, H, O}` is the unique winning complex on `>= 50%` of positive-`Phi` states under `XOR`, with `mean clamped Phi_4 > 0`.
- **H4 (Global-only vs. global + local recurrence):** Adding full local feedback on top of full global closure lowers 4-node integration: under `XOR`, `mean clamped Phi_4(fb = 1.0, sc = 1.0) < mean clamped Phi_4(fb = 1.0, sc = 0.0)`. Across the 45-cell main grid, grand-mean `mean clamped Phi_4` strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic noise decay):** Across all 12 `(corner, rule)` noise curves (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), `mean winning clamped Phi` and `mean clamped Phi_4` are monotonically non-increasing (within `1e-9`) from `eps = 0.0` to `0.50`, reaching `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 upstream software-engineering audit):** The study and its PyPhi 4.0 audit harness reproduce `>= 7` distinct upstream PyPhi 4.0 defects (pinned `b78d0e342`) with exact `file:line` references, while all 77 `site-packages/pyphi/**/*.py` files remain unmodified.

---

## 4. Pre-Registered Controls (C1–C3)

- **C1 (Pure-feedforward & `eps = 0.50` exact zero-`Phi` check):**
  - Pure feedforward `(fb = 0.0, sc = 0.0, eps = 0.05)`, all 3 rules: `max clamped Phi <= 1e-12` over all 11 subsets x 16 states.
  - All 12 `(corner, rule)` networks at `eps = 0.50`: `max clamped Phi <= 1e-12`.
- **C2 (Node-relabeling invariance):** Reverse node order `(I, A, H, O) -> (O, H, A, I)` on 4 networks (`(fb = 1.0, sc = 0.0)` for `AND`, `XOR`, `MAJ`, and `(0.5, 0.5, XOR)`) across all 11 subsets x 16 states (704 paired `sia()` comparisons). PASS iff `0` clamped asymmetries; raw asymmetries are reported as a PyPhi defect.
- **C3 (TPM integrity & PyPhi immutability):** All network TPMs have shape `(16, 4)` with probabilities in `[0, 1]`; combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files is unchanged before and after execution (baseline `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).
