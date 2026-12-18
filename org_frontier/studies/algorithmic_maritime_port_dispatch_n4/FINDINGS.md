# Findings: Automated Container Port & Vessel Dispatch Triad (`algorithmic_maritime_port_dispatch_n4`)

**Study slug**: `algorithmic_maritime_port_dispatch_n4`  
**Run summary**: 150 cells (`75` main grid + `48` extra noise sweep + `12` deterministic anchors + `6` C1 decoupled + `9` C2 relabeled), **26,400 exact `pyphi.new_big_phi.sia` calls**, completed in `88.42 s` (`--jobs 2`).  
**Environment & Integrity**: Exact IIT 4.0 via `/workspace/obgs-venv/bin/python` (PyPhi pinned `b78d0e342`; unused `graphillion` stub disclosed in `site-packages`). All `77` files under `site-packages/pyphi/` remained byte-for-byte unmodified (SHA-256 before and after: `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).

---

## 1. Control Checks (3 / 3 Passed)

| Control | Design | Result | Key Metrics |
|---|---|---|---|
| **C1 (`C` decoupled)** | Independent fair coin $p_C = 0.5$, `C` marginalized out of `V, T, D` (6 cells) | **PASS** | `inc_C = 0.0%` and `mean_phi4_clamped = 0.0` in all 6 cells |
| **C2 (Node relabeling)** | Permute $(V,C,T,D) \mapsto (D,T,C,V)$ across 9 cells (`462` positive subsystem pairs) | **PASS** | `max |ΔΦ| = 1.55e-15`, `0` positive failures, `0` winner-set mismatches (note: `62` negative-$Phi$ pairs asymmetric up to `0.435238` bits, logged in `PYPHI-PORT-03`) |
| **C3 (`eps = 0.50` collapse)** | Maximal symmetric noise across 12 `(regime, rule)` cells | **PASS** | `0` positive states, `mean_phi4_clamped = 0.0` everywhere |

---

## 2. Pre-Registered Hypothesis Verdicts

| Hypothesis | Verdict | Evidence from Run |
|---|---|---|
| **H1 (Automation Expulsion & `{V,T,D}` Capture)** | **REFUTED** | At $(a=1.0, f=0.0, \varepsilon=0.05)$, crew `C` inclusion is indeed **`0.0%`** across all 3 rules, but the automated triad `{V, T, D}` fails the `>= 75%` bar: it wins only `14.3%` (`2/14`) in `AND`, `12.5%` (`2/16`) in `MAJ`, and **`0.0%` (`0/16`) in `XOR`**. Instead, automation fragments the terminal into dyads (`{V, D}` wins `16/16` in `XOR`, even expelling the TOS AI `T`). |
| **H2 (Floor Radio Restores Crew via Islanding)** | **SUPPORTED** | At $(a=1.0, f=1.0, \varepsilon=0.05)$, crew `C` inclusion jumps to **`100.0%`** (`16/16`) in all 3 rules while unique 4-node wins stay at **`0.0%`** (`0/16`). The human floor-radio dyad `{C, D}` captures **`100.0%` (`16/16`)** of states in `AND`, `XOR`, and `MAJ`, expelling both Vessel `V` and TOS AI `T` (`0.0%` inclusion). |
| **H3 (Hybrid Interior Peak for $\Phi_4$)** | **SUPPORTED** | **3 of 3 rules** peak strictly in the interior ($0 < a < 1, 0 < f < 1$) while all four corners have $\Phi_4 = 0$: `AND` peaks at $(0.50, 0.25)$ (`0.057461` bits; max state `0.826486`), `XOR` at $(0.75, 0.50)$ (`0.036044` bits; max `0.495221`), and `MAJ` at $(0.75, 0.50)$ (`0.033512` bits; max `0.268098`). |
| **H4 (Rule Ordering `XOR > AND > MAJ`)** | **REFUTED** | Across the 25 main-grid cells ($\varepsilon = 0.05$), mean clamped $\Phi_4$ ordered **`AND` (`0.016298`) > `XOR` (`0.015559`) > `MAJ` (`0.010340`)** bits (`AND` exceeds `XOR` by `0.000740` bits, `+4.75%`). |
| **H5 (Monotonic Noise Decay & Collapse)** | **SUPPORTED** | All **12 / 12** `(regime, rule)` trajectories across $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ are monotonically non-increasing and collapse to `0.0` at $\varepsilon = 0.50$. At $(0.50, 0.50)$: `AND` `0.046666 → 0.041777 → 0.026995 → 0.008597 → 0.0`; `XOR` `0.034433 → 0.029471 → 0.018277 → 0.006349 → 0.0`; `MAJ` `0.021555 → 0.019503 → 0.014178 → 0.006396 → 0.0`. |
| **H6 (PyPhi 4.0 Upstream Audit & Integrity)** | **SUPPORTED** | **6 of 8** audited upstream PyPhi 4.0 issues empirically reproduced on our port networks (threshold `>= 5`) with `site-packages/pyphi/` completely unmodified. |

---

## 3. Substantive Coordination Takeaways

1. **Full TOS automation expels the dockworker crew without building a coherent automated triad.** At $(a=1, f=0)$, `C` drops to `0.0%` inclusion across every rule, yet `{V, T, D}` rarely integrates as a 3-node complex (`0%–14.3%`). Under `XOR`, the Vessel and Drayage Dispatcher `{V, D}` lock into a `16/16` dyad that leaves out *both* the crane crew and the TOS AI.
2. **A full human floor-radio backchannel rescues the crew by splitting the port.** Turning floor radio to $f = 1.0$ under full automation ($a = 1.0$) does not re-integrate the 4-node terminal (`0.0%` unique 4-node wins); instead, `{C, D}` captures `100%` of states in all three rules, detaching the quay/gate human floor from the Vessel and TOS.
3. **Whole-terminal 4-node integration exists only in the partial-automation, partial-radio interior.** All four extremes—manual without radio `(0,0)`, manual with radio `(0,1)`, full TOS without radio `(1,0)`, and full TOS with full radio `(1,1)`—produce `0.000000` mean $\Phi_4$. Only balanced hybrid regimes (such as $a \in \{0.50, 0.75\}, f \in \{0.25, 0.50\}$) sustain positive 4-node integration, and deterministic anchors ($\varepsilon = 0.0$) preserve the same interior-only pattern (`AND 0.047845`, `XOR 0.035702`, `MAJ 0.022059` at `(0.5, 0.5)`, with `0` at all other corners).

---

## 4. Upstream PyPhi 4.0 Audit (`results/pyphi_audit.json`)

Six of eight probed issues reproduced empirically on the port-dispatch networks (all exact `file:line` verified against pinned `b78d0e342`):

1. **`PYPHI-PORT-02` (High — Reproduced)** — `pyphi/new_big_phi/__init__.py:578-582`: `maximal_complex()` tie-breaking is node-order dependent and flips winners under relabeling `perm=(3,2,1,0)` on `2/46` positive states at $(a=1.0, f=0.0, \text{AND})$: states `(1,0,0,1)` (`Φ = 0.232257`) and `(1,1,0,1)` (`Φ = 0.359648`) flip from `{T, D}` to `{V, T}`.
2. **`PYPHI-PORT-03` (High — Reproduced)** — `pyphi/new_big_phi/__init__.py:297-413`: `new_big_phi.sia()` returns **`2,555` negative `sia.phi` values** across the 75-cell main grid (minimum `-0.875536` bits), and negative `sia.phi` is asymmetric under relabeling on **`62` pairs** in C2 (max asymmetry `0.435238` bits).
3. **`PYPHI-PORT-04` (High — Reproduced)** — `pyphi/tpm.py:478-488; pyphi/convert.py:218-391`: round-tripping a 2D state-by-node TPM through `state_by_node2state_by_state → state_by_state2state_by_node` changes its shape from `(16, 4)` to `(2, 2, 2, 2, 4)` and injects `2.22e-16` floating-point drift, causing `ExplicitTPM.infer_cm()` to mutate **`74 / 75`** main port networks and inject **`306` false edges**.
4. **`PYPHI-PORT-05` (Medium — Reproduced)** — `pyphi/network.py:58-75; pyphi/new_big_phi/__init__.py:297-413`: omitting `cm` (`cm=None`) or supplying a dense `cm = np.ones((4,4))` on the 7-edge sparse network $(a=1, f=0, \text{XOR})$ causes a **`24.43×`** (`cm=None`) and **`25.45×`** (dense `cm`) wall-time slowdown in `sia()` (`0.1285 s` and `0.1339 s` vs `0.0053 s` over 8 states).
5. **`PYPHI-PORT-07` (Medium — Reproduced)** — `pyphi/tpm.py:329-347`: `ExplicitTPM(tpm_2d_16x4).conditionally_independent()` crashes with `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 2D state-by-node TPMs.
6. **`PYPHI-PORT-08` (Medium — Reproduced)** — `pyphi/jsonify.py:131,186-188,267`: `pyphi.jsonify.dumps()` and `loads()` on `SystemIrreducibilityAnalysis` silently drop tie metadata (emitting `11` `PyPhiWarning` messages that tie information is lost).
7. **Negative audit checks (not reproduced on these networks)**: `PYPHI-PORT-01` (`0/48` singleton wins in `maximal_complex()`) and `PYPHI-PORT-06` (`0.0` max `|ΔΦ|` and `0` sign flips between `PRECISION=6` and `PRECISION=13` across 24 tested hybrid states).

---

## 5. Reproduction

```bash
# Fast CI check (<15s)
/workspace/obgs-venv/bin/python ci/reproduce.py algorithmic-maritime-port-dispatch-n4-quick

# Full 150-cell study (~88s with --jobs 2)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_maritime_port_dispatch_n4.study --jobs 2
```
