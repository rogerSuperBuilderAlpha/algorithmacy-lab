# Findings — Algorithmic Content Moderation & Independent Oversight Board Triad (n = 4)

- **Study:** `org_frontier/studies/algorithmic_social_content_moderation_appeals_n4/`
- **Pre-registration:** `hypotheses.md` (Commit 1: `1b718ed8503fd6213934277b238a0e7d860652ca`, pushed alone before any PyPhi execution)
- **Instrument & Environment:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` in `/workspace/obgs-venv/bin/python` (pinned PyPhi commit `b78d0e342`, `--jobs 2`).
- **PyPhi Disk Integrity:** All `77/77` `site-packages/pyphi/**/*.py` files verified untouched before and after execution (`SHA-256 = 7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).
- **Environment Disclosure:** An unused `graphillion.py` stub is present at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; it is not invoked by this study's exact `new_big_phi.sia()` code path.
- **Scale & Runtime:** `111` unique networks (`75` main-grid cells at `eps = 0.05`, `24` additional noise-sweep cells across `eps in {0.01, 0.15, 0.30, 0.50}` on `(1.0, 1.0)` and `(0.5, 0.5)`, and `12` deterministic `eps = 0.0` corners), totaling `19,536` exact sweep `sia()` calls plus `1,424` control `sia()` calls (`20,960` total excluding audit probes), completed in `212.84 s`.

## Executive Summary

When automated takedowns replace community moderation without oversight reversal (`a = 1.0, r = 0.0`), the automated classifier and oversight board (`{A, B}`) lock into a closed two-actor complex in `100.0%` (`16/16`) of states across `AND`, `XOR`, and `MAJ`, expelling both the Creator (`C = 0.0%`) and the Human Moderator (`M = 0.0%`). Total expulsion already hits sharply at `a = 0.50` across all three rules.

Restoring full binding oversight reversal (`a = 1.0, r = 1.0`) **does not uniformly restore the creator or unify the four-actor system**. Under `XOR`, all four actors lock into a unique `{C, M, A, B}` complex (`8/8` positive states, `mean Phi_4 = 0.436225` bits, `C = 100.0%`, `M = 100.0%`). Under `AND` and `MAJ`, however, binding oversight reversal restores the **Human Moderator** (`M = 84.62%` under `AND`, `75.00%` under `MAJ`) while leaving the **Creator below 40% inclusion** (`C = 38.46%` under `AND`, `25.00%` under `MAJ`) and producing `0.0%` unique 4-node complex wins—splitting instead across `{M, A}`, `{C, M, B}`, and `{A, B}`.

## Controls (3/3 PASS)

| Control | Description | Evaluations | Result | Exact Metrics |
|---|---|---|---|---|
| **C1** | Decoupled null 4-node network (all-0.5 TPM) | `176` (`11 x 16`) | **PASS** | `0/176` nonzero, `max |Phi| = 0.000000` |
| **C2** | Node-relabeling `(C,M,A,B) -> (B,A,M,C)` on `(0.5,0.5)` & `(1.0,1.0)` | `96` full-system states | **PASS** | `0/96` clamped mismatches (`max |dPhi| = 1.11e-16`); exposed `40/96` raw `sia.phi` asymmetries up to `0.474716` bits |
| **C3** | Noise-floor collapse at `eps = 0.50` on `(1.0,1.0)` & `(0.5,0.5)` | `1,056` (`6 x 11 x 16`) | **PASS** | `0/1,056` nonzero, `max |Phi| = 0.000000` |

## Hypothesis Verdicts (H1–H6)

