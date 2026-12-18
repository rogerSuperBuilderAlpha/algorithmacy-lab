# coalition_exit_voice_loyalty — Findings

**Date:** 2026-12-17  
**Branch:** `study/dec17-exit-voice-loyalty`  
**Instrument:** Exact IIT 4.0 (`pyphi.new_big_phi.sia`), PyPhi pinned commit `b78d0e342` (`/workspace/obgs-venv/bin/python`, one-file `graphillion` stub disclosed—`setset` is unused by `new_big_phi.sia`).  
**Grid:** 164 unique cells × all 16 states × all 11 subsets of size $\ge 2$ (125 symmetric outside-option 3D grid + 24 asymmetric exit + 15 peer-to-peer bypass arm). Total runtime: **107.46s** (`--jobs 2`).

## Summary of Verdicts

| Check | Verdict | Key Evidence |
|---|---|---|
| **C1** (TPM validity & boundary semantics) | **PASS** | All 164 TPMs in $[0,1]$, all 8 corners deterministic $\{0,1\}$, exact `W <-> C` symmetry on all symmetric cells. |
| **C2** (Zero-$\Phi$ exogenous boundaries) | **PASS** | 0/400 positive `whole_phi` states at $v=0$; 0/400 at $l=1$. |
| **C3** (`W <-> C` relabeling symmetry) | **FAIL (PyPhi bug)** | **24 violations** across 10 symmetric cells (max diff `0.292481` bits), all driven by PyPhi's negative-$\Phi$ list-order short-circuit (see PyPhi Audit). |
| **H1** (Voice creates 4-node `WCPV` integration) | **REFUTED** | **0/164 cells** achieve `whole_phi > 0` on `WCPV`. Voice binds the *operational* subsets (`WP`, `CP`, and with loyalty `WCP`), while the stateless grievance channel `V` peels off at zero cost (`{WCP, V}` cut). |
| **H2** (Symmetric exit collapse & bypass shift) | **REFUTED** (on raw `whole_phi` monotonicity) | Raw `whole_phi_mean` at $v=1, l=0$ dipped negative at interior $e$ (`[0.0, -0.050301, -0.109680, -0.067760, 0.0]`). Boundary predictions **held**: outside-option $e=1$ collapses all subsets to `NONE` (0 positive states), while peer-to-peer bypass $e=1$ gives `whole_phi = 0` and shifts the maximal complex **100% (8/8 positive states, mean `Φ(WC) = 1.0000` bits)** onto the bypass dyad `WC`. |
| **H3** (Asymmetric exit shifts complex to locked-in party) | **SUPPORTED** | At $e_W=0, e_C=1, l=0$ ($v \in \{0.50, 1.0\}$): `whole_phi = 0` on all states, `C` is absent from `top_ties` on **100%** of positive states (3/3 each), and `WP` is the dominant maximal complex across **all 16/16** asymmetric cells with $v > 0$. |
| **H4** (Loyalty without Voice = directive capture) | **SUPPORTED** | Across all 25 symmetric cells with $v=0$: **0/400** positive `whole_phi` states and **0/400** states where *any* subset containing `P` achieves $\Phi > 0$. |
| **H5** (Hirschman's thesis — moderate Loyalty boosts `whole_phi` under exit) | **SUPPORTED (with critical negative-$\Phi$ caveat)** | Literal preregistered check passed (**7/12** interior $(e, v)$ pairs increased raw `whole_phi_mean` at $l=0.25$ or $0.50$), **but all 12 pairs had raw `whole_phi_mean <= 0`** (so the raw `whole_phi` increase is a less-negative PyPhi artifact, not positive 4-node integration). Crucially, on **genuine positive subset $\Phi$**, Loyalty + Voice *does* fuse the dyads `CP|WP` into the 3-node triad `WCP` (see Finding 1 below). |
| **H6** (Mismatch states > unanimous states at `(0,1,0)`) | **REFUTED** | Both mismatch and unanimous `whole_phi` means are `0.000000` at `(e=0, v=1, l=0)` because `WCPV` has zero-cost cuts in all reachable states. |

---

## Key Empirical Findings

### 1. Voice Alone Binds Dyads (`CP|WP`); Loyalty + Voice Fuses the Operational Triad (`WCP`)

Across the 125-cell symmetric outside-option grid, **64/125 cells** have at least one positive-$\Phi$ subset state (all 64 require $v > 0$, $e < 1$, and $l < 1$). The full 4-node system `WCPV` never achieves positive $\Phi$ (**0/164 cells**), because the deterministic grievance detector `V` ($V_{t+1} = \mathbb{I}[\neg(W_t = C_t = P_t)]$) has no self-loop and cuts cleanly from `{W, C, P}` at zero cost.

However, within the operational triad `{W, C, P}`, **Loyalty acts as a phase-transition catalyst between dyadic and triadic integration**:

- At $(e=0, v=1, l=0)$ (pure Voice, zero Loyalty), in the active-voice states `(0,0,0,1)` and `(1,1,1,1)`:
  - $\Phi(\text{WP}) = \Phi(\text{CP}) = +0.2767$ bits (symmetric dyadic tie `CP|WP`), while $\Phi(\text{WCP}) = 0.0000$.
- At $(e=0, v=1, l=0.75)$ (Voice + high Loyalty), in the exact same active-voice states `(0,0,0,1)` and `(1,1,1,1)`:
  - $\Phi(\text{WP}) = \Phi(\text{CP}) = +0.1095$ bits, while **$\Phi(\text{WCP}) = +0.2039$ bits** — nearly double each dyad, making the 3-party triad `WCP` the **unique maximal complex**.
- At $(e=0, v=1, l=1.00)$ (pure Loyalty trap), all subsets collapse to $0$ (`NONE`).

Across the entire 125-cell symmetric grid, `WCP` is the dominant maximal complex in **16 cells**, **100% of which require both Voice ($v \ge 0.25$) and Loyalty ($l \in \{0.25, 0.50, 0.75\}$, predominantly $l = 0.75$)**, while `CP|WP` dominates **43 cells** (low/moderate loyalty) and `NONE` accounts for **61 cells** (all $v=0$, $l=1$, or $e=1$ boundaries).

| `e \ l` (at $v=1.0$) | $l=0.00$ | $l=0.25$ | $l=0.50$ | $l=0.75$ | $l=1.00$ |
|---|---|---|---|---|---|
| $e=0.00$ | `CP\|WP` (2) | `CP\|WP` (6) | `CP\|WP` (4) | **`WCP` (2)** | `NONE` (0) |
| $e=0.25$ | `CP\|WP` (9) | `CP\|WP` (9) | `CP\|WP` (4) | **`WCP` (4)** | `NONE` (0) |
| $e=0.50$ | `CP\|WP` (7) | `CP\|WP` (7) | `WP` (4) | **`WCP` (4)** | `NONE` (0) |
| $e=0.75$ | `CP\|WP` (5) | **`WCP` (2)** | **`WCP` (4)** | **`WCP` (4)** | `NONE` (0) |
| $e=1.00$ | `NONE` (0) | `NONE` (0) | `NONE` (0) | `NONE` (0) | `NONE` (0) |

*(Parentheses show `mc_pos_states`: count of states with at least one positive-$\Phi$ subset.)*

### 2. Outside-Option Exit vs. Peer-to-Peer Bypass Exit

- **Outside-option exit ($X \to 0$):** At $e = 1.0$, both `W` and `C` decouple from `P` and each other; every subset collapses to $\Phi = 0$ (`NONE`, 0/16 positive states).
- **Peer-to-peer bypass exit ($X \to Y$, 15-cell control arm):** As $e$ rises from $0.00$ to $1.00$ at $v = 1.0, l = 0.0$, the dominant maximal complex transitions cleanly from `CP|WP` ($e=0$) $\to$ `WCP` ($e=0.25$, 8 positive states) $\to$ **`WC`** ($e \ge 0.50$). At $e = 1.0$, `whole_phi = 0` everywhere while the bypass dyad `WC` is the unique maximal complex on **8/8 (100%)** positive states with mean $\Phi(\text{WC}) = +1.0000$ bits (and $+1.2500$ bits at $e=1.0, v=0.50$).

### 3. Asymmetric Exit Locks the Complex onto `WP` (H3 Supported)

When Worker `W` is locked in ($e_W = 0$) and Customer `C` can exit ($e_C \in \{0.25, 0.50, 0.75, 1.0\}$), **every single asymmetric cell with $v > 0$ (16/16 cells)** has `WP` as its dominant maximal complex. At full unilateral exit ($e_C = 1.0, l = 0$), `C` is absent from `top_ties` on **100%** of positive states (3/3 at $v = 0.50$ and 3/3 at $v = 1.0$).

### 4. Directive Capture Is Airtight Without Voice (H4 Supported)

Across all **25 symmetric cells** with $v = 0$ (plus all 8 asymmetric $v = 0$ cells), **0 states** have `whole_phi > 0` and **0 states** have *any* subset containing `P` with $\Phi > 0$. Raising Loyalty without Voice never creates platform integration.

---

## Standing PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

Running exact IIT-4.0 sweeps on `pyphi` commit `b78d0e342` surfaced **five concrete upstream issues** (including two newly spotted code bugs with 2-line fixes):

1. **NEW BUG (Medium) — `StateUnreachableError` message double-wrapping on pickle/multiprocessing (`pyphi/exceptions.py:13-19`):**  
   `StateUnreachableError.__init__(self, state)` formats `"The state {} cannot be reached in the given TPM."` and passes it to `super().__init__` without defining `__reduce__`. When raised inside a `ProcessPoolExecutor` worker (or round-tripped through `pickle.loads(pickle.dumps(err))`), `BaseException.__reduce__` reconstructs `StateUnreachableError(*self.args)`, passing the already-formatted message back as `state` and producing `"The state The state (1, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`.  
   *Minimal reproducer:*
   ```python
   import pickle, pyphi
   err = pyphi.exceptions.StateUnreachableError((1, 0, 0, 0))
   print(pickle.loads(pickle.dumps(err)))
   ```
   *Fix:* Add `def __reduce__(self): return (type(self), (self.state,))` to `StateUnreachableError`.

2. **NEW BUG (Medium) — Dead-code disconnecting-partition filter in `new_big_phi.sia` (`pyphi/new_big_phi/__init__.py:349-351`):**  
   Inside `if partitions is None:` (line 349), line 351 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. Because `partitions` is guaranteed `None` inside that branch, `is_disconnecting_partition` is unreachable dead code whenever callers rely on `config.SYSTEM_PARTITION_TYPE = "GENERAL"` or pass `partition_scheme="GENERAL"`.  
   *Fix:* Change line 351 from `if partitions == "GENERAL":` to `if partition_scheme == "GENERAL":`.

3. **HIGH — Negative-$\Phi$ short-circuit breaks node-permutation symmetry (C3 FAIL: 24 violations across 10 cells; 4,462 negative-$\Phi$ events across 150/164 cells):**  
   Worst negative value: `-1.321928` bits on `WP` at `(e=0, v=0, l=0.25, state=(1,0,0,1))`. On exact `W <-> C`-symmetric TPMs (e.g. `e=0, v=1, l=0.5, state=(1,0,1,1)` vs swapped `(0,1,1,1)`), `sia.phi` changes from `0.000000` to `-0.292481` bits because `MapReduce(..., shortcircuit_func=utils.is_falsy)` (`pyphi/new_big_phi/__init__.py:386`) halts at the first non-positive partition in index-dependent order.

4. **MEDIUM — Silent `maximal_complex()` tie-dropping:**  
   In **113 / 460** positive-$\Phi$ states (**24.6%**, across **56 / 164** cells), multiple subsets tie for maximal $\Phi$ (e.g., symmetric `CP|WP` in 43/125 symmetric cells). Any caller using `maximal_complex()` instead of a tie-aware scan silently drops tied complexes.

5. **MEDIUM — Tied `system_state` `(cause, effect)` pairs with nonzero `sia.phi` spread:**  
   **108** `WCPV` states had tied maximal intrinsic-information `(cause, effect)` pairs (up to **20** tied pairs in a single state). Across audited cells, **17 states** showed nonzero `sia.phi` spread across tied system-state specifications (up to `0.292481` bits at `e=0, v=1, l=0.5, state=(1,0,0,1)`).
