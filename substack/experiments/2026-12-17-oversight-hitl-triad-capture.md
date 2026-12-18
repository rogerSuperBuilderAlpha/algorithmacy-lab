# When human oversight stays a rubber stamp, breaks the triad, or gets captured

*Study: [`org_frontier/studies/oversight_hitl_triad_capture/`](../../org_frontier/studies/oversight_hitl_triad_capture/) · Exact IIT 4.0 (`pyphi b78d0e342`) · 132 systems (4 base `n = 3` + 128 `n = 4`)*

Put a human auditor `O` on top of an algorithmic triad—worker `W`, platform `S`, and counterpart `C`—and ask a plain structural question: does human-in-the-loop oversight actually change who holds the coordination together?

We tested 128 four-node arrangements across four canonical platform rules (`AND`, `OR`, `XOR`, and matched-sign asymmetric `VETO`) and four real-world oversight designs: passive audit logs, kill-switch vetoes, intermittent sampling (`p ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`), and co-determining governance. All six hypotheses were pre-registered before running a single calculation; three were supported and three were overturned in ways that sharpen the theory.

## 1. Passive audit logs are 100% rubber stamps

Across all 16 passive audit-log designs—whether the auditor logs the platform's output `S`, logs the majority vote of all three participants, computes a full parity checksum `W ⊕ S ⊕ C`, or runs a noisy log—the four-node whole-system integration is **exactly `0.0000`** in every single case. The auditor never enters the irreducible core, and the underlying `{W, S, C}` triad's `Φ` does not budge by even `10⁻⁹`.

More transparency or richer logging does not bring a human into the coordination. Without a causal path back into the system, an auditor is mathematically an audience.

## 2. Inhibitory kill-switches break the triad and create a platform–auditor dyad

Giving the auditor a reactive kill-switch (`O' = S`, `S' = g(W, C) ∧ ¬O`) does not produce a four-node human-AI-worker core. On `AND`, `OR`, and `VETO`, whole-system `Φ` stays **`0.0000`**, the original `{W, S, C}` triad collapses (from `2.00` down to `0.00` on `AND`/`VETO` and `0.0690` on `OR`), and the **platform–auditor dyad `{S, O}`** takes over as the sole maximal complex at `Φ = 2.0000`.

When the kill-switch is applied intermittently with probability `p`, the `AND` and `VETO` triads lose their integration **linearly**: `Φ_WSC = 2(1 − p)` (`2.00 → 1.80 → 1.50 → 1.00 → 0.50 → 0.00`). Between `p = 0.50` and `p = 0.75`, the arrangement crosses a sharp boundary: the triad stops being the dominant core and `{S, O}` captures the top.

## 3. Approval gates and co-determination: half of all active cores are still captured

Even when the four-node system `{W, S, C, O}` achieves strictly positive whole-system `Φ`, **exactly half (21 of 42)** of those systems are still **outscored by a smaller sub-complex** (`{W, S, C}`, `{S, O}`, `{W, S}`, `{S, C}`, or `{W, C, O}`).

- **Conjunctive approval (`g(W, C) ∧ O`)** on `AND` and `VETO` is the one case where intermittent sampling immediately turns four-node `Φ` positive at `p = 0.1` (`0.04 → 0.11 → 0.28 → 0.54`), yet the triad `{W, S, C}` still outscores it at `2.00` until `p = 1.0`, where four-node `Φ` jumps discontinuously to **`3.0000`** and absorbs `O` cleanly into a strict unique `{W, S, C, O}` core. On `OR`, the same approval gate collapses the triad into `{S, O}`; on `XOR`, `O` stays completely outside across the entire `p` sweep.
- **Parity co-determination (`codet_joint_party_xor`)**, where `O` reads both parties (`O' = W ⊕ C`) and both parties jointly depend on `S` and `O`, is the only architecture that absorbs `O` into a **strict unique 4-node core across all four gates (4/4)**. By contrast, wiring every node into a dense `codet_full_ring` absorbs **0/4**—more connections do not guarantee a unified 4-node core.

## What this means for governance—and for PyPhi

For organizational design, "human-in-the-loop" is not one mechanism. Passive audit logs are zero-effect rubber stamps; reactive kill-switches squeeze out the parties and lock the platform and auditor into a `{S, O}` dyad; and even genuine four-way coupling splits the core half the time unless the oversight rule matches the polarity or parity of the underlying platform gate.

Running the 2,080 states also surfaced a **new upstream PyPhi 4.0 bug**: `StateUnreachableError` (`pyphi/exceptions.py:16-22`) double-formats its error message whenever it crosses a `multiprocessing` / `ProcessPoolExecutor` boundary, alongside live counts of `maximal_complex()`'s `NullPhiStructure` `AttributeError` (1,672 states) and silent tie-dropping (93 of 132 systems). Every number and reproducer is in [`FINDINGS.md`](../../org_frontier/studies/oversight_hitl_triad_capture/FINDINGS.md) and [`results/pyphi_audit.json`](../../org_frontier/studies/oversight_hitl_triad_capture/results/pyphi_audit.json).
