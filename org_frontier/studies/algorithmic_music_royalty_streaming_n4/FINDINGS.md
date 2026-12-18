# Findings: Streaming Music Algorithmic Playlist & Royalty Pool Triad (`n = 4`)

**Study slug:** `algorithmic_music_royalty_streaming_n4`  
**Date:** 2026-12-18  
**Method:** Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`), `/workspace/obgs-venv/bin/python`, `--jobs 2`.  
**Environment disclosure:** `site-packages/graphillion.py` is an unused minimal stub (`setset` raises `RuntimeError`); whole-system `sia` and `maximal_complex` never call it. `site-packages/pyphi/` was verified unmodified before and after the run (`77` `.py` files, SHA-256 `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).

---

## 1. Scale & Controls

- **Total scale:** `150` systems (`75` main grid at `eps = 0.05`, `60` additional noise-sweep cells across `eps ∈ {0.01, 0.15, 0.30, 0.50}` at 5 anchors, `12` deterministic `eps = 0.0` corner anchors, `3` C1 controls) plus `C2` relabeling checks = **`28,700` exact `sia` calls** in `198.68 s`.
- **C1 (`R` decoupled):** **PASS** — max `R` inclusion `0.0%`, max clamped `Φ_4 = 0.0` across all 16 states and all 3 rules.
- **C2 (Node relabeling invariance, `π = (3, 2, 1, 0)`):** **PASS** — across `178` positive-`Φ` states (`4,070` exact `sia` calls), `max |ΔΦ_4| = 4.44e-16` and `max |Δmax_Φ| = 8.88e-16` (both `< 1e-9`).
- **C3 (`eps = 0.50` collapse):** **PASS** — across all `15` `eps = 0.50` systems, max clamped `Φ_4 = 0.0` and max `mean_max_Φ = 0.0`.

---

## 2. Pre-Registered Hypothesis Verdicts

