# Closing the Loop: Why a Pipeline Only Becomes One Integrated System When the Outcome Feeds Back

**Study:** [`org_frontier/studies/feedforward_vs_recurrent_loop_n4/`](../../org_frontier/studies/feedforward_vs_recurrent_loop_n4/)  
**Date:** December 18, 2026

Picture a simple decision pipeline. An **input sensor `I`** collects a case. An **algorithm `A`** scores it. A **human reviewer `H`** checks the score. An **outcome `O`** is recorded. Information flows one way: `I → A → H → O`.

Integrated Information Theory (IIT 4.0) says a one-way pipeline like this cannot be an integrated whole: integration needs loops. We tested that claim directly, and then asked what happens when two different loops are closed:
- a **global loop `O → I`**, where the outcome feeds back into the next input (strength `fb`);
- a **local loop `H → A`**, where the reviewer's judgement feeds back into the algorithm (strength `sc`).

We computed exact IIT 4.0 `Phi` with PyPhi for **105 networks**, checking every multi-node subgroup in every state (**19,888 exact calculations**). All three controls passed.

---

### 1. A One-Way Pipeline Has Exactly Zero Integration

With both loops open (`fb = 0, sc = 0`), `Phi` was **exactly `0.000000`** for every subgroup and every state, under all three gate rules (`AND`, `XOR`, `MAJ`). Adding noise anywhere from 0% to 50% did not change that. IIT's feedforward result holds exactly in PyPhi 4.0 for this pipeline.

### 2. A Local Reviewer–Algorithm Loop Stays Local — Except Under `XOR`

With only the local loop closed (`fb = 0, sc = 1`), we expected the winning group to be exactly the reviewer–algorithm pair `{A, H}`. Under `AND` and `MAJ` that is what happened: `{A, H}` won all 8 states with positive `Phi`, and `I` and `O` were never included.

Under `XOR`, though, the full local loop produced **zero `Phi` everywhere**. The `{A, H}` pair only wins under `XOR` when the local feedback is partial (`sc = 0.50`, 16/16 states). Closing a loop is not enough; the rule inside the loop matters too.

### 3. The Global Loop Pulls the Whole Pipeline Together — Under `XOR`, and Only When Fully Closed

As the global loop `O → I` strengthens, the integration of the full 4-node system rises steadily for every rule. At full global closure (`fb = 1, sc = 0`):
- Under **`XOR`**, all four nodes `{I, A, H, O}` form the winning complex in **16/16** states (`1.508465` bits).
- Under **`AND`** and **`MAJ`**, the 4-node system never wins outright. The winners are the three-node groups `{I, H, O}` (8/12) and `{I, A, O}` (4/12).

There is also a gap in the middle. Under `XOR`, at `fb = 0.50` and `0.75`, the human reviewer `H` drops out and `{I, A, O}` wins all 16 states. `H` only comes back when the outcome fully determines the next input.

### 4. Adding the Local Loop on Top of the Global Loop Weakens the Whole

When both loops are fully closed (`fb = 1, sc = 1`), `XOR` 4-node integration falls from `1.508465` to `0.436225` bits — a **71% drop**. The four nodes still win together, but less strongly. Across the whole grid, `XOR` averages `0.269263` bits, while `AND` and `MAJ` both average `0.063687` bits. `AND` and `MAJ` came out identical because, with two inputs, our `MAJ` rule is OR, which is just `AND` with every yes and no swapped.

### 5. PyPhi 4.0 Upstream Audit

The runs reproduced **8 of 10** known upstream PyPhi 4.0 issues (pinned `b78d0e342`), including 296 negative raw `sia.phi` values (minimum `-1.781884` bits), 9/704 raw relabeling asymmetries, `+4` false edges in `infer_cm()` from a `1e-9` change, 1,140 `StateUnreachableError` pickle-doubling events at zero noise, a crash in `conditionally_independent()` on 2D tables, and 32/63 asymmetric "symmetric" cut matrices. None of the 77 PyPhi source files was modified.
