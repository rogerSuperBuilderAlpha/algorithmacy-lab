# Changing a display-precision setting in PyPhi flips the winning complex on 30% of all three-node networks

**Summary:** In PyPhi 4.0 (the reference Python toolbox for Integrated Information Theory), a single configuration parameter — `pyphi.config.PRECISION` — is supposed to control floating-point rounding and display precision. In practice, because PyPhi's partition selector compares normalized `Φ` values using `PRECISION`-dependent equality, changing `PRECISION` from 6 to 12 causes a **1.0-bit jump discontinuity** in `sia.phi` on **71.7% of all 4,096 three-node Boolean networks** (71 of 112 symmetry orbits) under infinitesimal execution noise, and flips which subset of nodes is declared the **maximal complex** on **30.5% of all three-node networks** (28 of 112 orbits, 1,248 forms). The same bug hits **52.5% of a 40-network four-node sample** (including 3-node subsystems). A 35-line two-pass fix eliminates 100% of the jumps and 739 partition-order bugs while preserving every interior result to machine precision.

*Full code, pre-registered hypotheses, raw tables, and upstream PyPhi patch preview:* [`org_frontier/studies/sia_precision_discontinuity_map/`](../../org_frontier/studies/sia_precision_discontinuity_map/)

---

## How a rounding setting causes a 1.0-bit cliff

When PyPhi 4.0 evaluates a subsystem, it tests every way to cut the system into parts and picks the minimum information partition (MIP) using a two-element sorting key (`pyphi/new_big_phi/__init__.py:291-295`):

```python
def sia_minimization_key(sia):
    return (sia.normalized_phi, -sia.phi)
```

The intent is sensible: minimize normalized `Φ`, and break exact ties by picking the cut with the *larger* raw `Φ`.

The bug hides in how Python compares that tuple:
- `sia.normalized_phi` is wrapped in a `PyPhiFloat`, which treats two numbers as **equal** whenever they are within `10**(-pyphi.config.PRECISION)`.
- `-sia.phi` is a plain Python `float` (applying unary `-` strips the `PyPhiFloat` wrapper).

Now take a simple two-node feedback loop (like the `(0, 2)` pair inside orbit 53, `code = 307`, state `(0, 0, 1)`):
- With zero noise (`ε = 0`), cutting both links gives `phi = 2.0` and `normalized_phi = 1.0`. Cutting one link gives `phi = 1.0` and `normalized_phi = 1.0`. They tie exactly, so PyPhi breaks the tie in favor of `phi = 2.0`.
- Add tiny bit-flip noise `ε = 10⁻⁶`. The one-link cut's `normalized_phi` dips `1.44 × 10⁻¹²` below the two-link cut's.
- Under `PRECISION = 6` (tolerance `10⁻⁶`), PyPhi still treats them as tied and returns **`sia.phi = 1.999993`**.
- Under default `PRECISION = 12` (tolerance `10⁻¹²`), the tie breaks and PyPhi drops by a full bit to **`sia.phi = 0.999997`**.

## How widespread is it?

We swept `PRECISION ∈ {4, 6, 8, 10, 12, 15}` and `ε ∈ {0.0, 1e-9, 1e-6, 1e-4, 1e-2}` across **all 112 three-node orbits (4,096 Boolean wiring forms)** and **40 stratified four-node networks** (10 coupled dyads/rings, 10 hub/quorum networks, 10 random 2-input networks, and 10 random 3-input networks):

- **Zero-noise invariance holds:** At `ε = 0.0`, **0 / 112** three-node orbits and **0 / 40** four-node networks jump across `PRECISION`. The bug lives strictly on the noisy boundary.
- **71.7% of all three-node networks jump:** Under infinitesimal noise, **71 / 112 orbits (2,936 / 4,096 forms)** suffer a `PRECISION`-dependent jump `> 0.05` bits (484 jump events, up to `1.000000` bit).
- **30.5% flip their maximal complex:** **28 / 112 orbits (1,248 / 4,096 forms)** change which subsystem wins maximal-complex status depending on `PRECISION`.
- **Two exact scaling laws:** Every single one of the **214 unique three-node jumping triples (100.0%)** is a bidirectional vs unidirectional cut tying at `normalized_phi = 1.0`. They divide with zero exceptions into **70 / 214 (32.7%) quadratic `O(ε²)`** cases (`β ∈ [1.8, 2.2]`, jumping near `PRECISION ≈ 2 · (-log₁₀ ε)`) and **144 / 214 (67.3%) linear `O(ε)`** cases (`β ∈ [0.8, 1.2]`, jumping already at `ε = 10⁻⁹` between `PRECISION = 8` and `10`).
- **Four-node networks jump beyond dyads:** **21 / 40 four-node networks (52.5%)** jump across all four families, including **4 random 3-input networks** with jumps on 3-node subsystems (`0.415` bits on `n4_rand3in_04` and `n4_rand3in_06`, `0.208` bits on `n4_rand3in_09`, and a `PRECISION`-induced sign flip from `0.0` to `-0.053655` on `n4_rand3in_10`).

## The fix

Decoupling MIP selection from `config.PRECISION` in a two-pass, partition-order-invariant selector (`select_mip_sia(tol=1e-12)`) and removing the `PRECISION`-coupled `utils.is_falsy` short-circuit:
1. Reduces `PRECISION`-dependent jumps from **71 / 112 → 0 / 112** three-node orbits and **21 / 40 → 0 / 40** four-node networks.
2. Preserves every non-jumping positive interior `Φ` value to **`0.00e+00`** bits.
3. Eliminates **739 / 739** reversed-partition-order mismatches (`660` in 3-node + `79` in 4-node) caused by non-transitive `PyPhiFloat` comparisons and negative-`Φ` short-circuiting.

We also logged a fourth upstream finding: `pyphi.config.override(PRECISION=...)` takes **~87 ms per call** (`8.69 s` for 100 empty calls), over a million times slower than direct attribute assignment. Both the standalone pytest reproducer (`results/test_sia_precision_reproducer.py`) and the clean unified diff (`results/upstream_patch_preview.diff`) are ready for upstream submission to `wmayner/pyphi`.
