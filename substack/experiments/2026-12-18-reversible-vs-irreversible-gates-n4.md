# Does Reversible Logic Keep Humans and Algorithms More Integrated?

**Study:** [`org_frontier/studies/reversible_vs_irreversible_gates_n4/`](../../org_frontier/studies/reversible_vs_irreversible_gates_n4/)  
**Date:** December 18, 2026

Ordinary logic gates lose information. An `AND` gate that outputs 0 could have received any of three inputs, so the past cannot be recovered. Reversible gates — controlled-NOT, Toffoli, Fredkin — are different: each output state comes from exactly one input state, so nothing is erased.

We asked whether replacing dissipative logic with reversible logic in a four-part human–algorithm system — human `H`, algorithm `A`, outcome `O`, auxiliary buffer `B` — makes the system more integrated under Integrated Information Theory (IIT 4.0), and whether it keeps the human inside the integrated core.

We built a reversible map from four reversible gates and mixed it with `AND`, `OR`, and `MAJ` rules using a reversibility weight `rev` from 0 to 1, plus a coupling `c`. We evaluated 105 networks (60 distinct) with 19,888 exact PyPhi `sia()` computations.

### 1. Reversibility did not increase four-part integration

At full coupling and 5% noise, the fully reversible system has mean four-node `Phi` of `0.039702` bits. The irreversible `AND` and `OR` systems have `0.047140` bits. The highest value on the grid is a partial mix, `rev = 0.25` with `AND`, at `0.055082` bits. The full system `{H, A, O, B}` never uniquely wins in the reversible case (0 of 12 states); the winners are mostly pairs such as `{A, B}` (4 states) and `{H, B}` (3 states).

### 2. Reversibility moved the core away from the human

Human inclusion in the winning complex falls from `81.8%` (`AND`/`OR`) and `75.0%` (`MAJ`) under irreversible logic to `58.3%` under reversible logic. Buffer inclusion rises from `18.2%` (`AND`/`OR`) to `75.0%`.

### 3. A reversible full system can still trigger "unreachable state" errors

The reversible map gives every state exactly one predecessor. Even so, PyPhi raised `StateUnreachableError` 32 times at zero noise, always for smaller subsets. The check (`validate.py:121-132`) looks at the subset after fixing the other nodes at their current values. Turning that check off removes all 32 errors and raises mean winning `Phi` from `0.978759` to `1.239380` bits.

### 4. Checks and PyPhi issues

The `eps = 0.50` null check passed, and PyPhi's files were unchanged. The relabeling check failed: 4 of 704 comparisons changed even after clamping negative `Phi` to zero (up to `0.858846` bits). In total, 9 of 11 known PyPhi 4.0 issues reproduced.
