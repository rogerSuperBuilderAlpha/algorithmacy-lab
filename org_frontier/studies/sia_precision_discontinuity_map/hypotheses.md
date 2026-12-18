# SIA Precision Discontinuity Map (PyPhi 4.0) — Pre-Registered Hypotheses

**Locked before any study code is written or run.** Deep-dive empirical & upstream-PR follow-up to `org_frontier/studies/iit3_vs_iit4_stochastic_mc` (PR #1574).

## Background & Problem Statement

In PR #1574 (`iit3_vs_iit4_stochastic_mc`), an audit of IIT 4.0 (`pyphi` pinned `b78d0e342`) uncovered a high-severity numerical discontinuity in `pyphi/new_big_phi/__init__.py:291-295`:

```python
def sia_minimization_key(sia):
    """Return a sorting key that minimizes the normalized phi value.

    Ties are broken by maximizing the phi value."""
    return (sia.normalized_phi, -sia.phi)
```

Because `SystemIrreducibilityAnalysis.__post_init__` wraps `normalized_phi` in `PyPhiFloat` (whose `__eq__` and `__lt__` compare values up to `10**(-pyphi.config.PRECISION)` via `pyphi.utils.eq`), whereas unary `-sia.phi` evaluates to a plain Python `float`, the one-pass MIP loop in `sia()` (`pyphi/new_big_phi/__init__.py:397-408`) uses `config.PRECISION` as a hard tie-breaking threshold on `normalized_phi`.

On the anchor reproducer from PR #1574 — `code = 307` (orbit 53), `ε = 1e-6`, `state = (0, 0, 1)`, `Subsystem(net, (0, 0, 1), (0, 2))`:
- At `ε = 0.0`, the bidirectional 2-edge cut (`phi = 2.0, norm = 1/2, normalized_phi = 1.0`) and unidirectional 1-edge cut (`phi = 1.0, norm = 1, normalized_phi = 1.0`) tie exactly on `normalized_phi`, and `-sia.phi` breaks the tie to `phi = 2.0`.
- At `ε = 1e-6`, the unidirectional cut's `normalized_phi` dips `~2e-12` below the bidirectional cut's: under `PRECISION = 6` (`tol = 1e-6`), `PyPhiFloat.__eq__` treats them as tied and returns `sia.phi = 1.999993`; under default `PRECISION = 12` (`tol = 1e-12`), the tie breaks and `sia.phi` drops discontinuously by **1.0 bit** to `0.999997`, flipping the major complex of 240/4,096 three-node forms from a 3-node vs 2-node tie to a strict 3-node triad.

This study maps the exact prevalence, mathematical scaling, `n = 4` generalization, and upstream-patch fixability of this discontinuity.

## Experimental Design

### Instrument & Environment
- **PyPhi 4.0:** `/workspace/obgs-venv/bin/python` (`pyphi 1.2.1.dev1470+gb78d0e342`, Python 3.13, one-file `graphillion` stub disclosed).
- **Noise model:** Uniform independent bit-flip execution noise `T_ε(s, j) = (1 - ε) * T_0(s, j) + ε * (1 - T_0(s, j))` with connectivity matrix `CM` unchanged.
- **Parameter sweep:**
  - `pyphi.config.PRECISION ∈ {4, 6, 8, 10, 12, 15}` (6 settings, evaluated live via `pyphi.config.override(PRECISION=P)`).
  - `ε ∈ {0.0, 1e-9, 1e-6, 1e-4, 1e-2}` (5 noise levels).
- **Discontinuity threshold:** A `PRECISION`-dependent `sia.phi` jump discontinuity is defined as `max_P sia.phi(P) - min_P sia.phi(P) > 0.05` bits at a fixed `(form, ε, state, subsystem)`.

### Panels
1. **Panel A — Full 3-node census (all 112 orbits = 4,096 Boolean wiring forms):**
   - Canonical orbit representatives and orbit sizes from `org_frontier.studies.three_node_orbits.run.orbits()` under `S_3 × Z_2^3`.
   - At `ε = 0.0`, evaluate all deterministic reachable states; at `ε > 0.0`, evaluate all 8 states (also reporting deterministic-reachable-only subsets).
   - For each `(orbit, ε, PRECISION, state)`, compute `new_big_phi.all_complexes(net, state)` (all 2-node and 3-node strongly connected subsystems) and whole-system `new_big_phi.sia`.
2. **Panel B — Stratified `n = 4` Boolean wiring sample (40 deterministic + noisy forms):**
   - 40 deterministically seeded (`seed = 20261217`) 4-node Boolean networks stratified across 4 families of 10 forms each:
     1. `coupled_dyads_rings` (10 forms): 4-node rings and coupled 2-node copy/AND/XOR dyads with structural cut symmetries.
     2. `hub_quorum_threshold` (10 forms): 4-node hub-and-spoke and weighted-threshold/majority motifs.
     3. `random_sc_2in` (10 forms): strongly connected random 2-input Boolean networks.
     4. `random_sc_3in` (10 forms): strongly connected random 3-input Boolean networks.
   - Evaluated across `PRECISION ∈ {4, 6, 8, 10, 12, 15}` and `ε ∈ {0.0, 1e-9, 1e-6, 1e-4, 1e-2}` on up to 4 deterministic reachable states per form (plus 2 off-attractor states at `ε > 0` when available, capped at 4 states total per form for compute budget), evaluating both whole-system `sia` and all 2-, 3-, and 4-node complexes via `all_complexes`.
3. **Panel C — Tolerance-aware `sia_minimization_key` patch prototype & verification:**
   - Tested in-process (monkeypatched without modifying the installed venv) and exported as a clean unified diff (`results/upstream_patch_preview.diff`) plus standalone pytest reproducer.
   - Replaces the single-pass `PyPhiFloat` comparison in `sia()` with a two-pass, partition-order-invariant selector decoupled from `config.PRECISION`: find exact `min_norm = min(float(s.normalized_phi) for s in sias)`, collect `near_min = [s for s in sias if float(s.normalized_phi) - min_norm <= tol]` with fixed machine tolerance `tol = 1e-12` (and also benchmark `tol = 0.0` and `tol = 1e-9` for sensitivity), then maximize `float(s.phi)` within `near_min` (recording ties within `tol`).

## Pre-Registered Hypotheses (Falsifiable)

- **H1 (3-node prevalence & orbit scope):** Across all 112 3-node orbits (4,096 forms) swept over `PRECISION ∈ {4, 6, 8, 10, 12, 15}` and `ε ∈ {0.0, 1e-9, 1e-6, 1e-4, 1e-2}`, at least 7 orbits (≥ 240 forms, including all 7 tied-MC orbits from PR #1574: `53, 59, 86, 99, 103, 107, 108`) AND at least 15% of all 4,096 forms (≥ 615 forms) exhibit a `PRECISION`-dependent `sia.phi` jump discontinuity (`> 0.05` bits) on at least one `(ε, state, subsystem)`.
- **H2 (Maximal-complex cardinality & identity flips):** Across all 112 3-node orbits, changing `PRECISION` within `{4, 6, 8, 10, 12, 15}` at `ε ∈ {1e-9, 1e-6, 1e-4}` flips the maximal complex winner set or cardinality on at least 7 orbits (≥ 240 forms), including flipping all 7 PR #1574 tied-MC orbits from a 3-node vs 2-node tie (at low `PRECISION`) to a strict 3-node maximal complex (at high `PRECISION`) at `ε = 1e-6`.
- **H3 (Exact mathematical mechanism — quadratic `O(ε^2)` cut separation):** On the anchor reproducer (`code = 307, state = (0,0,1), subsystem = (0,2)`) and on ≥ 90% of all 3-node jumping `(orbit, state, subsystem)` triples, the jump occurs between a bidirectional cut and a unidirectional cut that tie exactly at `normalized_phi = 1.0` at `ε = 0.0` and separate quadratically with noise `|Δ normalized_phi(ε)| = C · ε^β` with empirical log-log slope `β ∈ [1.8, 2.2]` across `ε ∈ {1e-6, 1e-4, 1e-2}`.
- **H4 (`n = 4` generalization & beyond-dyad jumps):** In Panel B (40 stratified `n = 4` forms), at least 25% (≥ 10/40) of forms exhibit a `PRECISION`-dependent `sia.phi` jump (`> 0.05` bits) on at least one `(ε, state, subsystem)`, AND at least one `n = 4` form exhibits either a jump `> 1.05` bits or a jump on a 3-node or 4-node subsystem (demonstrating the bug is not restricted to 2-node dyads).
- **H5 (Zero-noise invariance):** At `ε = 0.0`, sweeping `PRECISION ∈ {4, 6, 8, 10, 12, 15}` produces **0** `sia.phi` jumps `> 0.05` bits across all 112 3-node orbits and all 40 `n = 4` forms (confirming the discontinuity is an infinitesimal-noise boundary phenomenon, not a deterministic rounding error).
- **H6 (Patch efficacy, order invariance & control preservation):** The two-pass `config.PRECISION`-decoupled selector (`tol = 1e-12`) reduces `PRECISION`-dependent `sia.phi` jumps (`> 0.05` bits) to **0 / 112** 3-node orbits and **0 / 40** `n = 4` forms across all `ε`, preserves exact `ε = 0.0` tie-breaking (`phi = 2.0` on `code = 307`) and exact interior `sia.phi` (within `1e-9` bits) on 100% of non-jumping controls, and produces 0 partition-order discrepancies under reversed partition order.

## Controls

- **C1 (Anchor reproducer):** `code = 307` (orbit 53), `ε = 1e-6`, `state = (0, 0, 1)`, `Subsystem(net, (0, 0, 1), (0, 2))` yields `sia.phi = 1.999993` at `PRECISION = 6` and `sia.phi = 0.999997` at `PRECISION = 12` (exact `~1.0`-bit jump).
- **C2 (Deterministic baseline replication):** At `ε = 0.0, PRECISION = 12`, whole-system `Φ_4` and major-complex sizes on the anchor orbits from PR #1571 / PR #1574 match published values within `1e-6`.
- **C3 (Strict interior minimum invariance):** On orbits with strict unique interior MIPs — orbit `106` (`code = 869`, XOR/XNOR) and orbit `40` (`code = 278`, AND+AND+XOR) — `sia.phi` and maximal complex identity remain invariant (`max spread < 1e-4` bits) across all `PRECISION ∈ {4, 6, 8, 10, 12, 15}` at all `ε`, both unpatched and patched.
