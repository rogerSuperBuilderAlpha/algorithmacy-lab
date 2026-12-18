# AI-Synthesized Newsroom, Wire Aggregation & Fact-Checking Coordination (n = 4) — Findings

Study: `org_frontier/studies/ai_newsroom_wire_factcheck_n4/`. Pre-registration: `hypotheses.md` (commit 1 `94c5eeee0`, pushed before any run).
All numbers below come from `results/grid_results.csv`, `results/summary.json` and `results/pyphi_audit.json`, produced by `study.py`.

## Setup

Four binary nodes: Primary Source / Witness `W`, Journalist / Editor `E`, AI Synthesis / Wire Engine `A`, Reader / Public `R`.

- `s` (AI-aggregation reliance): as `s` rises, `E` writes from the AI aggregate `A` instead of `W`, and `A` aggregates reader reactions `R` and published copy instead of `W`, closing the `E <-> A` and `A <-> R` loops.
- `v` (direct source-to-reader access & editorial verification): as `v` rises, `R` checks `W` directly, `E` reads `W` even when `s` is high, and `W` is consulted by `E` and `R`. At `v = 0`, `W` only keeps its own state.
- Rules: `AND`, `XOR`, `MAJ`. Symmetric noise `eps`.

Scale: 153 cells = 75 main (`eps = 0.05`, 5 `s` x 5 `v` x 3 rules) + 60 noise (`eps` in {0.01, 0.15, 0.30, 0.50} at 5 corners x 3 rules) + 15 deterministic anchors (`eps = 0.0`) + 3 `W`-decoupled control cells. 25,468 exact IIT-4.0 `sia` calls. Full run wall time 170.26 s with `--jobs 2` (the box was heavily loaded by other runs; earlier identical full runs took 178.03 s and 215.83 s and gave the same grid). PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`; `graphillion` is a stub on this box (not used by `sia`).

For each reachable state, every subsystem of size >= 2 is scored with `max(0, sia.phi)`, and the maximal complex is the subsystem with the highest score (ties within 1e-9 tracked). Rates are over reachable states.

## Controls

| Control | Result |
|---|---|
| C1 `W`-decoupled (`s = 0, v = 0.5, eps = 0.05`) | PASS: 0% `W` inclusion and `Phi_4 = 0` in all 3 rules |
| C2 relabeling `(W,E,A,R) -> (R,A,E,W)` on untied positive states | PASS: 3 untied positive states, max diff 0.00e+00 |
| C3 high-noise collapse at `eps = 0.50` | PASS: 0 positive states across 12 cells |
| C4 synthetic-loop structure at `(s = 1, v = 0)` (extra structural check) | PASS: `W` has no edge to or from `E`, `A`, `R` other than its self-loop, and 0% `W` inclusion, in all 3 rules |

## Hypothesis verdicts: H1 S, H2 R, H3 R, H4 S, H5 S, H6 S

### H1 — High AI aggregation severs the witness into a synthetic {E, A, R} loop: SUPPORTED
At `v = 0, s >= 0.5, eps = 0.05` (9 cells), `W` inclusion is 0.0% in every cell. Of the 75 positive states, 75 (100.0%) have all their maximal complexes inside `{E, A, R}`. The unique winner is `{E, A}`, `{A, R}` or `{E, A, R}` in 50.69% of reachable states on average. The editor-AI pair `{E, A}` is the most common synthetic core: at `s = 0.75, v = 0` it wins 2/16 (AND), 10/16 (XOR) and 12/16 (MAJ) states; at `s = 1, v = 0` XOR gives `{E, A, R}` on 8/16 states, MAJ gives `{E, A}` 8 and `{A, R}` 4 of 16, and AND gives 2 tied states.

### H2 — Sharp threshold in s for witness expulsion: REFUTED
At `v = 0`, `W` inclusion is already 0.0% at `s = 0.0` in all 3 rules (AND, XOR, MAJ each `[0.0, 0.0, 0.0, 0.0, 0.0]` across `s`). There is no threshold because the witness is never in a maximal complex when nobody consults it: at `v = 0`, `W` is a one-way source that drives `E` and `A` but receives nothing back. Even a newsroom that relies fully on the primary source leaves the source outside its integrated core. What changes with `s` is which synthetic subset wins (for XOR at `v = 0`: `{E, A}` on 8/16 at `s = 0`, `{E, A, R}` on 8/16 at `s = 1`).

### H3 — Verification restores W and the whole newsroom rather than disintermediating into {W, R} / {W, E}: REFUTED
At `s = 1.0`, moving `v` from 0 to 1 raises `W` inclusion in every rule: AND 0.0% -> 12.5%, XOR 0.0% -> 50.0%, MAJ 0.0% -> 37.5%. But only XOR restores the whole newsroom: at `(s = 1, v = 1)` the unique 4-node win rate is 50.0% in XOR (`{W, E, A, R}` on 8/16 states) versus 0.0% for `{W, E}` + `{W, R}`, while AND has unique 4-node 0.0% versus `{W, R}` 6.25% (plus one tied state), and MAJ has unique 4-node 0.0% versus `{W, E}` + `{W, R}` 25.0% (`{W, E}` 2, `{W, R}` 2, `{W, E, A}` 2, `{E, A}` 2 of 16). Because the hypothesis requires all three rules, it is refuted.

Across the main grid, the unique 4-node complex wins only under XOR: 47 states in 10 cells, all at `v >= 0.75`. AND and MAJ never produce a unique 4-node win. Under AND, `W` inclusion never exceeds 12.5%; verification brings the witness back mainly as a `{W, R}` pair. Under MAJ, `W` inclusion reaches 50% (at `s = 0.75, v = 1`), split across `{W, E}`, `{W, R}` and `{W, E, A}`.

### H4 — XOR resists synthetic-loop exclusion better than AND/MAJ: SUPPORTED
Across `s >= 0.5, v <= 0.25, eps = 0.05`, mean `W` inclusion is XOR 8.33%, AND 0.0%, MAJ 0.0%. The XOR gain comes from partial verification: at `v = 0.25`, XOR `W` inclusion is 37.5% at `s = 0.5` (`{W, E, R}` 4, `{W, E}` 2 of 16) and 12.5% at `s = 0.75` (`{W, E, R}` 2 of 16). At `v = 0` all rules stay at 0.0%.

### H5 — Noise robustness and monotonicity: SUPPORTED
At `(s = 1, v = 0)`, `W` inclusion is 0.0% at every `eps` in {0.01, 0.05, 0.15, 0.30} for all 3 rules. At `(s = 1, v = 1)`, `W` inclusion is higher than at `(s = 1, v = 0)` at every one of those noise levels for all 3 rules: AND 12.5%, XOR 50.0%, MAJ 37.5% (31.25% at `eps = 0.30`). 12 of 12 rule-noise pairs pass. Mean `max(0, Phi_4)` is non-increasing across `eps` in {0.01, 0.05, 0.15, 0.30, 0.50} in all 15 corner sweeps; for example XOR at `(s = 1, v = 1)`: 0.482895, 0.416703, 0.268197, 0.100475, 0.0 bits.

### H6 — PyPhi 4.0 upstream audit: SUPPORTED
9 distinct issues logged (below).

## PyPhi 4.0 upstream audit

No file under `site-packages/pyphi/` was modified: the SHA-256 over all 31 `site-packages/pyphi/*.py` files was `328f29aa...cd332` before and after the runs (files dated 2026-12-13). Details and reproducers are in `results/pyphi_audit.json`.

| ID | Location | Finding |
|---|---|---|
| PYPHI-NEWS-01 (high) | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi` on 5,405 / 24,940 calls (21.67%), worst -4.158639 bits. Under relabeling, 30 / 36 states where at least one side was negative changed (max diff 1.142796 bits, no sign flips); e.g. AND state (0,1,1,0): -0.180448 -> 0.0. Untied positive states matched exactly. |
| PYPHI-NEWS-02 (medium) | `pyphi/network.py:94-106` | `Network(tpm, cm=None)` defaults to an all-ones CM. At `(s = 1, v = 0)`, where `W` is decoupled, mean slowdown 13.94x (AND 12.71x, XOR 16.89x, MAJ 12.22x; timings vary with box load); `sia.phi` unchanged on all states here. |
| PYPHI-NEWS-03 (medium) | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` returns `NullPhiStructure` without `.node_indices` on 40 / 240 calls (16.67%), and returns one winner on 6 / 98 positive states with tied maximal complexes. |
| PYPHI-NEWS-04 (medium) | `pyphi/tpm.py:446-488`, `pyphi/new_big_phi/__init__.py:297-413` | Exact `!=` in `infer_edge()` counts a `v = 1e-6` ghost verification edge (at `s = 0.5`) as real: CM edges 11 -> 14 in all 3 rules; mean slowdown 51.76x (AND 68.67x, XOR 68.75x, MAJ 17.87x; timings vary with box load). The ghost edge also changes `sia.phi` by up to 1.304770 bits (AND). `PRECISION = 6` vs 13 changes the partition on 11 states, max error 1.373e-06 bits, 0 false positives. |
| PYPHI-NEWS-05 (low) | `pyphi/new_big_phi/__init__.py:32-62, 369-370` | Silent cause/effect `system_state` ties on 4,027 / 24,940 calls (16.15%); 43 complex-tie states in the grid. |
| PYPHI-NEWS-06 (low) | `pyphi/exceptions.py:13-19` | `StateUnreachableError` message is double-wrapped after pickle: "The state The state (1, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM." |
| PYPHI-NEWS-07 (low) | `pyphi/new_big_phi/__init__.py:350, 352` | Dead code: `if partitions == 'GENERAL':` (line 352) is nested inside `if partitions is None:` (line 350), so it is unreachable. |
| PYPHI-NEWS-08 (medium) | `pyphi/tpm.py:329-345`, `pyphi/convert.py:218-300` | `ExplicitTPM(tpm_16x4).conditionally_independent()` crashes with `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |
| PYPHI-NEWS-09 (high) | `pyphi/convert.py:218-300`, `pyphi/tpm.py:473-488` | `convert.sbn2sbs -> convert.sbs2sbn` round-trip of a clean 16x4 TPM adds drift up to 2.22e-16 and returns shape (2,2,2,2,4). After converting back to 2D, `ExplicitTPM.infer_cm()` changes the CM on 75 / 75 main-grid networks, adding 202 spurious edges. |

Performance note: with `--jobs 2`, the `--quick` mode took 118.47 s on the heavily loaded box before overlapping the audit with the cell workers, and 60.69 s after; the 96 quick cells alone take about 46 s wall with 2 workers, so the <45 s target was not met under this load.

No warnings were recorded in the parent process.

## Reproduction

```
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.ai_newsroom_wire_factcheck_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python ci/reproduce.py ai-newsroom-wire-factcheck-n4-quick
```

The `--quick` CI mode runs 96 cells (every cell used by C1-C4 and H1-H5 scoring) and writes to a temporary directory, so it does not overwrite `results/`.
