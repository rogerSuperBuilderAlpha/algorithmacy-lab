# multi_agent_llm_tool_orchestrator_n4 — Findings

**Study:** Agentic Orchestrator & Tool-Use Triads (`n = 4`)  
**Nodes:** `(H, O, S, E)` — Human Principal `H`, Orchestrator Agent `O`, Specialist Sub-Agent `S`, External Environment / Tool State `E`  
**Instrument:** Exact IIT 4.0 via pinned PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)  
**Pre-registration:** [`hypotheses.md`](hypotheses.md) (committed prior to running any PyPhi computation)  
**Runtime:** `87.42 s` (`75` main grid networks, `7,008` exact `sia()` calls, plus controls `C1`–`C3` and 5 PyPhi upstream audit probes)

---

## Summary Verdicts

| Check / Hypothesis | Verdict | Key Result |
|---|---|---|
| **C1** Fully autonomous (`g = 0, m = 0`) expels `H` | **PASS** | `H` inclusion = `0.00%` (`0/48` states), `Φ_4 = 0`; `{O, S, E}` positive in all 3 rules (`XOR 1.587858`, `AND 0.238474`, `MAJ 0.083583` bits) |
| **C2** Decoupled specialist `S` | **PASS** | `S` inclusion = `0.00%` (`0/96` states), `Φ_4 = 0`; `{H, O, E}` positive in all 6 networks (`0.064611`–`1.587858` bits) |
| **C3** Node-relabeling invariance (`H,O,S,E → E,S,O,H`) | **PASS** | `0/24` positive pairs break invariance (max diff `2.22e-16` bits); `19/27` negative pairs break invariance (max diff `0.826069` bits) |
| **H1** Autonomous `{O, S, E}` dominance at low coupling | **R** (Refuted on breadth) | `{O, S, E}` beats `{H, O, S, E}` in low-coupling quadrant for all 3 rules (`XOR 81.25%`, `MAJ 25.00%`, `AND 20.31%` vs `0.00%`), but at `(0, 0)` `{O, S, E}` captures `100%` of positive states only in `XOR` (vs `50.0%` in `AND`, `33.33%` in `MAJ`, where the rest collapse to `{O, E}`) |
| **H2** Direct observability `m` beats orchestrator gating `g` | **R** (Refuted, `0/3` rules) | Orchestrator gating `g` yields **higher** `H` inclusion than direct observability `m` in `AND` (`29.69%` vs `7.81%`) and `XOR` (`37.50%` vs `15.63%`), and higher `Φ_4` in `XOR` (`0.115039` vs `0.098340`). Direct `m` beats `g` on `H` inclusion only in `MAJ` (`21.88%` vs `12.50%`), where both single channels have `Φ_4 = 0` |
| **H3** Intermediate delegation trough at `(0.5, 0.5)` | **S** (Supported) | Mid-coupling `(0.5, 0.5)` drops `mean max(0, Φ_4)` relative to `(1.0, 1.0)` by `-66.42%` (`AND`), `-97.24%` (`XOR`), and `-100.00%` (`MAJ`) |
| **H4** Discrepancy escalation (`XOR`) leads 4-node core capture | **S** (Supported) | Across the 16 positive-coupling cells (`g > 0, m > 0`), `XOR` achieves `21.09%` unique 4-node capture (`100%` at `(1, 1)`), vs `0.39%` for `AND` and `0.00%` for `MAJ` |
| **H5** Super-additive `(g = 1, m = 1)` interaction | **S** (Supported) | Full dual-channel coupling beats `max(Φ_4(1,0), Φ_4(0,1))` in all 3 rules: `AND 2.19×` (`0.103174` vs `0.047140`), `XOR 7.24×` (`1.508465` vs `0.208351`), `MAJ` (`0.125221` vs `0.000000`) |
| **H6** PyPhi 4.0 upstream audit | **S** (Supported) | `5` reproducible upstream issues logged in `results/pyphi_audit.json` with exact file/line references |

---

## Key Empirical Findings

### 1. Autonomous Expulsion and the `{O, E}` Dyad Collapse (C1, H1)
When human approval gating and direct environment intervention are both turned off (`g = 0, m = 0`), Human `H` has zero outgoing causal edges and becomes a strictly passive observer of `O`. Across all 3 tool-execution rules, `H` is excluded from every multi-node maximal complex (`0/48` states) and `Φ_4 = 0.000000`.

