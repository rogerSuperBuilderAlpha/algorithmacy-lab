# asymmetric_party_memory — findings

Hypotheses: [`hypotheses.md`](hypotheses.md), commit f6663a8c, fixed before `run.py` existed.
Every number below is in [`results/run_output.txt`](results/run_output.txt) and
[`results/results.json`](results/results.json) (`python -m org_frontier.studies.asymmetric_party_memory.run --write`,
PyPhi b78d0e342).

**Forms.** W, S, C. Each party reads S and its own last bit: copy (S), and (S ∧ own), or (S ∨ own),
toggle (S ⊕ own). 16 party pairs, mediator AND and OR, deterministic and η = 0.1 on every node.

**Control C1: PASS.** Both parties copy: AND whole Φ 2.000000, core W+S+C; OR whole Φ 2.000000.

**Whole Φ, deterministic** (rows W's rule, columns C's rule):

| AND | copy | and | or | toggle |
|---|---|---|---|---|
| copy | 2.000000 | 2.000000 | 0 | 0 |
| and | 2.000000 | 2.000000 | 0 | 0 |
| or | 0 | 0 | 0 | 0 |
| toggle | 0 | 0 | 0 | **2.000000** |

| OR | copy | and | or | toggle |
|---|---|---|---|---|
| copy | 2.000000 | 0 | 2.000000 | 2.000000 |
| and | 0 | 0 | 0 | 0 |
| or | 2.000000 | 0 | 2.000000 | 2.000000 |
| toggle | 2.000000 | 0 | 2.000000 | 2.000000 |

| | verdict | what the run shows |
|---|---|---|
| H1 mirror | **SUPPORTED** | swapping the parties' rules changes nothing, all settings |
| H2 the breaking memory is fatal even on one side | **SUPPORTED** | AND: any **or** party → 0; OR: any **and** party → 0 |
| H3 one toggling party keeps the triad | **REFUTED** | OR: yes (2.000000). AND: **no**: copy/toggle and and/toggle give 0 |
| H4 safe rules keep the plain value | **REFUTED** | AND {copy, and, toggle}: copy/toggle gives 0, not 2.000000 |
| H5 noise does not rescue a broken form | **SUPPORTED** | 18 forms have whole Φ 0 deterministically; all 18 still 0 at η = 0.1 |

## What it shows

1. **Under AND, toggling only works in pairs.** If both parties toggle, the triad binds
   (2.000000, core W+S+C). If only one toggles, whole Φ is 0, whether the other copies or uses
   and memory. Under OR, toggling never breaks anything: one or both toggling parties give 2.000000.
2. **The breaking memory from `memory_rules` breaks the triad even when only one party has it**:
   or memory under AND, and memory under OR.
3. **A note on cores (not pre-registered).** Some forms have whole Φ 2.000000 while the reported
   maximal complex is a pair with Φ 2.000000: AND copy/and → W+S, AND and/copy → S+C. With noise,
   AND and/and (whole 1.155438) reports core S+C at 1.373755, and OR copy/or reports S+C at 1.373755.
   So "the whole triad binds" and "the triad is the tightest unit" come apart for mixed memory.

## Limits

Three nodes, AND and OR mediators only, four memory rules, one noise level.
