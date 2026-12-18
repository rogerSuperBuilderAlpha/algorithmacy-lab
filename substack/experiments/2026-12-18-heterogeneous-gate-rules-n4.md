# One Majority Gate on the Algorithm Can Collapse an Organization—While Two Majority Gates at the Edge Can Beat All-XOR

In our previous 4-node studies of algorithmic organizations using Integrated Information Theory (IIT 4.0) and PyPhi, every actor in the organization used the same decision rule: all `AND` (strict consensus), all `XOR` (contrastive sensitivity), or all `MAJ` (majority averaging).

Real organizations do not work that way. An algorithm may run one kind of logic while human decision-makers, external counterparties, and institutional rules run others. So we ran the complete mixed-rule grid: all `3^4 = 81` combinations of `{AND, XOR, MAJ}` across a fixed, strongly connected 4-node organization—Human (`H`), Algorithm (`A`), Counterparty (`C`), and Institutional Rule (`I`)—plus a 6-corner noise sweep (`111` unique networks and `20,877` exact IIT 4.0 `sia()` evaluations in total).

## Three Surprises From the 81-Organization Grid

We pre-registered six hypotheses before running a single PyPhi call. Three were supported (`H1`, `H5`, `H6`) and three were refuted (`H2`, `H3`, `H4`)—and the refutations are where the real organizational insight lives.

### 1. A Mixed Organization Beats All-XOR

On the homogeneous baseline (`eps = 0.05`), `XOR^4` (`0.416703` bits) beats `AND^4` (`0.047140` bits) and `MAJ^4` (`0.000000` bits), as expected (`H1` supported).

Yet across all 81 heterogeneous organizations, **uniform `XOR^4` is not number one.** The highest mean 4-node integration belongs to **`XOR-XOR-MAJ-MAJ`** (`0.424538` bits)—contrastive `XOR` on the Human and Algorithm hubs, paired with majority-averaging `MAJ` on the Counterparty and Institutional Rule. Putting contrastive logic at the core and stabilizing majority logic at the institutional edge integrates *more* strongly on average than making every node contrastive.

### 2. Where You Put a Single `XOR` Node Flips Completely Between `AND` and `MAJ` Organizations

Can a single contrastive (`XOR`) actor rescue an otherwise `AND` or `MAJ` organization? We predicted it would work at least 3 of 4 positions (`H3`), and that the central hubs would always beat the peripheral counterparty (`H4`). Both were refuted by an exact, complementary pattern:

- In an **all-`AND`** organization (`0.047140` bits), switching the **Algorithm `A`** or **Counterparty `C`** to `XOR` **doubles** integration to `0.094279` bits (`2.00×`), while switching the **Human `H`** or **Institution `I`** does nothing (`0.047140` bits).
- In an **all-`MAJ`** organization (`0.000000` bits), the **exact opposite** two positions work: switching **Human `H`** (`0.228260` bits, rank #6 overall) or **Institution `I`** (`0.079403` bits) creates strong 4-node integration, while switching **Algorithm `A`** or **Counterparty `C`** leaves integration at `0.000000` bits.

Across all 81 networks, having `XOR` on the Algorithm hub `A` still averages `+26.19%` higher `Φ_4` than having `XOR` on the peripheral Counterparty `C` (`0.114057` vs `0.090384` bits), and mean `Φ_4` rises monotonically with the count of `XOR` nodes (`0.011635 → 0.031729 → 0.086582 → 0.155511 → 0.416703` bits). But individual placement matters so much that the rank correlation is only `ρ = 0.536154` (refuting `H2`'s `0.70` threshold).

### 3. One Majority Gate on the Algorithm Collapses Three `XOR` Nodes to Zero

The starkest result in the grid is **`XOR-MAJ-XOR-XOR`**: even when the Human, Counterparty, and Institutional Rule all run `XOR`, placing a single majority-averaging `MAJ` gate on the stateless central Algorithm `A` collapses 4-node integration to **exact `0.000000` bits** across all 16 states. Every other 3-`XOR` configuration stays between `0.114130` and `0.340008` bits.

## PyPhi 4.0 Upstream Audit

Following our standing research rule, we audited PyPhi 4.0 (`b78d0e342`) live during the sweep and reproduced **7 of 9** upstream software defects—including `2,552 / 18,765` negative raw `sia.phi` values (down to `-3.229849` bits), `125 / 1,056` raw node-relabeling asymmetries (0 clamped), `102 / 192` singleton returns and `46 / 192` inconsistent `NullPhiStructure` returns from `maximal_complex()`, a `ValueError` crash in `ExplicitTPM.conditionally_independent()` on valid 2-D state-by-node TPMs, `76 / 76` live `StateUnreachableError` pickle doublings, `1e-9` ghost edges in `infer_cm()`, and `32 / 63` asymmetric cut matrices from `_cut_matrices(4, symmetric=True)`—with zero on-disk changes to `site-packages/pyphi/`.

*Study code, pre-registered hypotheses, and full JSON results:* `org_frontier/studies/heterogeneous_gate_rules_n4/`.
