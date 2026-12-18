# Findings: Heterogeneous Node Logic Rules in Algorithmic Organizations (n = 4)

- **Study path:** `org_frontier/studies/heterogeneous_gate_rules_n4/`
- **Branch:** `study/dec18-heterogeneous-rule-triad-n4`
- **Run date:** 2026-12-18
- **Environment:** `/workspace/obgs-venv/bin/python`, PyPhi pinned `b78d0e342`, `--jobs 2`
- **Runtime:** `146.28 s` (full 111-network sweep + C1–C3 + PyPhi 4.0 upstream audit); quick CI mode `10.54 s`
- **Unused dependency stub disclosure:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is a minimal stub (its `setset` raises `RuntimeError` if invoked). Exact whole-system IIT 4.0 `sia()` never calls `graphillion`; no `site-packages/pyphi/` file was modified on disk (combined SHA-256 across all 77 `pyphi/**/*.py` files before and after: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).

## 1. Scale & Controls

- **Scale:** `111` unique 4-node networks (`81` heterogeneous tuples `{AND, XOR, MAJ}^4` at `eps = 0.05` + `30` additional noise-sweep networks across `6` focal corners × `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`).
- **Exact IIT 4.0 calls:** `18,765` sweep `sia()` calls + `2,112` C2 relabeling `sia()` calls = **`20,877` exact `sia()` calls**.
- **C1 (TPM, Topology & Uniqueness): PASS.** Max TPM error `0.0` at `eps ∈ {0.0, 0.05, 0.50}`; `CM` is strongly connected with trivial automorphism group (size `1`); all `81` main-grid TPMs are pairwise distinct.
- **C2 (Node-Relabeling Clamped Invariance): PASS (with PyPhi raw asymmetries logged).** Across `1,056` paired `sia()` calls on the 6 focal corners under `(H, A, C, I) -> (I, C, A, H)`, **`0/1,056` clamped asymmetries** (`max |ΔΦ_clamped| = 0.0`), while PyPhi produced **`125/1,056` raw negative-cut asymmetries** up to `1.241629` bits.
- **C3 (Maximal-Noise Null & Site-Packages Integrity): PASS.** At `eps = 0.50`, `max Φ_4 = 0.0` across all 6 focal corners; all 77 `site-packages/pyphi/**/*.py` files verified unchanged (`7bf48781...`).

## 2. Hypothesis Verdicts (3 Supported, 3 Refuted)

| Hypothesis | Verdict | Key Empirical Evidence |
|---|---|---|
| **H1** (Homogeneous baseline ordering) | **SUPPORTED** | At `eps = 0.05`, `XOR^4 (0.416703) > AND^4 (0.047140) > MAJ^4 (0.000000)` bits; `unique_4node_rate`: `XOR^4 = 100.0%` (`>= 75%`), `MAJ^4 = 0.0%` (`<= 25%`). |
| **H2** (Monotonic scaling by XOR count `k`) | **REFUTED** | Group means increase strictly (`k=0: 0.011635 < k=1: 0.031729 < k=2: 0.086582 < k=3: 0.155511 < k=4: 0.416703` bits), **but** Spearman `ρ = 0.536154 < 0.70` because `28/81` networks collapse to `Φ_4 = 0.0` and placement creates huge within-`k` spread. |
| **H3** (Single-XOR injection sufficiency) | **REFUTED** | Single-`XOR` injection lifts only **`2/4` sites** in `AND^4` (`A, C` both double to `0.094279` bits = `2.00×`; `H, I` stay at `0.047140`) and only **`2/4` sites** in `MAJ^4` (`H = 0.228260`, `I = 0.079403`; `A, C` stay at `0.000000`), missing the `>= 3/4` bar in both backgrounds. |
| **H4** (Hub vs. peripheral XOR asymmetry) | **REFUTED** | Marginal `Φ_4` when `r_A = XOR` (`0.114057`) beats `r_C = XOR` (`0.090384`) by **`+26.19%`** (`>= 10%`), and hub `H` beats `C` in `MAJ^4` (`0.228260 > 0.0`), **but** in `AND^4` hub `A` **ties** peripheral `C` (`0.094279 == 0.094279`). |
| **H5** (Noise decay across focal corners) | **SUPPORTED** | `6/6` focal corners reach exact `0.0` at `eps = 0.50` and `6/6` decay monotonically for `eps >= 0.01` (and across all `eps >= 0.0`). |
| **H6** (PyPhi 4.0 upstream audit) | **SUPPORTED** | **`7/9`** pre-registered PyPhi 4.0 defects reproduced empirically with `0/77` `site-packages/pyphi/` files modified. |

