# Hypotheses — Disintermediation Bypass Threshold (`disintermediation_bypass_threshold`)

**Pre-registered before writing study code or running PyPhi.**
Date: 2026-12-17 | Exact IIT-4.0 PyPhi commit `b78d0e342` (with one-file `graphillion` stub; `new_big_phi.sia` does not call `graphillion`).

## 1. Scientific Question

The `disintermediation` thread (`org_frontier/threads/disintermediation/THREAD.md`) showed in discrete random-rule ensembles that a one-way direct channel entrenches a mediator while a two-way direct channel disintermediates it. Here we replace the discrete jump with a **continuous peer-to-peer bypass weight** `γ ∈ {0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0}` starting from irreducibly integrated platform-mediated arrangements at `n = 3` (`{W, S, C}`) and `n = 4` (`{P1, P2, P3, S}`), across symmetric (`AND`, `OR`), asymmetric (`ASYM`), and parity (`XOR`, `XNOR`) platform gates, at low baseline bit-flip noise `ε = 0.01` and deterministic endpoints (`ε = 0.0`, `γ ∈ {0.0, 1.0}`).

We ask:
1. At what exact bifurcation threshold `γ*` does the direct peer dyad `{W, C}` (or peer sub-coalition at `n = 4`) overtake the full mediated system and expel the platform `S` from the maximal complex?
2. Does `γ*` differ systematically across symmetric (`AND`, `OR`), asymmetric (`ASYM`), and parity (`XOR`, `XNOR`) platform gates?
3. Does `whole_phi` increase monotonically with `γ` even as the platform `S` gets expelled from the maximal complex, or does platform expulsion occur while `whole_phi` is declining toward collapse?

## 2. Exact Model Specification

- **`n = 3` (`W=0, S=1, C=2`)**:
  - Platform `S` reads `(W, C)` via gate `g_S ∈ {AND, OR, ASYM, XOR, XNOR}`, where `ASYM(W, C) = W ∧ ¬C`.
  - Mediated party response `m_i(S)`: `m_W(S) = S, m_C(S) = S` for `AND, OR, XOR, XNOR`; for `ASYM`, `m_W(S) = S, m_C(S) = 1 - S` (complementary role mediation so the `γ = 0` baseline is irreducibly triadic at `(W=1, S=1, C=0)`, creating genuine structural tension with positive peer alignment).
  - Direct peer bypass `b_i`: `b_W(C) = C, b_C(W) = W` (symmetric two-way peer alignment).
  - Substitution bypass update for each party `i ∈ {W, C}`:
    `p_clean(i) = (1 - γ) * m_i(S) + γ * b_i(peer)`,
    `P(X_i' = 1 | x) = (1 - 2ε) * p_clean(i) + ε`.
  - Platform update: `P(S' = 1 | x) = (1 - 2ε) * g_S(W, C) + ε`.

- **`n = 4` (`P1=0, P2=1, P3=2, S=3`)**:
  - Platform `S` reads `(P1, P2, P3)` via `AND = P1∧P2∧P3`, `OR = P1∨P2∨P3`, `ASYM = P1∧P2∧¬P3`, `XOR = P1⊕P2⊕P3`, `XNOR = ¬(P1⊕P2⊕P3)`.
  - Mediated party response: `m_i(S) = S` for `AND, OR, XOR, XNOR`; for `ASYM`, `m_1(S) = S, m_2(S) = S, m_3(S) = 1 - S`.
  - Direct pairwise peer bypass: `b_i(P_{-i}) = 0.5 * P_j + 0.5 * P_k` (equal-weight average of the two pairwise peer links into `P_i`).
  - Same substitution update with bit-flip noise `ε`.

