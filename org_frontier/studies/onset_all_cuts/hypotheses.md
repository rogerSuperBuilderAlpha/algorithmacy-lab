# onset_all_cuts — hypotheses

Do the onset equation of #1476 and #1489 (the "+1" equation, cut voters → S) and the Φ values reported there describe the **true minimum over all cuts**, or only PyPhi's early-stopped value? (Backlog item 1 of #1500.)
Committed before any study code and before any Φ of this study was computed. Scope: the non-dummy tables of #1476 and #1489, state 0…0 only (other states belong to the parallel disagreeing-voter study; the slope of η\* near ½ belongs to the parallel slope-law study).

**What was done before this commit (disclosed).** (a) From #1500: PyPhi's `new_big_phi.sia` stops its cut search at the first cut with φ ≤ 0 (`shortcircuit_func=utils.is_falsy`; `SIA.__bool__` is φ > 0), and returns the best cut, by (normalized φ, −φ), among the cuts enumerated up to and including that one. A replay of that rule reproduced PyPhi in 48 of 48 dummy systems. (b) `pre_enum.py` (this folder) builds the tables, η grid and formula values and enumerates cut positions; it computes no Φ. (c) A timing probe of two systems (w2111q2 and w21111q2 at η = 0.20, not in the grid), printing only elapsed seconds: 4 voters ≈ 2 s for `sia` and 2 s for a full scan; 5 voters ≈ 16 s and 18 s on the loaded box. No Φ was read.

## Definitions

