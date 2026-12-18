# Tired Humans, Reliable Algorithms: When Unequal Channel Noise Decides Who Stays in the Loop

When people work with an algorithm, the two sides are rarely equally reliable. People get tired, distracted, and inconsistent; software repeats the same rule every time. Does an ultra-reliable algorithm push fatigued humans out of the decision loop? And does a noisy algorithm hand the loop back to the humans?

We tested this with **Integrated Information Theory (IIT 4.0)** and **PyPhi** (`pyphi.new_big_phi.sia()`) on a fixed four-party feedback system:

- **`H1`, `H2` (two humans):** each reads the other human, the algorithm `A`, and the outcome `O`. Both have the same channel noise `eps_H`.
- **`A` (algorithm):** reads both humans and the outcome, with its own channel noise `eps_A`.
- **`O` (outcome):** reads both humans and the algorithm, with a fixed baseline noise of `0.05`.

Every node reads the other three, so the wiring never changes. Only the noise on each channel changes. We swept `eps_H` and `eps_A` over {0.01, 0.05, 0.15, 0.30, 0.50} under three rules (`AND`, `XOR`, `MAJ`), plus corners where the humans or the algorithm are fully deterministic: **108 unique 4-node networks** and **43,494 exact `sia()` calls**.

---

## 1. Integration Peaks When Everyone Is Equally Noisy, Not When Everyone Is Reliable

We expected the lowest noise to give the strongest four-party integration (**H3**). It did not. At `(eps_H, eps_A) = (0.01, 0.01)`, mean `Phi_4` was **AND 0.146765**, **XOR 0.853571**, **MAJ 0.276582** bits.

The peak for every rule was at **`(0.05, 0.05)`**: **AND 0.518736**, **XOR 3.016929**, **MAJ 0.476421** bits. That is the matched diagonal (**H2 supported**), and `0.05` is exactly the outcome's own noise. Under `XOR`, the four-party complex `{H1, H2, A, O}` wins all 16/16 states across a band around matched noise.

In plain terms: **a system holds together best when the humans, the algorithm, and the outcome are about equally noisy, not when the channels are as clean as possible.**

---

## 2. A Reliable Algorithm Does Not Push Out Tired Humans Under XOR

At fatigued humans with a near-perfect algorithm, `(eps_H = 0.30, eps_A = 0.01)`, we predicted the algorithm–outcome pair `{A, O}` would win and both humans would drop below 50% inclusion (**H1**). This held only under `MAJ`: `{A, O}` won 8/14 positive states (57.14%), with each human at 42.86%.

- **AND:** `{A, O}` won only 3/11 states (27.27%).
- **XOR:** `{A, O}` won 0/16 states. The full four-party complex won **16/16**, and both humans stayed at **100%** inclusion.

Both humans are fully expelled only when they become coin flips (`eps_H = 0.50`): under `AND` and `MAJ`, `{A, O}` then wins every positive state.

---

## 3. A Noisy Algorithm Gives the Loop Back to the Humans Only Under XOR

At reliable humans with a coin-flip algorithm, `(eps_H = 0.01, eps_A = 0.50)`, the algorithm dropped to **0%** inclusion under every rule. But the human triad `{H1, H2, O}` came back only under **XOR**, where it won **16/16** states (**H4 refuted** as a general rule). Under `AND` and `MAJ`, `{H1, H2, O}` never won uniquely; the winners were human dyads `{H1, H2}`, `{H1, O}`, and `{H2, O}`.

Across the grid, `XOR` integrates most strongly, but `MAJ` beats `AND`: grand mean `Phi_4` is **XOR 0.599415 > MAJ 0.122245 > AND 0.094660** bits (**H5 refuted**).

---

## 4. PyPhi 4.0 Engineering Audit

Running these networks reproduced **8/9** upstream PyPhi 4.0 defects without changing a single byte of the installed package (77-file SHA-256 identical): 669 negative raw `sia.phi` values (min -3.158880 bits); 753/26,400 raw relabeling asymmetries, including 296 under the symmetric `H1 <-> H2` swap (0 after clamping); `infer_cm()` dropping 135 edges in the 27 networks with a coin-flip channel; a `1e-9` perturbation adding a ghost edge; `maximal_complex()` returning `NullPhiStructure` on 7/48 states; `conditionally_independent()` crashing on valid 2D TPMs; `StateUnreachableError` messages doubling when passed between processes; and `_cut_matrices(4, symmetric=True)` returning 32/63 asymmetric matrices.

---

*Full pre-registered hypotheses, exact code, and JSON results live in `org_frontier/studies/asymmetric_noise_channel_triad_n4/`.*