- **Metrics**:
  - For every state `s ∈ {0,1}^n` and every subset `K ⊆ V` with `|K| ≥ 2`, compute exact IIT-4.0 `sia(Subsystem(net, s, K)).phi`.
  - Clip negative stochastic `sia.phi` to `0.0` for `phi_pos = max(0.0, sia.phi)` while logging raw negative values separately for the PyPhi upstream audit.
  - `whole_phi = max_s phi_pos(V, s)`; `peer_phi = max_s phi_pos(P, s)` where `P = {W, C}` (`n=3`) or `{P1, P2, P3}` (`n=4`).
  - `top_complexes`: all subsets `K` (`|K| ≥ 2`) achieving `max_K max_s phi_pos(K, s)` within `1e-9`.
  - **Platform expelled** at `γ` iff `all(S not in K for K in top_complexes)`.
  - **Grid bifurcation threshold `γ*`**: smallest `γ ∈ {0.0, 0.1, ..., 1.0}` at which `S` is expelled from `top_complexes`.

## 3. Controls

- **C1 (Deterministic endpoints & exact bit-flip duality)**:
  1. At `γ = 0.0, ε = 0.0`: all 10 baseline systems (5 gates × `n ∈ {3, 4}`) have `whole_phi > 0` and `S` belongs to at least one globally maximal complex.
  2. At `γ = 1.0, ε = 0.0`: all 10 systems have `whole_phi == 0.0` (within `1e-9`), `S` is expelled from all globally maximal complexes, and `peer_phi > 0`.
  3. Across all `γ ∈ {0.0, ..., 1.0}` at `ε = 0.01` (both `n = 3` and `n = 4`): `|whole_phi(AND) - whole_phi(OR)| < 1e-9` and `|whole_phi(XOR) - whole_phi(XNOR)| < 1e-9`.

- **C2 (One-way bypass entrenchment control at `n = 3, ε = 0.01`)**:
  - Keeping `W` purely mediated (`p_clean(W) = m_W(S)`) while only `C` bypasses (`p_clean(C) = (1 - γ) m_C(S) + γ W`): `S` is **never** expelled from the maximal complex at any `γ ∈ {0.0, ..., 1.0}` for any of the 5 gates (`0/5` gates expelled; `Φ({W, C}) == 0` everywhere).

## 4. Pre-Registered Hypotheses

- **H1 (Universal single-crossing disintermediation threshold)**:
  At `ε = 0.01`, all 10 systems (5 gates × `n ∈ {3, 4}`) expel `S` from `top_complexes` at some `γ* ∈ [0.1, 1.0]` and keep `S` expelled for every `γ ≥ γ*` (no re-entry).

- **H2 (Parity gates bifurcate earliest)**:
  At both `n = 3` and `n = 4` (`ε = 0.01`), parity gates have strictly lower grid thresholds than symmetric gates:
  `γ*(XOR) = γ*(XNOR) < γ*(AND) = γ*(OR)`.

- **H3 (Asymmetric gate bifurcates earlier than symmetric gates)**:
  Because `ASYM` pits complementary mediated roles against symmetric peer alignment, destructive interference lowers its threshold relative to `AND`/`OR`:
  `γ*(ASYM) < γ*(AND)` at both `n = 3` and `n = 4` (`ε = 0.01`).

- **H4 (`whole_phi` is non-monotonic and expulsion precedes collapse)**:
  Under substitution bypass (`ε = 0.01`), `0/10` systems have monotonically non-decreasing `whole_phi(γ)` across `γ ∈ [0.0, 1.0]`, and in at least `8/10` systems `S` is expelled while `whole_phi(γ*) > 0` (platform expulsion precedes whole-system collapse).

- **H5 (Peer-link dilution raises `γ*` from `n = 3` to `n = 4`)**:
  Moving from 2 peers (`n = 3`) to 3 peers (`n = 4`) with pairwise averaging (`γ/2` per link) satisfies `γ*(n = 4) ≥ γ*(n = 3)` for all 5 gates and `γ*(n = 4) > γ*(n = 3)` for at least 3/5 gates.

- **H6 (Full peer coalition wins at `γ = 1.0` for `n = 4`)**:
  At `n = 4, γ = 1.0, ε = 0.01`, the unique maximal complex is the full 3-peer coalition `{P1, P2, P3}` (not a 2-peer dyad) for all 5/5 gates.
