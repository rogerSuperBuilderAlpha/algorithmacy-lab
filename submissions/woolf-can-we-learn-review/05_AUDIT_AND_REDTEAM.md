# Stage 5 Audit and Red-Team Report: Woolf (2026) Review

- Project: /workspace/woolf-can-we-learn-review/
- Manuscript: pipeline/04_MANUSCRIPT.md ("Historical Lessons Under Algorithmacy"), SHA-256 prefix 87066e03 (confirmed)
- Mode: book-review (Daniel Woolf, 2026, *Can We Learn from the Past?*, Cambridge Elements in Historical Theory and Practice, CC BY-NC-ND 4.0)
- Inputs verified (SHA-256 prefixes): 00_BRIEF.md (d9d2582e), 01_DECONSTRUCTION.md (2b7da398), 02_RESEARCH_SYNTHESIS.md (bf2b50f0), 03_ALGORITHMACY_ANALYSIS.md (2371fc73), 03b_OUTLINE.md (023540e1), HANDOFF_01.md (5d18e11d), HANDOFF_02.md (39028ca8), HANDOFF_03.md (89ac6e86), HANDOFF_04.md (3d69f6e6).
- Designated text: source/woolf_2026_can_we_learn_from_the_past.page-marked.txt. Page-marker offset verified across all 74 numbered printed pages (printed pp. 1 to 75, zero offset mismatches: printed p. = PDF p. - 6).
- Algorithmacy Lab commit verified: 1e41b0c3 (rogerSuperBuilderAlpha/algorithmacy-lab, read via GitHub connector, no local clone).

## Verdict

**REVISE**

- CRITICAL: 0
- MAJOR: 0
- MINOR: 4 (m1, m2, m3, m4)

The manuscript is unusually clean: all 45 quotations are verbatim on their pinned printed pages, all 28 references have 1:1 parity with zero fabrication and zero claims resting on metadata-only or unread sources, every Algorithmacy Lab path and reported metric matches commit 1e41b0c3, Roger's December 19 theory definitions and the three-way Möbius credit are exact, the disclosure is byte-identical to Schwitzgebel 06_FINAL (312 bytes, prefix 619be834), and both clean_prose.py (0 flags) and Substack style checks pass. Four surgical minor fixes are needed before acceptance.

## Findings and Exact Revisions

### m1 (MINOR): APA 7 Classical-Work Format for Cicero (L23 and L185)

- Location: L23 (in-text citation) and L185 (References, R12).
- Basis: Under APA 7 §§8.28 and 9.42 and the official APA Style guidance (Becker, 2021, *Citing classical and religious works*, citing the 7th ed. *Publication Manual*, p. 303), an undated republished online classical work uses "(n.d.)" in the publication-date slot of the reference entry and appends "(Original work published 55 B.C.E.)" at the end of the entry; APA 7 uses "B.C.E." with periods rather than "BCE"; and canonical locators ("Book II, Section 36") belong in the in-text citation rather than the reference entry. Live inspection of https://www.thelatinlibrary.com/cicero/oratore2.shtml (HTTP 200) confirms no publication date on the page and confirms the exact Latin text of section 36 ("Historia vero testis temporum, lux veritatis, vita memoriae, magistra vitae, nuntia vetustatis, qua voce alia nisi oratoris immortalitati commendatur?"), verifying Woolf's p. 12 addition of "est".
- Original (L23):
  `Checking the Latin text adds a minor nuance: Woolf quotes the tag with "est" as an indicative maxim, whereas Marcus Antonius omits "est" and folds "magistra vitae" into a rhetorical question praising the orator's voice as the sole instrument granting history immortality (Cicero, 55 BCE; Woolf, 2026, p. 12).`
- Exact revision (L23):
  `Checking the Latin text adds a minor nuance: Woolf quotes the tag with "est" as an indicative maxim, whereas Marcus Antonius omits "est" and folds "magistra vitae" into a rhetorical question praising the orator's voice as the sole instrument granting history immortality (Cicero, 55 B.C.E./n.d., Book II, Section 36; Woolf, 2026, p. 12).`