| ID | Pre-Registered Claim | Verdict | Exact Evidence (`results/summary.json`) |
|---|---|---|---|
| **H1** | At `(1.0, 0.0)`, `{A, B}` uniquely wins `100%` (`16/16`) across all 3 rules, expelling `C` and `M` to `0%` (`Phi_4 = 0`) | **SUPPORTED** | `AB` unique wins: `16/16` in `AND`, `XOR`, `MAJ`; `C = 0.0%`, `M = 0.0%`, `mean Phi_4 = 0.000000` in all 3 rules |
| **H2** | At `(1.0, 1.0)`, full oversight reversal restores `C >= 50%` and `M >= 50%` in all 3 rules and yields `> 0%` unique `CMAB` wins in `XOR` and `AND` | **REFUTED** | `XOR`: `C = 100.0%`, `M = 100.0%`, `CMAB = 8/8 (100.0%)`, `Phi_4 = 0.436225`. `AND`: `M = 84.62%` but `C = 38.46%` (`5/13`), `CMAB = 0/13 (0.0%)`, `Phi_4 = 0.086841`. `MAJ`: `M = 75.00%` but `C = 25.00%` (`4/16`), `CMAB = 0/16 (0.0%)`, `Phi_4 = 0.018955` |
| **H3** | At `(0.0, 0.0)`, `{C, M}` uniquely wins `16/16`; at `(0.0, 1.0)`, `A = 0%` across all 3 rules and `{C, M, B}` uniquely wins `>= 50%` in `XOR` and `AND` | **REFUTED** | `(0, 0)`: `CM = 16/16` (`A = B = 0%`) in all 3 rules. `(0, 1)`: `A = 0.0%` in all 3 rules and `XOR` achieves `CMB = 16/16 (100.0%)`, but `AND` achieves `0/12 (0.0%)` unique `CMB` (splits `8 MB + 4 CM`; `MAJ` splits `8 MB + 8 CM`) |
| **H4** | Main-grid mean clamped `Phi_4` strictly orders `XOR > AND > MAJ`, with `XOR` highest single-cell peak | **SUPPORTED** | Main-grid mean `Phi_4`: `XOR = 0.041096 > AND = 0.018214 > MAJ = 0.009105` bits. Single-cell peaks: `XOR = 0.436225` at `(1.0, 1.0)` > `AND = 0.086841` at `(1.0, 1.0)` > `MAJ = 0.027717` at `(0.5, 0.75)` |
| **H5** | Monotonic noise decay to `0` at `eps = 0.50` on all 6 curves; monotonic non-increasing `C` inclusion along `r = 0` | **SUPPORTED** | All `6/6` noise curves strictly non-increasing to `0.000000` at `eps = 0.50`. Along `r = 0`, `C` inclusion is `100% -> 100% -> 0% -> 0% -> 0%` across `a in {0, 0.25, 0.5, 0.75, 1.0}` in all 3 rules |
| **H6** | Reproduce `>= 6` concrete upstream PyPhi 4.0 (`b78d0e342`) defects with exact `file:line` references | **SUPPORTED** | `6/8` targeted probes reproduced and logged in `results/pyphi_audit.json` |

## Key Phase-Diagram Results (`eps = 0.05`)

| Cell `(a, r)` | Rule | Pos. States | Mean `Phi_4` (bits) | `C` Incl. | `M` Incl. | `A` Incl. | `B` Incl. | Unique Winners |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `(0.0, 0.0)` | AND / XOR / MAJ | 16 | 0.000000 | 100.0% | 100.0% | 0.0% | 0.0% | `CM: 16` |
| `(0.0, 1.0)` | XOR | 16 | 0.000000 | 100.0% | 100.0% | 0.0% | 100.0% | `CMB: 16` |
| `(0.0, 1.0)` | AND | 12 | 0.000000 | 33.3% | 100.0% | 0.0% | 66.7% | `MB: 8, CM: 4` |
| `(0.0, 1.0)` | MAJ | 16 | 0.000000 | 50.0% | 100.0% | 0.0% | 50.0% | `MB: 8, CM: 8` |
| `(0.5, 0.0)` | AND / XOR / MAJ | 16 | 0.000000 | 0.0% | 0.0% | 100.0% | 100.0% | `AB: 16` |
| `(1.0, 0.0)` | AND / XOR / MAJ | 16 | 0.000000 | 0.0% | 0.0% | 100.0% | 100.0% | `AB: 16` |
| `(0.5, 0.5)` | XOR | 16 | 0.018306 | 50.0% | 75.0% | 56.3% | 43.8% | `CM: 6, AB: 3, MA: 3, CMAB: 1, MB: 1, CAB: 1, MAB: 1` |
| `(0.5, 0.5)` | AND | 16 | 0.026419 | 75.0% | 75.0% | 31.3% | 31.3% | `CM: 11, AB: 4, CMAB: 1` |
| `(0.5, 0.5)` | MAJ | 16 | 0.017735 | 75.0% | 75.0% | 25.0% | 25.0% | `CM: 12, AB: 4` |
| `(1.0, 1.0)` | XOR | 8 | 0.436225 | 100.0% | 100.0% | 100.0% | 100.0% | `CMAB: 8` |
| `(1.0, 1.0)` | AND | 13 | 0.086841 | 38.5% | 84.6% | 61.5% | 53.8% | `MA: 6, CMB: 5, AB: 2` |
| `(1.0, 1.0)` | MAJ | 16 | 0.018955 | 25.0% | 75.0% | 75.0% | 50.0% | `MA: 8, CMB: 4, AB: 4` |

