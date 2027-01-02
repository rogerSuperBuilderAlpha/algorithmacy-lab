# Stage 5 Audit and Red Team: Medicinal Politics Under Algorithmacy

## Verdict and Summary

- Verdict: **REVISE**
- Counts: **0 CRITICAL / 7 MAJOR / 4 MINOR**
- Project: `/workspace/liu-platos-medicinal-politics-review/`
- Mode: book-review (copyrighted non-open-access Cambridge Element; `source/` stays local)
- Manuscript audited: `pipeline/04_MANUSCRIPT.md` (sha256 prefix `7c49ae79`, 6,653 body words per `score_review.py`)
- Audit date: January 2, 2027 (America/New_York)

All 33 verbatim quotations from Liu (2026) match the page-marked source text verbatim on their pinned printed pages, citation parity is 27:27 with zero fabricated DOIs or metadata-only overclaims, zero pronouns refer to Liu, all eight Algorithmacy Lab studies at commit `1e41b0c3` match their reported numbers, `clean_prose.py --inspect` reports 0 flags, and the Disclosure paragraph is byte-identical (312 bytes, `619be834`) to the Schwitzgebel `06_FINAL.md` benchmark.

Revision is required primarily because the new standing enumerated-list check caught five misparaphrased lists of Liu's points (M1-M5 at L23, L25, L31, L33/L35, and L37), alongside an incomplete Möbius citation (M6 at L125) and a leaked internal pipeline label `Tension T2` (M7 at L87). Four minor polish items (m1-m4) cover mild grading phrasing at L47 and L145, body access-level narration at L65, a double space at L125, and trimming the single 21-word quotation at L37 for tighter fair-use discipline.

## 1. Input Verification (8-Character SHA-256 Prefixes)

| File | Expected Prefix | Confirmed Prefix | Status |
|---|---|---|---|
| `pipeline/00_BRIEF.md` | `e0ab0b68` | `e0ab0b68` | MATCH |
| `pipeline/01_DECONSTRUCTION.md` | `395288c8` | `395288c8` | MATCH |
| `pipeline/02_RESEARCH_SYNTHESIS.md` | `8e621edb` | `8e621edb` | MATCH |
| `pipeline/03_ALGORITHMACY_ANALYSIS.md` | `a3ec47e1` | `a3ec47e1` | MATCH |
| `pipeline/03b_OUTLINE.md` | `23781e2d` | `23781e2d` | MATCH |
| `pipeline/04_MANUSCRIPT.md` | `7c49ae79` | `7c49ae79` | MATCH |
| `pipeline/HANDOFF_01.md` | n/a | `c2392ffd` | READ |
| `pipeline/HANDOFF_02.md` | n/a | `49f88b40` | READ |
| `pipeline/HANDOFF_03.md` | n/a | `5e1d223d` | READ |
| `pipeline/HANDOFF_04.md` | `ac9839f9` | `ac9839f9` | MATCH |
| `source/liu_2026_platos_medicinal_politics.page-marked.txt` | `8b791879` | `8b791879` | MATCH |

Source offset verification: all 70 PDF pages are marked; printed pp. 1-61 correspond strictly to PDF pp. 7-67 (`printed = PDF - 6`, 0 offset discrepancies). PDF p. 63 is marked `PRINTED p. [57] (no number printed; inferred)`, and the manuscript's only reference to p. 57 (L69, `pages 57 to 61, with page 57 inferred`) notes the inference accurately.

## 2. Brief-to-Body Framing, Promises, Closing Check, and Theory Compatibility

### Brief-to-Body Framing Table

| Brief Item / Question | Where Addressed | Evidence | Status |
|---|---|---|---|
| Full cover-to-cover review of Liu (2026) | L5-L71 | Covers Sections 1, 2.1-2.4, 3.1-3.5, 4, footnotes, and pp. 57-61 apparatus | Addressed (fix M1-M5 list paraphrases) |
| Non-open-access fair-use compliance; `source/` local | L5-L150 | 33 verbatim Liu spans, 206 words (0.74% of source); no source text pushed | Compliant (optional trim m4) |
| Cite reviewed online edition as 2026; note Nov vs Dec 2, 2026 | L5, L69, L189 | Online Dec 2, 2026 vs print Jan 31, 2027 vs PDF Nov 2026 noted accurately | Compliant |
| Full title with subtitle in References; no subtitle in review title | L1, L189 | H1 has no subtitle; L189 preserves full title and subtitle | Compliant |
| Algorithmacy lens without anachronism | L7, L75-L145 | Plato kept strictly in oracy and literacy; false triads ruled out at L83 | Compliant |
| `STYLE_GUIDE.md` overrides (no "Below, I", no dashes, no body bold) | Whole manuscript | 0 dashes, 0 body bold, 0 "Below, I", 0 `clean_prose` flags | Compliant (fix M7, m1-m3) |

