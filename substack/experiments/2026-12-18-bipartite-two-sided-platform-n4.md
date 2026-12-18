# Who Wins When Buyers and Sellers Leave the Platform? Exact IIT 4.0 on Two-Sided Matching

On a two-sided platform, buyers and sellers usually never deal with each other directly. The platform's matching algorithm pairs them, and a posted market price tells each side what to expect. A natural worry follows: if the platform sits between the two human sides, does the platform become the system's real center, pushing buyers and sellers out? And if buyers and sellers start dealing directly (disintermediation), do they get that center back?

We tested both questions with **Integrated Information Theory (IIT 4.0)** and **PyPhi** (`pyphi.new_big_phi.sia()`) on a four-party model:

- **`B` (Buyer)** and **`S` (Seller):** at `d = 0`, each responds only to the matcher `M` and the price `P`. As off-platform disintermediation `d` grows, direct contact with the other side replaces the matcher's input.
- **`M` (Algorithmic Matcher):** matches `B` and `S`, and is driven by the market price `P` with price-feedback weight `p`.
- **`P` (Market Price):** aggregates `B` and `S`, and is set by the matcher's pricing `M` with weight `p`. Together, `p` controls the `P <-> M` loop.

We evaluated **105 unique 4-node networks** across `d in {0.0, 0.25, 0.50, 0.75, 1.0}`, `p in {0.0, 0.50, 1.0}`, three rules (`AND`, `XOR`, `MAJ`), and six noise levels, totaling **21,183 exact `sia()` calls**. For each state we asked which group of parties forms the most integrated complex. All hypotheses were pre-registered before any run.

---

## 1. Pure Platform Intermediation Does Not Reliably Push Out Buyers and Sellers

At `d = 0` with full price feedback (`p = 1`), we expected the platform dyad `{M, P}` to win and both human sides to drop out. That happened only partly, and only under `MAJ`: `{M, P}` won 6 of 11 positive states (54.5%), but buyer and seller inclusion was still 36.4%.

Under `AND`, the winners were cross-side pairs such as `{B, M}` and `{S, P}`, and each human side was included 45% of the time. Under `XOR`, the whole four-party system `{B, S, M, P}` won all 4 positive states. A platform that mediates every interaction does not, by itself, become the center.

## 2. Disintermediation Removes the Matcher, but Often Keeps the Price

At full disintermediation (`d = 1`), both humans were in the winning complex at least half the time in 8 of 9 cases. But the buyer–seller pair `{B, S}` itself won at least half the positive states in only 3 of 9.

Without price feedback (`p = 0`), the market price stayed attached to the humans. Under `XOR`, `{B, S, P}` won all 8 positive states. The matcher dropped out (`M` inclusion 0%), but the price did not.

The strongest integration in the whole study appeared at full disintermediation **with** full price feedback under `XOR`: `{B, S, M, P}` won all 16 states at `1.508465` bits. Direct contact between buyer and seller, combined with a closed price loop between matcher and price, tied all four parties together. Under `MAJ` at the same point, the platform dyad `{M, P}` still won 8 of 13 positive states.

## 3. The Hybrid Middle Is Not Where Integration Peaks

We expected a mix of platform mediation and direct contact (`d = 0.50`) to maximize integration of the full four-party system. It did so in only 1 of 9 combinations of price feedback and rule (`p = 0.5`, `XOR`).

Without price feedback, four-party integration fell steadily as disintermediation rose, for all three rules. With full price feedback under `XOR`, it rose steadily with disintermediation, from `0.115397` to `1.508465` bits, passing through a stretch at `d = 0.5` to `0.75` where `{M, P}` won most states.

Across the 45-cell main grid, average four-party integration ordered `XOR (0.192101) > AND (0.095334) > MAJ (0.039740)` bits. At the pure-platform corner, though, `AND (0.182093)` beat `XOR (0.115397)`.

## 4. Noise Sweep & PyPhi 4.0 Engineering Audit

- **Noise:** Only 1 of 12 corner noise curves decreased from `eps = 0.0`. At zero noise, 12 to 15 of the 16 states cannot be reached (163 unreachable states in total), which pulls the average down. From `eps = 0.01` to `0.50`, all 12 curves fall steadily to `0.0`.
- **PyPhi 4.0 audit (7/9 reproduced):** No byte of `site-packages/pyphi/` was changed (77-file SHA-256 identical before and after). We reproduced:
  - negative raw `sia.phi` (1,630 of 16,743 calls, minimum `-4.158639` bits);
  - raw relabeling asymmetries (217 of 4,224 paired calls, up to `1.757669` bits, none after clamping). 106 of these came from swapping the identical buyer and seller, which is a pure ordering artifact;
  - `1e-9` ghost-edge sensitivity in `infer_cm()` (+2 false edges);
  - `maximal_complex()` returning `NullPhiStructure` (7 of 48 states, which raises `AttributeError` on `.node_indices`);
  - `ExplicitTPM.conditionally_independent()` crashing on a valid 2D state-by-node TPM (`pyphi/tpm.py:329-343`);
  - `StateUnreachableError` messages doubled after passing through `ProcessPoolExecutor`;
  - `_cut_matrices(4, symmetric=True)` returning 32 of 63 asymmetric matrices (`pyphi/partition.py:739`).

---

*Full pre-registered hypotheses, exact code, and JSON results live in `org_frontier/studies/bipartite_two_sided_platform_n4/`.*
