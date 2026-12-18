# Findings: Excitatory Consensus vs. Inhibitory Devil's-Advocate Dissent in Signed Directed Triads (n = 4)

- **Study path**: `org_frontier/studies/inhibitory_vs_excitatory_coupling_n4/`
- **Branch**: `study/dec18-inhibitory-excitatory-n4`
- **Pre-registration**: Commit 1 (`db736092ae7f356e148788fdb423eab2c58dbf78`, `hypotheses.md` alone, before any PyPhi code was written or run)
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia()` on pinned PyPhi `1.2.1.dev1470+gb78d0e342`
- **Scale**: **105** unique 4-node networks (**18,480** exact `sia()` calls across all 11 multi-node subsets $\times$ 16 states) in **180.71 s** (`--jobs 2`), plus 3,168 C2 relabeling checks and 880 `XOR` sign-gauge checks.
- **Controls**: **3/3 PASSED** (`C1`, `C2` clamped invariance, `C3` PyPhi disk SHA-256 unchanged).
- **Verdicts**: **3 SUPPORTED** (`H1`, `H2`, `H6`), **3 REFUTED** (`H3`, `H4`, `H5`).

---

## 1. Headline Result

**Whether inhibitory "devil's-advocate" dissent helps or hurts integration depends entirely on the gate rule: `XOR` is exactly blind to edge signs (a parity gauge symmetry), while `AND` and `MAJ` lose whole-system integration as soon as inhibitory links appear—and partial inhibition (`inh = 0.50`), which turns a link into an uninformative constant, is the most destructive setting of all for `XOR`.**

Topology: nodes `(H1, H2, A, O)` on the 4-cycle `H1 -> H2 -> A -> O -> H1` plus always-excitatory cross-links `H1 <-> A` and `H2 <-> O`; the first $k$ cycle edges are inhibitory (NOT-inverted with strength $\text{inh}$ before the target gate).

At full inhibition ($\text{inh} = 1.0$, $\varepsilon = 0.05$), mean clamped $\Phi_4$:

| Rule | $k=0$ (consensus) | $k=1$ (odd) | $k=2$ (even) | $k=3$ (odd) | $k=4$ (even) |
|---|---:|---:|---:|---:|---:|
| **AND** | `0.347365` | `0.039702` | `0.000000` | `0.000000` | `0.000000` |
| **XOR** | `0.683140` | `0.683140` | `0.683140` | `0.683140` | `0.683140` |
| **MAJ** | `0.083935` | `0.000000` | `0.000000` | `0.000000` | `0.083935` |

- **`XOR` sign blindness (H1)**: the sorted multiset of clamped $\Phi$ over all 11 subsets $\times$ 16 states is identical across $k = 0..4$ (max difference $\le 2.3 \times 10^{-16}$). For odd $k$ the *state-by-state* values differ by up to `1.366280` bits: odd sign flips permute which states carry which $\Phi$ (a gauge relabeling of node values), while even $k$ leaves every state unchanged.
- **`AND`**: any full inhibition collapses 4-node integration; $\Phi_4$ falls from `0.347365` to `0.039702` at $k=1$ and to `0.000000` for $k \ge 2$.
- **`MAJ`**: inhibitory dissent does **not** rescue `MAJ`; $k \in \{1, 2, 3\}$ drive $\Phi_4$ to `0.000000`. At $k = 4$ `MAJ` returns exactly to the consensus value `0.083935`, because inverting all four cycle inputs is equivalent to flipping the values of alternating nodes (`H2`, `O`)—a gauge symmetry of `MAJ` on this topology (verified exactly on the TPM). `AND` has no such flip symmetry.
- **Partial inhibition ($\text{inh} = 0.50$)** cuts the inhibitory edge (constant $0.5$ input). Under `XOR`, $\text{XOR}(0.5, v) = 0.5$, so the target's other (cross) input is silenced too: each partially inhibited cycle edge removes 2 functional edges, and $\Phi_4 = 0.000000$ with **no** positive-$Phi$ subset in any state for all $k \ge 1$.

---

## 2. Exact Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Observed Result |
|---|---|---|
| **H1** (`XOR` sign-gauge invariance at $\text{inh}=1.0$) | **SUPPORTED** | Mean clamped $\Phi_4 = 0.683140$ bits for all $k \in \{0,1,2,3,4\}$; sorted multiset of all 176 subset $\times$ state clamped $\Phi$ values matches $k=0$ within $2.3 \times 10^{-16}$. State-by-state differences up to `1.366280` bits at odd $k$ (gauge permutation of states), `0.0` at even $k$. |
| **H2** (Odd-cycle frustration collapses `AND` and `MAJ` vs. $k=0$) | **SUPPORTED** | `AND`: $k=1$ `0.039702`, $k=3$ `0.000000` < $k=0$ `0.347365`. `MAJ`: $k=1$ `0.000000`, $k=3$ `0.000000` < $k=0$ `0.083935`. (But even $k=2$ also collapses both, so the effect is inhibition per se, not odd parity.) |
| **H3** (Inhibitory dissent rescues `MAJ` from zero-$\Phi$ collapse) | **REFUTED** | `MAJ` consensus is not zero ($k=0$: `0.083935` bits), and no inhibitory $k$ raises it: $k=1,2,3$ give `0.000000`, $k=4$ returns `0.083935` (gauge-equivalent to $k=0$). |
| **H4** (Main-grid `XOR > AND > MAJ`; balanced $k \in \{2,4\}$ > frustrated $k \in \{1,3\}$ for `AND`, `MAJ`) | **REFUTED** | Ordering holds: `XOR` (`0.500969`) > `AND` (`0.172185`) > `MAJ` (`0.048185`) bits. Balance clause fails for `AND`: balanced mean `0.000000` < frustrated mean `0.019851`. `MAJ` balance clause holds (`0.041968` > `0.000000`) only because $k=4$ is gauge-equivalent to consensus. |
| **H5** (All 12 corner $\times$ rule noise curves decay monotonically to 0) | **REFUTED** | **8/12** monotonic; **4/12** (all `AND`: `(k=0, inh=1.0)`, `(k=1, inh=1.0)`, `(k=2, inh=1.0)`, `(k=1, inh=0.5)`) jump upward from $\varepsilon = 0.0$ to $\varepsilon = 0.01$ (e.g. `0.457519 -> 0.584709`, `0.025940 -> 0.234997`) before decaying to `0.0` at $\varepsilon = 0.50$, because deterministic $\varepsilon = 0.0$ dynamics leave 863 subsystem states unreachable. |
| **H6** (PyPhi 4.0 upstream audit reproduces $\ge 7/10$ defects, disk untouched) | **SUPPORTED** | **8/10** defects reproduced; all 77 `site-packages/pyphi/**/*.py` files byte-identical before and after. |

---

## 3. Main Grid ($\varepsilon = 0.05$): Mean Clamped $\Phi_4$ (bits)

| Rule | inh | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ |
|---|---|---:|---:|---:|---:|---:|
| AND | 0.00 | `0.347365` | `0.347365` | `0.347365` | `0.347365` | `0.347365` |
| AND | 0.50 | `0.347365` | `0.085408` | `0.026116` | `0.000000` | `0.000000` |
| AND | 1.00 | `0.347365` | `0.039702` | `0.000000` | `0.000000` | `0.000000` |
| XOR | 0.00 | `0.683140` | `0.683140` | `0.683140` | `0.683140` | `0.683140` |
| XOR | 0.50 | `0.683140` | `0.000000` | `0.000000` | `0.000000` | `0.000000` |
| XOR | 1.00 | `0.683140` | `0.683140` | `0.683140` | `0.683140` | `0.683140` |
| MAJ | 0.00 | `0.083935` | `0.083935` | `0.083935` | `0.083935` | `0.083935` |
| MAJ | 0.50 | `0.083935` | `0.018379` | `0.032915` | `0.000000` | `0.000000` |
| MAJ | 1.00 | `0.083935` | `0.000000` | `0.000000` | `0.000000` | `0.083935` |

At $\text{inh} = 0.0$ inhibitory edges act excitatory, so all $k$ give identical TPMs (checked in C1).

Winning complexes at $\text{inh} = 1.0$: `XOR` wins uniquely with the full 4-node `{H1, H2, A, O}` on 8/8 positive-$Phi$ states for every $k$. `MAJ` at $k \in \{1, 3\}$ splits into the dyads `{H1, A}` (8 states) and `{H2, O}` (8 states); at $(k=3, \text{inh}=0.5)$ `{H2, O}` wins 16/16.

---

## 4. Controls (C1–C3)

- **C1 (Analytical TPM/CM & $\varepsilon = 0.50$ null)**: **PASS**. All 105 networks have shape `(16, 4)`, entries in `[0, 1]`, max analytical error `0.0`; analytical CM matches functional dependence on all 93 networks with $\varepsilon < 0.5$; $\text{inh}=0$ gives identical TPMs for all $k$; max clamped $\Phi = 0.000000$ across all 12 $\varepsilon = 0.50$ networks.
  - *Implementation note*: the pre-registration described CM as "edge present unless inhibitory and $\text{inh}=0.5$". Under `XOR` at $\text{inh}=0.5$, a constant-$0.5$ cycle input also silences the target's cross input, so the analytical CM is defined as the exact functional dependence of the noise-free TPM (which equals the pre-registered rule everywhere else). This only affects `XOR` at $\text{inh}=0.5$, $k \ge 1$, where $\Phi = 0$ for every subset.
- **C2 (Node-relabeling invariance + `XOR` sign-gauge)**: **PASS on clamped $\Phi$** (`0/3,168` clamped asymmetries), while exposing **228/3,168 raw `sia.phi` asymmetries** up to `0.667167` bits (worst: reversal on `(k=1, inh=1.0, AND)`, subset `H1H2AO`, state `(0,1,1,1)`: `-0.437645 -> -1.104812`). `XOR` sign-gauge test: multiset-invariant across $k$ (see H1).
- **C3 (PyPhi disk integrity & quick determinism)**: **PASS**. Combined SHA-256 across all **77** `site-packages/pyphi/**/*.py` files is `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` before and after. `--quick --jobs 2` completes in **11.62 s** (`< 30 s`).

### Environment Disclosure
The Python environment (`/workspace/obgs-venv/bin/python`) contains an unused `graphillion.py` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. This study never imports or calls `graphillion`; all computations run exclusively through exact `pyphi.new_big_phi.sia()`.

---

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (8/10 Reproduced)

| # | Defect | Reproduced | Verified Source Reference | Observed Evidence on This Study |
|---|---|---|---|---|
| 1 | Negative raw `sia.phi` | **YES** | `pyphi/new_big_phi/__init__.py:297` (`sia`) | **1,271 / 18,480** calls returned negative raw `sia.phi`; min `-2.521344` bits on `(k=1, inh=1.0, AND, eps=0.01)`, `H1H2AO`, state `(0,1,1,1)`. |
| 2 | Node-relabeling asymmetry | **YES** | `pyphi/new_big_phi/__init__.py:290-330` (`sia_minimization_key`, `sia`), shortcircuit `:389` | **228 / 3,168** raw asymmetries up to `0.667167` bits (`0/3,168` clamped). |
| 3 | `infer_cm()` false/missing edges | NO | `pyphi/tpm.py:478` (`ExplicitTPM.infer_cm`) | `0 / 45` main-grid networks mutated. |
| 4 | `cm=None` slowdown & drift | NO | `pyphi/network.py:98` (`Network.__init__`) | `1.191×` slowdown (`1.611 s -> 1.918 s`, below `1.5×`), `0.0` drift on `(k=1, inh=1.0, XOR, 0.05)`. |
| 5 | `1e-9` ghost edge | **YES** | `pyphi/tpm.py:478` (`ExplicitTPM.infer_cm`) | Adding `1e-9` to absent `H1 -> O` injects `+1` false edge (`8 -> 9`); slowdown `1.086×`. |
| 6 | `maximal_complex()` & `NullPhiStructure` | **YES** | `pyphi/new_big_phi/__init__.py:519,578` | Across 192 states: **66** `NullPhiStructure` returns, all **66** raising `AttributeError` on `.node_indices`, and **23** winner changes under node reversal; 0 singletons. |
| 7 | `StateUnreachableError` pickle doubling | **YES** | `pyphi/exceptions.py:13-16` | Fired live **863** times at $\varepsilon = 0.0$; `pickle` and `ProcessPoolExecutor` both double-wrap the message (`"The state The state (1, 0, 1, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`). |
| 8 | `conditionally_independent()` on 2D TPM | **YES** | `pyphi/tpm.py:329` | `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`. |
| 9 | `_cut_matrices(4, symmetric=True)` asymmetry | **YES** | `pyphi/partition.py:721` | **32 / 63** matrices asymmetric despite `symmetric=True`. |
| 10 | `jsonify.dumps(sia)` warnings & dropped ties | **YES** | `pyphi/jsonify.py:186` | **7 `PyPhiWarning`s**; `ties` dropped. |

*Ergonomics*: `pyphi` exposes no top-level `pyphi.__version__` (use `importlib.metadata.version("pyphi")`).

---

## 6. Reproduction

```bash
/workspace/obgs-venv/bin/python -m org_frontier.studies.inhibitory_vs_excitatory_coupling_n4.study --quick --jobs 2
/workspace/obgs-venv/bin/python -m org_frontier.studies.inhibitory_vs_excitatory_coupling_n4.study --jobs 2
```
