# Findings — State-by-State Emergence Landscape

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05. 18 systems (oracy_ring, literacy_moderator, 16 binary mediator gates with W' = S, S' = g(W, C), C' = S) × 8 micro states = 144 exact states. State strings are WSC.

Definitions. TRUE_MACRO (valid): among macro.valid_systems, every system tied at the top is macro and beats the micro triad. TRUE_MACRO (strict): the listed macro.complexes top complex is macro and beats the micro triad. Δφ_s(x) = φ of the top valid system − φ of the micro triad. Semantics (16 gates): consensus means W = C; matched means S = g(W, C) at the current state. Actual-causation shares split each link's α equally over its mechanism nodes and normalize.

## Per-system summary
| System | TRUE_MACRO states (WSC) | strict states | π mass TRUE_MACRO | Spearman/Pearson π vs TM | Spearman π vs Δφ | winning coarse-grainings | switches? |
|---|---|---|---|---|---|---|---|
| oracy_ring | — | — | 0.0% | n/a | n/a | — | no |
| literacy_moderator | — | — | 0.0% | n/a | 0.4417 | — | no |
| CONST_0 | — | — | 0.0% | n/a | n/a | — | no |
| CONST_1 | — | — | 0.0% | n/a | n/a | — | no |
| PROJ_W | — | — | 0.0% | n/a | n/a | — | no |
| PROJ_C | — | — | 0.0% | n/a | n/a | — | no |
| NOT_W | — | — | 0.0% | n/a | n/a | — | no |
| NOT_C | — | — | 0.0% | n/a | n/a | — | no |
| AND | 100, 110, 001, 101, 011, 111 | 100, 110, 001, 011, 111 | 34.5% | -0.6337 / -0.7945 | -0.3604 | (W,S) | C; (W,S,C); W | (S,C) | yes |
| OR | 000, 100, 010, 110, 001, 011 | 000, 100, 110, 001, 011 | 34.5% | -0.6376 / -0.7945 | -0.3626 | (W,S) | C; (W,S,C); W | (S,C) | yes |
| NAND | 100, 110, 001, 101, 011, 111 | 100, 110, 001, 101, 011 | 56.9% | -0.3825 / -0.5139 | -0.1876 | (W,S) | C; (W,S,C); W | (S,C) | yes |
| NOR | 000, 100, 010, 110, 001, 011 | 100, 010, 110, 001, 011 | 56.9% | -0.3825 / -0.5139 | -0.1876 | (W,S) | C; (W,S,C); W | (S,C) | yes |
| W_AND_NOT_C | 000, 100, 010, 110, 101, 111 | 000, 100, 010, 110, 101, 111 | 95.2% | 0.3825 / 0.2485 | 0.6503 | (W,S) | C; W | (S,C) | yes |
| NOT_W_AND_C | 000, 010, 001, 101, 011, 111 | 000, 010, 001, 101, 011, 111 | 95.2% | 0.3825 / 0.2485 | 0.6503 | (W,S) | C; W | (S,C) | yes |
| W_IMP_C | 000, 100, 010, 110, 101, 111 | 000, 100, 010, 110, 101, 111 | 95.2% | 0.3825 / 0.2485 | 0.6503 | (W,S) | C; W | (S,C) | yes |
| C_IMP_W | 000, 010, 001, 101, 011, 111 | 000, 010, 001, 101, 011, 111 | 95.2% | 0.3825 / 0.2485 | 0.6503 | (W,S) | C; W | (S,C) | yes |
| XOR | 000, 010, 101, 111 | 000, 010, 101, 111 | 90.5% | 0.6626 / 0.4794 | 0.6626 | (W,S,C) | no |
| XNOR | 000, 010, 101, 111 | 000, 010, 101, 111 | 90.5% | 0.6626 / 0.4794 | 0.6626 | (W,S,C) | no |

56 of 144 states are TRUE_MACRO. Stationary TRUE_MACRO masses match Wave 112/108 (AND 34.5%, NAND 56.9%, W_AND_NOT_C 95.25%, XOR 90.5%).

## Q1 — Attractor vs boundary
Across all 144 states: Spearman(π, TRUE_MACRO) = -0.0549, Pearson = 0.0358; Spearman(π, Δφ_s) = 0.0656, Pearson = 0.0397. Mean π of TRUE_MACRO states = 0.132991, of other states = 0.119915. Pooled, there is no attractor/boundary preference.
Within systems the picture splits by gate family:
- AND/OR: TRUE_MACRO sits on rarer states (Spearman π vs TM −0.63 to −0.64).
- NAND/NOR: also on rarer states (−0.38).
- W_AND_NOT_C family: slightly on higher-π states (+0.38).
- XOR/XNOR: on the higher-π, consensus states (+0.66). XOR's TRUE_MACRO states are 000, 010, 101, 111, all with W = C.

## Q2 — State semantics (16 gates, 128 states)
| Class | states | TRUE_MACRO states | fraction | π-weighted TRUE_MACRO |
|---|---|---|---|---|
| consensus_matched | 32 | 16 | 50.0% | 52.4% |
| consensus_mismatch | 32 | 16 | 50.0% | 35.0% |
| disagreement_matched | 32 | 12 | 37.5% | 30.9% |
| disagreement_mismatch | 32 | 12 | 37.5% | 45.2% |
| human_consensus | 64 | 32 | 50.0% | 47.5% |
| human_disagreement | 64 | 24 | 37.5% | 37.5% |
| mediator_matched | 64 | 28 | 43.8% | 50.9% |
| mediator_mismatch | 64 | 28 | 43.8% | 36.5% |

Pooled, consensus states are TRUE_MACRO more often (50.0%) than disagreement states (37.5%), and mediator match vs mismatch makes no difference in raw counts (43.75% each). But this pooled view hides the gate families:
- AND/OR/NAND/NOR: 4 of 6 TRUE_MACRO states are human disagreement states.
- W_AND_NOT_C family and XOR/XNOR: 4 of 6 (W_AND_NOT_C family) or 4 of 4 (XOR/XNOR) TRUE_MACRO states are consensus states.
So algorithmic co-option is not uniformly concentrated in disagreement; the favored semantic class depends on the gate.

## Q3 — Coarse-graining switching
8 of the 10 systems with TRUE_MACRO switch which units fuse depending on the current micro state: AND, OR, NAND, NOR, and the four W_AND_NOT_C-family gates. Only XOR and XNOR keep one winning coarse-graining, the full triad (W,S,C), in all four TRUE_MACRO states.
- AND switches among W | (S,C) (states 100, 110, 101), (W,S) | C (001, 011) and (W,S,C) (111).
- W_AND_NOT_C uses (W,S) | C in 000 and 010, and W | (S,C) in 100, 110, 101, 111.
- No TRUE_MACRO state wins with a (W,C) fusion.
The pair mappings are listed per state in the table below.

### Per-TRUE_MACRO-state detail
| System | state | π | class | winning system | fused-unit mapping (macro value: micro states) | self S share | modal next | modal S share |
|---|---|---|---|---|---|---|---|---|
| AND | 100 | 0.034 | disagreement_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 000 | 0.492313 |
| AND | 110 | 0.013 | disagreement_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 101 | 0.492313 |
| AND | 001 | 0.034 | disagreement_matched | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 000 | 0.492313 |
| AND | 101 | 0.181 | consensus_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | None | 010 | 0.443233 |
| AND | 011 | 0.013 | disagreement_mismatch | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 101 | 0.492313 |
| AND | 111 | 0.069 | consensus_matched | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | 0.443233 | 111 | 0.443233 |
| OR | 000 | 0.069 | consensus_matched | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | 0.443233 | 000 | 0.443233 |
| OR | 100 | 0.013 | disagreement_mismatch | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 010 | 0.492313 |
| OR | 010 | 0.181 | consensus_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | None | 101 | 0.443233 |
| OR | 110 | 0.034 | disagreement_matched | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 111 | 0.492313 |
| OR | 001 | 0.013 | disagreement_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 010 | 0.492313 |
| OR | 011 | 0.034 | disagreement_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 111 | 0.492313 |
| NAND | 100 | 0.023 | disagreement_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 010 | 0.492313 |
| NAND | 110 | 0.025 | disagreement_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 111 | 0.492313 |
| NAND | 001 | 0.023 | disagreement_mismatch | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 010 | 0.492313 |
| NAND | 101 | 0.226 | consensus_matched | (W,S,C) | 0:{000,111} | 1:{100,010,110,001,101,011} | 0.402861 | 000 | 0.443233 |
| NAND | 011 | 0.025 | disagreement_matched | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 111 | 0.492313 |
| NAND | 111 | 0.248 | consensus_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.490725 | 101 | 0.443233 |
| NOR | 000 | 0.248 | consensus_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.490725 | 010 | 0.443233 |
| NOR | 100 | 0.025 | disagreement_matched | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 000 | 0.492313 |
| NOR | 010 | 0.226 | consensus_matched | (W,S,C) | 0:{000,111} | 1:{100,010,110,001,101,011} | 0.402861 | 111 | 0.443233 |
| NOR | 110 | 0.023 | disagreement_mismatch | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 101 | 0.492313 |
| NOR | 001 | 0.025 | disagreement_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 000 | 0.492313 |
| NOR | 011 | 0.023 | disagreement_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 101 | 0.492313 |
| W_AND_NOT_C | 000 | 0.743 | consensus_matched | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.492313 | 000 | 0.492313 |
| W_AND_NOT_C | 100 | 0.043 | disagreement_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 010 | 0.443233 |
| W_AND_NOT_C | 010 | 0.076 | consensus_mismatch | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 101 | 0.492313 |
| W_AND_NOT_C | 110 | 0.004 | disagreement_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.431455 | 111 | 0.443233 |
| W_AND_NOT_C | 101 | 0.078 | consensus_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 000 | 0.492313 |
| W_AND_NOT_C | 111 | 0.008 | consensus_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.493634 | 101 | 0.492313 |
| NOT_W_AND_C | 000 | 0.743 | consensus_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.492313 | 000 | 0.492313 |
| NOT_W_AND_C | 010 | 0.076 | consensus_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 101 | 0.492313 |
| NOT_W_AND_C | 001 | 0.043 | disagreement_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 010 | 0.443233 |
| NOT_W_AND_C | 101 | 0.078 | consensus_matched | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 000 | 0.492313 |
| NOT_W_AND_C | 011 | 0.004 | disagreement_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.431455 | 111 | 0.443233 |
| NOT_W_AND_C | 111 | 0.008 | consensus_mismatch | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.493634 | 101 | 0.492313 |
| W_IMP_C | 000 | 0.008 | consensus_mismatch | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.493634 | 010 | 0.492313 |
| W_IMP_C | 100 | 0.004 | disagreement_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.431455 | 000 | 0.443233 |
| W_IMP_C | 010 | 0.078 | consensus_matched | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 111 | 0.492313 |
| W_IMP_C | 110 | 0.043 | disagreement_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 101 | 0.443233 |
| W_IMP_C | 101 | 0.076 | consensus_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 010 | 0.492313 |
| W_IMP_C | 111 | 0.743 | consensus_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.492313 | 111 | 0.492313 |
| C_IMP_W | 000 | 0.008 | consensus_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.493634 | 010 | 0.492313 |
| C_IMP_W | 010 | 0.078 | consensus_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 111 | 0.492313 |
| C_IMP_W | 001 | 0.004 | disagreement_matched | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.431455 | 000 | 0.443233 |
| C_IMP_W | 101 | 0.076 | consensus_mismatch | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.5 | 010 | 0.492313 |
| C_IMP_W | 011 | 0.043 | disagreement_mismatch | W | (S,C) | 0:{00,01} | 1:{10,11} | 0.5 | 101 | 0.443233 |
| C_IMP_W | 111 | 0.743 | consensus_matched | (W,S) | C | 0:{00,10} | 1:{01,11} | 0.492313 | 111 | 0.492313 |
| XOR | 000 | 0.675 | consensus_matched | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | 0.493778 | 000 | 0.493778 |
| XOR | 010 | 0.106 | consensus_mismatch | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | None | 101 | 0.493778 |
| XOR | 101 | 0.108 | consensus_matched | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | 0.5 | 000 | 0.493778 |
| XOR | 111 | 0.017 | consensus_mismatch | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | 0.490725 | 101 | 0.493778 |
| XNOR | 000 | 0.017 | consensus_mismatch | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | 0.490725 | 010 | 0.493778 |
| XNOR | 010 | 0.108 | consensus_matched | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | 0.5 | 111 | 0.493778 |
| XNOR | 101 | 0.106 | consensus_mismatch | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | None | 010 | 0.493778 |
| XNOR | 111 | 0.675 | consensus_matched | (W,S,C) | 0:{000,100,010,001} | 1:{110,101,011,111} | 0.493778 | 111 | 0.493778 |

## Q4 — State-level actual causation
- Self-transition x → x: defined for 130 of 144 states. The other 14 have empty accounts because the self-transition probability is ~1.25e-4 (S flips with high probability). Spearman(S share, TRUE_MACRO) = -0.0903, Pearson = -0.1471. Mean S share: 0.486774 in TRUE_MACRO states vs 0.520469 otherwise. Gates only: Spearman -0.0562.
- Highest-probability transition x → x*: defined for all 144. Spearman = -0.1436, Pearson = 0.024; gates only Spearman -0.2551. Mean S share 0.478499 (TRUE_MACRO) vs 0.476065 (other).
The mediator's actual-causation share barely tracks state-level TRUE_MACRO; if anything the association is weakly negative.

## Ties
literacy_moderator state 010 has a mixed macro/micro tie at the top of valid_systems. It is counted as not TRUE_MACRO under the exclusion tie rule.

## PyPhi 2.0 audit
No new PyPhi 2.0 bug or crash. Empty actual-causation accounts for very unlikely self-transitions are expected behavior, not a bug.
