# Paper 1: changes for v2

Edits to `main.tex` after the November 2026 arXiv package. The tar
(`royce_sigma_ai_judgment_arxiv.tar`) still holds the original v1 text. Each edit is marked in
`main.tex` with a `% [C: …]` comment, so the file still compiles.

| # | Line | Old | New | Reason | Source |
|---|---|---|---|---|---|
| C1 | 387 | ~~"…continuous vendor telemetry ($b_3 = 0$) and advisory clinical staging ($b_2 = 0$)."~~ | "…continuous vendor telemetry ($b_3 = 0$)." | The prose fixed $b_2 = 0$, but $q = \{w_{00}, w_{04}\}$ includes $w_{04} = 0100$ ($b_2 = 1$). Roger chose (3 Dec 2026) to leave $b_2$ open so that $q$ is right as written, and so that the $P_1$ step at line 406 ($q_{P_1} = \{w_{00}\}$, which drops $w_{04}$) removes something. | Bit definitions, lines 372–378; $P_1$ constraint ($b_0 = 0$ excludes $b_2 = 1$), line 399 |

## Flagged, not applied (Paper 2 lit review run 2, 4 Dec 2026)

These are wrong or unsupported facts, each with the source that corrects it. No edit is made until
Roger decides. Sources and locators are in paper2_litreview/SYNTHESIS.md §6 (Run 2 table) and
AUDIT.md Run 2.

| # | Line | Paper 1 says | What the source says | Source |
|---|---|---|---|---|
| F1 | 192 | Lee & See (2004) assume trust and verification "sit at opposite ends of a single continuum" | Lee & See never use "continuum". The framing is Pyae's ("endpoints of a single continuum"), which Pyae calls an implicit assumption of the later literature. | Lee & See in-press manuscript; Pyae 2026 §I, §II.A |
| F2 | 192 | r = 0.01 …, 36.6%, 8.5% (uncited) | Exact match. Cite it as one convenience survey (N = 153). | Pyae 2026, arXiv 2607.24761, §IV.B, §IV.E |
| F3 | 194 | v_bal; "RLHF" makes models "far more persuasive"; "human raters" (uncited) | v_bal and the flat or worse verifiability are confirmed. But the study tests DPO, does not measure persuasiveness, and mostly uses LLM raters. | Zhu et al. 2026, arXiv 2604.04418, §§1, 4, 7.1 |
| F4 | 196 | "retained roughly 90% of the model's generated output" | Not found. The nearest figure is a 0.87 mode of a retainment index, in the same BCG study's working paper. | Dell'Acqua et al. 2023, HBS WP 24-013, App. C |
| F5 | 198 | "Quantitative studies … d = 0.72" (uncited) | One study, not several. d = 0.72 confirmed. The causal clause is the author's interpretation. | Pyae 2026 §IV.D |
| F6 | 134 | Sheffer "proved that an asymmetric serial order relation cannot be defined solely in terms of a symmetric relation" | **Resolved 4 Dec (full text).** Mostly supported, but narrower: Sheffer "shows more generally that an unsymmetric order relation cannot be defined in the system of the 1905 paper based on the O-relation" (p. 178). Scope it to the 1905 Σ-system. Scanlan p. 181 also supports the next sentence: the antecedent–consequent relations "only arise when an element is 'chosen' as the origin". | Scanlan 2010, TCSPS 46(2), pp. 178, 181 (Project MUSE via Bentley) |
| F7 | 132 | Royce 1905 quote at "p. 379" | **Resolved 4 Dec.** The quote is on *Trans. AMS* 6(3) **p. 361**. The SEP's p. 387 is the same page in the 1951 *Logical Essays* reprint (pp. 379–441), and 379 is that reprint's first page. Also, the ellipsis drops "the F-relations are the only natural means of expressing the geometrical ordinal relations", Royce's contrast between logic and geometry. | Royce 1905 scan, p. 361 (AMS via Bentley); notes/H_library_access.md |
| F8 | 79 | Royce: O-relation is "the logical relation *par excellence*… the relation between 'yes' and 'no'…" at "p. 359" | Not on p. 359 of Royce 1905, and not seen on pp. 356–361. The source is not located; Royce 1913 (*Principles of Logic*) is a candidate, unchecked. | Royce 1905 scan (AMS via Bentley) |
| F9 | bib | `scanlan2011sheffer`: vol. 47, no. 2, pp. 202–212, 2011 | Vol. 46, no. 2 (Spring 2010), first page 178. Pp. 202–220 of that issue are Pratt's "The Politics of Disjunction". | Crossref 10.2979/tra.2011.46.2.178; Project MUSE article 396806 |

## Still open (from SERIES_PLAN.md)

- Uncited figures: r = 0.01, 36.6%, 8.5% (line 192); v_bal (line 194); d = 0.72 (line 198); ~90% retention attribution (line 196).
- Law 5 wording, line 121.
