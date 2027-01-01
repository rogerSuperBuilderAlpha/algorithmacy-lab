# Stage 5 Audit and Red Team: "Punctuated Equilibrium Under Algorithmacy"

- Project: /workspace/breunig-punctuated-equilibrium-review/
- Target: pipeline/04_MANUSCRIPT.md (SHA prefix: 76217e91)
- Mode: book-review (full effort)
- Source reviewed: Breunig, C., Koski, C., & Workman, S. (2026). *Punctuated Equilibrium Theory: A Policy Theory of Politics*. Cambridge Elements in Public Policy. Cambridge University Press. DOI 10.1017/9781009666244 (CC BY-NC-ND 4.0)
- Date: December 31, 2026 (America/New_York)

## Verdict

REVISE

- CRITICAL: 0
- MAJOR: 4 (M1, M2, M3, M4)
- MINOR: 4 (m1, m2, m3, m4)

The manuscript is well researched, fair to the Element, and grounded in verified primary pages, rendered figures, live DOI records, and exact lab data at commit 1e41b0c3. Every one of the 16 quotations, all 4 figures, all 35 references, and all 10 Algorithmacy Lab numerical summaries verify cleanly. Four MAJOR findings and four MINOR findings require targeted revision before acceptance: restoring Roger Hunt's December 19, 2026 definition of oracy on L56 (M1); cutting the uncited @twittwoods X post paraphrase on L72 (M2); replacing the grading/jargon heading on L143 and "honest" on L78 (M3); removing soft praise/grading words including the grading ending on L165 (M4); correcting "1913" to the book's printed "1914" on L10 (m1); adding the printed subtitle to the Element's reference entry on L203 (m2); replacing clipped "nulls" on L151 (m3); and splitting the 75-word sentence on L106 (m4).

## Summary of Target Metrics

- Body word count (score_review.py): 6,751 words (in corpus band 6,190-7,171; median 6,573). Total words before References: 7,143.
- Authorial "I" rate: 2.07 per 1,000 words (in band 0.14-2.75). Zero third-person "Roger Hunt's" self-references.
- Citation-to-reference parity: 35:35 (0 missing in References, 0 uncited references; strict APA 7 section 9.45 alphabetical order).
- Quotations: 16 double-quoted spans (15 from Breunig et al., 2026; 1 from Stark & Vanden Broeck, 2024, p. 16). All 16 VERIFIED.
- Surface hygiene: 0 em dashes, 0 en dashes, 0 spaced hyphens, 0 body bold, 0 "not X, but Y", 0 clean_prose.py flags.
- Disclosure: byte-identical (312 bytes) to /workspace/kernohan-surething-review/pipeline/06_FINAL.md.

## Seven Required Rulings