- Original (L185):
  `Cicero, M. T. (55 BCE). *De oratore* (Book II, section 36). The Latin Library. https://www.thelatinlibrary.com/cicero/oratore2.shtml`
- Exact revision (L185):
  `Cicero, M. T. (n.d.). *De oratore*. The Latin Library. https://www.thelatinlibrary.com/cicero/oratore2.shtml (Original work published 55 B.C.E.)`

### m2 (MINOR): Ungrammatical Quotation Splice (L45)

- Location: L45, third sentence.
- Basis: Splicing the finite clause "capacity to prove a hypothesis is negligible" into the noun-phrase slot "have a ..." makes the sentence ungrammatical. Woolf (2026, p. 50) writes: "their capacity to prove a hypothesis is negligible. Rather, they are 'fuzzy' concepts and serve a principally heuristic function."
- Original (L45):
  `Analogies, on his account, have a "capacity to prove a hypothesis is negligible" and instead "serve a principally heuristic function" (Woolf, 2026, p. 50).`
- Exact revision (L45):
  `For analogies, "their capacity to prove a hypothesis is negligible," and they instead "serve a principally heuristic function" (Woolf, 2026, p. 50).`

### m3 (MINOR): Wrong Printed-Page Pin for Jordanova Footnote (L71)

- Location: L71, second sentence.
- Basis: Woolf's single footnote citing Jordanova (2005) on the gendering of *historia magistra* appears on printed p. 12 ("Jordanova 2005 suggests that this genders the magistra, like historia itself, as female"), whereas p. 65 holds only the bibliography entry for Jordanova (2005).
- Original (L71):
  `Woolf completely omits the British History & Policy network founded in 2002, John Tosh's *Why History Matters*, and Ludmilla Jordanova's *History in Practice*, citing Jordanova only once in a footnote on the gendering of *historia magistra* (Woolf, 2026, p. 65).`
- Exact revision (L71):
  `Woolf completely omits the British History & Policy network founded in 2002, John Tosh's *Why History Matters*, and Ludmilla Jordanova's *History in Practice*, citing Jordanova only once in a footnote on the gendering of *historia magistra* (Woolf, 2026, pp. 12, 65).`

### m4 (MINOR): Misplaced Citations Across the Two Sentences of the Scope Note (L77)

- Location: L77, sentences 1 and 2.
- Basis: Sentence 1 names the five full-text works read in full without an end-of-sentence parenthetical, while Sentence 2 tacks "Reyna & Brainerd, 2023; Stark & Vanden Broeck, 2024" onto a sentence strictly about correcting Woolf's bibliographic slips for Khong, Kleistra, and MacMillan. Splitting the parentheticals onto their matching sentences preserves end-of-sentence citation placement and matches each source to the claim it supports.
- Original (L77):
  `I read Woolf's Element, Cicero's Latin passage, the 1837 Hegel passage, Stark and Vanden Broeck's framework, and Reyna and Brainerd's numeracy synthesis in full, and I use the remaining secondary books and articles only for what their published abstracts or synopses report. The reference list gives Khong's year as 1992, Kleistra's and MacMillan's names as their publishers print them, and Kleistra's page range as published, which corrects small slips in Woolf's own list (Khong, 1992; Kleistra, 2025; MacMillan, 2008; Reyna & Brainerd, 2023; Stark & Vanden Broeck, 2024).`
- Exact revision (L77):
  `I read Woolf's Element, Cicero's Latin passage, the 1837 Hegel passage, Stark and Vanden Broeck's framework, and Reyna and Brainerd's numeracy synthesis in full, and I use the remaining secondary books and articles only for what their published abstracts or synopses report (Cicero, 55 B.C.E./n.d., Book II, Section 36; Hegel, 1837; Reyna & Brainerd, 2023; Stark & Vanden Broeck, 2024; Woolf, 2026). The reference list gives Khong's year as 1992, Kleistra's and MacMillan's names as their publishers print them, and Kleistra's page range as published, which corrects small slips in Woolf's own list (Khong, 1992; Kleistra, 2025; MacMillan, 2008).`

## Explicit Rulings Requested

