# Pre-Registered Hypotheses: Algorithmic Fisheries Quota Enforcement & Satellite Vessel-Monitoring Governance (n = 5)

**Study directory:** `org_frontier/studies/algorithmic_fisheries_quota_enforcement_n5/`  
**Branch:** `study/dec18-fisheries-quota-n5`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 whole-system `pyphi.new_big_phi.sia()` (pinned PyPhi 4.0 `b78d0e342`, explicit sparse `cm`, untouched `site-packages/pyphi/`).

---

## 1. System Definition (n = 5)

We model a 5-node maritime fisheries quota governance system with binary states `s = (F, I, A, P, C) ∈ {0, 1}^5`:

| Index | Label | Actor / Component | Operational Role |
|---:|:---:|---|---|
| 0 | `F` | Small-Scale Fisher | Coastal/artisanal fisher deciding harvest/reporting under quota pressure |
| 1 | `I` | Industrial Fleet | Commercial vessel fleet equipped with AIS/VMS transponders and quota allocations |
| 2 | `A` | Satellite/AI Vessel-Monitoring Engine | Automated VMS/SAR anomaly detection and algorithmic quota-enforcement engine |
| 3 | `P` | Port Inspector | Dockside enforcement officer executing landing inspections, holds, and citations |
| 4 | `C` | Regional Fisheries Council | Co-management governance body (fishers, scientists, regulators) setting quota rules and overrides |

### Parameterized Regime Mechanisms

Let `a ∈ [0, 1]` denote **Satellite/AI VMS automation weight**, `g ∈ [0, 1]` denote **Regional Council co-management override weight**, `eps ∈ [0, 0.5]` denote symmetric channel noise, and `R ∈ {AND, XOR, MAJ}` denote the multi-input integration rule:
- **1 active input `x`:** `R(x) = x` (identical noisy relay across `AND`, `XOR`, `MAJ`).
- **2 active inputs `(x, y)`:** `AND(x, y) = x & y`, `XOR(x, y) = x ^ y`, `MAJ(x, y; self) = 1 if (x + y + self) >= 2 else 0` (self-state tie-breaker).
- **3 active inputs `(x, y, z)`:** `AND(x, y, z) = x & y & z`, `XOR(x, y, z) = x ^ y ^ z`, `MAJ(x, y, z) = 1 if (x + y + z) >= 2 else 0` (exact odd-input majority).

The four corner deterministic mechanisms `f^{(a, g)}(s)` are:

1. **`(a = 0.0, g = 0.0)` — Manual Dockside Enforcement (`{F, I, P}` triad):**
   - `F <- R(I, P)`, `I <- R(F, P)`, `P <- R(F, I)`, `A <- A`, `C <- C`.
2. **`(a = 1.0, g = 0.0)` — Full Satellite/AI VMS Automation without Council Override (`{A, P}` enforcement dyad):**
   - `F <- P` (one-way dockside lockout), `I <- A` (one-way VMS alert), `A <- P`, `P <- A`, `C <- C`.
3. **`(a = 0.0, g = 1.0)` — Manual Co-Management (`{F, I, P, C}` 4-node human governance):**
   - `F <- R(P, C)`, `I <- R(F, C)`, `P <- R(I, C)`, `C <- R(F, I, P)`, `A <- A`.
4. **`(a = 1.0, g = 1.0)` — Full Satellite/AI VMS + Co-Management Council Override (`{F, I, A, P, C}` 5-node governance):**
   - `F <- R(P, C)`, `I <- R(F, A)`, `A <- R(I, P, C)`, `P <- R(F, A)`, `C <- R(F, I, P)`.

For any `(a, g, eps)`, each node's transition probability `P(node_i(t+1) = 1 | s)` is the bilinear convex mixture of the four noisy corner outputs (`noisy(b, eps) = 1 - eps` if `b = 1` else `eps`). The explicit sparse connectivity matrix `cm` is derived analytically from the TPM (`cm[j, i] = 1` iff flipping node `j` changes `p_i(s)` by `> 1e-12` for at least one state `s`).

### Experimental Grid (63 Unique `n = 5` Networks)

- **Main regime grid (27 networks):** `a ∈ {0.0, 0.5, 1.0}` × `g ∈ {0.0, 0.5, 1.0}` × `R ∈ {AND, XOR, MAJ}` at `eps = 0.05`. All 32 global states × all 26 multi-node subsystems evaluated via exact `pyphi.new_big_phi.sia()`.
- **Noise sweep (30 additional networks):** `(a = 1.0, g = 0.0)` and `(a = 1.0, g = 1.0)` across `R ∈ {AND, XOR, MAJ}` and `eps ∈ {0.0, 0.01, 0.15, 0.30, 0.50}` (combined with `eps = 0.05` from the main grid to form 6 complete 6-point noise curves).
- **Deterministic manual corners (6 additional networks):** `(a = 0.0, g = 0.0)` and `(a = 0.0, g = 1.0)` at `eps = 0.0` across `R ∈ {AND, XOR, MAJ}` (all reachable states evaluated; unreachable states logged).

