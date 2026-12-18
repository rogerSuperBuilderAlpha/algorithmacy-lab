# Findings: Decentralized DAO Governance — Token-Weighted Whale Capture vs. Quadratic/Delegated Voting (n = 4)

**Study**: `org_frontier/studies/dao_token_vs_quadratic_governance_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-dao-governance-n4`  
**Pre-registration**: [`hypotheses.md`](hypotheses.md) (Commit 1: `b05dffab`)  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)  
**Scale**: 135 exact IIT-4.0 network cells (75 main grid at `eps = 0.05` + 60 voter-apathy cells), 2,160 full-network states, 23,760 `sia` evaluations (runtime 119.6s at `--jobs 2`).

## Executive Summary

**Verdict tally**: `H1 S, H2 R, H3 R, H4 R, H5 R, H6 S` (Controls `C1–C4` all **PASS**).

- **Plutocratic capture is complete (`H1` supported).** At full whale dominance with no counterbalance (`w = 1, q = 0`), the whale dyad `{W, V}` is the unique maximal complex on **100% (16/16)** of states in all three rules, Small Holder `S` inclusion is **0.0%**, and the 4-node complex never wins.
- **The exclusion threshold is rule-dependent and not monotone (`H2` refuted).** Along `q = 0`, `S` inclusion reaches 0% at `w* = 0.5` for `AND` (`0.125, 0.125, 0, 0, 0`) and `MAJ` (`0.125, 0.25, 0, 0, 0`). For `XOR` the sequence is `0, 0.375, 0.25, 0, 0`: `S` is already excluded at balanced governance (`w = 0`), where `{D, V}` wins 8/16 states, and partial whale tilt (`w = 0.25`) *raises* `S` inclusion to 37.5%. So `S` is only last excluded at `w = 0.75` in `XOR`.
- **Full quadratic/delegated counterbalance replaces whale capture with small-holder-bloc capture; it does not restore 4-node governance (`H3` refuted).** At `q = 1`, `W` has in-degree only from `V` and no outgoing edges, so `W` inclusion is **0.0%** and `Phi_4 = 0` for every `w`. At `(w = 1, q = 1)` the unique 4-node rate stays **0.0%** in all rules, while the split rate is **25.0%** (`AND`), **100.0%** (`XOR`, all `{S, D}`), and **37.5%** (`MAJ`). `S` inclusion rises to 56.25% (`AND`), 100% (`XOR`), 75% (`MAJ`), but `W` is expelled.
- **Only partial counterbalance integrates all four, and only under `XOR`.** Unique 4-node `{W, S, D, V}` wins occur in just 5 of 75 main-grid cells, all `XOR`: `(w, q) = (0, 0.25)` **37.5%**, `(0.25, 0.25)` 18.75%, `(0.25, 0)` 12.5%, `(0, 0.5)` and `(0.25, 0.5)` 6.25%. `AND` and `MAJ` never produce a unique 4-node complex (0/25 cells each).
- **Rule hierarchy (`H4` refuted).** Over the 72 non-plutocratic main cells, mean `max(0, Phi_4)` is `XOR 0.056134 > AND 0.022746 > MAJ 0.004924` bits, and mean unique 4-node rate is `XOR 0.0339 > AND 0.0000 = MAJ 0.0000`. `XOR` leads, but `AND` beats `MAJ`.
- **Voter apathy (`H5` refuted on the retention clause).** Mean `max(0, Phi_4)` decays monotonically to 0 at `eps = 0.50` in every rule and regime, but at `eps = 0.30` the counterbalanced regime `(0, 1)` has unique 4-node rate 0% in all rules (0/3 retain). One notable exception to decay of integration: at balanced `XOR (0, 0)`, raising `eps` from 0.15 to 0.30 turns the `{D, V}` winners into unique 4-node wins on **50.0% (8/16)** of states.

## Controls