1. **Cicero APA 7 ruling**: Defect (m1, MINOR). The Latin Library URL (https://www.thelatinlibrary.com/cicero/oratore2.shtml) resolves HTTP 200 and matches the manuscript's description of *De Oratore* II.36, but the citation and reference entry must follow APA 7 §§8.28 and 9.42 as specified in m1.
2. **Numbered H2 headings ruling**: Not a defect. Under /workspace/review-style-corpus/STYLE_GUIDE.md L124, *"Aristotle numbers its 11 headings ('1. Introduction' ... '11. Open Questions and Limits of the Analysis'). The others leave headings unnumbered. Either is published; unnumbered is more common (8 of 9)."* The manuscript numbers its four body H2 headings consistently (1 through 4), leaves H3 subheadings unnumbered, and leaves Disclosure and References unnumbered. Logged in Author Sign-Off only in case Roger prefers unnumbered headings.
3. **Woolf bibliographic slip corrections**: All three verified live and against Woolf's printed text:
   - Khong: Woolf prints "Khong 1993" in notes and "Khong, Yuen Foong 1993." in References. Verified publication year is 1992 (DOI 10.1515/9780691212913).
   - Kleistra: Woolf prints "Kliestra 2025" in note 200 and "Journal of Applied History 7: 25-59" in References. Verified spelling and pages via Crossref (DOI 10.1163/25895893-bja10047): Kleistra, Yvonne (2025), *Journal of Applied History*, 7(1), 27-59.
   - MacMillan: Woolf prints "Margaret Macmillan" / "Macmillan, Margaret 2008." Verified publisher spelling is Margaret MacMillan (2008, Viking).
4. **Omitted works (History & Policy, Tosh, Jordanova)**: Checked at L71. Stated strictly as a plain fact of omission, with no invented claims about their content and no reference entries built on metadata-only records.
5. **Series editorship**: Stated once, in plain words, at L3 ("in its Elements in Historical Theory and Practice series, which Woolf edits").
6. **Disclosure**: Byte-identical to /workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md (312 bytes, SHA-256 prefix 619be834), with zero AI-assistance prefix.

## Check 1: Quotation Audit (45/45 Verified)

All 45 double-quoted spans in the body were checked verbatim against source/woolf_2026_can_we_learn_from_the_past.page-marked.txt (and The Latin Library for Cicero's *De Oratore* II.36). Q40 ("yes-or-no" on p. 55) splits across a PDF line break ("yes-or- / no") and matches verbatim once line-break hyphenation is joined. Q36 on L45 is verbatim from p. 50 but spliced ungrammatically into the surrounding clause (logged as m2).

| # | Line | Quotation | Pin | Verdict | Access Level |
|---|---|---|---|---|---|
| Q1 | L11 | "More people probably assume that the past holds potential lessons (wh..." | Woolf, 2026, p. 1 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q2 | L11 | "Over the last two centuries, 'history' has become a professional disc..." | Woolf, 2026, p. 2 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q3 | L11 | "Consequently, the notion of learning specific practical or even broad..." | Woolf, 2026, p. 2 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q4 | L13 | "there is a wide gap between offering 'no' lessons whatsoever and offe..." | Woolf, 2026, p. 4 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q5 | L15 | "the discursive result of historiographic research as constructed by h..." | Woolf, 2026, p. 6 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q6 | L15 | "Through much of recorded history, the past has held extraordinary nor..." | Woolf, 2026, pp. 6-7 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q7 | L19 | "the idea of historia as a storehouse of examples typifies Roman rathe..." | Woolf, 2026, p. 7 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q8 | L19 | "Thucydides never actually describes history as 'philosophy teaching b..." | Woolf, 2026, p. 8 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q9 | L21 | "generating rather than merely illustrating concepts" | Woolf, 2026, p. 9 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q10 | L21 | "lessons are less to be found in history than bestowed on it through a..." | Woolf, 2026, p. 11 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q11 | L23 | "Cicero's formulation was distinctive, but the ideas behind it were by..." | Woolf, 2026, p. 12 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q12 | L23 | "est" | Cicero, 55 BCE; Woolf, 2026, p. 12 | VERIFIED | FULL TEXT (Woolf p. 12 + Latin Library) |
| Q13 | L23 | "est" | Cicero, 55 BCE; Woolf, 2026, p. 12 | VERIFIED | FULL TEXT (Woolf p. 12 + Latin Library) |
| Q14 | L23 | "magistra vitae" | Cicero, 55 BCE; Woolf, 2026, p. 12 | VERIFIED | FULL TEXT (Woolf p. 12 + Latin Library) |
| Q15 | L25 | "the antithesis, or nearly, of historia magistra vitae" | Woolf, 2026, p. 13 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q16 | L25 | "the belief in history as both a source of and an instructor in wisdom..." | Woolf, 2026, pp. 14-16 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q17 | L25 | "they typically turn on the commonality and unchangeability of human n..." | Woolf, 2026, p. 18 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q18 | L27 | "The position of the Enlightenment as to history's didactic value was ..." | Woolf, 2026, pp. 20-21 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q19 | L27 | "The change was by no means abrupt and never complete" | Woolf, 2026, p. 21 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q20 | L27 | "historicism stressed the 'unique' qualities of individual historical ..." | Woolf, 2026, p. 22 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q21 | L31 | "In this manner, Laonikos exposes the danger of assigning predictive v..." | Woolf, 2026, pp. 23-24 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q22 | L31 | "each of which represents a constraint on the potential to learn from it" | Woolf, 2026, p. 25 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q23 | L33 | "Yet solutions from the past are rarely scalable" | Woolf, 2026, p. 27 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q24 | L33 | "none fully forecloses its possibility" | Woolf, 2026, p. 28 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q25 | L35 | "Yet in practice, analogies and comparisons are inescapable for histor..." | Woolf, 2026, p. 31 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q26 | L35 | "It is reasonable to suggest that analogies are neither good nor bad i..." | Woolf, 2026, p. 32 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q27 | L37 | "the classical magistra vitae evolved into an ancilla vitae, and histo..." | Woolf, 2026, p. 33 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q28 | L37 | "a self-defeating argument since by using historical examples to show ..." | Woolf, 2026, pp. 33-34 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q29 | L39 | "Another word for that practical past might simply be 'experience', wh..." | Woolf, 2026, p. 36 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q30 | L41 | "confining those analogies to a narrow set drawn exclusively from rece..." | Woolf, 2026, p. 37 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q31 | L41 | "the Bolingbrokean preference for recent history far too closely" | Woolf, 2026, p. 37 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q32 | L41 | "normalizing or defanging the new, and anaesthetizing its shock" | MacMillan, 2008; Woolf, 2026, pp. 39-40 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q33 | L43 | "The verb 'can' also imposes limitations by virtue of requiring severa..." | Woolf, 2026, p. 42 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q34 | L43 | "lessons are subjective reactions to an event and are never immanent i..." | Woolf, 2026, p. 46 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q35 | L43 | "locations and social settings wherein we are able to learn about it a..." | Woolf, 2026, pp. 47-48 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q36 | L45 | "contiguity in time between events in a series" | Woolf, 2026, p. 51 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q37 | L45 | "capacity to prove a hypothesis is negligible" | Woolf, 2026, p. 50 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q38 | L45 | "serve a principally heuristic function" | Woolf, 2026, p. 50 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q39 | L47 | "These systems are dynamic: but again, they forecast rather than predict" | Woolf, 2026, pp. 52-53 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q40 | L47 | "Ultimately, whether to derive lessons from the past is not a yes-or-n..." | Woolf, 2026, p. 55 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q41 | L47 | "The past can be a valuable resource, but the raw material it yields, ..." | Woolf, 2026, p. 55 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q42 | L53 | "However, this now seems to me something of a false distinction: our c..." | Woolf, 2026, p. 41 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q43 | L55 | "our third-hand comprehension of a historian's account" | Woolf, 2026, p. 35 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q44 | L59 | "pushes hard against just such presumptions" | Woolf, 2026, pp. 42-45 | VERIFIED | FULL TEXT (source/ page-marked) |
| Q45 | L89 | "The memory of disaster survives in the minds of witnesses, but when t..." | Woolf, 2026, p. 47 | VERIFIED | FULL TEXT (source/ page-marked) |

## Check 2: References and 1:1 Parity (28:28)

- Parity: 28 unique cited works in body, 28 entries in References. Zero uncited references; zero missing entries.
- APA 7 §9.8 author lists: Full author lists in all 28 entries; zero "et al." in References (Peters et al. 2006 lists all 6 authors).
- End-of-sentence parenthetical rule (00_BRIEF.md): 0 narrative citations; 0 mid-sentence citations.
- Metadata-only / NOT READ check: Zero claims built on any source marked METADATA ONLY or NOT READ in 02_RESEARCH_SYNTHESIS.md.
- Plain page numbers and plain hyphens in ranges: Confirmed across body and References.
- Live DOI and metadata checks: All 14 DOIs resolved via Crossref or OpenAlex; Maini (2020) title confirmed against Crossref as "On Historical Dynamics by P. Turchin" (vol. 5, issue 1, Article 3).

| Ref | Entry | Body Lines | Cites | Verification | Depth (Stage 2) |
|---|---|---|---|---|---|
| R1 | Adelman, J. (2016) | L71 | 1 | VERIFIED (Chronicle URL + Stage 2 abstract) | ABSTRACT ONLY |
| R2 | Algorithmacy Lab (2026a) | L107 (x3), L137 | 4 | VERIFIED (GitHub commit 1e41b0c3, all 11 numbers) | FULL TEXT (repo) |
| R3 | Algorithmacy Lab (2026b) | L105 (x2), L107, L137, L153 | 5 | VERIFIED (GitHub commit 1e41b0c3, all 5 numbers) | FULL TEXT (repo) |
| R4 | Algorithmacy Lab (2026c) | L105, L107, L137 | 3 | VERIFIED (GitHub commit 1e41b0c3, all 6 numbers) | FULL TEXT (repo) |
| R5 | Algorithmacy Lab (2026d) | L111 (x3), L149 | 4 | VERIFIED (GitHub commit 1e41b0c3, all 9 numbers) | FULL TEXT (repo) |
| R6 | Algorithmacy Lab (2026e) | L103 (x3), L135, L137, L153 | 6 | VERIFIED (GitHub commit 1e41b0c3, all 7 numbers) | FULL TEXT (repo) |
| R7 | Algorithmacy Lab (2026f) | L109 (x2), L141, L153 | 4 | VERIFIED (GitHub commit 1e41b0c3, all 8 numbers) | FULL TEXT (repo) |
| R8 | Algorithmacy Lab (2026g) | L101 | 1 | VERIFIED (GitHub commit 1e41b0c3, all 5 numbers) | FULL TEXT (repo) |
| R9 | Algorithmacy Lab (2026h) | L101 (x2), L133, L141 | 4 | VERIFIED (GitHub commit 1e41b0c3, all 4 numbers) | FULL TEXT (repo) |
| R10 | Algorithmacy Lab (2026i) | L115 (x4), L139 | 5 | VERIFIED (GitHub commit 1e41b0c3, all 7 numbers) | FULL TEXT (repo) |
| R11 | Berridge, V. (2008) | L73 | 1 | VERIFIED (DOI 10.1017/s0025727300000168 via OpenAlex) | ABSTRACT ONLY |
| R12 | Cicero, M. T. (55 BCE) -> (n.d.) [m1] | L23 | 1 | VERIFIED TEXT / APA FORMAT FIX (HTTP 200 Latin Library) | FULL TEXT |
| R13 | Green, A. R. (2016) | L73 | 1 | VERIFIED (DOI 10.1057/978-1-137-52086-9 via OpenAlex) | ABSTRACT ONLY |
| R14 | Hegel, G. W. F. (1837) | L59 | 1 | VERIFIED (1837 Duncker und Humblot ed., Stage 2) | FULL TEXT |
| R15 | Jervis, R. (1976) | L57 | 1 | VERIFIED (Princeton UP 1976, Stage 2) | ABSTRACT ONLY |
| R16 | Khong, Y. F. (1992) | L65, L77 | 2 | VERIFIED (DOI 10.1515/9780691212913; corrects Woolf 1993) | ABSTRACT ONLY |
| R17 | Khong, Y. F. (2022) | L67 (x2), L69, L113, L143 | 5 | VERIFIED (DOI 10.1093/ia/iiac192 via OpenAlex) | ABSTRACT ONLY |
| R18 | Kleistra, Y. (2025) | L57 (x2), L77, L143 | 4 | VERIFIED (DOI 10.1163/25895893-bja10047 via Crossref; corrects pp. 27-59 & spelling) | ABSTRACT ONLY |
| R19 | Kuukkanen, J.-M. (2015) | L69 (x2), L113 | 3 | VERIFIED (DOI 10.1057/9781137409874 via OpenAlex) | ABSTRACT ONLY |
| R20 | MacMillan, M. (2008) | L41, L77, L113, L139 | 4 | VERIFIED (Viking 2008; corrects Woolf 'Macmillan') | ABSTRACT ONLY |
| R21 | Maini, A. (2020) | L75, L93, L135 | 3 | VERIFIED (DOI 10.1007/s41247-019-0063-x via Crossref) | ABSTRACT ONLY |
| R22 | Peters et al. (2006) | L5, L85 (x2), L87, L139, L143 | 6 | VERIFIED (DOI 10.1111/j.1467-9280.2006.01720.x; full 6 authors) | ABSTRACT ONLY |
| R23 | Reyna, V. F., & Brainerd, C. J. (2023) | L5, L77, L85 (x2), L87, L101, L133, L139, L141, L143 | 10 | VERIFIED (DOI 10.1038/s44159-023-00188-7) | FULL TEXT |
| R24 | Stark, D., & Pais, I. (2020) | L7, L83, L91 | 3 | VERIFIED (DOI 10.6092/issn.1971-8853/12221; no pin per rule) | ABSTRACT ONLY |
| R25 | Stark, D., & Vanden Broeck, P. (2024) | L7, L77, L83, L91, L137, L155 | 6 | VERIFIED (DOI 10.1177/26317877241257213; p. 16 pin) | FULL TEXT |
| R26 | Turchin, P. (2003) | L75, L93, L135 | 3 | VERIFIED (DOI 10.23943/princeton/9780691180779.001.0001) | ABSTRACT ONLY |
| R27 | Watkins, E. A., & Stark, D. (2018) | L7, L83, L91 | 3 | VERIFIED (DOI 10.6092/issn.1971-8853/8364; no pin per rule) | ABSTRACT ONLY |
| R28 | Woolf, D. (2026) | L3-L155 (throughout) | 55+ | VERIFIED (DOI 10.1017/9781009263207; local PDF & marked text) | FULL TEXT |

## Check 3: Coverage, Fidelity, and Lab Grounding

- Coverage: Covers Woolf's Introduction (pp. 1-6), Part I Sections 1-5 (pp. 6-22), Part II Sections 6-14 (pp. 23-52), and Conclusion (pp. 53-55). Matches Stage 1's coverage log and all 14 numbered sections.
- Fidelity to Stages 1-3b: Preserves Woolf's anti-immanence claim, non-binary stance, five weak critiques, four presuppositions, four internal tensions (Capacity vs Heeding, Oakeshott practical past vs footnote 127, Historicism vs Presuppositions 1-2, Historical distance calibration), and all three Stage 2 blind spots. Preserves Stage 3's integrate/revise/reject synthesis, five propositions, four open questions, and four objections without inflating claim strength.
- Lab grounding (commit 1e41b0c3): All 9 directories (foundations/ai_preference_learning_and_rlhf_feedback_loops_in_triads through org_frontier/studies/pyphi2_cooptation_four_modes_mobius) exist at commit 1e41b0c3, and all 62 cited metrics across Algorithmacy Lab (2026a-2026i) match the repository FINDINGS.md and README.md files verbatim. All lab results are framed in plain words as in-silico analogies on small Boolean models with an explicit validation gap, zero "Wave N" labels, no triad-exit prescriptions, and plain reporting of counterfactual-accountability nulls (Algorithmacy Lab, 2026d).

## Check 4: Theory Fidelity

- Roger's December 19 definitions (ARCHITECTURE.md L423-429): Verified verbatim at L83 for oracy ("an ostensive, parochial, directly dyadic environment"), literacy ("a symbolic, representational, moderated dyadic environment"), and algorithmacy ("an opaque, cooptive, irreducible (fully mediated) triadic environment"), framed with people as subjects ("In oracy, people navigate...").
- Numeracy model, not Ong: Explicitly uses Peters et al. (2006) and Reyna & Brainerd (2023) at L5, L85-87, L101, L133, L139, L143; zero Ong media-replacement claims.
- Algorithmacy is not legibility: Stated explicitly at L7, L103, L135, L137.
- Three-way Möbius credit: Exact form "(Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018)" at L7, L83, and L91, with no page pins on Stark & Pais (2020) or Watkins & Stark (2018), and all three in References with verified metadata.
- No AI-mind or organizational-mind claims: Explicitly disclaimed at L7 and L151.
- Cooptation framed as Roger's proposal: Explicitly framed as "my proposal" at L7, L83, and L113.

## Check 5: Faithfulness and Adversarial Red-Team Read

Woolf's hedges (his "probably" on p. 1, "neither unique nor original" on p. 12, "none fully forecloses its possibility" on p. 28, "forecast rather than predict" on pp. 52-53, and his non-binary conclusion on p. 55) are preserved fairly without caricature. The algorithmacy extension is grounded in Woolf's own references to generative AI (pp. 1-2) and risk algorithms/cliodynamics (pp. 52-53) and explicitly flags the small-Boolean validation gap.

### Ranked Adversarial Objections

1. **Scope-mismatch objection (highest damage)**: A historian reviewer may argue that Woolf's Element is an introductory synthesis of historiographic theory, not a study of platform economics, so treating platform mediation as a "blind spot" holds the book to an external rubric.
   - *What answers it*: L147 already addresses this well by noting that Woolf himself introduces LLMs on pp. 1-2 and risk algorithms in Section 14, and by framing algorithmacy as an extension beyond Woolf's literate boundary rather than an internal failure of his historiography.
2. **Abstract-only secondary literature objection (moderate damage)**: Twelve of the sixteen non-lab secondary sources (including Khong 1992, Khong 2022, Kleistra 2025, Kuukkanen 2015, Maini 2020, Berridge 2008, Green 2016) were consulted via abstracts/synopses only, which risks missing caveats in the full texts (for example, Maini's exact mathematical criteria or Kleistra's coding frame).
   - *What answers it*: L77 discloses this plainly, and every claim stays within abstract-level summaries; strengthening the review before journal submission (if ever adapted beyond Substack) would require full-text inspection of Khong (2022), Kleistra (2025), and Maini (2020).
3. **Boolean-to-institution leap objection (moderate damage)**: A formal modeler or political scientist may still question whether three-node and six-node Boolean networks illuminate multi-actor historical memory and state policymaking, even as analogies.
   - *What answers it*: L101, L111, L115, and L149 keep the explicit validation gap and report the counterfactual-accountability nulls plainly; empirical tests like Proposition 4 and Open Question 3 (L139, L143) are what would bridge the gap.
4. **Tension 1 (Capacity vs Heeding) charity objection (low-moderate damage)**: A defender of Woolf could argue that Section 7 (p. 27) catalogs historical critics' taxonomy of weak constraints, whereas Section 13 (p. 41) states Woolf's own considered view, so there is no contradiction.
   - *What answers it*: L53 quotes Woolf's own self-retraction ("However, this now seems to me something of a false distinction", p. 41), which makes the point fair as an unresolved tension rather than a logical fallacy.

## Check 6: Hygiene (Reported Separately)

- Em dashes: 0. En dashes: 0. Spaced hyphens used as dashes: 0.
- Body bold: 0.
- "not X, but Y" outside quotations: 0 (the 1 instance counted by score_review.py is inside a verbatim Woolf quotation).
- clean_prose.py --inspect: 0 flagged characters (length 54,257 chars, exit 0).
- Subtitle in title: None ("Historical Lessons Under Algorithmacy").
- Doubled words: 0. Lowercase sentence starts: 0.
- Repeated 6-grams: Only two benign thematic phrases appear 3x ("in the eye of the beholder", "and their record of thought is" in the parallel L83 definition frame).
- Technical "pipeline" usage: L7 ("ranking or forecasting pipeline") and L137 ("curation or forecasting pipeline") refer strictly to software/ML pipelines, not writing-pipeline narration.
- Optional housekeeping (not a finding): Five double spaces appear in body prose (L25, L43, L53, L101, L113) and trailing spaces appear on 13 lines; cleaning them during the revision pass is harmless and tidy.

## Check 7: Substack Style Match (Reported Separately)

Checked against /workspace/review-style-corpus/STYLE_GUIDE.md (controlling for reviews), /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md (including §8), and published late exemplars (*Aristotle on Human Thought*, *Building Word Meanings*, *Ancient Greek Concepts*).

- score_review.py metrics:
  - Body words: 6,663 (in band 6,190-7,171; median 6,573)
  - Average sentence words: 26.5 (in band 23.8-29.7)
  - Average paragraph words: 103.3 (in band 91.2-125.6)
  - Headings: 10 (in band 9-17)
  - Citations per 1,000 words: 26.56 (in band 26.01-32.16)
  - Hedges per 1,000 words: 3.45 (in band 1.37-4.36)
  - Authorial "I" per 1,000 words: 1.95 (in band 0.14-2.75)
  - "rather than" per 1,000 words: 2.25 (in band 1.62-3.72)
  - Semicolons per 1,000 words: 7.05 (in band 4.80-11.72)
- MAJOR style checks: 0 ordinal chains (>2); 0 editorial "we" outside verbatim quotes; 0 praise or grading adjectives; 0 process narration; 0 choppy imperative scene openings; 0 negation setups or micro-paragraph denials; 0 grading endings (L155 closes cleanly on what Woolf's Element does and where its boundary lies).
- MINOR style checks: 0 "Below, I" roadmaps; all stated counts match their lists (14 sections, 2 boundaries, 5 weak critiques, 4 presuppositions, 4 internal tensions, 3 blind spots, 4 negative rules, 2 oracy junctures, 2 third parties, 4 modalities, 7 table dimensions, 3 integrate / 3 revise / 3 reject, 5 propositions, 4 open questions, 4 objections); 0 repeated nominal "X is the practice of" definitions; 0 "Because"/"When" openers over 40 words; 0 rhetorical questions; 0 third-person "Roger Hunt's"; 0 tool/file/access/audit jargon in body or headings.
- Restyling fidelity: No concessions, citations, quotations, or upstream substance were dropped.

## Author Sign-Off Items (Not Defects)

1. **Disclosure**: Byte-identical to Schwitzgebel 06_FINAL (312 bytes, prefix 619be834); confirm before publication.
2. **Figures 1-3 and Table 1 caption**: score_review.py flags missing Figure 1-3 and Table 1 captions/placeholders; Review Desk handles figures in the final pass, and Table 1 sits at L119-127 with prose intro at L117.
3. **Numbered H2 headings**: Permitted under STYLE_GUIDE.md L124 (matching *Aristotle on Human Thought*), though unnumbered is more common (8 of 9 late exemplars). Confirm whether to keep "1." through "4." or drop the numerals.
4. **Cooptation framing**: Confirm comfort with "my proposal" framing of cooptation and the four modalities (threat, blackmail, inspiration, reason).
5. **Secondary-source scope note**: Confirm comfort with abstract/synopsis-level reliance on the 12 secondary works disclosed in L77.

## Unverified Items

- Woolf's note 3 anonymous Futubull blog posting (Nov. 20, 2025) remains unverified upstream (not cited in 04_MANUSCRIPT.md).
- Full texts of the 12 abstract-verified secondary works (Adelman 2016, Berridge 2008, Green 2016, Jervis 1976, Khong 1992, Khong 2022, Kleistra 2025, Kuukkanen 2015, MacMillan 2008, Maini 2020, Peters et al. 2006, Turchin 2003, plus Stark & Pais 2020 and Watkins & Stark 2018) were not read beyond abstracts/synopses; all claims in the manuscript stay within abstract-level facts and are disclosed at L77.