## 3. Core Scientific Discoveries

### 3.1 A Heterogeneous Organization (`XOR-XOR-MAJ-MAJ`) Beats All-XOR (`XOR^4`)

Across all `81` heterogeneous rule tuples at `eps = 0.05`, the highest mean 4-node integrated information is **not** homogeneous `XOR^4`:

| Rank | Rule Tuple `(H, A, C, I)` | `k` (`XOR` count) | `mean_phi4` (bits) | `unique_4node_rate` |
|---:|---|---:|---:|---:|
| 1 | `XOR-XOR-MAJ-MAJ` | 2 | **`0.424538`** | `56.2%` |
| 2 | `XOR-XOR-XOR-XOR` | 4 | `0.416703` | `100.0%` |
| 3 | `MAJ-XOR-XOR-XOR` | 3 | `0.340008` | `12.5%` |
| 4 | `XOR-XOR-XOR-MAJ` | 3 | `0.250294` | `18.8%` |
| 5 | `MAJ-XOR-MAJ-XOR` | 2 | `0.242378` | `0.0%` |
| 6 | `XOR-MAJ-MAJ-MAJ` | 1 | `0.228260` | `16.7%` |

Placing contrastive `XOR` logic on the two central hubs (`H` and `A`) while keeping majority-averaging `MAJ` on the peripheral counterparty `C` and institutional rule `I` lifts mean `Φ_4` above uniform `XOR^4` (`0.424538` vs `0.416703` bits).

### 3.2 Exact Complementary Site Selectivity in `AND^4` vs. `MAJ^4`

Single-`XOR` injection exhibits **exact positional complementarity** between `AND` and `MAJ` backgrounds:

