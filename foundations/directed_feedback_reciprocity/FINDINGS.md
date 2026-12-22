# FINDINGS: Directed Feedback Reciprocity & One-Sided Algorithmic Broadcast

## 1. Symmetric reciprocity dial (TRUE_MACRO mass %, E_pi[Phi])

| γ | AND | OR | XOR | W_AND_NOT_C |
|---|---|---|---|---|
| 0.00 | 0.0%, 0.000 | 0.0%, 0.000 | 0.0%, 0.000 | 0.0%, 0.000 |
| 0.10 | 49.6%, 0.473 | 49.6%, 0.405 | 50.4%, 0.234 | 58.4%, 0.210 |
| 0.25 | 47.5%, 1.274 | 47.5%, 1.104 | 14.0%, 0.701 | 55.3%, 0.598 |
| 0.50 | 32.0%, 2.456 | 32.0%, 2.161 | 0.0%, 1.589 | 61.7%, 1.072 |
| 0.75 | 22.1%, 2.938 | 22.1%, 2.736 | 0.0%, 1.875 | 71.5%, 1.203 |
| 0.90 | 17.2%, 3.475 | 17.2%, 3.347 | 0.0%, 2.123 | 91.4%, 1.245 |
| 1.00 | 16.4%, 4.123 | 16.4%, 4.053 | 90.5%, 2.323 | 95.2%, 1.233 |

- **Pure feedforward (γ = 0) is dead for integration:** every gate has $\mathbb{E}_\pi[\Phi] = 0$, $\mathbb{E}_\pi[|D|] = 0$ and 0% TRUE_MACRO. Any nonzero return loop restores integration.
- **Full CES $\mathbb{E}_\pi[\Phi]$ rises monotonically with reciprocity** for all four gates.
- **Macro emergence is not monotone in reciprocity.** For `AND`/`OR`, weak feedback (γ = 0.1) gives **49.6%** TRUE_MACRO, about 3× the fully closed loop (16.4%); the dominant emergent unit is a dyadic pair-macro (`SC`/`WS`) rather than the 3-unit `WSC` macro of γ = 1.
- **`XOR` is brittle to weak feedback:** 50.4% at γ = 0.1, 14.0% at 0.25, **0% for γ ∈ [0.5, 0.9]** (the 3-unit system is micro-integrated, `W|S|C`), then jumps to **90.5%** only at full reciprocity γ = 1.
- **`W_AND_NOT_C`** stays macro-emergent across the whole open dial (55–95%), rising to 95.2% at γ = 1.

## 2. Asymmetric / one-sided feedback (TRUE_MACRO mass %, E_pi[Phi], dominant unit)

| (γ_W, γ_C) | AND | OR | XOR | W_AND_NOT_C |
|---|---|---|---|---|
| (0, 0) | 0.0%, 0.000 | 0.0%, 0.000 | 0.0%, 0.000 | 0.0%, 0.000 |
| (1, 0) | 36.9%, 1.301, WS | 36.9%, 1.301, WS | 0.0%, 0.660, none | 36.9%, 1.301, WS |
| (0, 1) | 36.9%, 1.301, SC | 36.9%, 1.077, SC | 0.0%, 0.550, none | 11.7%, 0.738, SC |
| (1, 0.5) | 38.8%, 2.405, WS\|C | 38.8%, 2.405, WS\|C | 0.0%, 1.405, none | 74.7%, 1.200, WS\|C |
| (0.5, 1) | 38.8%, 2.405, W\|SC | 38.8%, 2.405, W\|SC | 0.0%, 1.405, none | 73.6%, 1.190, WS |
| (1, 1) | 16.4%, 4.123, WSC | 16.4%, 4.053, WSC | 90.5%, 2.323, WSC | 95.2%, 1.233, WS\|C |

- **One-sided broadcast collapses the macro into the coupled dyad.** For `AND`, `OR` and `W_AND_NOT_C` with (1, 0), the only TRUE_MACRO state forms the dyadic macro `WS`, which excludes the uncoupled human $C$; (0, 1) gives the mirror `SC`. The uncoupled human remains a micro unit.
- One-sided broadcast gives `AND`/`OR` **36.9%** TRUE_MACRO, more than double the fully reciprocal 16.4%, but with much lower $\mathbb{E}_\pi[\Phi]$ (1.30 vs 4.12).
- **`XOR` needs both return loops:** one-sided XOR has 0% TRUE_MACRO in every state (uniform π = 0.125), and partial feedback (1, 0.5) is also 0%.
- **`W_AND_NOT_C` breaks (1,0)/(0,1) symmetry:** broadcasting to $W$ (the side it affirms) gives 36.9% TRUE_MACRO, $\Phi$ = 1.301; broadcasting to $C$ (the side it vetoes) gives 11.7%, $\Phi$ = 0.738.

## 3. Actual causation audit (`pyphi.actual.account`)

| gate | (γ_W, γ_C) | stationary E[Σα] | (W%, S%, C%) |
|---|---|---|---|
| AND | (0, 0) | 1.7458 | (29.3, 41.5, 29.3) |
| AND | (1, 1) | 5.4429 | (27.3, 45.3, 27.3) |
| AND | (1, 0) | 2.9766 | (43.5, 46.3, 10.2) |
| XOR | (0, 0) | 1.7594 | (25.0, 50.0, 25.0) |
| XOR | (1, 1) | 5.3414 | (25.3, 49.4, 25.3) |
| XOR | (1, 0) | 3.5188 | (37.5, 50.0, 12.5) |

- No crashes or exceptions in `pyphi.actual` on feedforward or one-sided graphs (0 account errors).
- Feedforward transitions still carry actual-causal links (feedforward AND: Σα = 4.439 on (1,0,1) → (0,1,0)), even though $\Phi = 0$: actual causation survives where integrated information vanishes.
- One-sided feedback shifts actual-causal share toward the coupled human (AND (1,0): W 43.5% vs C 10.2%).

## 4. PyPhi 2.0 defect

**Swap-isomorphism break in one-sided XOR/OR broadcasts.** XOR with (1, 0) and XOR with (0, 1) are exact W↔C swaps, and state (0,1,0) is swap-invariant. Yet `pyphi.analyze(..., compute="full", formalism="IIT_4_0_2026")` gives `big_phi` = 0.659775 with 1 relation for (1, 0), versus 0.439850 with 0 relations for (0, 1). The cause of S=1 under XOR is tied between (W,C) = (1,0) and (0,1); PyPhi returns (1,0) in both cases, so the cause/effect congruence that decides the relation depends on which side gets feedback. `OR` shows the same pattern at (1,0) vs (0,1): $\mathbb{E}_\pi[\Phi]$ 1.301 vs 1.077. This is the same tie-breaking family as the Wave 95 De Morgan `big_phi` asymmetry. Reproducer: `repros/repro_wave104_one_sided_broadcast_swap_relation_asymmetry.py` (exits 1).

Macro Φ and TRUE_MACRO mass are swap-symmetric for XOR/AND, so the headline macro findings are unaffected; only full-CES $\mathbb{E}_\pi[\Phi]$ comparisons between (1,0) and (0,1) for XOR/OR are contaminated.