Across the 25-cell `(a, r)` grid per rule, unique 4-node `{C, M, A, B}` complex wins occur in `7/25` cells for `XOR`, `2/25` cells for `AND`, and `3/25` cells for `MAJ`.

At the deterministic `eps = 0.0` corners, `(1.0, 1.0)` reaches `mean Phi_4 = 0.500000` bits under `XOR` (`8/8` unique `CMAB`, `14` unreachable subsystem states), `0.114380` bits under `AND` (`3` positive states, `14` unreachable), and `0.021844` bits under `MAJ` (`16` positive states, `14` unreachable).

## Standing PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

| Probe ID | Status | Source Location | Empirical Measurement |
|---|---|---|---|
| **PYPHI-MOD-01** | **REPRODUCED** | `pyphi/new_big_phi/__init__.py:297-413` | `2,055` negative raw `sia.phi` calls in the 75-cell main grid (min `-0.663306` bits at `(0,1)` `AND`, `CMB`, state `(0,1,0,1)`); `40/96` raw relabeling asymmetries in C2 up to `0.474716` bits |
| **PYPHI-MOD-02** | **REPRODUCED** | `pyphi/convert.py:218-391`; `pyphi/tpm.py:478-488` | `sbn2sbs -> sbs2sbn` round-trip drift (`max = 2.22e-16`) mutated `75/75` main-grid networks in `ExplicitTPM.infer_cm()`, injecting `495` false edges |
| **PYPHI-MOD-03** | **REPRODUCED** | `pyphi/network.py:58-92` | `Network(tpm, cm=None)` on sparse anchor `(1.0, 0.0)` `AND` (`3` edges) caused a `17.76x` slowdown (`0.3924 s` vs `0.0221 s`) and `0.394479`-bit raw `sia.phi` drift |
| **PYPHI-MOD-04** | Not reproduced | `pyphi/tpm.py:478-488` | `1e-9` perturbation on sidelined node `M` injected `4` ghost edges (`3 -> 7`), but because `M` had no outgoing edges, runtime ratio was `0.983x` (below `1.5x` threshold) |
| **PYPHI-MOD-05** | **REPRODUCED** | `pyphi/new_big_phi/__init__.py:519-526, 578-582` | `NullPhiStructure` returned by `maximal_complex()` lacked `.node_indices` on `16/16` zero-`Phi` states |
| **PYPHI-MOD-06** | Not reproduced | `pyphi/new_big_phi/__init__.py:565-582` | `0/96` 1-node singletons and `0/96` `maximal_complex()` relabeling flips on `(0.5, 0.5)` and `(1.0, 1.0)` |
| **PYPHI-MOD-07** | **REPRODUCED** | `pyphi/tpm.py:329-347` | `ExplicitTPM.conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on 2D state-by-node TPMs |
| **PYPHI-MOD-08** | **REPRODUCED** | `pyphi/exceptions.py:13-19` | `StateUnreachableError` pickle round-trip doubled the message string (`"The state The state (0, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`) |

## Reproduction

```bash
# Fast CI check (< 20 s)
python -m org_frontier.studies.algorithmic_social_content_moderation_appeals_n4.study --quick

# Full 111-cell sweep + controls + PyPhi 4.0 audit (~213 s with --jobs 2)
python -m org_frontier.studies.algorithmic_social_content_moderation_appeals_n4.study --jobs 2
```