### Ruling 1: L72 @twittwoods X Post Paraphrase
**Ruling: CUT (logged as M2).**
Live verification via WebSearch located the post: dwayne woods (@twittwoods), posted December 31, 2026 at 17:49:54 UTC (URL: https://x.com/twittwoods/status/2138694149050392805), replying to Gerardo L. Munck's announcement of the Element. Exact text: "Odd title! Punctuated equilibrium is a conjecture about the dynamics of a system. It becomes explanatory only through a theory of what generates the punctuations and sustains the equilibria." (The shared X API connector returned HTTP 429 rate-limit until 2027-01-01T01:40:45Z, so WebSearch supplied the verified record.)
Three reasons favor cutting rather than adding an entry: (1) L72 currently paraphrases the post with no APA 7 citation or reference entry; (2) Woods's 27-word reply criticizes the book's title ("Odd title!"), not specifically "the book's claim to stand as a theory of politics," so L72 slightly stretches what the post says; and (3) a same-day 27-word X reply does not belong as a load-bearing opening in a scholarly review. Cutting it keeps parity at 35:35 and leaves Table 1 (L134) and L145 intact.
For completeness, if Roger ever chose to keep the post instead, the verified APA 7 section 10.15 entry would be:
Woods, D. [@twittwoods]. (2026, December 31). Odd title! Punctuated equilibrium is a conjecture about the dynamics of a system. It becomes explanatory only through [Post]. X. https://x.com/twittwoods/status/2138694149050392805
(in-text: (Woods, 2026); parity would become 36:36). Recommended action: CUT using the exact replacement in M2.

### Ruling 2: Publication Year (2026 vs. 2027)
**Ruling: KEEP 2026 (no year change; add printed subtitle to L203 under m2).**
Live Crossref metadata for DOI 10.1017/9781009666244 records type "monograph", published-online [2026, 12, 29], issued [2026, 12, 29], published [2026, 12, 29], and published-print [2027, 1, 31]. Visual inspection of the rendered PDF copyright page (PDF p. 4) confirms "Copyright Christian Breunig, Chris Koski, and Samuel Workman 2026" and "First published 2026", and the abstract page (PDF p. 5) confirms "First published online: December 2026." Under APA 7 sections 9.13 and 10.2, authors cite the version actually used. Because this monograph is issued in 2026 and its scheduled print date (January 31, 2027) has not even arrived as of December 31, 2026, 2026 is the exact correct year. This is consistent with both the Guo ruling (cite the version used: arXiv v5 dated 2025) and the Dietrich ruling (use the print issue year only when a journal article has already appeared in a print issue). Zero in-text occurrences need to change.

### Ruling 3: Heading "Propositions, Scope Limits, and Honest Nulls" (L143)
**Ruling: FAILS style rules (logged as M3; paired with L78 "honest" and L151 "nulls" under m3).**
"Honest" is a grading/praise adjective banned under STYLE_GUIDE.md and SUBSTACK_PROSE_MODEL.md (L265), and "Nulls" is clipped lab jargon absent from the Substack book-review exemplars. Replace L143 with:
`## Propositions, Scope Limits, and Null Findings`
Also remove "honest" from L78 ("honest refutations" -> "refutations") and expand "Computational nulls" on L151 to "Computational null findings".

### Ruling 4: Mortensen et al. (2023), Ostrom 1990 Slip, and Omitted Critiques
**Ruling: PASS (verified and bounded to abstract/metadata access levels).**
- Ostrom 1990 slip: Visually verified on printed p. 6 (PDF p. 12: "Ostrom's (1995) Institutional Analysis and Development Framework") and printed p. 84 (PDF p. 90: "Ostrom, E. (1995). Governing the commons: The evolution of institutions for collective action. Cambridge University Press."). *Governing the Commons* was first published in 1990; 1995 is a reprint. L118 states this accurately, and L153 discloses Ostrom (1990) is cited solely for bibliographic context.
- Mortensen et al. (2023): Visually verified on printed p. 50 Figure 3 (PDF p. 56) and printed p. 51 Figure 4 (PDF p. 57) ("Source: Updated data from Mortensen et al. 2023.") and verified absent from printed p. 84 (PDF p. 90), which lists only Mortensen (2005), Mortensen et al. (2011), and Mortensen & Shannon (2025). Live Crossref verification of DOI 10.4324/9781003308201-4 confirms the 2023 chapter is Baumgartner, F. R., Jones, B. D., & Mortensen, P. B. (2023), *Theories of the Policy Process* (5th ed., pp. 65-99), Routledge. L118 frames this accurately as a likely author-order slip.
- Omitted critiques (Eldredge & Gould, 1972; Givel, 2010; Prindle, 2012; Dowding, Hindmoor, & Martin, 2016): All four records verified live. L112-L114 stay strictly within what the verified abstracts and metadata support, and L153 discloses the scope cleanly in one plain note.

### Ruling 5: Fairness to the Book
**Ruling: PASS.**
The review accurately reconstructs all six chapters, credits the Comparative Agendas Project's cross-national coding system, the L-moments distributional toolkit, cross-national replications, and Chapter 6's emphasis on organizational analytical capacity. Bibliographic and editorial slips (Ostrom 1995, Mortensen et al. 2023, Breunig 2022, "policy equilibrium theory", "platokurtic", and the p. 69 judiciary summary slip) are all visually verified and explicitly kept secondary (L118-L120). Critiques target claims the authors explicitly make: the generality thesis (p. 2), archival legibility (pp. 20, 40), non-normativity alongside Chapter 6 prescriptions (pp. 48, 70-73), and the open question on social media volatility (p. 67).

### Ruling 6: Disclosure Parity
**Ruling: PASS.**
L169 (312 bytes) is byte-identical to the Disclosure paragraph in /workspace/kernohan-surething-review/pipeline/06_FINAL.md (312 bytes).

### Ruling 7: Theory Fidelity to Roger's December 19, 2026 Definitions
**Ruling: FAILS ON ONE POINT (M1, L56); PASSES ON ALL OTHERS.**
- Oracy (L56): **FAILS (M1)**. L56 writes "a sensory, immediate, unmediated interpersonal environment" instead of Roger's December 19, 2026 definition in ARCHITECTURE.md (L423): "an ostensive, parochial, directly dyadic environment."
- Literacy (L56) and Algorithmacy (L58): PASS (exact canonical terms).
- Three parallel conditions (phenomenological, cognitive, coordinative) (L58): PASS.
- Numeracy model (Peters et al., 2006; Reyna & Brainerd, 2023) rather than Ong (L60): PASS.
- Algorithmacy is not legibility (L64): PASS.
- Three-way Möbius attribution with full reference entries (Stark & Pais, 2020, p. 49; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018, p. 65) (L90, L104, L159, L233, L235, L239): PASS.
- Cooptation four modalities (threat, blackmail, inspiration, reason) framed explicitly as Roger's own theoretical proposal (L90): PASS.
- In-silico labels, validation gap, and triad-exit caveats for 0.0000 endpoints across all 10 lab references: PASS.
- No AI-mind or consciousness claims; intent explicitly restricted to human actors and firms (L90, L149): PASS.

## Findings

### MAJOR Findings

#### M1 [Theory Fidelity] - L56: Oracy definition departs from Roger's December 19, 2026 canonical adjectives
- **Location**: L56 ("Why Algorithmacy Is Not Legibility", para 1)
- **Original**:
  `In oracy, people navigate a sensory, immediate, unmediated interpersonal environment; its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory.`
- **Issue**: Substitutes "sensory, immediate, unmediated interpersonal" for Roger's canonical December 19, 2026 adjectives in ARCHITECTURE.md (L423) and Stage 3 (03_ALGORITHMACY_ANALYSIS.md): "ostensive, parochial, directly dyadic."
- **Exact Revision**:
  `In oracy, people navigate an ostensive, parochial, directly dyadic environment; its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory.`

#### M2 [Citation / Scope - Ruling 1] - L72: Uncited @twittwoods X post paraphrase
- **Location**: L72 ("What Generates Punctuations in a Platform Triad", para 1)
- **Original**:
  `The Element's release on December 29, 2026 drew an immediate conceptual challenge in early social media reception. Posting on X on December 31, 2026, the commentator @twittwoods questioned the book's claim to stand as a theory of politics, contending that punctuated equilibrium is a conjecture about system dynamics that becomes explanatory only through a theory of what generates the punctuations and sustains the equilibria. As documented early reception rather than peer-reviewed scholarship, that remark nonetheless puts a finger on a real theoretical tension inside the Element. Breunig, Koski, and Workman describe error accumulation, disproportionate information processing, and institutional friction in detail, yet their generator of punctuations remains largely exogenous and passive (Breunig et al., 2026, pp. 8-14, 34).`
- **Issue**: Paraphrases a 27-word X reply without an APA 7 citation or reference entry, stretches Woods's comment on the book's title ("Odd title!") into a critique of its "claim to stand as a theory of politics," and relies on a same-day social media reply where the theoretical point stands cleanly on its own.
- **Exact Revision**:
  `A basic theoretical tension sits at the core of the Element's claim to stand as a general theory of politics. Punctuated equilibrium is a conjecture about system dynamics that becomes explanatory only through an account of what generates the punctuations and sustains the equilibria. Breunig, Koski, and Workman describe error accumulation, disproportionate information processing, and institutional friction in detail, yet their generator of punctuations remains largely exogenous and passive (Breunig et al., 2026, pp. 8-14, 34).`

#### M3 [Style - Ruling 3] - L143 & L78: Grading adjective "Honest" and clipped lab jargon "Nulls"
- **Location**: L143 (H2 heading) and L78 ("What Generates Punctuations in a Platform Triad", para 4)
- **Original (L143)**:
  `## Propositions, Scope Limits, and Honest Nulls`
- **Original (L78)**:
  `Small-model in-silico experiments again supply an analogical baseline, alongside honest refutations that guard against overclaiming.`
- **Issue**: "Honest" is a grading/praise adjective, and "Nulls" in a section heading is clipped lab jargon inconsistent with exemplar headings.
- **Exact Revision (L143)**:
  `## Propositions, Scope Limits, and Null Findings`
- **Exact Revision (L78)**:
  `Small-model in-silico experiments again supply an analogical baseline, alongside refutations that guard against overclaiming.`

#### M4 [Style] - L18, L38, L48, L165: Soft praise/grading words and grading ending
- **Location**: L18, L38, L48, and L165 (closing paragraph)
- **Original (L18)**:
  `The book deserves a fair reconstruction on its own terms, crediting its distributional toolkit, its cross-national empirical replications, and its emphasis on organizational analytical capacity (Breunig et al., 2026, pp. 28-31, 44, 51-55, 71).`
- **Original (L38)**:
  `That arc makes the Element a cohesive statement of how policy scholars measure and interpret documented political attention.`
- **Original (L48)**:
  `That statistical apparatus gives policy science a disciplined way to compare institutional friction across countries and decades.`
- **Original (L165)**:
  `Breunig, Koski, and Workman consolidate three decades of comparative agenda-setting research into an accessible account of how boundedly rational institutions process documented political information (Breunig et al., 2026, pp. 1-73). Their Element succeeds where legislative archives, annual budgets, and mutually exclusive topic codes faithfully record how public attention moves. Its boundary sits where the record of thought shifts from the public text to the opaque, cooptive platform, demanding governance tracking and institutional analytical capacity that archival legibility alone cannot supply.`
- **Issue**: SUBSTACK_PROSE_MODEL.md (L265) and STYLE_GUIDE.md flag praise/grading adjectives ("cohesive", "disciplined", "accessible", "faithfully") and endings that grade the source ("succeeds") as MAJOR style defects.
- **Exact Revision (L18)**:
  `Reconstructing the book on its own terms means crediting its distributional toolkit, its cross-national empirical replications, and its emphasis on organizational analytical capacity (Breunig et al., 2026, pp. 28-31, 44, 51-55, 71).`
- **Exact Revision (L38)**:
  `That arc traces how policy scholars measure and interpret documented political attention across national settings.`
- **Exact Revision (L48)**:
  `That statistical apparatus gives policy science a standardized way to compare institutional friction across countries and decades.`
- **Exact Revision (L165)**:
  `Breunig, Koski, and Workman consolidate three decades of comparative agenda-setting research into an account of how boundedly rational institutions process documented political information (Breunig et al., 2026, pp. 1-73). Their Element holds where legislative archives, annual budgets, and mutually exclusive topic codes record how public attention moves. Its boundary sits where the record of thought shifts from the public text to the opaque, cooptive platform, demanding governance tracking and institutional analytical capacity that archival legibility alone cannot supply.`

### MINOR Findings

#### m1 [Factual / Source Attribution] - L10: "1913" does not match the book's printed "1914"
- **Location**: L10 ("Punctuated Equilibrium as a Policy Theory of Politics", para 1)
- **Original**:
  `On March 10, 2010, the United States enacted the Affordable Care Act after decades of stalled healthcare reform, and on June 27, 2024, Germany put into force a citizenship law rewriting rules that had endured since 1913 (Breunig et al., 2026, pp. 1-2).`
- **Issue**: Printed p. 1 (PDF p. 7) explicitly writes "the original 1914 naturalization law", and "1913" never appears in the book. Attributing "1913" to (Breunig et al., 2026, pp. 1-2) misrepresents what pp. 1-2 state. (Historically the statute was passed in 1913 and took effect January 1, 1914.)
- **Exact Revision**:
  `On March 10, 2010, the United States enacted the Affordable Care Act after decades of stalled healthcare reform, and on June 27, 2024, Germany put into force a citizenship law rewriting rules that had endured since 1914 (Breunig et al., 2026, pp. 1-2).`

#### m2 [APA 7 Reference Format] - L203: Missing printed subtitle on Element reference entry
- **Location**: L203 ("References")
- **Original**:
  `Breunig, C., Koski, C., & Workman, S. (2026). *Punctuated equilibrium theory*. Cambridge University Press. https://doi.org/10.1017/9781009666244`
- **Issue**: Both the title page (PDF p. 3) and abstract page (PDF p. 5) print the subtitle *A Policy Theory of Politics*. Under APA 7 section 9.19, include the subtitle from the title page.
- **Exact Revision**:
  `Breunig, C., Koski, C., & Workman, S. (2026). *Punctuated equilibrium theory: A policy theory of politics*. Cambridge University Press. https://doi.org/10.1017/9781009666244`

#### m3 [Style - Jargon] - L151: Clipped lab noun "nulls"
- **Location**: L151 ("Propositions, Scope Limits, and Honest Nulls", para 4)
- **Original**:
  `Computational nulls from the same lab repository guard directly against overclaiming.`
- **Issue**: Clipped lab shorthand echoing the L143 heading.
- **Exact Revision**:
  `Computational null findings from the same lab repository guard directly against overclaiming.`

#### m4 [Style - Sentence Architecture] - L106: Overloaded 75-word sentence
- **Location**: L106 ("Subsystem Borders and the Möbius Platform", para 3)
- **Original**:
  `In Chapter 1, the authors contend that open democratic systems process information more effectively than authoritarian regimes, yet in Chapter 5 they acknowledge recent skepticism and quote Annemieke van den Dool and Jialin Li's review concluding that empirical studies "confirm a punctuated equilibrium pattern of policymaking in China but provide only limited evidence for more intense punctuations compared with democracies" (Breunig et al., 2026, pp. 4, 62; van den Dool & Li, 2023, p. 283).`
- **Issue**: Packs two contrasting chapters and a 22-word quotation into a single 75-word sentence.
- **Exact Revision**:
  `In Chapter 1, the authors contend that open democratic systems process information more effectively than authoritarian regimes (Breunig et al., 2026, p. 4). In Chapter 5, however, they acknowledge recent skepticism and quote Annemieke van den Dool and Jialin Li's review concluding that empirical studies "confirm a punctuated equilibrium pattern of policymaking in China but provide only limited evidence for more intense punctuations compared with democracies" (Breunig et al., 2026, p. 62; van den Dool & Li, 2023, p. 283).`

## Verification Tables

### 1. Quotation Audit (16 of 16 VERIFIED)

All 15 Breunig et al. (2026) quotations were verified visually against 150-dpi PNGs rendered with pdftoppm from source/breunig_2026_punctuated_equilibrium.pdf (printed page = PDF page minus 6). Quotation Q11 was verified against the local full text of Stark & Vanden Broeck (2024).

| # | Line | Source & Page (PDF p.) | Section | Access | Status |
| --- | --- | --- | --- | --- | --- |
| Q1 | L10 | Breunig et al. (2026, p. 2; PDF p. 8) | Ch. 1 | FULL TEXT (PNG) | VERIFIED |
| Q2 | L12 | Breunig et al. (2026, p. 2; PDF p. 8) | Ch. 1 | FULL TEXT (PNG) | VERIFIED |
| Q3 | L12 | Breunig et al. (2026, p. 3; PDF p. 9) | Sec. 1.1 | FULL TEXT (PNG) | VERIFIED |
| Q4 | L14 | Breunig et al. (2026, p. 5; PDF p. 11) | Sec. 1.2 | FULL TEXT (PNG) | VERIFIED |
| Q5 | L24 | Breunig et al. (2026, p. 9; PDF p. 15) | Ch. 2 | FULL TEXT (PNG) | VERIFIED |
| Q6 | L38 | Breunig et al. (2026, p. 54; PDF p. 60), quoting Baumgartner et al. (2009, p. 615) | Sec. 5.1 | FULL TEXT (PNG) | VERIFIED |
| Q7 | L44 | Breunig et al. (2026, p. 20; PDF p. 26) | Sec. 3.1 | FULL TEXT (PNG) | VERIFIED |
| Q8 | L52 | Breunig et al. (2026, p. 40; PDF p. 46) | Ch. 4 (Congress) | FULL TEXT (PNG) | VERIFIED |
| Q9 | L64 | Breunig et al. (2026, p. 40; PDF p. 46) | Ch. 4 (Congress) | FULL TEXT (PNG) | VERIFIED |
| Q10 | L76 | Breunig et al. (2026, p. 67; PDF p. 73) | Ch. 5 | FULL TEXT (PNG) | VERIFIED |
| Q11 | L104 | Stark & Vanden Broeck (2024, p. 16) | Local full text L784-785 | FULL TEXT | VERIFIED |
| Q12 | L106 | Breunig et al. (2026, p. 62; PDF p. 68), quoting van den Dool & Li (2023, p. 283) | Ch. 5 (Autocracies) | FULL TEXT (PNG) | VERIFIED |
| Q13 | L116 | Breunig et al. (2026, p. 48; PDF p. 54) | Ch. 4 | FULL TEXT (PNG) | VERIFIED |
| Q14 | L118 | Breunig et al. (2026, pp. 50-51; PDF pp. 56-57) | Figs. 3-4 source | FULL TEXT (PNG) | VERIFIED |
| Q15 | L120 | Breunig et al. (2026, Abstract; PDF p. 5) | Front matter | FULL TEXT (PNG) | VERIFIED |
| Q16 | L120 | Breunig et al. (2026, p. 26; PDF p. 32) | Sec. 3.3 | FULL TEXT (PNG) | VERIFIED |

### 2. Figure Audit (4 of 4 VERIFIED against Rendered PNGs)

- **Figure 1 (printed p. 15, PDF p. 21)**: American Politics triangle (Legislature, Interest Groups, Agencies) with solid punctuation arrows (IG->Leg, Leg->Ag, IG->Ag) and dashed equilibrium arrows (Leg->IG, Ag->Leg, IG->Ag); Comparative Politics four-node cross (Government, Political Parties, Parliament, Interest Groups) with solid arrows (PP->Parl, Parl->Gov, IG->Gov) and dashed arrows (Gov->PP, Parl->PP, Gov->IG). Matches L28 and L30 exactly.
- **Figure 2 (printed p. 26, PDF p. 32)**: Four panels around true value tau (A: biased, high variance; B: centered, high variance; C: off-center, low variance; D: centered, low variance ideal). Prose prints "platokurtic over tau". Matches L46 and L120 exactly.
- **Figure 3 (printed p. 50, PDF p. 56)**: 1991-2024 annual bar chart peaking above 45 in 2016, dipping sharply in 2017, rebounding near 30 through 2021, tapering through 2024; source line "Updated data from Mortensen et al. 2023." Matches L34 and L118 exactly.
- **Figure 4 (printed p. 51, PDF p. 57)**: Smoothed relative frequency curves 1991-2024 (US declining from >0.90 to ~0.11, crossing Non-US around 2008-2009 as Non-US climbs >0.60; US and non-US rising to ~0.19; EU and other IOs <0.10); same Mortensen et al. 2023 source line; prose twice cites "Breunig, 2022". Matches L36, L118, and L120 exactly.

### 3. Citations, DOIs, and Lab Grounding (35 of 35 VERIFIED)

- **Parity**: 35 distinct in-text citation keys; 35 reference entries; 0 missing, 0 uncited. Strict APA 7 section 9.45 alphabetical order confirmed (including Baumgartner, Breunig et al. before Baumgartner & Jones; van den Dool under V). All 3+ author citations use "et al." per APA 7 section 8.17.
- **Live DOI Resolution**: All 21 Crossref DOIs and both DataCite Sociologica DOIs (Stark & Pais, 2020; Watkins & Stark, 2018) resolved live with matching authors, titles, volumes, issues, pages, and issue years. Non-DOI books (Eldredge & Gould, 1972; Ostrom, 1990) verified against bibliographic records and used strictly for bibliographic context (disclosed on L153).
- **Algorithmacy Lab Grounding (2026a-2026j at commit 1e41b0c3)**: All 10 repository paths fetched live from rogerSuperBuilderAlpha/algorithmacy-lab at commit 1e41b0c3 via the GitHub connector. Every reported count, correlation, and regime mean (including computed summary.json means for 2026f, 2026h, and 2026i, and README/JSON figures for 2026a-2026e, 2026g, and 2026j) matches the manuscript to the fourth decimal place.

### 4. Coverage and Upstream Fidelity

- Covers all 6 chapters of the Element (pp. 1-73), all 4 figures, the CAP coding scheme (26 countries, 3 US states, 21 major topics, ~240 subtopics), the 586-article comparative bibliometric count, the 217 printed references, and the verified errata from Stages 1 and 2.
- Faithfully carries Stage 3's algorithmacy analysis, four-modality cooptation taxonomy, Table 1 dimensions, five propositions, and lab nulls, with the single exception of the drifted oracy adjectives on L56 (M1).

### 5. Prose Assessment: Hygiene and Style Reported Separately

#### Hygiene: PASS
- Em dashes: 0. En dashes: 0. Spaced hyphens: 0. Page ranges use plain hyphens throughout.
- Body bold: 0. Subtitle in title: none.
- Formulaic "not X, but Y": 0. Editorial "we" outside quotes: 0. Third-person self-references: 0.
- Hidden Unicode (clean_prose.py --inspect): 0 flagged characters.
- Pipeline/tool jargon (Crossref, HTTP codes, file names, "abstract-only", "metadata-only", "closed-access"): 0 in body prose; one plain scope note on L153.

#### Style (STYLE_GUIDE.md and SUBSTACK_PROSE_MODEL.md Section 8): REVISE (M3, M4, m3, m4)
- **MAJOR style issues**: L143 heading ("Honest Nulls") and L78 ("honest refutations") (M3); soft praise/grading words on L18, L38, L48 and grading ending ("accessible", "succeeds", "faithfully") on L165 (M4).
- **MINOR style issues**: Clipped "Computational nulls" on L151 (m3); overloaded 75-word sentence on L106 (m4).
- **Passing style checks**: Length (6,751 score words, in 6,190-7,171 band), authorial "I" rate (2.07/1,000w, in 0.14-2.75 band), zero "Below, I" roadmaps, zero First/Second/Third ordinal chains, zero rhetorical questions, zero negation setups, concrete factual opening on L10.

## Adversarial Red-Team Objections (Ranked by Damage)

1. **[HIGH] Scope-mismatch objection ("A concise Cambridge Element on legislative policy theory is not a theory of digital platforms")**: The review anticipates this on L141, noting that the authors themselves claim a general theory of politics (p. 2), introduce web scraping and automated coding (p. 24), and flag social media volatility (p. 67). Answerable as written; keeping the critique anchored to the authors' own generality claim rather than demanding a platform textbook keeps the review fair.
2. **[MEDIUM-HIGH] Toy-model leap ("Three-to-six-node Boolean networks cannot refute empirical public policy scholarship")**: Answered on L66, L78, L149, and L151 by labeling every lab result an in-silico analogy with an open empirical validation gap and foregrounding refuted hypotheses (H3-H5 in 2026g) and null findings (2026d, 2026e).
3. **[MEDIUM] Abstract-only secondary citations ("17 secondary works were read only as abstracts")**: Answered transparently by the single plain scope note on L153 and by keeping every secondary citation strictly within abstract-verified claims.
4. **[LOW-MEDIUM] Historical date nitpick on L10**: Breunig et al. print "March 10, 2010" for the ACA (historically signed March 23, 2010) and "1914" for the German naturalization law (enacted 1913, effective January 1, 1914). Fixing "1913" to "1914" (m1) ensures fidelity to pp. 1-2; Roger can decide whether to leave the book's March 10, 2010 date untouched or attribute it explicitly to the Element's opening.

## Unverified Items

- None of the 35 references or 16 quotations failed verification.
- The 17 secondary studies listed on L153 were verified at ABSTRACT ONLY level (plus 2 bibliographic-context works at METADATA ONLY), as transparently bounded in L153.
- The Cambridge Core landing page returned HTTP 429 on automated WebFetch; bibliographic metadata was verified live via Crossref and directly from the rendered PDF front matter (PDF pp. 3-5).

## Sign-Off Items for Roger (Not Counted as Defects)

1. **L169 Disclosure**: Byte-identical to Kernohan 06_FINAL.md; awaits Roger's final read and approval before publication.
2. **Figures 1-3**: score_review.py flags the absence of Figures 1-3 captions/placeholders (Table 1 is present); Review Desk / Roger to decide whether to add the standard review figures.
3. **L10 ACA date ("March 10, 2010")**: Accurately repeats Breunig et al. (2026, p. 1), though historically President Obama signed the ACA on March 23, 2010. Decide whether to keep as written (matching p. 1) or note the book's opening date.
4. **Four cooptation modalities (L90-L98)**: Explicitly framed as Roger's own theoretical proposal; confirm wording and fit verdicts.
5. **17 abstract-only and 2 bibliographic-context secondary references (L153)**: Confirm comfort with the scope note.

## Auditor correction to Ruling 1 (M2, L72), supersedes the replacement text above

The earlier replacement for L72 kept the sentence "Punctuated equilibrium is a conjecture about system dynamics that becomes explanatory only through an account of what generates the punctuations and sustains the equilibria." That sentence is a close paraphrase of the @twittwoods post. Cutting the citation while keeping the wording would present another writer's idea without credit. The ruling stays CUT, and the corrected replacement drops that sentence as well:

"A basic theoretical tension sits at the core of the Element's claim to stand as a general theory of politics. Breunig, Koski, and Workman describe error accumulation, disproportionate information processing, and institutional friction in detail, yet their generator of punctuations remains largely exogenous and passive (Breunig et al., 2026, pp. 8-14, 34)."

Parity stays 35:35. No other citation is dropped. Counts are unchanged.