However, whether the remaining agents form a full autonomous triad `{O, S, E}` depends sharply on the tool-execution rule:
- **`XOR` (discrepancy-triggered escalation):** `{O, S, E}` captures **100% (16/16)** of states with `mean max(0, Φ_OSE) = 1.587858` bits.
- **`AND` (strict approval):** `{O, S, E}` captures only **50.0% (4/8)** of positive states (`mean max(0, Φ_OSE) = 0.238474` bits); the other 4 positive states collapse to the `{O, E}` dyad, and 8/16 states have no multi-node complex.
- **`MAJ` (consensus):** `{O, S, E}` captures only **33.33% (4/12)** of positive states (`mean max(0, Φ_OSE) = 0.083583` bits), while 8/12 collapse to `{O, E}`.

### 2. Orchestrator Gating (`g`) vs. Direct Environment Observability (`m`) (H2 — Refuted)
Contrary to our pre-registered prediction (H2), **direct `H <-> E` observability/intervention (`m`) did not outperform orchestrator approval gating (`g`)**:

| Rule | Pure Gating (`g > 0, m = 0`) Mean `H` Incl. | Pure Direct (`g = 0, m > 0`) Mean `H` Incl. | Pure Gating Mean `Φ_4` | Pure Direct Mean `Φ_4` |
|---|---:|---:|---:|---:|
| `AND` | **29.69%** | 7.81% | 0.023513 | **0.023811** |
| `XOR` | **37.50%** | 15.63% | **0.115039** | 0.098340 |
| `MAJ` | 12.50% | **21.88%** | 0.000000 | 0.000000 |

In both `AND` and `XOR`, gating the Orchestrator `O` keeps the human inside the maximal complex **2.4× to 3.8× more often** than direct environment access alone. Notably, at `(g = 0.0, m = 1.0)` in `XOR`, `H` inclusion drops to **0.00%** because the `{O, E}` dyad captures all 16/16 states even though `mean max(0, Φ_4) = 0.208351` bits; by contrast, at `(g = 1.0, m = 0.0)`, `{H, O, E}` captures 8/16 states (`50.0%` `H` inclusion). Because `O` is the hub that fans out to both `S` and `E`, gating `O` anchors `H` to the causal hub, whereas bypassing `O` to act directly on `E` allows the `{O, E}` loop to outcompete `H`.

### 3. The Half-Delegation Trough and Dual-Channel Super-Additivity (H3, H4, H5)
Key corner and midpoint metrics (`mean max(0, Φ_4)`, `H` inclusion rate, and unique 4-node capture rate):

| Rule | `(0.0, 0.0)` | `(1.0, 0.0)` | `(0.0, 1.0)` | `(0.5, 0.5)` | `(1.0, 1.0)` |
|---|---|---|---|---|---|
| `AND` | `Φ_4=0.000000`, `H=0.0%`, `4N=0.0%` | `Φ_4=0.047140`, `H=43.8%`, `4N=0.0%` | `Φ_4=0.047140`, `H=18.8%`, `4N=0.0%` | `Φ_4=0.034643`, `H=25.0%`, `4N=0.0%` | `Φ_4=0.103174`, `H=12.5%`, `4N=0.0%` |
| `XOR` | `Φ_4=0.000000`, `H=0.0%`, `4N=0.0%` | `Φ_4=0.208351`, `H=50.0%`, `4N=0.0%` | `Φ_4=0.208351`, `H=0.0%`, `4N=0.0%` | `Φ_4=0.041674`, `H=56.3%`, `4N=6.3%` | `Φ_4=1.508465`, `H=100.0%`, `4N=100.0%` |
| `MAJ` | `Φ_4=0.000000`, `H=0.0%`, `4N=0.0%` | `Φ_4=0.000000`, `H=25.0%`, `4N=0.0%` | `Φ_4=0.000000`, `H=37.5%`, `4N=0.0%` | `Φ_4=0.000000`, `H=25.0%`, `4N=0.0%` | `Φ_4=0.125221`, `H=37.5%`, `4N=0.0%` |