For each system (table, η, state 0…0, all hub and voter nodes), a **cut** is one of the partitions of PyPhi's `SET_UNI/BI` scheme (22, 150, 1061, 7896 cuts for 3, 4, 5, 6 nodes). Each has φ = min(φ_cause, φ_effect) and normalized φ = φ × normalization factor (for 2-part cuts, 1/|from|·|to|).
- **Φ_rep** — Φ returned by `new_big_phi.sia` (early stop on), no override of any short circuit (these tables are strongly connected).
- **Φ_true** — φ of the cut with the smallest (normalized φ, −φ) over **all** cuts, none skipped. This is exactly what `sia` would return without the early stop.
- **voters → S** — the cut matrix with ones at rows 1…n of column 0 (the cut of #1476/#1489). Its position in the enumeration is **1** for 3, 4, 5 and 6 nodes (the cut S → voters is at position 2); position 0 is some other cut (recorded, not predicted).
- **Agreement**: |Φ_rep − Φ_true| < 1e-9.

## Facts that make most predictions follow

1. If Φ_rep > 0 then no cut had φ ≤ 0 (otherwise the search would have stopped there and returned a value ≤ 0), so the search covered every cut and Φ_true = Φ_rep exactly. Below the onset, agreement is therefore forced.
2. Φ_rep ≤ 0 exactly when some cut has φ ≤ 0, and Φ_true ≤ 0 exactly when some cut has φ ≤ 0. The **sign, and hence the onset location, is the same for the reported and the true minimum**; only the value above the onset can differ.
3. Voters → S sits at position 1, so once it has φ ≤ 0 the search stops at position 0 or 1. Φ_rep is then the better of the cut at position 0 and voters → S. A cut at a later position can lower the true minimum only if its normalized φ is below that of voters → S (which has the smallest possible count of nominal ones, n, so the largest weight 1/n among the cuts that tie on φ).

## Table sets and grid

55 distinct non-dummy tables: 14 of #1476 (the 12 bracketed forms plus w31111q2 and w22111q2) and 42 of #1489, minus one duplicate table (`tables.json`, with η\*, the 6-point grid and p1, f, formula values to full precision). Sizes: 1 two-voter, 2 three-voter, 8 four-voter, 44 five-voter tables (6 tables have equal weights).
η\* is the root of the "+1" equation of #1476, p1[log2(p1/f)+1] = (1−p1)[log2((1−p1)/(1−f))+1], with p1 = Σ_x t(x) η^|x| (1−η)^(n−|x|) and f the share of 1s; it matches the η\* published in #1489 to 1e-9 for all its tables (asserted in `pre_enum.py`).
Grid: 0.8η\*; η\*−5e-6; η\*+5e-6; and η\* + q(½ − η\*) for q = 0.25, 0.5, 0.75. Tables with 2–4 voters: all 6 points (66 evaluations). Tables with 5 voters: η\*−5e-6, η\*+5e-6 and q = 0.5 only (132 evaluations; `--jobs 2`, no new 5-voter table started after 45 minutes, unreached tables reported). **198 evaluations in all**: 66 below the onset (11 at 0.8η\*, 55 at η\*−5e-6), 55 just above it, 77 further above it (33 + 44).

## Hypotheses

PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, stub `graphillion` (disclosed in FINDINGS), exact, tolerance 1e-9 unless stated.

- **H1 (below the onset: forced agreement).** In all 66 evaluations below the onset: Φ_rep > 0, **no** cut has φ ≤ 0, Φ_true = Φ_rep (difference below 1e-12). *Predicted: 66 of 66 (this follows from fact 1; a failure would mean the early stop is not what I think).*
- **H2 (just above the onset).** In all 55 evaluations at η\*+5e-6: Φ_rep < 0; Φ_true = Φ_rep; Φ_rep = p1·log2(p1/f) (the formula, given in `tables.json`); the winning cut is voters → S for both; the number of cuts with φ ≤ 0 is at most 3. *Predicted: 55 of 55.*
- **H3 (further above the onset, 77 evaluations).** (a) Φ_true ≤ Φ_rep in the key order, i.e. (normalized φ, −φ) of the true winner is ≤ that of the reported one, in 77 of 77 (logically forced). (b) Agreement in at least 90% (at least 70 of 77). (c) Φ_rep equals the formula p1·log2(p1/f) in at least 95% (at least 74 of 77). *Predicted: (b) and (c) hold.*
- **H4 (mechanism).** (a) In all 198 evaluations, replaying the rule "best (normalized φ, −φ) among the cuts up to and including the first cut with φ ≤ 0" over the full cut list reproduces Φ_rep to 1e-9 (198 of 198). (b) In every evaluation with Φ_rep < 0 (132 expected), the first cut with φ ≤ 0 is at position 0 or 1 (132 of 132; fact 3). *Predicted: both hold.*
- **H5 (onset location).** In all 198 evaluations sign(Φ_true) = sign(Φ_rep); at η\*−5e-6 both are positive and at η\*+5e-6 both are negative for all 55 tables. So the equation's η\* locates the onset of the true minimum as well, to within 1e-5 (the probe width). *Predicted: 55 of 55 sign changes, 198 of 198 sign agreement.*
- **H6 (where they diverge).** For any divergence (Φ_true < Φ_rep − 1e-9) found: the winning cut of the true minimum is a cut other than voters → S and is at a position after 1 in the enumeration, and its normalized φ is below that of voters → S. *Predicted: any divergence occurs only above η\*+5e-6 (never at ±5e-6) and in at most 10% of the 77 further-above evaluations. If there is no divergence at all, H6 is reported as vacuous, not as supported.*
- **Overall:** SUPPORTED if H1–H5 hold; a divergence counts against H3(b) and H6 only as stated. Anything else is reported as it stands.

## Implication for the published results (to be checked, not assumed)

- If H2 and H5 hold, the onset locations and the Φ values at η\*+5e-6 of #1476 and #1489 are true minima over all cuts, not only PyPhi's early-stopped value.
- If H3(b) fails, values above the onset in other studies (for example those at η = 0.45 and 0.49 in #1500 and #1493) are only PyPhi's reported value, and the named studies in FINDINGS are to be read that way. No other study is edited here.

## Where the predictions might fail (noted in advance)

1. Another cut may become negative within 1e-5 of η\* for some table, so H2's "at most 3 cuts with φ ≤ 0" and agreement could fail at +5e-6.
2. The cut at position 0 may have φ ≤ 0 and a normalized φ different from voters → S; then Φ_rep is that cut (H4(b) still holds, H2's "winner is voters → S" would not).
3. The number "90%" for H3(b) is a guess; #1500 found 16 of 48 reduced systems with disagreement on random (non-monotone) tables, and these tables are monotone thresholds.
4. Five-voter tables may not all finish in 45 minutes.

Venv `/workspace/obgs-venv/bin/python`, `--jobs 2`, every PyPhi value cached.

## Note added before the full run (same commit as study.py)

While testing `--quick`, the script evaluated one system of the scored set once: 1of2 at η\*+5e-6 (a 2-voter table): reported Φ = all-cuts minimum = formula = −0.133205263, cut voters → S in both. This is the quick check in `study.py`; it is re-computed and scored in the full run like every other cell. No other Φ of this study was read.
