# Pre-Registered Hypotheses: Streaming Music Algorithmic Playlist & Royalty Pool Triad (`n = 4`)

**Study slug:** `algorithmic_music_royalty_streaming_n4`  
**Directory:** `org_frontier/studies/algorithmic_music_royalty_streaming_n4/`  
**Date pre-registered:** 2026-12-18  
**Method:** Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`), `/workspace/obgs-venv/bin/python`, max `--jobs 2`.  
**Environment disclosure:** `site-packages/graphillion.py` is an unused minimal stub (`setset` raises `RuntimeError`); whole-system `sia` and `maximal_complex` do not invoke `graphillion`. `site-packages/pyphi/` is never modified (verified by SHA-256 over all 77 `pyphi/**/*.py` files before and after the run).

---

## 1. Domain & Formal Model

We model a 4-node binary discrete-time Markov system representing streaming music discovery and royalty distribution:

- **`0: R` (Recording Artist):** release/catalog state (`0` = niche/organic, `1` = high-signal/aligned).
- **`1: L` (Listener):** streaming engagement state (`0` = passive/default, `1` = active/engaged).
- **`2: P` (Playlist / Recommendation Algorithm):** algorithmic promotion state (`0` = baseline, `1` = boosted).
- **`3: G` (Rights / Royalty Pool Clearinghouse):** royalty settlement state (`0` = standard/low pool payout, `1` = high/boosted payout).

### Control Parameters

- **Algorithmic playlisting share** `p in {0.0, 0.25, 0.50, 0.75, 1.0}`: shifts listener discovery from organic artist discovery (`R -> L`, weight `1 - p`) to algorithmic playlisting (`P -> L`, weight `p`), and shifts playlist curation from catalog-listener indexing (`R, L -> P`, weight `1 - p`) to engagement-pool feedback (`L, G -> P`, weight `p`).
- **User-centric direct patronage / payout link** `u in {0.0, 0.25, 0.50, 0.75, 1.0}`: shifts artist compensation from pro-rata pool settlement (`G -> R`, weight `1 - u`) to direct listener patronage (`L -> R`, weight `u`), and shifts clearinghouse accounting from pro-rata platform volume (`L, P -> G`, weight `1 - u`) to user-centric artist-listener attribution (`R, L -> G`, weight `u`).
- **Logic rule** `rule in {AND, XOR, MAJ}`:
  - `f_AND(a, b) = 1` if `a == 1 and b == 1` else `0`
  - `f_XOR(a, b) = a ^ b`
  - `f_MAJ(a, b) = 0.5 * (a + b)` (unbiased 2-input soft majority, preserving identical causal support `{a, b}` across all three rules without introducing rule-specific self-loops)
- **Symmetric flip noise** `eps`: for any clean target probability `m in [0, 1]`, `P(X_i' = 1 | s) = eps + (1 - 2*eps) * m`.

### Transition Equations

For state `s = (R, L, P, G) in {0, 1}^4`:

```
m_R(s) = (1 - u) * G + u * L
m_L(s) = (1 - p) * R + p * P
m_P(s) = (1 - p) * f_rule(R, L) + p * f_rule(L, G)
m_G(s) = (1 - u) * f_rule(L, P) + u * f_rule(R, L)
P(X_i(t+1) = 1 | s) = eps + (1 - 2 * eps) * m_i(s)
```

### Experimental Grid & Controls

1. **Main grid:** `5 p x 5 u x 3 rules = 75` systems at `eps = 0.05` (all 16 binary states evaluated per system; all 11 non-singleton subsets of size `>= 2` evaluated via exact `sia` to determine winning complex(es) with exact tie tracking within `1e-9`).
2. **Noise sweep:** `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at 5 anchors `(p, u) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` across all 3 rules (`75` cells; `60` distinct from the `eps = 0.05` main grid).
3. **Deterministic anchors:** `eps = 0.0` at the 4 corners `(0, 0), (1, 0), (0, 1), (1, 1)` across all 3 rules (`12` systems).
4. **Controls:**
   - **C1 (`R` decoupled):** `m_R = 0.5` with `(L, P, G)` at `(p = 1.0, u = 0.0)`, `eps = 0.05`, all 3 rules. Pass criterion: `R` inclusion `== 0.0%` and clamped `Phi_4 == 0.0` across all 16 states and all 3 rules.
   - **C2 (Node relabeling invariance on positive states):** Reverse node permutation `pi = (3, 2, 1, 0)` applied to `(0.0, 0.0)`, `(1.0, 0.0)`, `(1.0, 1.0)`, `(0.5, 0.5)` at `eps = 0.05`, all 3 rules. Pass criterion: `max |dPhi_4| < 1e-9` and `max |dmax_Phi| < 1e-9` across all positive-`Phi` states.
   - **C3 (`eps = 0.50` collapse):** At `eps = 0.50`, `P(X_i' = 1 | s) = 0.5` identically. Pass criterion: clamped `Phi_4 == 0.0` and `max_Phi == 0.0` across all 16 states and all 3 rules.

---

## 2. Pre-Registered Falsifiable Hypotheses

- **H1 (Algorithmic playlisting expels the recording artist under pro-rata pooling):** At `u = 0.0`, `p = 1.0` (`eps = 0.05`), recording artist `R` has `0.0%` inclusion in the winning complex across all 3 rules, and a subset of `{L, P, G}` captures `100%` of positive-`Phi` states in every rule that has positive states.
  - *Falsification:* `R` appears in any winning complex at `(p = 1.0, u = 0.0)` in any rule, or no rule produces positive-`Phi` platform complexes.

- **H2 (User-centric direct patronage at full playlisting restores `R` inclusion, but fails to make the full 4-node system the majority unique winner):** Moving from `(p = 1.0, u = 0.0)` to `(p = 1.0, u = 1.0)` at `eps = 0.05` raises `R` inclusion to `> 50%` of positive-`Phi` states in at least 2 of 3 rules, yet the full 4-node system `{R, L, P, G}` is the unique winning complex on strictly `< 50%` of positive-`Phi` states in every rule.
  - *Falsification:* `R` inclusion stays `<= 50%` in 2 or more rules, OR `{R, L, P, G}` is the unique winning complex on `>= 50%` of positive-`Phi` states in any rule at `(p = 1.0, u = 1.0)`.

- **H3 (Organic discovery + user-centric patronage collapses to the artist-listener dyad `{R, L}`):** At `(p = 0.0, u = 1.0)`, `eps = 0.05`, both `P` and `G` have `0.0%` inclusion across all 3 rules, and `{R, L}` is the unique winning complex on `100%` of positive-`Phi` states in all 3 rules.
  - *Falsification:* Either `P` or `G` has `> 0%` inclusion, or `{R, L}` wins `< 100%` of positive-`Phi` states in any rule.

- **H4 (Logic-rule ordering on whole-system integration):** Across the 75-cell main grid (`eps = 0.05`), mean clamped whole-system `Phi_4` strictly obeys `mean(Phi_4 | XOR) > mean(Phi_4 | AND) > mean(Phi_4 | MAJ)`.
  - *Falsification:* Any tie or reversal in the strict ordering `XOR > AND > MAJ`.

- **H5 (Monotonic noise decay):** Across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` averaged over the 5 anchor points, mean clamped `Phi_4` is non-increasing with `eps` (tolerance `1e-9`) for every rule, strictly positive at `eps = 0.01` for at least 2 rules, and `0.0` at `eps = 0.50` for all 3 rules.
  - *Falsification:* Any non-monotonic increase `> 1e-9` with increasing `eps`, fewer than 2 rules positive at `eps = 0.01`, or any non-zero value at `eps = 0.50`.

- **H6 (Empirical PyPhi 4.0 upstream issue audit):** Active inspection of PyPhi 4.0 (`b78d0e342`) during this study reproduces at least 5 distinct, empirically grounded upstream bugs, edge cases, or performance/ergonomics issues—each recorded in `results/pyphi_audit.json` with exact `file:line`, measured impact on this study's networks, and a standalone minimal reproducer.
  - *Falsification:* Fewer than 5 distinct upstream issues reproduce on this study's networks.