For every evaluated reachable state, we record raw `sia.phi`, clamped `Φ = max(0.0, sia.phi)`, and the maximal-complex set `argmax_{S, |S| >= 2} Φ(S)` (when `max Φ > 1e-12`, tracking both unique wins and ties within `1e-12`).

---

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Automation Expulsion):** At `(a = 1.0, g = 0.0, eps = 0.05)`, the automated enforcement dyad `{A, P}` is the unique maximal complex on **100.0% (32/32)** of global states across all three rules (`AND`, `XOR`, `MAJ`), expelling `F`, `I`, and `C` to **0.0%** maximal-complex inclusion and yielding `mean Φ_5 = 0.000000` bits.
- **H2 (Co-Management Council Recovery):** At `(a = 1.0, g = 1.0, eps = 0.05)`, restoring full Regional Council co-management override recovers Small-Scale Fisher `F`, Industrial Fleet `I`, and Regional Council `C` each to **`>= 50.0%`** maximal-complex inclusion (over positive-`Φ` states) across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Full 5-Node Integration Rule Separation):** At `(a = 1.0, g = 1.0, eps = 0.05)`, the full 5-node governance complex `{F, I, A, P, C}` wins uniquely on **`>= 50.0%`** of positive-`Φ` states under `XOR`, while `AND` and `MAJ` fracture into smaller sub-complexes (**`< 50.0%`** unique 5-node wins) and have strictly lower mean clamped `Φ_5` than `XOR`.
- **H4 (Global Rule Ordering & Manual Containment):** Across the 27-cell main grid (`eps = 0.05`), mean clamped 5-node integration `Φ_5` strictly orders **`XOR > AND > MAJ`**; and at `(a = 0.0, g = 0.0, eps = 0.05)`, `A` and `C` have **0.0%** maximal-complex inclusion across all three rules.
- **H5 (Monotonic Noise Decay):** Across all 6 noise curves (`(1.0, 0.0)` and `(1.0, 1.0)` × `{AND, XOR, MAJ}`, `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), mean maximal-complex `Φ` decays monotonically (non-increasing within `1e-9` bits) to `0.000000` bits at `eps = 0.50`, with no noise-induced stochastic resonance peak.
- **H6 (PyPhi 4.0 `n = 5` Upstream Audit):** Running the `n = 5` fisheries sweep and targeted diagnostic probes against untouched pinned PyPhi 4.0 (`b78d0e342`) reproduces **at least 6 distinct upstream PyPhi 4.0 defects** with exact `file:line` provenance, including:
  1. Negative raw `sia.phi` values (`< 0.0`) from `MapReduce` `utils.is_falsy` short-circuiting (`pyphi/new_big_phi/__init__.py`).
  2. Exact `n = 5` node-reversal (`(0,1,2,3,4) -> (4,3,2,1,0)`) raw `sia.phi` asymmetries under `C2`.
  3. Unreachable dead-code branch `if partitions == "GENERAL":` nested inside `if partitions is None:` (`pyphi/new_big_phi/__init__.py:354-356`).
  4. `sbn2sbs -> sbs2sbn` floating-point round-trip drift (`~1e-16`) mutating `ExplicitTPM.infer_cm()` on `n = 5` fisheries networks (`pyphi/tpm.py:478`).
  5. Severe runtime slowdown (`>= 5×`) when passing `cm=None` vs explicit sparse `cm` on a sparse `n = 5` fisheries network.
  6. Additional core defects: `_cut_matrices(5, symmetric=True)` asymmetry (`pyphi/partition.py:721`), `StateUnreachableError` pickle message doubling (`pyphi/exceptions.py:13-19`), `ExplicitTPM.conditionally_independent()` crash (`pyphi/tpm.py:329`), and `NullPhiStructure` missing `.node_indices`.

---

## 3. Controls (C1–C3)

- **C1 (Decoupled Null):** A 5-node decoupled network (`p_i(s) = noisy(s_i, eps = 0.05)`, `cm = I_5`) must yield `max Φ = 0.000000` bits across all 26 multi-node subsystems on all 32 states (0 multi-node complexes).
- **C2 (Exact `n = 5` Node-Relabeling Invariance):** Reversing node indices `(0, 1, 2, 3, 4) -> (4, 3, 2, 1, 0)` on `(1.0, 1.0, eps = 0.05)` for `AND`, `XOR`, and `MAJ` must satisfy exact TPM isomorphism (`max |ΔTPM| = 0.0`). We check both clamped `max(0, Φ)` and raw `sia.phi` invariance across all 26 subsystems × 32 states (reporting any raw or clamped symmetry breaks transparently in `FINDINGS.md` and `results/pyphi_audit.json`).
- **C3 (Maximum-Noise Collapse):** At `eps = 0.50`, all evaluated networks must yield `max Φ = 0.000000` bits across all 26 multi-node subsystems and all 32 states.
- **Integrity Control:** Compute combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files before and after all runs; require exact match (0 files modified on disk).