- **Half-delegation trough (H3):** Blending autonomous and human-gated policies at `(0.5, 0.5)` slashes 4-node integration by `-66.42%` (`AND`), `-97.24%` (`XOR`), and `-100.00%` (`MAJ`) relative to `(1.0, 1.0)`.
- **Dual-channel super-additivity (H5):** Neither single channel alone produces a 4-node maximal complex in any rule (`0.0%` unique 4-node capture at both `(1, 0)` and `(0, 1)`). Combining both channels at `(1.0, 1.0)` multiplies `mean max(0, Φ_4)` by `2.19×` in `AND`, `7.24×` in `XOR` (jumping to `100.0%` unique 4-node capture at `1.508465` bits), and lifts `MAJ` from `0.000000` to `0.125221` bits.
- **Discrepancy escalation leads (H4):** Across all 16 strictly positive-coupling cells (`g > 0, m > 0`), `XOR` averages `21.09%` unique 4-node capture (`57.81%` `H` inclusion, `0.268593` bits), compared with `0.39%` for `AND` (`26.17%` `H` inclusion, `0.073229` bits) and `0.00%` for `MAJ` (`25.00%` `H` inclusion, `0.017620` bits).

---

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`, H6 Supported)

All 5 issues below were reproduced on pinned PyPhi `1.2.1.dev1470+gb78d0e342` (`PRECISION = 13`, stub `graphillion`):

1. **`PYPHI-ORCH-01` [high] — `pyphi/new_big_phi/__init__.py:297-425`:** `1,320 / 7,008` (`18.84%`) exact `sia()` calls returned negative `phi` (worst `-1.787046` bits). Under exact node relabeling `(H, O, S, E) -> (E, S, O, H)`, `0 / 24` positive pairs broke invariance (max diff `2.22e-16` bits), whereas `19 / 27` (`70.37%`) negative pairs broke invariance by up to `0.826069` bits.
2. **`PYPHI-ORCH-02` [high] — `pyphi/network.py:94-106`:** `Network(tpm, cm=None)` defaults to an all-ones connectivity matrix, bypassing `is_strong()` at decoupled `H` (`g = 0, m = 0`). Across the 3 rules, omitting `cm` caused an `18.8×`–`21.0×` slowdown (`AND 18.8×`, `XOR 19.6×`, `MAJ 21.0×`) and emitted `4` spurious negative `sia.phi` states per rule (`12 / 48` total; worst `-1.362746` bits on `AND`).
3. **`PYPHI-ORCH-03` [high] — `pyphi/new_big_phi/__init__.py:290-296`; `pyphi/tpm.py:470-489`:** At a ghost gate `(g = 1e-6, m = 0)`, `infer_edge()`'s exact `!=` comparison marks `H -> O` active, causing a `12.8×`–`104.4×` slowdown (`AND 34.3×`, `XOR 104.4×`, `MAJ 12.8×`) just to return `<= 3.08e-7` bits at `PRECISION = 13`. Dropping to PyPhi's default `PRECISION = 6` introduces up to `0.603006` bits of error on `AND` (`1` MIP flip, `6` sign flips, `5` false-positive `Φ_4 > 0`), `0.557400` bits on `MAJ` (`3` MIP flips, `10` sign flips, `7` false positives), and `8` sign flips / `8` false positives on `XOR`.
4. **`PYPHI-ORCH-04` [medium] — `pyphi/new_big_phi/__init__.py:520-605`:** Across `144` direct `maximal_complex()` calls, `30` (`20.83%`) returned `NullPhiStructure` and raised `AttributeError` on `.node_indices`. Across the main grid, `2 / 972` (`0.21%`) positive states (`MAJ` at `(1.0, 1.0)`, `HE|OS`) had exact multi-complex ties that `maximal_complex()` silently collapses to a single winner.
5. **`PYPHI-ORCH-05` [medium] — `pyphi/new_big_phi/__init__.py:32-115, 370-420`:** `310 / 7,008` (`4.42%`) `sia()` calls exhibited silent partition ties (`0` `system_state` ties).

---

## Reproducing

```bash
# Quick CI verification (~22 s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.multi_agent_llm_tool_orchestrator_n4.study --quick

# Full 75-cell sweep + controls + PyPhi audit (~87 s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.multi_agent_llm_tool_orchestrator_n4.study --jobs 2
```

Artifacts: `results/summary.json`, `results/grid_results.csv`, `results/pyphi_audit.json`.
