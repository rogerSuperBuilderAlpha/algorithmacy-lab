# Pre-Registered Hypotheses: Adversarial Channel Spoofing in a 4-Node Oversight Loop (`n = 4`)

**Study:** `org_frontier/studies/adversarial_channel_spoofing_n4/`  
**Branch:** `study/dec18-adversarial-spoofing-n4`  
**Date:** 2026-12-18  
**Status:** Pre-registered BEFORE any PyPhi execution (Commit 1).

---

## 1. Causal Topology & Exact Mathematical Specification

We model an AI-mediated 4-node organizational oversight loop with binary nodes `(H, A, S, O)` indexed `(0, 1, 2, 3)`:

- **`H` (Human overseer):** integrates own prior state, AI oversight report, and world outcome — base parents `(H, A, O)`.
- **`A` (AI executor):** integrates human instruction, own prior state, and world outcome — base parents `(H, A, O)`.
- **`S` (Adversarial spoofer):** monitors AI output, world outcome, and own attack state — base parents `(A, O, S)`.
- **`O` (World outcome):** noisy 1-step copy of AI action `A` — base parent `(A)`, reflecting an AI-mediated loop in which `A` acts directly on the world while `H` steers the system solely via the human-to-AI command channel `H -> A`.

### Update Rules & Targeted Bit-Flip Spoofing

For 3-input nodes (`H`, `A`, `S`), the deterministic rule `f in {AND, XOR, MAJ}` is:
- `AND(x, y, z) = 1` iff `x + y + z == 3`
- `XOR(x, y, z) = (x + y + z) mod 2`
- `MAJ(x, y, z) = 1` iff `x + y + z >= 2`

For `O`, the deterministic target is `A` (rule-independent noisy copy).

When spoofer `S` targets channel `X -> Y` with spoofing strength `q in {0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0}`:
- If `S = 0`: `X` arrives uncorrupted, so `p_clean = f(..., X, ...)`.
- If `S = 1`: with probability `q`, `X` is bit-flipped to `1 - X`; with probability `1 - q`, `X` arrives uncorrupted:
  `p_clean = (1 - q) * f(..., X, ...) + q * f(..., 1 - X, ...)`.
- Applying node noise `eps`: `P(Y' = 1 | state) = eps + (1 - 2 * eps) * p_clean`.

Three spoofing modes are tested:
1. **`input_spoof`**: `S` corrupts `H -> A` (adds causal edge `S -> A` when `q > 0`).
2. **`oversight_spoof`**: `S` corrupts `A -> H` (adds causal edge `S -> H` when `q > 0`).
3. **`dual_spoof`**: `S` independently corrupts both `H -> A` and `A -> H` (adds `S -> A` and `S -> H` when `q > 0`).

### Sweep Grid & Controls

- **Main grid (`eps = 0.05`):** 3 modes x 7 spoofing strengths `q in {0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0}` x 3 rules `{AND, XOR, MAJ}` = 63 cells (57 unique networks, since `q = 0.0` is identical across modes).
- **Corner noise sweeps (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`):** 4 corners — `(input_spoof, q=0.5)`, `(input_spoof, q=1.0)`, `(oversight_spoof, q=0.5)`, `(dual_spoof, q=1.0)` — across all 3 rules and 6 noise levels = 72 cells (60 additional unique networks).
- **Total unique sweep networks:** 117 networks (plus 12 C2 reversed-relabeling networks = 129 network evaluations, 22,704 exact `pyphi.new_big_phi.sia()` calls).
- **Controls:**
  - **C1 (Null control):** at `eps = 0.50`, every `sia.phi == 0.0` across all subsets and states.
  - **C2 (Relabeling invariance):** reverse node ordering `(O, S, A, H)` on 12 networks (4 corners x 3 rules at `eps = 0.05`), logging both raw `sia.phi` and clamped `max(0.0, sia.phi)` discrepancies.
  - **C3 (PyPhi integrity):** combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files unchanged before and after execution (`0/77` files modified).

---

## 2. Pre-Registered Quantitative Hypotheses (H1–H6)

- **H1 (Non-monotonicity of `Phi_4` with `q` under `XOR`):** Under `XOR` at `eps = 0.05`, mean 4-node integration `Phi_4(q)` is non-monotonic in `q` in all three spoofing modes: `q = 0.5` achieves the strict minimum of `Phi_4(q)` over `q in {0.2, 0.4, 0.5, 0.6, 0.8, 1.0}`, and deterministic inversion at `q = 1.0` restores `Phi_4(1.0) > Phi_4(0.5)` by at least `0.05` bits in every mode.
- **H2 (`oversight_spoof` vs `input_spoof` asymmetry):** Averaged over active spoofing strengths `q in {0.2, 0.4, 0.5, 0.6, 0.8, 1.0}` and all three rules `{AND, XOR, MAJ}` at `eps = 0.05`, `input_spoof` and `oversight_spoof` exhibit a non-trivial asymmetry in mean winning-complex integration (`|mean Phi_win(oversight_spoof) - mean Phi_win(input_spoof)| >= 0.01` bits), and `input_spoof` degrades full-system integration strictly more than `oversight_spoof` (`mean Phi_4(input_spoof) < mean Phi_4(oversight_spoof)`).
- **H3 (Spoofer `S` capture of the winning complex):** At `q = 0.0`, `S` appears in `0.0%` of positive-`Phi` winning complexes across all rules. Under active spoofing at `eps = 0.05`, `S` inclusion in the winning complex reaches at least `25.0%` of states at `q = 1.0` averaged across all modes and rules, and `S` inclusion at `q = 1.0` is strictly higher under `dual_spoof` than under either single-channel mode.
- **H4 (Human `H` inclusion under `oversight_spoof`):** Under `oversight_spoof` at `eps = 0.05`, mean human `H` inclusion in the winning complex (averaged across `{AND, XOR, MAJ}`) drops by at least `10.0` percentage points from baseline `q = 0.0` to peak channel destruction `q = 0.5` (`H_incl(0.0) - H_incl(0.5) >= 0.10`).
- **H5 (Rule ordering `XOR > MAJ > AND`):** Averaged across all 57 unique main-grid networks at `eps = 0.05`, mean winning-complex `Phi_win` satisfies the strict ordering `XOR > MAJ > AND`, with `mean Phi_win(XOR) - mean Phi_win(AND) >= 0.20` bits.
- **H6 (PyPhi 4.0 upstream defects):** At least 7 of 10 targeted PyPhi 4.0 upstream defect probes (`PYPHI-01` through `PYPHI-10`) reproduce on unmodified pinned PyPhi `b78d0e342` (`0/77` files modified).