| Hypothesis | Verdict | Key Empirical Evidence |
|---|---|---|
| **H1** (Pro-rata + full playlisting expels `R`) | **SUPPORTED** | At `(p = 1.0, u = 0.0)`, `R` inclusion is `0.0%` in all 3 rules (`AND`: `12` pos states, `PG: 7, LP: 5`; `XOR`: `16` pos states, `PG: 8, LPG: 8`; `MAJ`: `16` pos states, `LP: 10, PG: 6`). Expulsion already reaches `0.0%` at `p = 0.75` in all 3 rules. |
| **H2** (User-centric patronage at `p = 1.0` restores `R > 50%` in `>= 2` rules without `>= 50%` unique 4-node wins) | **REFUTED** | Fails on *both* clauses because the 3 rules diverge sharply at `(p = 1.0, u = 1.0)`: `XOR` jumps to `100.0%` `R` inclusion with `16/16` (**`100.0%`**) unique `{R, L, P, G}` wins; `AND` rises to only `30.0%` `R` inclusion (`3/10` unique 4-node wins, `LP: 6, LPG: 1`); `MAJ` remains stuck at `0.0%` `R` inclusion (`LP: 16/16`). |
| **H3** (Organic discovery + user-centric patronage collapses to `{R, L}`) | **SUPPORTED** | At `(p = 0.0, u = 1.0)`, `P` and `G` inclusion are `0.0%` across all 3 rules, and `{R, L}` is the unique winning complex on `16/16` (`100.0%`) states in `AND`, `XOR`, and `MAJ`. |
| **H4** (Rule ordering `XOR > AND > MAJ` on mean clamped `Φ_4`) | **SUPPORTED** | Main-grid mean clamped `Φ_4`: **`XOR = 0.228496` > `AND = 0.034695` > `MAJ = 0.021137`** bits. |
| **H5** (Monotonic noise decay across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`) | **SUPPORTED** | Strictly monotone non-increasing for all 3 rules, all 3 positive at `eps = 0.01` (`XOR: 0.763100`, `AND: 0.066790`, `MAJ: 0.022348`), and all `0.0` at `eps = 0.50`. |
| **H6** (Empirical PyPhi 4.0 upstream issue audit, `>= 5` issues) | **SUPPORTED** | **`8` distinct upstream PyPhi 4.0 issues** empirically reproduced on this study's networks and logged in `results/pyphi_audit.json`. |

---

## 3. Core Empirical Findings

### 3.1 Early Expulsion Cliff Under Pro-Rata Pooling (`u = 0.0`)

Under pro-rata clearinghouse payouts (`u = 0.0`), recording artist `R` is not merely expelled at `p = 1.0` (where `R` loses all outgoing edges analytically); `R` inclusion already drops to **`0.0%` at `p = 0.75`** across all three rules:

| `p` (`u = 0.0`) | `XOR` `R` inc / top winner | `AND` `R` inc / top winner | `MAJ` `R` inc / top winner |
|---:|---|---|---|
| `0.00` | `100.0%` / `RLPG` (`16/16`) | `100.0%` / `RPG` | `100.0%` / `RPG` |
| `0.25` | `100.0%` / `RLPG` | `85.7%` / `RPG` | `100.0%` / `RLG` |
| `0.50` | `75.0%` / `RLG` | `26.7%` / `LP` | `75.0%` / `RLG` |
| `0.75` | `0.0%` / `LPG` | `0.0%` / `PG` | `0.0%` / `LP` |
| `1.00` | `0.0%` / `PG` (`8 PG, 8 LPG`) | `0.0%` / `PG` (`7 PG, 5 LP`) | `0.0%` / `LP` (`10 LP, 6 PG`) |

### 3.2 User-Centric Patronage at Full Playlisting (`p = 1.0`) Depends on Coordination Logic

Turning on user-centric direct patronage (`u: 0.0 -> 1.0`) while keeping algorithmic playlisting at `p = 1.0` produces three completely different structural regimes:

- **Synergistic (`XOR`):** `R` remains at `0.0%` through `u = 0.50`, crosses over at `u = 0.75` (`37.5%`, `6/16` unique `RLPG` wins), and achieves **`100.0%` full 4-node integration (`16/16` unique `RLPG` wins)** at `u = 1.0`.
- **Conjunctive (`AND`):** `R` rises gradually from `0.0%` (`u = 0.0, 0.25`) to `16.7%` (`u = 0.50`), `20.0%` (`u = 0.75`), and `30.0%` (`3/10` positive states, `3` unique `RLPG` wins) at `u = 1.0`, while the listener–playlist dyad `{L, P}` retains `6/10` positive states.
- **Additive soft majority (`MAJ`):** `R` stays at **`0.0%` for every `u ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`**. Even at `u = 1.0`, the listener–playlist dyad `{L, P}` captures `16/16` states, demonstrating that a user-centric payout link alone cannot break algorithmic playlist capture when platform curation and clearinghouse settlement are purely additive.

### 3.3 Main-Grid Aggregates & Deterministic Anchors (`eps = 0.0`)

- Across all 75 main-grid cells (`eps = 0.05`):
  - `XOR`: `400/400` positive states, `82` unique 4-node wins, peak `mean Φ_4 = 1.508465` at `(0.0, 0.0)`, mean node inclusions `(R=63.3%, L=92.3%, P=59.0%, G=53.3%)`.
  - `AND`: `360/400` positive states, `13` unique 4-node wins, peak `mean Φ_4 = 0.122798` at `(1.0, 1.0)`, mean node inclusions `(R=58.6%, L=77.2%, P=53.0%, G=33.4%)`.
  - `MAJ`: `400/400` positive states, `8` unique 4-node wins, peak `mean Φ_4 = 0.099261` at `(0.5, 0.0)`, mean node inclusions `(R=53.0%, L=95.0%, P=52.0%, G=21.0%)`.
- At deterministic `eps = 0.0` corners, `14/16` states are unreachable (`2/16` reachable) in all 12 systems; ties proliferate (`0` unique 4-node wins), confirming that small noise (`eps = 0.05`) breaks deterministic degeneracy while preserving the corner topology.

---

## 4. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Eight distinct upstream PyPhi 4.0 (`b78d0e342`) issues were empirically reproduced on this study's networks:

1. **`PYPHI-STR-01` [medium] (`pyphi/new_big_phi/__init__.py:297`):** `sia()` returned `2,195` negative raw `phi` values across the 75-cell main grid (minimum `-1.726226` bits), requiring explicit clamping to `0.0`.
2. **`PYPHI-STR-02` [high] (`pyphi/network.py:58`):** `Network(tpm, cm=None)` defaults to an all-ones CM, causing up to **`25.72x` slowdown** (`AND` at `(1.0, 0.0)`) and **`0.122724`-bit `phi` drift** (`XOR` at `(0.0, 1.0)`).
3. **`PYPHI-STR-03` [medium] (`pyphi/new_big_phi/__init__.py:297`):** Perturbing an absent edge by `1e-12` (`p = 1.0 - 1e-12`) inflates `CM` from `6` to `8` edges and causes up to **`17.44x` slowdown** (`AND`) and **`14.34x`** (`XOR`) with zero change in `phi`.
4. **`PYPHI-STR-05` [high] (`pyphi/tpm.py:478`):** `state_by_node2state_by_state -> state_by_state2state_by_node` round-trips introduce `2.22e-16` float drift, causing `ExplicitTPM.infer_cm()` to alter **`74/75` main-grid networks** and inject **`512` false edges**.
5. **`PYPHI-STR-06` [medium] (`pyphi/tpm.py:329`):** `ExplicitTPM(tpm).conditionally_independent()` crashes with `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on standard 2D state-by-node TPMs.
6. **`PYPHI-STR-09` [medium] (`pyphi/new_big_phi/__init__.py:459`):** `maximal_complex()` returns `NullPhiStructure` on `14/240` checked states, which raises `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'`, breaking polymorphism with `SystemIrreducibilityAnalysis`.
7. **`PYPHI-STR-07` [medium] (`pyphi/new_big_phi/__init__.py:578`):** `maximal_complex()` flips winning complexes under exact node relabeling `π = (3, 2, 1, 0)` on **`6/178`** positive states even though exact `sia` values are invariant to `8.88e-16`.
8. **`PYPHI-STR-08` [low] (`pyphi/exceptions.py:13`):** `StateUnreachableError` doubles its message length (`58 -> 104` chars) after a `pickle.loads(pickle.dumps(e))` round-trip on our `eps = 0.0` unreachable states.
