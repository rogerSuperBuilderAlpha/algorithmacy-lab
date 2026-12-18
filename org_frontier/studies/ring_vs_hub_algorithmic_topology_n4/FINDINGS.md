# Findings: Peer-to-Peer Ring vs. Centralized Algorithmic Hub Topology (n = 4)

- **Study path**: `org_frontier/studies/ring_vs_hub_algorithmic_topology_n4/`
- **Branch**: `study/dec18-cyclic-ring-vs-star-n4`
- **Pre-registration**: Commit 1 (`56544aab1c6ceab5c0d4b30ac979bbf7df2a5f7f`, `hypotheses.md` alone)
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia()` on pinned PyPhi `1.2.1.dev1470+gb78d0e342`
- **Scale**: **105** unique 4-node networks (**18,480** exact `sia()` calls across all 11 multi-node subsets $\times$ 16 states) in **147.85 s** (`--jobs 2`).
- **Controls**: **3/3 PASSED** (`C1`, `C2` clamped invariance, `C3` PyPhi disk SHA-256 unchanged).
- **Verdicts**: **2 SUPPORTED** (`H2`, `H6`), **4 REFUTED** (`H1`, `H3`, `H4`, `H5`).

---

## 1. Headline Result

**Centralizing three human peers through a single algorithmic hub destroys integrated information across every coordination rule (`AND`, `XOR`, `MAJ`) compared to a decentralized peer-to-peer ring—and if the hub broadcasts top-down without upward feedback, integration collapses identically to zero.**

Even when the algorithmic hub is **fully reciprocal** ($r = 1.0$), moving from a pure peer-to-peer ring ($w = 0.0$) to a pure hub-and-spoke star ($w = 1.0$) slashes integrated information:
- **`XOR`**: pure peer-ring $\Phi_3(\{H_1, H_2, H_3\}) = 0.688776$ bits $\to$ pure star $\Phi_4 = 0.054973$ bits (**$-92.0\%$**, a **12.5× drop**).
- **`AND`**: pure peer-ring $\Phi_3 = 0.575029$ bits $\to$ pure star $\Phi_4 = 0.116335$ bits (**$-79.8\%$**, a **4.9× drop**).
- **`MAJ`**: pure peer-ring $\Phi_3 = 0.103991$ bits $\to$ pure star $\Phi_4 = 0.000000$ bits (**$-100\%$**, total collapse of 4-node integration).

Moreover, across all three rules at full reciprocity ($r = 1.0$), **whole-system $\Phi_4$ never peaks at the pure star ($w = 1.0$)**—it peaks at an **intermediate hybrid ring+hub topology** that retains direct peer-to-peer links alongside the hub:
- `AND` peaks at $w = 0.75$ ($\Phi_4 = 0.168199$ bits vs. $0.116335$ at $w = 1.0$).
- `XOR` peaks at $w = 0.75$ ($\Phi_4 = 0.062988$ bits vs. $0.054973$ at $w = 1.0$).
- `MAJ` peaks at $w = 0.25$ ($\Phi_4 = 0.022038$ bits vs. $0.000000$ at $w = 1.0$).

---

## 2. Exact Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Observed Result |
|---|---|---|
| **H1** (Pure peer ring $w=0$ uniquely wins 100% of positive-$\Phi$ states; $A$ excluded) | **REFUTED** | Hub `A` inclusion is `0.0%` and $\Phi_4 = 0.000000$ across all 9 cells at $w = 0.0$, but 3-node `{H1, H2, H3}` only wins 100% on `(r=0.0, XOR)`. On `AND` it wins `14.29%` (2/14) and on `MAJ` `25.00%` (4/16 at $r=0, 0.5$) / `12.50%` (2/16 at $r=1$) because 2-node peer dyads beat the 3-node ring on most states; on `XOR` at $r \in \{0.5, 1.0\}$ it wins `50.00%` (8/16). |
| **H2** (Top-down broadcast hub $w=1, r=0$ collapses all integration to 0) | **SUPPORTED** | At $(w = 1.0, r = 0.0, \varepsilon = 0.05)$, `pos_states = 0`, mean $\Phi_4 = 0.000000$ bits, and mean winning-complex $\Phi = 0.000000$ bits across all 11 subsets $\times$ 16 states for `AND`, `XOR`, and `MAJ`. |
| **H3** (Pure star $w=1, r=1$ `XOR` $\ge 80\%$ unique 4-node, highest $\Phi_4$, and $>$ peer ring) | **REFUTED** | `XOR` achieves `100.0%` unique 4-node wins on positive-$\Phi$ states (vs. `AND` `12.5%`, `MAJ` `0.0%`), **but** pure-star mean $\Phi_4$ is higher under `AND` (`0.116335` bits) than `XOR` (`0.054973` bits; `MAJ` `0.000000`), and `XOR` pure-star $\Phi_4$ (`0.054973`) is 12.5× *lower* than `XOR` pure-ring $\Phi_3$ (`0.688776`). |
| **H4** (Main-grid $\Phi_4$ orders `XOR > AND > MAJ` and $r=1$ peaks at $w=1.0$) | **REFUTED** | Main-grid mean clamped $\Phi_4$ orders **`AND` (`0.030926`) > `XOR` (`0.020573`) > `MAJ` (`0.005199`)** bits, and **0/3** rules peak at $w = 1.0$ (`AND` peaks at $w = 0.75$: `0.168199`; `XOR` peaks at $w = 0.75$: `0.062988`; `MAJ` peaks at $w = 0.25$: `0.022038`). |
| **H5** (All 12 corner $\times$ rule noise curves decay monotonically to 0) | **REFUTED** | **5/12** curves decay monotonically; **7/12** (`(0,0) AND`, `(0,1) AND/XOR/MAJ`, `(0.5,1) AND`, `(1,1) AND/MAJ`) jump sharply upward from $\varepsilon = 0.0$ to $\varepsilon = 0.01$ before decaying monotonically to `0.0` at $\varepsilon = 0.50$, because deterministic dynamics at $\varepsilon = 0.0$ render 956 subsystem states unreachable (`StateUnreachableError`). |
| **H6** (PyPhi 4.0 upstream audit reproduces $\ge 7/10$ defects with disk untouched) | **SUPPORTED** | **8/10** upstream defects reproduced directly on this study's networks with all 77 `site-packages/pyphi/**/*.py` files byte-identical before and after. |

---

## 3. Main Grid Summary ($\varepsilon = 0.05$, Full Reciprocity $r = 1.0$)

| Rule | $w = 0.00$ (Pure Ring) $\Phi_4$ / $\Phi_{\text{ring}}$ | $w = 0.25$ $\Phi_4$ | $w = 0.50$ $\Phi_4$ | $w = 0.75$ $\Phi_4$ | $w = 1.00$ (Pure Star) $\Phi_4$ | Peak $w$ ($\Phi_4$) |
|---|---:|---:|---:|---:|---:|---|
| **AND** | `0.000000` / `0.575029` | `0.023302` | `0.059553` | **`0.168199`** | `0.116335` | $w = 0.75$ |
| **XOR** | `0.000000` / `0.688776` | `0.033454` | `0.062811` | **`0.062988`** | `0.054973` | $w = 0.75$ |
| **MAJ** | `0.000000` / `0.103991` | **`0.022038`** | `0.014750` | `0.006292` | `0.000000` | $w = 0.25$ |

Across all 45 main-grid cells ($w \in \{0, 0.25, 0.50, 0.75, 1.0\} \times r \in \{0, 0.50, 1.0\} \times 3$ rules):
- Mean clamped $\Phi_4$: **`AND` `0.030926` bits > `XOR` `0.020573` bits > `MAJ` `0.005199` bits**.
- At $r = 0.0$ (no upward feedback from peers into `A`), $\Phi_4 = 0.000000$ bits and `A` inclusion $= 0.0\%$ for every $w$ and every rule, while peer-ring $\Phi_{\text{ring}}$ decays smoothly to `0.0` as $w \to 1.0$.

---

## 4. Controls (C1–C3)

- **C1 (Analytical TPM/CM & $\varepsilon = 0.50$ null)**: **PASS**. All 105 networks have exact shape `(16, 4)`, probabilities in `[0, 1]`, max analytical error `0.0`, exact analytical CM matching non-constant functional dependencies, and max clamped $\Phi = 0.000000$ across all 12 $\varepsilon = 0.50$ networks.
- **C2 (Node-relabeling invariance)**: **PASS on clamped $\Phi$** (`0/3,168` clamped asymmetries, `max_clamped_diff = 0.0`), while exposing **251/3,168 raw `sia.phi` asymmetries** up to `1.663327` bits (worst case: peer swap `(H2, H1, H3, A)` on `(w=1.0, r=1.0, AND, eps=0.05)`, subset `H1H2H3A`, state `(1,0,1,1)`: `0.0 -> -1.663327` bits).
- **C3 (PyPhi disk integrity & quick determinism)**: **PASS**. The 77 `site-packages/pyphi/**/*.py` files are unmodified across the run. The path-independent digest (SHA-256 of each file, keyed by its path relative to the package root) is `2366fbc64a4ed27670a01ca3a1162c1446c55062acec2ba27c6baa3f25ce8ae3`. The absolute-path digest from the original install, `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471`, is stored in `results/summary.json` and changes with the install prefix. `--quick --jobs 2` completes deterministically in **6.99 s** (`< 25 s`).

### Environment Disclosure
The Python environment (`/workspace/obgs-venv/bin/python`) contains an unused `graphillion.py` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. This study never imports or calls `graphillion`; all computations run exclusively through exact `pyphi.new_big_phi.sia()`.

---

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (8/10 Reproduced)

| # | Defect | Reproduced | Verified Source Reference | Observed Evidence on This Study |
|---|---|---|---|---|
| 1 | Negative raw `sia.phi` | **YES** | `pyphi/new_big_phi/__init__.py:297` (`sia`) | **1,970 / 18,480** calls (`10.66%`) returned negative raw `sia.phi`; min `-4.307221` bits on `(1.0, 1.0, AND, 0.01)`, `H1H2H3A`, state `(0,1,1,1)`. |
| 2 | Node-relabeling asymmetry | **YES** | `pyphi/new_big_phi/__init__.py:290-330` (`sia_minimization_key`, `sia`) | **251 / 3,168** raw asymmetries up to `1.663327` bits under peer swap / reversal (`0/3,168` clamped asymmetries). |
| 3 | `infer_cm()` false edges | NO | `pyphi/tpm.py:478` (`ExplicitTPM.infer_cm`) | `0 / 45` main-grid networks mutated (clean exact dyadic/decimal TPM entries on this topology). |
| 4 | `cm=None` slowdown & drift | NO | `pyphi/network.py:98` (`Network.__init__`) | `1.29×` slowdown (`1.354 s -> 1.747 s`, below `1.5×` threshold), `0.0` drift on `(1.0, 1.0, XOR, 0.05)`. |
| 5 | `1e-9` ghost edge | **YES** | `pyphi/tpm.py:478` (`ExplicitTPM.infer_cm`) | Adding `1e-9` to absent spoke `H1 -> H2` injects `+1` false edge (`6 -> 7`) and slows `sia()` by `1.242×`. |
| 6 | `maximal_complex()` & `NullPhiStructure` | **YES** | `pyphi/new_big_phi/__init__.py:519,578` (`NullPhiStructure`, `maximal_complex`) | Across 144 states: **48** 1-node singleton winners, **26** live `NullPhiStructure` `AttributeError`s on `.node_indices`, and **28** relabeling winner flips under node reversal. |
| 7 | `StateUnreachableError` pickle doubling | **YES** | `pyphi/exceptions.py:13-16` (`StateUnreachableError.__init__`) | Fired live **956** times across `eps = 0.0` runs; both `pickle.loads(pickle.dumps(err))` and `ProcessPoolExecutor` double-wrap the message (`"The state The state (1, 0, 1, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`). |
| 8 | `conditionally_independent()` on 2D TPM | **YES** | `pyphi/tpm.py:329` (`ExplicitTPM.conditionally_independent`) | Crashes on 2D state-by-node TPM with `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`. |
| 9 | `_cut_matrices(4, symmetric=True)` asymmetry | **YES** | `pyphi/partition.py:721` (`_cut_matrices`) | **32 / 63** returned matrices are asymmetric despite `symmetric=True`. |
| 10 | `jsonify.dumps(sia)` warnings & dropped ties | **YES** | `pyphi/jsonify.py:186` (`dumps`) | Emits **7 `PyPhiWarning`s** and drops `ties` (`has_ties_attr=True`, `ties_serialized=False`). |

*(Additional ergonomic friction noted during execution: `pyphi` does not expose `pyphi.__version__` at top level, requiring `importlib.metadata.version("pyphi")`.)*