| Injection Site | `AND` Background `mean_phi4` (vs `0.047140`) | `MAJ` Background `mean_phi4` (vs `0.000000`) |
|---|---|---|
| `H = XOR` | `0.047140` (`1.00×`, inert) | **`0.228260`** (active, rank #6 overall) |
| `A = XOR` | **`0.094279`** (`2.00×`, active) | `0.000000` (inert) |
| `C = XOR` | **`0.094279`** (`2.00×`, active) | `0.000000` (inert) |
| `I = XOR` | `0.047140` (`1.00×`, inert) | **`0.079403`** (active) |

In an all-`AND` organization, injecting `XOR` at `A` or `C` doubles `Φ_4` while `H` and `I` do nothing. In an all-`MAJ` organization, the exact opposite holds: injecting `XOR` at `H` or `I` creates substantial 4-node integration (`0.228260` and `0.079403` bits) while `A` and `C` remain at `0.000000`.

### 3.3 Hub-Majority Bottleneck (`XOR-MAJ-XOR-XOR` Collapses to `0.000000`)

Among the eight `k = 3` organizations (three `XOR` nodes and one non-`XOR` node), seven integrate positively (`0.114130` to `0.340008` bits), but **`XOR-MAJ-XOR-XOR` collapses to exact `0.000000` bits** across all 16 states. Putting a single majority-averaging gate on the stateless central algorithmic hub `A` acts as a total 4-node integration bottleneck even when the human, counterparty, and institution all run `XOR`.

### 3.4 Noise Sweep Summary (`eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

| Focal Corner | `eps=0.0` | `eps=0.01` | `eps=0.05` | `eps=0.15` | `eps=0.30` | `eps=0.50` |
|---|---:|---:|---:|---:|---:|---:|
| `XOR-XOR-XOR-XOR` | `1.000000` | `0.482895` | `0.416703` | `0.268197` | `0.100475` | `0.000000` |
| `AND-XOR-AND-AND` | `0.666667` | `0.118333` | `0.094279` | `0.049952` | `0.014569` | `0.000000` |
| `AND-AND-AND-AND` | `0.500000` | `0.059167` | `0.047140` | `0.024976` | `0.007284` | `0.000000` |
| `XOR-AND-AND-AND` | `0.333333` | `0.059167` | `0.047140` | `0.024976` | `0.007284` | `0.000000` |
| `MAJ-MAJ-MAJ-MAJ` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | `0.000000` |
| `MAJ-XOR-MAJ-MAJ` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | `0.000000` |

## 4. PyPhi 4.0 Upstream Software Audit (`b78d0e342`)

**7/9** pre-registered upstream defects reproduced empirically during the run (details in `results/pyphi_audit.json`):

1. **D1 — Negative raw `sia.phi` (`pyphi/new_big_phi/__init__.py:297`):** `2,552 / 18,765` sweep `sia()` calls returned negative raw `sia.phi` (min `-3.229849` bits on `AND-AND-AND-AND`, `eps=0.01`, state `(1,1,0,0)`, full 4-node subsystem).
2. **D2 — C2 node-relabeling raw asymmetry (`pyphi/new_big_phi/__init__.py:297`):** `125 / 1,056` paired `sia()` calls under `(H,A,C,I) -> (I,C,A,H)` differed in raw `sia.phi` by up to `1.241629` bits (0 clamped asymmetries).
3. **D5 — `1e-9` ghost edge in `ExplicitTPM.infer_cm()` (`pyphi/tpm.py:478`):** Adding `1e-9` to a single TPM entry in `AND-XOR-AND-AND` caused `infer_cm()` to hallucinate `+1` false causal edge. (Notably, on unperturbed 3-input non-degenerate TPMs, `D3` `infer_cm()` mutated `0/81` networks and `D4` `cm=None` showed `0.0` drift—demonstrating that `infer_cm()` fails specifically under tiny numerical perturbations or degenerate inputs.)
4. **D6 — `maximal_complex()` singletons, relabeling flips & inconsistent `NullPhiStructure` return type (`pyphi/new_big_phi/__init__.py:578`, `pyphi/new_big_phi/__init__.py:519`):** Across `192` C2 calls (`96` paired states), `maximal_complex()` returned **`102/192` 1-node singletons**, flipped winning complexes under node reversal on **`9/96` paired states**, and returned `NullPhiStructure` (lacking `.node_indices`, raising `AttributeError`) instead of `SystemIrreducibilityAnalysis` on **`46/192` calls**.
5. **D7 — `ExplicitTPM.conditionally_independent()` crashes on valid 2-D state-by-node TPMs (`pyphi/tpm.py:329`):** Calling `ExplicitTPM(focal_tpm).conditionally_independent()` on a valid `(16, 4)` state-by-node TPM raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` (while passing `0/10` false negatives on converted state-by-state TPMs).
6. **D8 — `StateUnreachableError` message doubling across pickle (`pyphi/exceptions.py:13`):** Reproduced live on **`76/76` unreachable states** during `eps = 0.0` `ProcessPoolExecutor` runs and in direct pickle round-trip (`58 -> 104` chars).
7. **D9 — `_cut_matrices(4, symmetric=True)` asymmetry (`pyphi/partition.py:721`):** `32 / 63` cut matrices generated with `symmetric=True` are asymmetric (`m != m.T`).

## 5. Reproduction

```bash
/workspace/obgs-venv/bin/python -m org_frontier.studies.heterogeneous_gate_rules_n4.study --quick --jobs 2
/workspace/obgs-venv/bin/python -m org_frontier.studies.heterogeneous_gate_rules_n4.study --jobs 2
```