### Opening Promises, Closing Check, and Theory Compatibility
- **Opening promises (L5-L9)**: L7 promises reconstruction within oracy and literacy (fulfilled L11-L43), critical boundary testing (fulfilled L45-L71), and an algorithmacy reading without anachronism (fulfilled L73-L145). L9 sets two boundaries (no AI/organizational minds; algorithmacy is not legibility) and frames cooptation as Roger's proposal; all hold across the body.
- **Closing section check (L145)**: Introduces no new claim, concept, or source. However, its opening phrase ("Liu's Element succeeds in demonstrating") carries mild grading tone (flagged as m1).
- **Theory compatibility**: `03_ALGORITHMACY_ANALYSIS.md` includes Section 4 (`## 4. Compatibility and Blind Spots`), and `04_MANUSCRIPT.md` L121-L127 explicitly respects all five compatibility dimensions and all philological blind spots (catarrh/flatulence, 546c-547b grammar, *agnoia*/*amathia*, Hippocratic treatise debates).

## 3. Enumerated Lists and Named Sets Check (Standing Check)

Every list, count, or named set attributing points to Liu or other sources in `04_MANUSCRIPT.md` was checked item-by-item against the marked source text for content, order, count, and page pin.

| # | Line | Named Set / Count in Manuscript | Source Pin | Verified Source Content | Result |
|---|---|---|---|---|---|
| 1 | L9 | Two boundaries governing review | Authorial | (1) No AI/org minds; (2) Algorithmacy is not legibility | PASS |
| 2 | L13 | Three recurring ways medical concepts function in Plato | Liu p. 2 | (1) illuminate individual psyches; (2) own medical theory; (3) political phenomena | PASS |
| 3 | L15 | Three steps of the Element | Liu pp. 4-5 | Section 2 (medical model), Section 3 (kallipolis puzzle), Section 4 (broader lessons) | PASS |
| 4 | L15 | Three broader lessons in Section 4 | Liu p. 5 | (1) not traceable to one/small group; (2) reforms systematically misdirected; (3) not confined to leaders | PASS |
| 5 | L19 | Four contexts in *Republic* | Liu pp. 6-8 | (1) paradigmatic *technē*; (2) bodily health/psychic virtue parallel; (3) political analysis; (4) critique of contemporary medicine | PASS |
| 6 | L21 | Four Hippocratic accounts of body constituents | Liu p. 10 | *Nature of Man* (4 fluids), *Regimen* (fire/water), *Breaths* (air), *Ancient Medicine* (rejects elemental hypotheses) | PASS |
| 7 | L23 | Three grounds against prolonged regimens | Liu p. 19 | (1) sustain/prolong bodily disorder; (2) preoccupation impeding craft/civic role; (3) **distract from cultivation and practice of virtue (406b-407c)** | **FAIL (M1)**: item 3 wrongly replaced with "encourage indulgent lifestyles built on medical patching" |
| 8 | L23 | Twofold answer on systemic illness in kallipolis | Liu p. 20 | (1) less vulnerable via *paideia*; (2) rare illness possible and not every systemic illness incurable | PASS |
| 9 | L25 | Four Hippocratic targets + three distinctive Platonic claims | Liu pp. 20-21 | Targets (p. 20): (1) health as fragile equilibrium; (2) proliferation of disease types/complex treatments; (3) elaborate regimen as primary determinant; (4) regimen inside medical expertise. Claims (pp. 20-21): (1) sturdy equilibrium; (2) specific partly external ailments vs systemic illness; (3) simple/moderate regimen regulated by guardians | **FAIL (M2)**: all 4 targets and 2 of 3 claims substituted from earlier pages |
| 10 | L27 | Three diagnostic functions (diagnosis, prognosis, treatment) | Liu p. 25 | Diagnose, prognosticate, prescribe treatment | PASS |
| 11 | L31 | Three threats flagged during kallipolis construction | Liu p. 26 | (1) excessive wealth/poverty among craftspeople (421c-422a); (2) **guardians' private property (464b-c)**; (3) **errors introducing dialectic (537e-539d)** | **FAIL (M3)**: items 2-3 wrongly given as "excessive territorial growth" and "innovations in education" with wrong pin 421c-424c |
| 12 | L31 | Four degenerate constitutions | Liu p. 26 | Timocracy, oligarchy, democracy, tyranny | PASS |
| 13 | L31 | 424d-e propagation sequence | Liu pp. 28-36 | Musical education -> character/habits -> contracts/laws -> private/public order | PASS |
| 14 | L33 | "Two key moves in Book 4" | Liu p. 33 (ms pins 33, 35, 48) | Actual p. 33 two moves: (1) vigilance against 5 concerns ensures no further decline (423d-424a); (2) no vigilance required beyond those 5 | **FAIL (M4)**: substituted p. 35 ("formation of youths") and p. 48 ("not reducible to individual psychic conditions") |
| 15 | L35 | Multistage guardian *paideia* (Books 2-7) | Liu p. 30 | Early music/physical training -> later math/dialectic | PASS |
| 16 | L35 | Three structural implications in Book 4 | Liu pp. 33-34 | (1) five concerns are avoidable, nonincidental factors; (2) vigilance shields city from unpreventable external incidents; (3) concerns arise early and are fundamental because guardians exist only in kallipolis/decent city | **FAIL (M4)**: misattributed to youth formation; items 1-2 invented/conflated |
| 17 | L37 | Three dimensions of medical vocabulary in Books 8-9 | Liu p. 39 (ms pins 36-39) | Actual p. 39 threefold explanatory role: (1) deleterious effects of regime-types; (2) causal mechanisms of political breakdown; (3) distinguishing appropriate from perverse treatments | **FAIL (M5)**: all 3 items misparaphrased |
| 18 | L39 | Two further pieces of supporting evidence | Liu pp. 49-50 | (1) Book 4 & Book 8 consistency on misassigning professions (423c-d, 546d-e); (2) Book 7 cave as *apaideusia* (514a-517c) | PASS |
| 19 | L41 | Two distinct capacities of civic sturdiness | Liu p. 51 | (1) robustness; (2) resilience | PASS |
| 20 | L41 | Two aspects of Plato's political ideal | Liu p. 53 | (1) not a static, ethereal blueprint; (2) not exempt from defects, most capable of recovery | PASS |
| 21 | L43 | Three lessons for existing regimes | Liu pp. 54-56 | (1) not simply malice/errors of small group; (2) systematically misdirected reforms; (3) private individuals can contribute to cultural/educational renewal | PASS |
| 22 | L47-57 | Four internal tensions + one methodological boundary problem | Authorial | L49 (first), L51 (second), L53 (third), L55 (fourth), L57 (fifth test / methodological boundary) | PASS |
| 23 | L63-67 | Three landmark omissions + three further omitted works + two rival traditions | Secondary | Jaeger/Vegetti/Mansfeld (3); Lidz/Holmes 2010/Jouanna 2012 (3); Levin-Long/Ojakangas (2) | PASS |
| 24 | L69 | Eleven bibliographic discrepancies + parity slips | Liu pp. 57-61 | 11 named discrepancies (Withington, Backman, Craik, Kamtekar, Torres, Morrison, Brown, Hobbs, Rowe, Barney, Shields) + 1 uncited (Aristophanes 2000) + 3 missing (LSJ, Nehamas & Woodruff, Hermann) | PASS |
| 25 | L91 | Four cooptation modalities | Authorial | Threat, blackmail, inspiration, reason | PASS |
| 26 | L109-119 | Table 1 seven dimensions | Authorial | 7 rows verified | PASS |
| 27 | L123-143 | Five compatibility dimensions; three shared terms; two temptations; four propositions; four open questions; four objections | Authorial | All counts match their enumerated sentences/items (5, 3, 2, 4, 4, 4) | PASS |

## 4. Quotations Verification and Fair-Use Assessment

All 38 quoted spans in `04_MANUSCRIPT.md` (33 verbatim excerpts from Liu 2026, 1 Jaeger chapter title at L63, and 4 single-word term mentions at L125) were checked verbatim against `source/liu_2026_platos_medicinal_politics.page-marked.txt`.

| # | Line | Words | Quoted Span | MS Pin | Source Page | Status |
|---|---|---|---|---|---|---|
| 1 | L5 | 6 | "systematic medical model of political analysis" | p. 4 | p. 4 | VERIFIED |
| 2 | L13 | 6 | "illuminate conditions of individual human psyches," | p. 2 | p. 2 | VERIFIED |
| 3 | L13 | 7 | "sketches elements of his own medical theory," | p. 2 | p. 2 | VERIFIED |
| 4 | L13 | 6 | "methodological rather than metaphysical in commitment" | p. 4 | p. 4 (n. 8) | VERIFIED |
| 5 | L15 | 4 | "reforms are systematically misdirected" | p. 5 | p. 5, p. 55 | VERIFIED |
| 6 | L19 | 5 | "paradigmatic branch of craft knowledge" | pp. 6-8 | p. 6 | VERIFIED |
| 7 | L19 | 8 | "structural parallel between bodily health and psychic virtue," | pp. 6-8 | p. 6 | VERIFIED |
| 8 | L21 | 6 | "pluralist ontology of four distinct fluids" | p. 10 | p. 10 | VERIFIED |
| 9 | L21 | 3 | "dynamic, cosmological model" | p. 10 | p. 10 | VERIFIED |
| 10 | L21 | 4 | "rejects elemental hypotheses entirely" | p. 10 | p. 10 | VERIFIED |
| 11 | L23 | 5 | "sustain and prolong bodily disorder" | p. 19 | p. 19 | VERIFIED |
| 12 | L23 | 11 | "does not claim that every instance of systemic illness is incurable" | p. 20 | p. 20 | VERIFIED |
| 13 | L27 | 1 | "doctor-like" | p. 25 | p. 23, p. 25 | VERIFIED |
| 14 | L33 | 4 | "the formation of youths," | pp. 33, 35, 48 | p. 35 | VERIFIED |
| 15 | L33 | 6 | "not reducible to individual psychic conditions" | pp. 33, 35, 48 | p. 48 | VERIFIED |
| 16 | L37 | 21 | "explicitly identifies the initial destabilizing error in the transition to timocracy as the philosopher-rulers' failure to implement the prescribed eugenic arrangements" | p. 39 | p. 39 | VERIFIED (flag m4 for trim) |
| 17 | L39 | 5 | "function as a triggering condition" | p. 47 | p. 47, p. 50 | VERIFIED |
| 18 | L41 | 3 | "sturdiness involves robustness" | p. 51 | p. 51 | VERIFIED |
| 19 | L41 | 3 | "sturdiness involves resilience" | p. 51 | p. 51 | VERIFIED |
| 20 | L41 | 5 | "not a static, ethereal blueprint" | p. 53 | p. 53 | VERIFIED |
| 21 | L43 | 10 | "impossible unless they are ready to reform their fundamental institutions" | pp. 54-55 | p. 55 | VERIFIED |
| 22 | L43 | 9 | "does not entirely foreclose the possibility of political improvement," | p. 56 | p. 56 | VERIFIED |
| 23 | L43 | 10 | "cannot themselves possess the clinical insight that this model requires" | p. 54 | p. 54 | VERIFIED |
| 24 | L43 | 3 | "a limited version" | p. 54 | p. 54 (n. 106) | VERIFIED |
| 25 | L49 | 3 | "might gradually escalate" | pp. 52-53 | p. 52 | VERIFIED |
| 26 | L51 | 10 | "cannot themselves possess the clinical insight that this model requires" | p. 54 | p. 54 | VERIFIED |
| 27 | L51 | 3 | "a limited version" | p. 54 | p. 54 (n. 106) | VERIFIED |
| 28 | L53 | 10 | "alone are insufficient to destroy or even corrupt a city" | p. 34 | p. 34 (n. 66) | VERIFIED |
| 29 | L55 | 7 | "failure to implement the prescribed eugenic arrangements," | pp. 39, 47 | p. 39 | VERIFIED |
| 30 | L55 | 5 | "function as a triggering condition" | pp. 39, 47 | p. 47, p. 50 | VERIFIED |
| 31 | L57 | 6 | "methodological rather than metaphysical in commitment," | p. 4 | p. 4 (n. 8) | VERIFIED |
| 32 | L63 | 4 | "Greek Medicine as Paideia" | n/a | Jaeger Vol. III ch. 1 title | VERIFIED (title) |
| 33 | L69 | 1 | "Beckman," | pp. 57-61 | p. 60 | VERIFIED |
| 34 | L87 | 10 | "cannot themselves possess the clinical insight that this model requires" | p. 54 | p. 54 | VERIFIED |
| 35-38 | L125 | 4 | "model", "systemic", "irreducible", "regimen" | pp. 4, 15, 25 | Lexical term mentions | VERIFIED (terms) |

- **Stephanus numbers**: All 26 Stephanus citations checked against Liu and standard *Republic* / *Phaedrus* pagination. All are accurate except `421c-424c` at L31 (corrected under M3 to `421c-422a, 464b-c, 537e-539d`).
- **Fair-use totals**: 33 verbatim Liu excerpts total **206 words** (214 words across all 38 spans). That is **3.10%** of the review (6,653 body words) and **0.74%** of Liu's main text (27,763 words across pp. 1-56; 0.70% of 29,327 words including references). Quoting is well within fair use for scholarly criticism and review.
- **Trim recommendation (m4)**: Quotation #16 at L37 (21 words) is the only span longer than 11 words; trimming it to the 10-word noun phrase `"the philosopher-rulers' failure to implement the prescribed eugenic arrangements"` keeps the full meaning without ellipses and reduces Liu quoted words to 195 (2.93% of review, 0.70% of source).

## 5. Specific Rulings

### Betegh Publication Year
- **Ruling: Keep 2021.** Live Crossref verification of the parent volume DOI `10.1163/9789004437081` confirms `published-print: 2021-01-01` and `issued: 2021-01-01` (hardback ISBN 9789004436060, ebook ISBN 9789004437081), while the individual chapter DOI `10.1163/9789004437081_013` reflects online-first posting on `2020-11-18`. Under the pipeline convention to cite the print volume year once the print volume exists, **2021** is correct.
- **Approved forms**: In-text `(Betegh, 2021)`; References `Betegh, G. (2021). Plato on illness in the *Phaedo*, the *Republic*, and the *Timaeus*. In C. Jorgenson, F. Karfík, & Š. Špinka (Eds.), *Plato's Timaeus: Proceedings of the Tenth Symposium Platonicum Pragense* (pp. 228-258). Brill. https://doi.org/10.1163/9789004437081_013`.

### Plato *Republic* Citation Form
- **Ruling: Approved as written.** `(Plato, ca. 375 B.C.E./1997, <Stephanus>)` with reference entry `Plato. (1997). *Republic* (G. M. A. Grube, Trans., rev. C. D. C. Reeve). In J. M. Cooper (Ed.), *Plato: Complete works* (pp. 971-1223). Hackett Publishing. (Original work published ca. 375 B.C.E.)` conforms to APA 7 §8.28 (classical works with canonical Stephanus locators) and §9.42 (translated/republished works). The Cooper (1997) Hackett edition matches Stage 2 Section 6, and Stephanus locators are placed consistently throughout.

## 6. Pronoun Check for Liu

- **Result: PASS (0 hits).** Every singular gendered pronoun (`he`, `she`, `his`, `her`, `him`, `himself`, `herself`) and every plural pronoun near Liu was inspected across L1-L150. The sole singular pronoun (`his` at L13) sits inside a verbatim quotation referring to Plato (`Plato "sketches elements of his own medical theory,"`). All plural pronouns near Liu refer to regimes, regimens, defects, citizens, omitted works, or discrepancies. Zero pronouns refer to Liu.

## 7. References, Parity, Live DOI Checks, and Slip Corrections

- **Parity**: **27:27** exact 1:1 match in both directions. 0 missing references, 0 uncited references, 0 narrative citations, 0 mid-sentence citations, 0 `et al.` in References, strict APA 7 §9.45 alphabetical ordering in References and inside every multi-work cluster. Plain hyphens used in all page ranges.
- **Live DOI and metadata verification**: All 19 non-lab references verified live against Crossref, OpenAlex, or publisher pages (NDPR HTTP 200 for Long 2015, review ID `2015.01.27`), plus the 3 standing verified metadata records (Watkins & Stark 2018; Stark & Pais 2020; Reyna & Brainerd 2023). Zero fabricated citations or DOIs.
- **Metadata-only / NOT READ check**: Zero claims built on Jaeger (1944), Vegetti (1995), or Mansfeld (1980), which are named solely as documented bibliographic omissions. All abstract-checked secondary works stay strictly inside their published abstracts/synopses, declared in the L71 scope note.
- **Reference-slip corrections in L69**: All 11 discrepancies in Liu pp. 57-61 were verified directly in `source/liu_2026_platos_medicinal_politics.page-marked.txt` and live metadata:
  1. Withington (1927): Liu prints `Volume IX` (p. 57) instead of Volume III.
  2. Ojakangas (2022) co-editor: Liu prints `Beckman, J.` (p. 60) instead of Jussi Backman (verified via OUP DOI `10.1093/oso/9780192847102.003.0003`).
  3. Craik (2018): Liu prints `The Oxford Handbook of the Hippocratic Corpus` (p. 58) instead of *The Cambridge Companion to Hippocrates*.
  4. Kamtekar (2019): Liu prints `605-626` (p. 59) instead of `604-626` (verified via Crossref `10.1093/oxfordhb/9780190639730.013.26`).
  5. Torres (2020), 6. Morrison (2001), 7. Brown (2003): wrong page ranges confirmed on pp. 58, 60, 61.
  8. Hobbs (2007), 9. Rowe (1986), 10. Barney (2022): truncated titles confirmed on pp. 57, 59, 60.
  11. Shields (2010): omitted chapter pages confirmed on p. 60.
  - Parity slips verified in `srcText`: Aristophanes (2000) appears on inferred p. 57 with 0 body hits; Liddell-Scott-Jones (pp. 15, 35), Nehamas & Woodruff (p. 8), and Hermann (p. 45) appear in footnotes with 0 reference entries.

## 8. Theory Fidelity and Lab Grounding

- **Dec 19 definitions (L77)**: Exact match to `ARCHITECTURE.md` L423-429: oracy ("an ostensive, parochial, directly dyadic environment"), literacy ("a symbolic, representational, moderated dyadic environment"), algorithmacy ("an opaque, cooptive, irreducible (fully mediated) triadic environment").
- **Numeracy model, not Ong (L79, L81)**: Explicitly grounded in Peters et al. (2006) and Reyna & Brainerd (2023), contrasting refactoring against Ong's replacement model.
- **Algorithmacy is not legibility (L9, L85, L97)**: Stated cleanly and consistently.
- **Möbius three-entry citation**: Correct at L9, L77, and L83, but **incomplete at L125** (flagged as **M6**).
- **No AI/organizational mind claims (L9, L93, L141)**: Explicitly ruled out throughout.
- **Cooptation framed as Roger's proposal (L9, L77, L91, L107)**: Framed consistently in first person.
- **Lab grounding at `1e41b0c3`**: All eight paths (`Algorithmacy Lab, 2026a-2026h`) exist at commit `1e41b0c3`, contain zero "Wave N" labels in body prose, are framed as in-silico analogies on small Boolean models with explicit validation gaps and null reporting (L105), and every numerical figure in L95-L107 was verified directly against `FINDINGS.md`, `README.md`, and `results/summary.json`.

## 9. Coverage and Upstream Fidelity

- Covers all 14 argument units of Liu (2026) from Section 1 through Section 4, footnotes (including notes 8, 66, 100, 105, 106), and pp. 57-61 references.
- Upstream fidelity is high except for the five misparaphrased enumerated lists (M1-M5), where Stage 4 compressed or substituted items from adjacent pages instead of preserving the exact lists in Liu and Stage 1.

## 10. Adversarial Read: Ranked Objections

1. **Rank 1 (High damage) - Exegetical compression of Liu's enumerated lists (M1-M5)**: A specialist reader checking pp. 19, 20-21, 26, 33-34, and 39 will immediately catch that five numbered summaries misstate Liu's actual items. *Answer*: Apply M1-M5 verbatim.
2. **Rank 2 (Moderate damage) - Cross-domain reach from ancient *paideia* to Boolean triads**: A classicist or organization theorist may argue that analogizing *Republic* 425e-426c and sheltered guardians to three-node Boolean models stretches both domains. *Answer*: The review already states strict anti-anachronism (L7, L83, L137) and explicit validation gaps (L93, L139); keeping M1-M5 accurate ensures the classical half of the comparison is airtight.
3. **Rank 3 (Moderate damage) - Abstract-only reliance on secondary Plato literature**: Except for Liu (2026) and Long (2015), secondary ancient-philosophy citations rest on published abstracts/synopses. *Answer*: The L71 scope note states this plainly, and no textual claim exceeds the checked summaries; removing the redundant body phrase at L65 (m2) keeps access disclosure strictly inside the scope note.
4. **Rank 4 (Low damage) - Closing-sentence evaluation tone**: Opening the closing paragraph with "Liu's Element succeeds in demonstrating" reads as a mild verdict on the author. *Answer*: Apply m1 ("Liu's Element shows").

## 11. Hygiene Audit (Reported Separately)

- `clean_prose.py --inspect`: **0 flags** (55,270 chars).
- Em dashes / en dashes / spaced hyphens: **0 / 0 / 0**.
- Bold in body prose: **0**.
- Formulaic "not X, but Y": **0**.
- Review title subtitle: **0** (`# Medicinal Politics Under Algorithmacy`).
- H2 headings unnumbered: **PASS** (all 7 H2 headings unnumbered).
- Double spaces: **1** at L125 before `Three shared terms` (**m3**).

## 12. Style Audit (Reported Separately)

Checked against `/workspace/review-style-corpus/STYLE_GUIDE.md` (controlling for reviews), `SUBSTACK_PROSE_MODEL.md` §8, and `score_review.py`:
- `score_review.py` band score: **100.0%** (all 9 metrics in band):
  - `body_words`: **6,653** (band 6,190-7,171)
  - `authorial_I_per_1000w`: **1.80** (band 0.14-2.75)
  - `avg_sentence_words`: 28.7; `avg_paragraph_words`: 112.9; `headings`: 11; `citations_per_1000w`: 30.51; `hedges_per_1000w`: 2.40; `rather_than_per_1000w`: 2.25; `semicolons_per_1000w`: 10.22.
  - Note: `score_review.py` flags missing Figure 1-3 captions; per settled ruling, omitting figures is intentional and not a defect.
- Ordinal chains (>2): **0**. Editorial "we": **0**. Rhetorical questions: **0**. Long "Because"/"When" openers (>40 words): **0**. Roadmaps ("Below, I"): **0**. Third-person "Roger Hunt's": **0**. One-sentence paragraphs / negation setups: **0**.
- **Style defects found**:
  - **M7 (L87)**: Internal pipeline code `Tension T2` leaked into body prose.
  - **m1 (L47, L145)**: Mild grading language (`Evaluated as a work of ancient philosophy, Liu's Element assembles a disciplined philological case` at L47; `Liu's Element succeeds in demonstrating` at L145).
  - **m2 (L65)**: Redundant access-level narration (`, checked through their published abstracts,`) in body prose outside the L71 scope note.

## 13. Disclosure Check

- **Result: PASS (exact byte match).** L149 is 312 bytes, sha256 prefix `619be834`, byte-identical to `/workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md`, with no AI-assistance prefix.

## 14. Findings and Exact Re-Verified Swaps

### MAJOR Findings (7)

**M1 (L23) - Misparaphrased third ground against prolonged regimens (Liu p. 19)**
- Original:
  `They are ineffective because they "sustain and prolong bodily disorder" instead of remedying its underlying cause, they breed excessive preoccupation with the body that impedes civic contribution, and they encourage indulgent lifestyles built on medical patching (Liu, 2026, p. 19).`
- Exact swap:
  `They are ineffective because they "sustain and prolong bodily disorder" instead of remedying its underlying cause, they breed excessive preoccupation with the body that impedes any craft or civic role, and they distract citizens from the cultivation and practice of virtue (Liu, 2026, p. 19; Plato, ca. 375 B.C.E./1997, 406b-407c).`

**M2 (L25) - Misparaphrased four Hippocratic targets and three distinctive Platonic claims (Liu pp. 20-21)**
- Original:
  `Plato challenges contemporary reliance on protracted dietetic management, over-intervention in chronic decay, excessive bodily self-monitoring, and neglect of psychic order (Liu, 2026, pp. 20-21). Against those targets, Plato insists that preventive regimen belongs inside civic education, that medical craft must serve civic function rather than extend barren survival, and that true political health requires aligning bodily habits with psychic virtue (Liu, 2026, pp. 20-21).`
- Exact swap:
  `Plato challenges conceiving health as a fragile equilibrium among bodily elements, proliferating disease types alongside complex treatments, treating an elaborate regimen as the primary determinant of health and illness, and placing regimen inside medical expertise (Liu, 2026, p. 20). Against those targets, Plato conceives health as a sturdy equilibrium, sharpens the distinction between specific partly external ailments and regimen-driven systemic illness, and insists that a salubrious regimen must be simple, moderate, and regulated by the guardians instead of doctors (Liu, 2026, pp. 20-21).`

**M3 (L31) - Misparaphrased three threats during kallipolis construction (Liu p. 26)**
- Original:
  `Liu notes three threats flagged during the construction of a kallipolis, namely wealth and poverty, excessive territorial growth, and innovations in education, alongside the progression through four degenerate constitutions: timocracy, oligarchy, democracy, and tyranny (Liu, 2026, p. 26; Plato, ca. 375 B.C.E./1997, 421c-424c, 544c).`
- Exact swap:
  `Liu notes three threats flagged during the construction of a kallipolis, namely excessive wealth or poverty among craftspeople, guardians possessing private property, and errors in introducing dialectic into guardian education, alongside the progression through four degenerate constitutions: timocracy, oligarchy, democracy, and tyranny (Liu, 2026, p. 26; Plato, ca. 375 B.C.E./1997, 421c-422a, 464b-c, 537e-539d, 544c).`

**M4 (L33 and L35) - Misparaphrased "two key moves" (p. 33) and "three structural implications" (pp. 33-34)**
- Original L33:
  `Liu highlights two key moves in Book 4 that give *paideia* its structural reach: Plato treats civic education as an ongoing, lifelong system whose primary site of operation is "the formation of youths," and Plato treats *paideia* as a collective civic feature "not reducible to individual psychic conditions" (Liu, 2026, pp. 33, 35, 48).`
- Exact swap L33:
  `Liu characterizes *paideia* across Book 4 and Book 8 as an ongoing, lifelong system centered on "the formation of youths" and as a collective civic feature "not reducible to individual psychic conditions" (Liu, 2026, pp. 35, 48).`
- Original L35:
  `From Book 4's focus on youth formation, Liu draws three structural implications: healthy upbringing reduces the need for intrusive litigation, subtle innovations in music and games threaten constitutional stability more deeply than commercial disputes, and external shocks alone cannot undo a well-educated city without internal educational erosion (Liu, 2026, pp. 33-34).`
- Exact swap L35:
  `From Plato's two moves in Book 4, requiring vigilance against five core lifestyle, economic, social, and political concerns and no others, Liu draws three implications: those five concerns are avoidable, nonincidental factors in decline; vigilance against them shields the city from erosion by unpreventable external incidents; and because guardians exist only in a kallipolis or a decent city, those concerns arise early and are fundamental to degeneration (Liu, 2026, pp. 33-34).`

**M5 (L37) - Misparaphrased threefold explanatory role of medical vocabulary in Books 8-9 (Liu p. 39)**
- Original:
  `Liu documents how Books 8 and 9 deploy medical vocabulary across three dimensions of political vice: bodily analogies of constitutional decay, diagnostic accounts of psychic pathology, and the progressive contagion linking one degenerate regime to the next (Liu, 2026, pp. 36-39).`
- Exact swap:
  `Liu documents how Books 8 and 9 deploy medical vocabulary in a threefold explanatory role across oligarchy, democracy, and tyranny: illuminating the deleterious effects of regime-types, clarifying the causal mechanisms of political breakdown, and distinguishing appropriate from perverse political treatments (Liu, 2026, p. 39).`

**M6 (L125) - Incomplete Möbius three-entry citation**
- Original:
  `On level of analysis, Liu moves between individual psychic formation and irreducibly collective civic culture inside a bounded ancient polis, whereas algorithmacy examines mediated coordination structures whose Möbius topology dissolves classical institutional boundaries (Liu, 2026, pp. 35, 48; Stark & Vanden Broeck, 2024, p. 16).`
- Exact swap:
  `On level of analysis, Liu moves between individual psychic formation and irreducibly collective civic culture inside a bounded ancient polis, whereas algorithmacy examines mediated coordination structures whose Möbius topology dissolves classical institutional boundaries (Liu, 2026, pp. 35, 48; Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018).`

**M7 (L87) - Internal pipeline label leaked into body prose**
- Original:
  `Liu's sheltered-citizen paradox in Tension T2 also clarifies a governance problem in modern mediated institutions.`
- Exact swap:
  `Liu's sheltered-citizen paradox also clarifies a governance problem in modern mediated institutions.`

### MINOR Findings (4)

**m1 (L47, L145) - Mild grading phrasing**
- Original L47: `Evaluated as a work of ancient philosophy, Liu's Element assembles a disciplined philological case linking Hippocratic dietetics to *Republic* political diagnostics.`
- Exact swap L47: `As a work of ancient philosophy, Liu's Element assembles a philological case linking Hippocratic dietetics to *Republic* political diagnostics.`
- Original L145: `Liu's Element succeeds in demonstrating that medical concepts in Plato's *Republic* operate as a structured diagnostic model linking Hippocratic regimen theory, collective *paideia*, and the distinction between triggering errors and foundational causes of political decline (Liu, 2026, pp. 4, 47, 51).`
- Exact swap L145: `Liu's Element shows that medical concepts in Plato's *Republic* operate as a structured diagnostic model linking Hippocratic regimen theory, collective *paideia*, and the distinction between triggering errors and foundational causes of political decline (Liu, 2026, pp. 4, 47, 51).`

**m2 (L65) - Redundant access-level narration in body prose outside scope note**
- Original: `Three further omitted works, checked through their published abstracts, bear directly on Liu's main claims.`
- Exact swap: `Three further omitted works bear directly on Liu's main claims.`

**m3 (L125) - Double space before "Three shared terms"**
- Original: `...p. 16).  Three shared terms carry distinct meanings...`
- Exact swap: Replace the double space with a single space when applying M6 on L125.

**m4 (L37) - Trim 21-word quotation #16 for tighter fair-use discipline**
- Original: `Liu candidly acknowledges that Plato "explicitly identifies the initial destabilizing error in the transition to timocracy as the philosopher-rulers' failure to implement the prescribed eugenic arrangements" through miscalculation of the nuptial number (Liu, 2026, p. 39; Plato, ca. 375 B.C.E./1997, 546b-d).`
- Exact swap: `Liu acknowledges that Plato explicitly identifies the initial destabilizing error in the transition to timocracy as "the philosopher-rulers' failure to implement the prescribed eugenic arrangements" through miscalculation of the nuptial number (Liu, 2026, p. 39; Plato, ca. 375 B.C.E./1997, 546b-d).`

## 15. Author Sign-Off Items (Not Defects)

1. **Disclosure statement (L149)**: Confirm the 312-byte disclosure paragraph (`619be834`) as final.
2. **Figures**: Confirm intentional omission of Figures 1-3 (Table 1 included).
3. **Cooptation framing**: Confirm first-person framing of cooptation and the four modalities as Roger's proposal.
4. **Secondary-source scope (L71)**: Confirm reliance on published abstracts/synopses for secondary Plato scholarship other than Long (2015).

## 16. Unverified Items

- None blocking. Brill's HTML product page (`brill.com/display/title/57430`) returned HTTP 405 to automated fetch, so the Betegh (2021) print publication year was verified directly via Crossref's parent-volume record (`10.1163/9789004437081`, `published-print: 2021-01-01`).

## Addendum from the Manuscript Auditor: refined M3 swap (supersedes the M3 exact swap above)

On p. 26, Liu introduces the threats with "These include, for example," so the passage gives examples rather than a closed set of three. It also says "errors in the timing or manner of introducing dialectic into the guardians' education." The earlier swap kept the count "three threats" and dropped "timing or manner". The refined L31 swap below corrects both points and keeps the claim at its original strength.

L31, original: `Liu notes three threats flagged during the construction of a kallipolis, namely wealth and poverty, excessive territorial growth, and innovations in education, alongside the progression through four degenerate constitutions: timocracy, oligarchy, democracy, and tyranny (Liu, 2026, p. 26; Plato, ca. 375 B.C.E./1997, 421c-424c, 544c).`

L31, replacement: `Liu notes that Plato repeatedly flags threats to a kallipolis during its construction, among them excessive wealth or poverty among the craftspeople, the guardians' possession of private property, and errors in the timing or manner of introducing dialectic into the guardians' education, alongside the progression through four degenerate constitutions: timocracy, oligarchy, democracy, and tyranny (Liu, 2026, p. 26; Plato, ca. 375 B.C.E./1997, 421c-422a, 464b-c, 537e-539d, 544c).`

Verified against printed p. 26 of the page-marked source. Verdict and counts are unchanged: REVISE, 0 CRITICAL, 7 MAJOR, 4 MINOR.