| Control | Description | Measured value | Status |
|---|---|---|---|
| **C1** | `S`-decoupled whale monopoly `(w = 1, q = 0)`, 3 rules | `S` out-degree 0; `max Phi_4 = 0.000000`; `incl(S) = 0`; synthetic fully decoupled `S` gives `max abs Phi_4 = 0` | **PASS** |
| **C2** | Holder symmetry `W <-> S` at `(w = 0, q = 0)` | `max_pos_diff = 0.00e+00`; `incl(W) == incl(S)` in 3/3 rules | **PASS** |
| **C3** | Cyclic relabeling `(W,S,D,V)->(S,D,V,W)` at `(0.5, 0.5)` | 4 positive states checked, `max_pos_diff = 1.67e-16` | **PASS** |
| **C4** | High-apathy collapse at `eps = 0.50` | 15 cells, all TPM entries 0.5, 0 nonzero `sia` values, 0 positive states | **PASS** |

## Hypothesis Verdicts

| Hypothesis | Verdict | Headline numbers |
|---|---|---|
| H1 Plutocratic capture | **S** | `{W,V}` unique on 16/16 states in AND, XOR, MAJ; `incl(S) = 0`; u4 = 0 |
| H2 Threshold `w*` | **R** | `w*`: AND 0.5, MAJ 0.5, XOR 0.0; non-monotone in XOR and MAJ |
| H3 Counterbalance restores 4-node | **R** | At `(1,1)` u4 = 0 in all rules; split 25.0% / 100.0% / 37.5%; `incl(W) = 0` |
| H4 `XOR > MAJ > AND` | **R** | phi4: XOR 0.056134 > AND 0.022746 > MAJ 0.004924 |
| H5 Apathy decay + retention | **R** | Monotone decay holds; retention 0/3 rules at `eps = 0.30` |
| H6 PyPhi audit >= 3 issues | **S** | 5 issues logged |

Main-grid tie states (exact ties among maximal complexes): 18 of 1,151 positive states.

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

All 77 `site-packages/pyphi/*.py` files had identical SHA-256 before and after the run. No Python warnings were emitted.

| ID | Location | Finding |
|---|---|---|
| `PYPHI-DAO-01` | `pyphi/network.py:94-106` | `Network(tpm, cm=None)` defaults to all-ones CM. At `(w=1, q=0)` (S, D sinks) this slows `sia` by **11.57x (MAJ) – 27.32x (XOR)** and yields 8 spurious negative `sia.phi` states per rule (worst `-0.183234`), while positive values agree (`max_abs_diff_pos = 0`). |
| `PYPHI-DAO-02` | `pyphi/tpm.py:470-477`, `pyphi/new_big_phi/__init__.py:290-294` | Ghost dominance `w = 1 - 1e-6` adds 4 edges per rule by exact `!=` inference; `sia` slows **31.8x – 39.5x** vs `w = 1` for `Phi_4 <= 1.70e-7`. `PRECISION = 6` vs 13 flips MIPs on 1 (AND), 6 (XOR), 2 (MAJ) of 16 states, with max error **0.357368** bits on XOR and 1 (AND) / 3 (MAJ) zero-crossing changes. |
| `PYPHI-DAO-03` | `pyphi/new_big_phi/__init__.py:381-405` | Negative `sia.phi` on **12.08% (2,870/23,760)** calls, worst `-4.080850`. Cyclic relabeling breaks **16/32** negative states (max diff **1.072661** bits) but 0/4 positive states (`<= 1.67e-16`). |
| `PYPHI-DAO-04` | `pyphi/new_big_phi/__init__.py:578-582, 519-526` | `maximal_complex()` returns `NullPhiStructure` without `.node_indices` on **25/240 (10.42%)** direct calls. |
| `PYPHI-DAO-05` | `pyphi/tpm.py:329-345` | `ExplicitTPM(tpm).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |

Note: the installed PyPhi default `PRECISION` is 13 (`pyphi/conf.py:722`); the `PRECISION = 6` probe is a coarser non-default setting.

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.dao_token_vs_quadratic_governance_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 python ci/reproduce.py dao-token-vs-quadratic-governance-n4-quick
```
