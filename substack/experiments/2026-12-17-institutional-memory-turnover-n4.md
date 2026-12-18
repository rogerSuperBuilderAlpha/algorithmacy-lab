# When staff turn over, a shared playbook keeps the team intact—while platform-locked memory can take over

*Experiment post, 17 December 2026. Study: `org_frontier/studies/institutional_memory_turnover_n4/`.*

What happens to an organization's coordination when people leave and new hires start from scratch? And does it
matter where the organization stores its memory—in a shared playbook everyone can read, inside a platform's
own closed memory, or through direct senior-to-junior apprenticeship?

We tested this in an exact four-node model using Integrated Information Theory (IIT 4.0, PyPhi `b78d0e342`):
a Senior (`S`), a Junior (`J`), a Platform (`P`), and an Institutional Memory or Playbook (`M`), with
5% baseline execution noise. At each step, the Junior—or in a second test, both Senior and Junior—resets to
an uninformed coin-flip state with turnover probability `p_turn` ranging from `0` to `1`. We compared four
memory setups across two coordination rules (conjunctive `AND` and parity `XOR`), 144 cells in total, after
locking six falsifiable predictions in advance.

**The main answer: platform-locked memory only takes over when BOTH humans turn over under conjunctive rules.**

- **Platform-proprietary memory (A3):** Here the platform and memory form a closed loop (`P ↔ M`) that
  humans only see through `P`. Under `AND` rules, the `{P, M}` core holds a constant integration score
  (`Φ = 0.806`) no matter how fast people leave.
  - If **both** Senior and Junior turn over at the same rate, `{P, M}` takes over as the system's maximal
    complex at `p_turn = 0.35` and stays in charge all the way to complete turnover (`p_turn = 1.0`), where it
    is the only integrated unit left.
  - If **only** the Junior turns over, `{P, M}` never takes over. The surviving Senior anchors the
    three-node group `{S, P, M}` at `Φ = 1.477`—well above `{P, M}`'s `0.806`—all the way to `p_turn = 1.0`.
    One stable human keeps the platform-memory loop from capturing the organization.

- **Shared playbook (A2) vs. mutual apprenticeship (A4):** Neither architecture ever lets a human-excluding
  core take over (64/64 cells below complete turnover remain human-inclusive).
  - Under `AND` rules, the **shared playbook (A2)** keeps the full four-node organization `{S, J, P, M}`
    together as the maximal complex longer than A3: up to `p_turn = 0.20` under Junior-only turnover (vs.
    `0.10` in A3), and all the way to **`p_turn = 0.85`** under symmetric turnover (vs. `0.10` in A3).
  - **Mutual apprenticeship (A4)**, where Senior and Junior hand off directly while Senior shares `M`,
    produces the single highest integration score in the entire study inside the three-node working triad
    `{S, J, P}` (`Φ = 4.600` at zero turnover). Because `M` only talks to the Senior, the playbook sits just
    outside that core, and under high Junior turnover the system falls back to the Senior–Playbook pair
    `{S, M}` (`Φ = 0.835`).

**Three surprises that refuted our predictions:**

1. **Equal turnover can beat lopsided turnover.** In 18 of 42 interior cases, whole-system `Φ` was strictly
   *higher* when both Senior and Junior turned over than when only the Junior turned over (for example,
   `1.319` vs. `0.791` in A2 `AND` at `p_turn = 0.35`). When only the Junior is unstable, the weakest cut
   cleanly peels the Junior off from the rest of the group. When both humans weaken together, no single node
   is cheap to sever, pushing the minimum cut to a three-part split and even causing a temporary upward jump
   in A2 `AND` from `1.140` (`p = 0.20`) to `1.319` (`p = 0.35`).
2. **Complete Junior turnover (`p_turn = 1.0`) zeroes the whole group everywhere—but `XOR` wipes out the
   survivors too.** As predicted, turning the Junior into pure noise every step forces whole-system `Φ = 0`
   in all 8 architecture-rule combinations. Under `AND`, the remaining `{S, P, M}` triad survives in A2, A3,
   and A4 (`0.794–1.477`). Under `XOR`, every subset that excludes `J` drops to `Φ = 0` identically—even
   at zero turnover—because averaging over an excluded node's unknown prior state acts like a one-time pad on
   a parity gate, erasing backward causal signal.
3. **PyPhi itself turned up a dead-code bug and tie-dropping.** Auditing our 144-cell run uncovered an
   unreachable `if partitions == "GENERAL":` check inside `if partitions is None:` in
   `pyphi/new_big_phi/__init__.py:350–352`, alongside 2,259 negative-`Φ` evaluations (breaking node-order
   symmetry on 3/5 checked cases) and 50 positive states where `maximal_complex()` silently drops tied
   winning subsets.

*Full numbers, controls (C1–C3 all pass), and PyPhi audit details are in
[`org_frontier/studies/institutional_memory_turnover_n4/FINDINGS.md`](../../org_frontier/studies/institutional_memory_turnover_n4/FINDINGS.md).*
