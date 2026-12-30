# Stage 5 Audit and Red-Team Report: conceptualising-concepts-review

Manuscript: pipeline/04_MANUSCRIPT.md, "Ancient Greek Concepts Under Algorithmacy", hash prefix 376d85b4 (matches the assigned hash). 8,114 words, of which 7,347 precede References.
Mode: book-review, full effort. Source: Betegh and Tsouna (Eds.) (2024), Conceptualising Concepts in Greek Philosophy, Cambridge University Press. Pages are printed pages; PDF page = printed arabic page + 22. Preface p. ix is PDF p. 11.
Date: December 29, 2026 (ET).

## 1. Verdict and Summary Counts

Verdict: REVISE.

| Category | CRITICAL | MAJOR | MINOR |
|---|---:|---:|---:|
| Content, citations, and lab data | 0 | 1 | 6 |
| Hygiene | 0 | 0 | 1 |
| Style | 0 | 0 | 3 |
| Total | 0 | 1 | 10 |

INFERENCE: The review covers every chapter, attributes chapter arguments to the correct authors, and keeps its comparisons with platforms separate from the ancient texts. One major error, on line 99, wrongly says that the volume's bibliography omits two works by Brandom. The error originated in Stage 2.

I read the brief, Stages 1 through 3, the outline, and Handoffs 1 through 4. SOURCE: I extracted each cited page separately from source/betegh_tsouna_2024.pdf with pdftotext -layout and mapped the private-use digits and ligatures. All 149 distinct cited pages match the page-marked text when whitespace is ignored, and each carries the expected printed page number. I rendered printed p. 455 to confirm the bibliography finding.

## 2. Citation and Reference Parity Audit

### 2.1 Bidirectional Parity, Ordering, and Placement

- 32 distinct works are cited in the text, and the reference list has 32 entries. Parity is 32/32 in both directions: no citation lacks an entry, and no entry is uncited.
- There are 180 parenthetical citations containing 202 citation instances. The combined citation on line 175, (Algorithmacy Lab, 2026d, 2026f), counts as two instances.
- All 180 parenthetical citations end their sentences, including those inside table cells. No narrative author-year citations occur.
- The reference list is alphabetical. Within one author, works follow title order: Betegh and Tsouna 2024a (whole book), 2024b (Epicureans), 2024c (Introduction), and Algorithmacy Lab 2026a to 2026f.
- de Haas is alphabetized under "de" and appears after Brown and before Duncombe.

### 2.2 DOI and URL Resolution

- 24 reference entries carry a DOI: 21 entries for the reviewed volume (the whole book, the introduction, and 19 chapters) and 3 journal articles. All 24 resolve through Crossref to the correct work, authors or editors, and year.
- These 24 entries use 4 distinct DOIs, because all 21 volume entries use the book DOI 10.1017/9781009369596. Crossref lists a separate DOI for every chapter (m2).
- Peters et al. (2006): Psychological Science, 17(5), 407-413, DOI 10.1111/j.1467-9280.2006.01720.x. Matches.
- Reyna and Brainerd (2023): Nature Reviews Psychology, 2, 421-439, DOI 10.1038/s44159-023-00188-7. Matches. APA 7 permits omitting the issue number for a journal paginated continuously by volume.
- Stark and Vanden Broeck (2024): Organization Theory, 5, DOI 10.1177/26317877241257213. Matches. Crossref gives no page range; the full text runs from p. 1 to p. 24.
- Both review URLs, Helmig (2025) and Hedrick (2025), resolve to the correct reviews. Helmig's date, December 4, 2025, is shown on the review. For Hedrick, the page metadata shows July 23, 2025 as the modification date; the month agrees with 2025.07.39.
- All six lab URLs resolve to the cited files at commit 2e6ab157.

### 2.3 Chapter Attribution, Page Ranges, and APA Chapter Format

SOURCE: I checked the contents (printed pp. v-vi), the list of contributors (pp. vii-viii), the opening page of the introduction and of each of the 19 chapters, and the end of each chapter by checking that the following page opens the next unit. All 19 chapters and the introduction have the correct authors, titles, and page ranges. Each of the 167 book pins falls within the chapter of the author named in the citation.

All 20 chapter entries use the APA 7 chapter form: chapter author, year, chapter title, In G. Betegh & V. Tsouna (Eds.), book title, page range, publisher, and DOI. The only departure is the choice of DOI. Crossref confirms every page range below. Each suffix attaches to 10.1017/9781009369596.

| Reference line | Entry | Printed pages | Chapter DOI suffix |
|---|---|---|---|
| 211 | Bénatouïl, 2024 | 345-367 | .018 |
| 215 | Betegh & Tsouna, 2024b | 203-236 | .012 |
| 217 | Betegh & Tsouna, 2024c | 1-15 | .003 |
| 219 | Bett, 2024 | 259-284 | .014 |
| 221 | Bonazzi, 2024 | 330-344 | .017 |
| 223 | Brown, 2024 | 96-118 | .008 |
| 225 | de Haas, 2024 | 368-383 | .019 |
| 227 | Duncombe, 2024 | 285-306 | .015 |
| 233 | Ierodiakonou, 2024 | 237-258 | .013 |
| 235 | Irwin, 2024 | 35-55 | .005 |
| 237 | Johansen, 2024 | 178-202 | .011 |
| 239 | Karamanolis, 2024 | 427-451 | .022 |
| 241 | Laks, 2024 | 16-34 | .004 |
| 243 | Lautner, 2024 | 404-426 | .021 |
| 245 | Magrin, 2024 | 384-403 | .020 |
| 247 | McKirahan, 2024 | 119-146 | .009 |
| 249 | Netz, 2024 | 307-329 | .016 |
| 253 | Rapp, 2024 | 147-177 | .010 |
| 257 | Sedley, 2024 | 74-95 | .007 |
| 261 | Warren, 2024 | 56-73 | .006 |

The contributors list contains 18 authors besides the two editors. Those 18 authors wrote Chapters 1-8 and 10-19, and the editors wrote Chapter 9. The manuscript discusses every one of them.

### 2.4 Source-Depth and Support Audit

| Source | Access level | Support |
|---|---|---|
| Betegh and Tsouna (Eds.), 21 entries | FULL TEXT, PDF | Supports all claims except the two pins in M1 and m1. |
| Stark and Vanden Broeck (2024) | FULL TEXT, source/theory/ PDF | Supports all 5 cited instances (pp. 1, 5-6, 8, 9, 16). |
| Reyna and Brainerd (2023) | FULL TEXT, Europe PMC XML | Supports both citations to the section "Risk according to fuzzy-trace theory". That section says gist is extracted in parallel with verbatim representations. |
| Peters et al. (2006) | ABSTRACT ONLY | Supports line 109. The abstract reports four studies, more effective use of numerical principles and less susceptibility to framing among highly numerate people, and a tendency that may sometimes lead to worse decisions. |
| Helmig (2025) | FULL TEXT, publisher page | Supports all 6 citations (lines 25, 43, 49, 57, 71). |
| Hedrick (2025) | FULL TEXT, publisher page | Supports line 95. |
| Algorithmacy Lab, 6 entries | FULL TEXT of the cited pinned files | Supports lines 143-151, 175, and 179. See section 5. |

Stark and Vanden Broeck detail: p. 1 and pp. 5-6 contrast co-optation on platforms with command in hierarchies, contracting in markets, and collaboration in networks. Pp. 5 and 16 describe the Möbius arrangement. P. 8 says classifications need not conform to the categories of lay or expert communities. P. 9 describes ongoing reclassifications and the co-optation of people who use algorithms.

Möbius attribution: Stark and Vanden Broeck do not put "Möbius-like topology" in quotation marks. On p. 16 they write that such platforms adopt structures and practices "yielding a Möbius-like topology with no inside or outside", followed by a parenthetical citation to Stark & Pais (2020) and Watkins & Stark (2018). On p. 5 they describe the Möbius strip "topologically without inside or outside" and cite Watkins & Stark (2018). The manuscript does not use the exact phrase. Line 125 paraphrases Stark and Vanden Broeck: "They describe an arrangement like a Möbius strip, with no separate inside and outside". This reports their description accurately and does not call the phrase their invention. It also omits the earlier authors they credit (m4).

Uncited factual claims: I found no specific uncited historical or numerical claim. The marketplace scenario is marked as hypothetical (line 127), and lines 13-15 present Roger's own definitions.

### 2.5 Upstream Exclusions

- AI-drafted AlgorLit abstract: ABSENT. The manuscript never names AlgorLit or submissions/algorlit2027_literacy_to_algorithmacy/. I compared the manuscript with the pinned ABSTRACT.md and found no shared sequence of six words. The manuscript's numeracy discussion cites Reyna and Brainerd and Peters et al. directly.
- UNVERIFIED item: ABSENT. Stage 3, line 305, marks Rapp's unresolved cross-reference "See p. 000 in this volume." (p. 149, n. 1) as UNVERIFIED. The manuscript does not mention it. Line 57 cites Rapp p. 149 only for setting aside concept formation, and footnote 2 on that page supports that statement. Line 99 reports only Sedley's separate unresolved cross-reference, which is printed on p. 89.
- Morel (2025), the METADATA ONLY source, is also absent.

The 20 claims that Stage 2 marked "not checked" were uncheckable against the ancient primary texts or were interpretive. HANDOFF_04 says all 20 are omitted. Nineteen are absent. One overlaps with line 75.

| # | Claim | Stage 1 page | Summary | Handling in manuscript |
|---|---|---|---|---|
| 1 | C1.2 | 19 | Early sensory theories could have led to an account of concept formation, but did not. | Absent |
| 2 | C7.3 | 159 | Peri Ideōn supports immanent universals. | Absent |
| 3 | C9.3 | 210 | Acquisition of preconceptions depends on contingencies. | Absent |
| 4 | C9.6 | 223 | Preconceptions do not play the role of meaning. | Absent |
| 5 | C11.3 | 267 | Sextus both sides with and suspends on common concepts. | Absent |
| 6 | C11.5 | 277 | Two passages leave Sextus' procedure unclear. | Absent |
| 7 | C12.5 | 298 | Stoic relative concepts relate to generic correlatives. | Absent as a specific claim. Line 75 shares only the general point about exclusive correlatives, cited to p. 286 and also stated by Duncombe on p. 306. |
| 8 | C12.6 | 305 | Sextus' argument works against exclusive generic correlatives. | Overlaps with line 75: "On Duncombe's reading, Sextus shows that such relative concepts cannot apply to anything" (pp. 305-306). Reported as Duncombe's reading, consistent with Stage 3, line 303. It does not separately flag that Sextus was unchecked (m5). |
| 9 | C13.1 | 308 | Differences between cultures concern frequency of practices. | Absent |
| 10 | C13.3 | 312 | Archimedes may have left foundations bare intentionally. | Absent |
| 11 | C13.4 | 314 | Apollonius' renaming was not an engagement with foundations. | Absent |
| 12 | C13.6 | 329 | Early conceptual engagement was harmonic. | Absent |
| 13 | C14.2 | 334 | The anonymous commentary reconciles Plato and the Stoics. | Absent |
| 14 | C16.3 | 372 | Divine intellect is in us only as a temporary object. | Absent |
| 15 | C16.6 | 381 | Memory plays a small role in Alexander. | Absent |
| 16 | C17.1 | 386 | Enn. 6.6.12-14 is the only place Plotinus mentions Stoic concepts. | Absent |
| 17 | C18.4 | 415 | Syrianus questions empirically acquired universals. | Absent |
| 18 | C18.5 | 421 | Proclus seems to endorse empirically acquired concepts with qualification. | Absent |
| 19 | C18.6 | 422 | Damascius holds later-born concepts exist but are unreliable. | Absent |
| 20 | C19.5 | 445 | Basil and Gregory distinguish initial and secondary concepts. | Absent |

## 3. Verbatim Quotation and Page-Pin Audit

Counts:
- Book page pins: 167. VERIFIED: 165. WRONG: 2. SOFTENED: 0. NOT CHECKED: 0. In both wrong cases the cited page exists inside the right chapter or unit, but the page does not support the sentence that cites it (line 55, first citation; line 99, bibliography citation).
- External theory pins: 7 (5 to Stark and Vanden Broeck, 2 section locators to Reyna and Brainerd). All 7 VERIFIED.
- Quotations: 7. VERIFIED: 7. WRONG: 0. NOT CHECKED: 0.

All book items were checked against the full-text PDF.

| Line | Quotation | Citation | Result |
|---|---|---|---|
| 19 | "different concepts of concept" | Preface, p. ix (PDF 11) | VERIFIED |
| 21 | "Nor has there ever been a single concept of concept either in antiquity or in modern times" | Introduction, p. 1 (PDF 23) | VERIFIED |
| 27 | "The contributors of this volume avoid prejudging what the ancients take concepts to be" | Introduction, p. 1 (PDF 23) | VERIFIED |
| 37 | "A stricter use of an existing word amounts to its re-conceptualisation" | Laks, p. 33 (PDF 55) | VERIFIED |
| 51 | "Not every general term denotes a kind or form" | Brown, p. 101 (PDF 123) | VERIFIED |
| 73 | "Having and using concepts, in the sceptic's laid-back fashion, is one thing; having definite beliefs is another" | Bett, p. 284 (PDF 306) | VERIFIED |
| 91 | "concepts are both mental and linguistic items" | Karamanolis, p. 428 (PDF 450) | VERIFIED |

The quotations differ from the printed text only in the manuscript's use of straight apostrophes.

The other two printing slips reported on line 99 are confirmed. Rapp p. 170 prints 921a twice when referring to Metaphysics A.9, and Rapp p. 159 cites the same discussion as Metaph. A.9, 991a9-14. Sedley p. 89 prints "self-predication', cf. above, p. 000".

Pin ledger by manuscript line. BT = Betegh & Tsouna.

| Line | Book pins checked | Result |
|---|---|---|
| 9 | Irwin, 2024 p. 48 | VERIFIED |
| 19 | BT 2024a p. ix; BT 2024a p. ix; BT 2024a p. ix | VERIFIED |
| 21 | BT 2024c p. 1; BT 2024c p. 1; BT 2024c p. 2 | VERIFIED |
| 23 | BT 2024c pp. 2-3; BT 2024c p. 3; BT 2024c p. 3; BT 2024c pp. 4-6 | VERIFIED |
| 27 | BT 2024c p. 1; BT 2024c pp. 1-2; Duncombe, 2024 p. 285; Johansen, 2024 p. 178 | VERIFIED |
| 29 | BT 2024c p. 3; BT 2024c p. 3; Ierodiakonou, 2024 p. 254; Magrin, 2024 p. 387 | VERIFIED |
| 31 | BT 2024c p. 1; Sedley, 2024 p. 92 | VERIFIED |
| 37 | Laks, 2024 pp. 16-17; Laks, 2024 pp. 19-20; Laks, 2024 p. 33 | VERIFIED |
| 39 | Laks, 2024 pp. 33-34; Laks, 2024 p. 34; Laks, 2024 p. 34 | VERIFIED |
| 41 | Irwin, 2024 p. 36; Irwin, 2024 p. 42; Irwin, 2024 pp. 36, 42; Irwin, 2024 pp. 42-43 | VERIFIED |
| 43 | Irwin, 2024 p. 36; Irwin, 2024 pp. 42, 48 | VERIFIED |
| 45 | Warren, 2024 pp. 62-65; Warren, 2024 p. 56; Warren, 2024 p. 56; Warren, 2024 pp. 59, 72 | VERIFIED |
| 47 | Sedley, 2024 p. 77; Sedley, 2024 pp. 84, 90; Sedley, 2024 pp. 92, 95 | VERIFIED |
| 49 | Brown, 2024 p. 97; Brown, 2024 p. 111; Brown, 2024 pp. 116-118 | VERIFIED |
| 51 | Brown, 2024 p. 98; Sedley, 2024 p. 92; Brown, 2024 p. 116; Sedley, 2024 p. 92; Brown, 2024 p. 101; Brown, 2024 p. 101 | VERIFIED |
| 55 | McKirahan, 2024 p. 119; Rapp, 2024 p. 148; McKirahan, 2024 p. 119; McKirahan, 2024 p. 123; McKirahan, 2024 p. 146 | WRONG: first McKirahan pin only (m1); other pins on this line VERIFIED |
| 57 | Rapp, 2024 pp. 150-151; Rapp, 2024 pp. 153, 168; Rapp, 2024 p. 149 | VERIFIED |
| 59 | Johansen, 2024 pp. 181, 202; Johansen, 2024 p. 202; Johansen, 2024 p. 202 | VERIFIED |
| 61 | McKirahan, 2024 p. 128; Johansen, 2024 p. 193; Johansen, 2024 p. 193; Johansen, 2024 p. 193; McKirahan, 2024 p. 128 | VERIFIED |
| 65 | BT 2024b pp. 203-205; BT 2024b p. 207; BT 2024b pp. 212-214; BT 2024b pp. 214-215; BT 2024b p. 235 | VERIFIED |
| 67 | BT 2024b pp. 218-219; BT 2024b p. 222; BT 2024b p. 228 | VERIFIED |
| 69 | Ierodiakonou, 2024 pp. 237-238; Ierodiakonou, 2024 pp. 242-243, 245; Ierodiakonou, 2024 p. 245; BT 2024b pp. 212-215; Ierodiakonou, 2024 p. 242 | VERIFIED |
| 71 | Ierodiakonou, 2024 p. 246; Ierodiakonou, 2024 pp. 247, 253-254 | VERIFIED |
| 73 | Bett, 2024 p. 260; Bett, 2024 p. 262; Bett, 2024 p. 282; Bett, 2024 p. 284 | VERIFIED |
| 75 | Duncombe, 2024 p. 286; Duncombe, 2024 p. 286; Duncombe, 2024 pp. 305-306; Duncombe, 2024 p. 306 | VERIFIED |
| 77 | Netz, 2024 pp. 307-308; Netz, 2024 p. 308; Netz, 2024 p. 308; Netz, 2024 pp. 315-316; Netz, 2024 p. 329 | VERIFIED |
| 81 | Bonazzi, 2024 pp. 331, 335-341; Bonazzi, 2024 p. 335; Bonazzi, 2024 pp. 338, 344; Bonazzi, 2024 p. 338 | VERIFIED |
| 83 | Bénatouïl, 2024 p. 351; Bénatouïl, 2024 p. 352; Bénatouïl, 2024 pp. 359, 366 | VERIFIED |
| 85 | de Haas, 2024 p. 368; de Haas, 2024 p. 371; de Haas, 2024 pp. 381-382; de Haas, 2024 pp. 368, 371 | VERIFIED |
| 87 | Magrin, 2024 p. 385; Magrin, 2024 p. 385; Magrin, 2024 pp. 396, 399; Magrin, 2024 pp. 387, 403 | VERIFIED |
| 89 | Lautner, 2024 pp. 404, 426; Lautner, 2024 p. 409; Lautner, 2024 pp. 417-418; Lautner, 2024 p. 417; Netz, 2024 p. 308 | VERIFIED |
| 91 | Karamanolis, 2024 p. 428; Karamanolis, 2024 p. 428; Karamanolis, 2024 pp. 431, 439, 443; Karamanolis, 2024 pp. 427-428 | VERIFIED |
| 95 | BT 2024c p. 14 | VERIFIED |
| 97 | BT 2024c pp. 3, 11; Bett, 2024 p. 259; BT 2024c p. 3 | VERIFIED |
| 99 | Rapp, 2024 p. 170; Bénatouïl, 2024 pp. 361-362; BT 2024a pp. 452-475; Laks, 2024 p. 16; Sedley, 2024 p. 89 | WRONG: BT 2024a pp. 452-475; other pins on this line VERIFIED |
| 101 | BT 2024c p. 1; Brown, 2024 p. 98; McKirahan, 2024 p. 123 | VERIFIED |
| 107 | McKirahan, 2024 p. 119; Brown, 2024 p. 101 | VERIFIED |
| 111 | BT 2024c pp. 1-2 | VERIFIED |
| 113 | BT 2024b pp. 214-215, 218-219; Irwin, 2024 p. 42 | VERIFIED |
| 115 | Johansen, 2024 p. 181; Warren, 2024 pp. 56, 60 | VERIFIED |
| 119 | BT 2024b p. 207; Ierodiakonou, 2024 pp. 242-243; Johansen, 2024 p. 181; BT 2024c p. 2; Netz, 2024 p. 308 | VERIFIED |
| 121 | Sedley, 2024 pp. 92, 95 | VERIFIED |
| 129 | Bénatouïl, 2024 pp. 351-352 | VERIFIED |
| 131 | Warren, 2024 p. 65; BT 2024b pp. 218-219; Ierodiakonou, 2024 p. 242; Netz, 2024 p. 308 | VERIFIED |
| 133 | Duncombe, 2024 p. 286 | VERIFIED |
| 135 | Bett, 2024 pp. 282, 284 | VERIFIED |
| 137 | Netz, 2024 p. 316 | VERIFIED |
| 161 | BT 2024c pp. 1-2 | VERIFIED |
| 162 | BT 2024b p. 222; Laks, 2024 p. 19 | VERIFIED |
| 163 | Irwin, 2024 pp. 36, 42 | VERIFIED |
| 164 | BT 2024b p. 207 | VERIFIED |
| 165 | Bénatouïl, 2024 pp. 351-352 | VERIFIED |
| 166 | Sedley, 2024 p. 95 | VERIFIED |
| 167 | Duncombe, 2024 p. 286 | VERIFIED |
| 168 | Netz, 2024 p. 308 | VERIFIED |
| 169 | Bett, 2024 p. 282 | VERIFIED |
| 173 | McKirahan, 2024 p. 119; BT 2024b pp. 213-215 | VERIFIED |
| 175 | BT 2024b pp. 218-219; Johansen, 2024 p. 181 | VERIFIED |
| 185 | BT 2024c p. 3; Duncombe, 2024 p. 306 | VERIFIED |
| 191 | BT 2024c pp. 1-3 | VERIFIED |

## 4. Coverage and Upstream Fidelity

Stage 1 records 29 of 29 units read: 7 front-matter units, the introduction, 19 chapters, the bibliography, and the index. The manuscript uses the preface and introduction and discusses all 19 chapters, and it cites the bibliography. Its reconstruction agrees with the central thesis that Stage 1 records for each chapter. The remaining front matter and the index do not need separate treatment. The three Aristotle chapters disagree in the manuscript as they do in the book, and the manuscript separates Epicurean and Stoic preconceptions.

INFERENCE: The manuscript follows Stage 3 wherever Stage 3 narrows Stage 2. It rejects mapping familiarity to oracy and definition to literacy (line 113), limits triadic classification by stated conditions (line 123), and presents refactoring as a proposal needing evidence (lines 115, 175). Contested readings are attributed to their authors, and Helmig's objections are retained.

Material reduced or dropped without introducing an error:
- Table 1 reduces Stage 3's twelve rows to nine. The removed rows concerned Stoic articulation, learning, and defining the central term. All three topics remain in the prose.
- McKirahan's own reading of Aristotle as empiricist (p. 120) is not stated explicitly. Line 59 says Johansen finds Aristotle neither rationalist nor empiricist. Adding McKirahan's label would show the disagreement more fully, but the omission does not misreport either author.
- Line 127 describes retained terms as a case in which "the operator alone could change that set". Stage 3, line 172, says retained terms would hold if the operator can change the tags or ranking rules and the users cannot set them alone. Stage 3, line 34, allows the power to be shared. The manuscript narrows this condition within a hypothetical example. I list this for Roger's sign-off rather than as an error.

## 5. Algorithmacy Lab Grounding Check

LAB: I read all five cited summary.json files and foundations/mind_and_world/FINDINGS.md from commit-pinned raw.githubusercontent.com URLs at 2e6ab157, together with the corresponding README files. I recomputed the values below. Most integrated-information figures are averages of E_pi_phi_s across the five mediator gates, as Stage 3 states; the manuscript does not need to repeat this for a general reader.

| Line | Claim | Pinned data | Result |
|---|---|---|---|
| 143 | Agreement 0.50 to 0.91; integration 0.00 to 0.16 to 0.10 (2026f) | Direct path: agreement 0.5000 to 0.9050; integration 0.0000, 0.1560 at tau 0.8, 0.0974 at tau 1 | VERIFIED |
| 143 | Two other paths end lower than they began (2026f) | 0.1414 to 0.0974; 0.1414 to 0.1074 | VERIFIED |
| 145 | 8.7 percent to 71.4 percent; each of three rules peaks at an intermediate setting (2026d) | XOR: 0.0867 at alpha 0.3, 0.7143 at alpha 0.4. Peaks: AND 0.2006 at 0.9, MAJ 0.4092 at 0.95, XOR 1.0 at 0.7 and 0.8 | VERIFIED |
| 147 | Disclosure model: agreement 0.77 to 0.91, integration 0.12 to 0.09; second case falls to 0.00 (2026b) | 0.7654 to 0.9050; 0.1183 to 0.0906; second regime 0.1183 to 0.0000 | VERIFIED |
| 149 | 24 models, correlation 0.16; no evidence that co-option widens the responsibility gap (2026a) | phi_s vs RGI Spearman 0.1562, Pearson 0.0491, n = 24. TRUE_MACRO strict vs RGI Spearman -0.1321 | VERIFIED |
| 149 | Higher error: average 0.12 to 0.09, one rule 0.09 to 0.25 (2026c) | 0.1183 to 0.0924; XOR 0.087 to 0.246 | VERIFIED |
| 151, 207 | Fixed vocabulary misses a shade; pointing works while the sample remains (2026e) | foundations/mind_and_world/FINDINGS.md, "Fineness of grain". This is a Lean development with no summary.json | VERIFIED |
| 175 | One model changes gradually, and one rule in another produces a sharp jump | 2026f and 2026d as above | VERIFIED |

The manuscript uses the main lab connections recorded in Stages 1 and 3. Unused items, such as essays, the Peirce and Hegel exegeses, and the Phaedrus card, are background leads, and omitting them leaves no gap. The disputed 35.9 percent figure mentioned in HANDOFF_03 is not used. Lines 141, 145, 151, and 191 state the limits of the models.

## 6. Theory Fidelity

| Requirement | Result |
|---|---|
| Three modes | Line 13 preserves all three definitions in people-as-subject form. "interpreting outcomes steadily" renders idempotent interpretation in plain language. |
| Three parallel conditions | Lines 15 and 131 name phenomenological, cognitive, and coordinative conditions. Line 15 marks any pairing of adjectives with conditions as interpretive. |
| Möbius form | Line 125 describes the Möbius arrangement and applies it as a comparison. Cooptation is treated as conditional (lines 127, 129, 181). See m4 for attribution. |
| Numeracy rather than Ong | Lines 109-111 follow the numeracy model, reject Ong's account of transitions, and limit what is borrowed from the two studies. |
| Algorithmacy distinct from legibility | Line 137 states "Algorithmacy is not legibility" and explains why publication of definitions is insufficient. |
| Phi | Line 141 defines Φ only as causal irreducibility. Later uses concern agreement, control, and responsibility within the models. |
| Consciousness or mind claims about AI | None. Line 15 reserves "concept" for the thoughts and meanings the contributors discuss, and line 173 says a classifier forms no concepts. |
| Anachronism | None found. Lines 3, 11, 115, 135, 155, 185, and 191 mark comparisons as Roger's own and deny that ancient authors anticipated algorithms. |

## 7. Adversarial Red-Team Review

### Steelman of the editors and contributors

Betegh and Tsouna assembled original studies of distinct ancient approaches and arranged them roughly chronologically to show how later authors responded to earlier ones, without claiming a linear history (pp. 1-2). Leaving "concept" open allowed contributors to distinguish mental items, incorporeal Stoic meanings, Platonic Forms, and shared mathematical practices without forcing them into one modern definition. Each contributor sets the scope of a specific inquiry, and several respond to other chapters. The editors also state that they wanted to assess ancient concerns on their own terms (p. 3) and to publish original studies rather than surveys (p. 14). On this defense, the limits that the review identifies are consequences of a deliberate editorial choice, and the review would be unfair if it judged the volume by questions about platforms that no contributor asked.

INFERENCE: The manuscript is generally fair. It gives the editors' reasons (lines 27, 95, 97), accepts their pluralism (lines 31, 101), keeps the contributors' hedges, and confines its own comparisons. The exception is the false criticism of the bibliography on line 99.

### Ranked objections

1. **The review falsely faults the book's bibliography.** A contributor could check line 99 and find all three Brandom works on printed p. 455. That would cast doubt on the other reported printing slips. Answer: apply M1.
2. **The comparison with platforms adds little to the historical study.** A historian could say that the second half uses the chapters as starting points for a separate theory, and that several comparisons are loose analogies, such as Euclidean pupils learning statements without proofs and a person repeating a platform definition (line 137). Answer: the review already limits its comparisons. It could add one or two sentences saying which specific conclusion about platform categories changed because of a chapter, beyond keeping three meanings of a label apart (lines 107, 173).
3. **The manuscript restates part of the editors' position as a tension.** Line 29 sees a tension between avoiding prejudgment and saying that most ancient philosophers appear to favor mental representations. The editors could reply that a descriptive survey of tendencies does not define the term for the contributors. The manuscript already records their hedge and the Stoic exception. Answer: no change required; Roger could add that the statement on p. 3 is a descriptive generalization.
4. **The definition of a mediated category may be too restrictive or circular.** Line 123 lists conditions for a category to belong to algorithmacy, but irreducibility itself appears only on line 121. A reader could ask how to test whether a given platform arrangement is irreducible. Answer: add that irreducibility would need a separate test, which line 179 partly supplies.
5. **The laboratory results are only loosely connected to the book.** The models contain no words or concepts, as line 141 acknowledges. Answer: the current scope statements are adequate. Shortening the lab section would reduce the distance, at the cost of losing reported null results.
6. **The review is long and largely reconstructive for Substack.** At 7,347 words before References, much of it summarizes chapters one after another. Answer: Roger can keep the full length to retain every chapter or shorten it. No venue limit was set.

## 8. Prose Hygiene and Substack Style

### 8.1 Prose Hygiene: 1 MINOR

- Em dashes: 0. En dashes: 0. The only dash character is the plain hyphen, used correctly in page ranges. No double hyphens or spaced hyphens used as dashes.
- Bold: only the **Keywords:** label on line 5.
- Title: "Ancient Greek Concepts Under Algorithmacy", no subtitle.
- Formulaic "not X, but Y": none. The uses of "rather than" state actual contrasts.
- Banned AI vocabulary: none found.
- The body consists of 72 paragraphs ranging from 15 to 115 words.

Exact output of python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT.md --inspect:

    {
      "length": 55017,
      "counts": {},
      "samples": {},
      "total_flagged": 0
    }

Clean hygiene is separate from the style assessment below.

### 8.2 Substack Style Match: 3 MINOR

I compared the manuscript with SUBSTACK_PROSE_MODEL.md, including Section 8, and with adaptationism-under-algorithmacy.md, causation-under-algorithmacy.md, epistemic-ecology-under-algorithmacy.md, and privacy-and-surveillance-under-algorithmacy.md.

Like those exemplars, it opens with the field's long-running question and then the platform situation, begins the introduction with a concrete case, writes in the first person singular, and ends on the scope of the work. Sentence length averages about 21.5 words.

- First/Second/Third chains: 0.
- Editorial "we": 0.
- Praise or grading adjectives about the source: 0 that rise to a finding. Line 101, "I find this variety more informative than a single editorial definition would have been", is a stated personal comparison and is followed by the cost.
- Process narration: none beyond the statement of the edition reviewed (line 11) and the allowed roadmap "Below, I reconstruct" (line 15).
- Imperative or staccato openings: 0.
- Negation setups: 0. Line 113 rejects a mapping that Stage 2 and the surrounding argument make relevant.
- Ending that grades the source: no.
- Nominal definitions: the three modes are defined once, with people as subjects (line 13).
- Front-loaded "Because" sentences over about 40 words: 0.
- Rhetorical questions: 0 in running prose. The right-hand column of Table 1 consists of proposed research questions, which is its stated purpose.

Restyling: the project contains no earlier full draft. Compared with Stages 1 through 3 and the outline, the manuscript retains the concessions, quotations, and central citations. All seven quotations are present, and the contested interpretations retain their qualifications.

Warburton explanation: Greek and technical terms such as nominal and real definition (line 41), preconception (line 65), and sayables (line 71) are explained where they first appear. The hypothetical marketplace is marked as hypothetical. The repeated treatment of McKirahan's distinction is noted in s1.

## 9. Mode Checks

- Coverage, assessment, comparative table, synthesis, and open questions are all present, as the brief requires for a book review.
- No venue length limit was specified. Anonymization does not apply to Substack.
- Reference style is APA 7, apart from m2.
- There were no coauthor or reviewer comments.
- The disclosure and placeholder are present on lines 193-195: "This review was drafted with AI assistance. [Roger to state his own review and changes]".

## 10. All Findings

### CRITICAL (0)

None.

### MAJOR (1)

**M1. Line 99. False claim about the shared bibliography.**
- Original: "The shared bibliography lists only one of the three works by Brandom that the chapters cite, omitting *Articulating Reasons* and *Tales of the Mighty Dead* (Bénatouïl, 2024, pp. 361-362; Betegh & Tsouna, 2024a, pp. 452-475; Laks, 2024, p. 16)."
- Evidence: printed p. 455 (PDF p. 477), confirmed on the rendered image, lists under Brandom, R. B.: (1994) *Making It Explicit*; (2000) *Articulating Reasons. An Introduction to Inferentialism*; and (2002) *Tales of the Mighty Deads: Historical Essays in the Metaphysics of Intentionality*. The incorrect claim also appears in 02_RESEARCH_SYNTHESIS.md, line 196. In the bibliography, the second and third Brandom entries begin with the year and do not repeat the author's name.
- Fix: delete that sentence and keep the other two verified slips. Bénatouïl, the edited volume, and Laks remain cited elsewhere, so parity is preserved.

### MINOR (6 content findings)

**m1. Line 55. Agreement attributed to McKirahan is not stated on the cited page.**
- Original: "McKirahan and Rapp agree that Aristotle had no single technical term for concept (McKirahan, 2024, p. 119; Rapp, 2024, p. 148)."
- Evidence: Rapp p. 148 says Aristotle does not have a single or technical term for what we would call a concept. McKirahan p. 119 says only that the vocabulary of concepts is barely present in Aristotle's logical works. I checked the rest of McKirahan's chapter for related wording and found no closer statement. The combined claim appears first in 02_RESEARCH_SYNTHESIS.md, line 23.
- Fix: replace the first two sentences with: "Rapp notes that Aristotle had no single technical term for concept, and McKirahan observes that the vocabulary of concepts is barely present in Aristotle's logical works (McKirahan, 2024, p. 119; Rapp, 2024, p. 148). McKirahan nevertheless asks whether those works contain an account of concepts." This keeps both citations and assigns each author only the statement on the cited page.

**m2. Lines 211, 215-227, 233-249, 253, 257, 261. Chapter entries use the book DOI although each chapter has its own DOI.**
- Original: each of the 20 chapter entries ends with "Cambridge University Press. https://doi.org/10.1017/9781009369596". For example, line 241: Laks, A. (2024). The emergence of the concept in early Greek philosophy. In G. Betegh & V. Tsouna (Eds.), *Conceptualising concepts in Greek philosophy* (pp. 16-34). Cambridge University Press. https://doi.org/10.1017/9781009369596
- Evidence: APA Style says that if a chapter has a DOI, the reference includes the chapter DOI. Crossref lists 20 such DOIs for the introduction and 19 chapters. The book DOI does resolve to the correct volume, so this does not mislead the reader about the work.
- Fix: for each chapter entry, replace the ending DOI with https://doi.org/10.1017/9781009369596 followed by the suffix listed in section 2.3. For line 241, use https://doi.org/10.1017/9781009369596.004. Keep the book DOI on line 213 for the whole volume.

**m3. Line 65. Ambiguous pronoun.**
- Original: "The editors argue that its content consists of the permanent properties of a kind of thing (Betegh & Tsouna, 2024b, pp. 212-214). They expressed preconceptions through different lists of properties, which they preferred to hierarchical definitions (Betegh & Tsouna, 2024b, pp. 214-215)."
- Evidence: p. 215 describes Epicurus and his followers as treating lists of permanent properties as their preferred alternatives to definitions. The nearest preceding subject is "The editors".
- Fix: "Epicurus and his followers expressed preconceptions through different lists of properties, which they preferred to hierarchical definitions (Betegh & Tsouna, 2024b, pp. 214-215)."

**m4. Line 125. Earlier sources for the Möbius description are not mentioned.**
- Original: "They describe an arrangement like a Möbius strip, with no separate inside and outside (Stark & Vanden Broeck, 2024, pp. 5, 16)."
- Evidence: Stark and Vanden Broeck cite Watkins & Stark (2018) on p. 5 and Stark & Pais (2020) and Watkins & Stark (2018) on p. 16 for this description. HANDOFF_03 asked Stage 4 to preserve that attribution.
- Fix: replace with "Drawing on earlier work, they describe an arrangement like a Möbius strip, with no separate inside and outside (Stark & Vanden Broeck, 2024, pp. 5, 16)." This keeps the current reference list unchanged.

**m5. Line 75. Overlap with a claim left unchecked upstream.**
- Original: "On Duncombe's reading, Sextus shows that such relative concepts cannot apply to anything, and Duncombe limits this conclusion to one strand of ancient thinking (Duncombe, 2024, pp. 305-306)."
- Evidence: the sentence accurately reports Duncombe, p. 306. It overlaps with C12.6, which Stage 2 did not check against Sextus. The attribution already makes clear whose interpretation it is.
- Fix: give the same pointer to the unchecked primary text in a single brief sentence inserted after the quoted sentence: "I take this reading of Sextus from Duncombe's chapter, without checking it against Sextus's own text." If Roger prefers to keep the paragraph shorter, he can accept the present wording, which already attributes the argument to Duncombe.

**m6. Line 133. Citation placed after the reviewer's own platform inference.**
- Original: "If the person does not say which comparison group to use, a platform may supply one, and a change in that group could change the meaning of the same rating (Duncombe, 2024, p. 286)."
- Evidence: Duncombe p. 286 defines constitutive relativity: a relative is constituted by its relation to an exclusive correlative. He does not discuss platforms. The paragraph frames itself as an application, but this citation can be read as Duncombe supporting the platform example.
- Fix: attach the citation to a statement of Duncombe's view and leave the platform inference uncited. Replace the first three sentences of line 133 with: "Duncombe's account of relatives helps explain what a person must specify under mediation. In his account, three ancient schools held that a relative is constituted by its relation to an exclusive correlative (Duncombe, 2024, p. 286). A request for a cheaper product or a more suitable candidate names a relative term. If the person does not say which comparison group to use, a platform may supply one, and a change in that group could change the meaning of the same rating."

### Hygiene findings (1)

**h1. Lines 29, 49, 73, 91, 135, 141, 169. Mixed British and American spelling.**
- Original: American forms "favor" (line 29), "criticizes" (line 49), and "behavior" (line 141); British forms "sceptic" (lines 73, 135, 169), "scepticism" (line 73), "sceptical" (line 91), and "Scepticism" (line 169).
- Fix: keep "sceptic's" unchanged inside the quotation on line 73. Outside quotations, use "skeptic" and "skeptical", or use British forms consistently throughout the author's own prose. Roger may instead retain the present wording, because "sceptic" is a common term of art for ancient scepticism; if so, no change is needed.

### Style findings (3)

**s1. Lines 107 and 173. Repeated explanation.**
- Original, line 173: "McKirahan separates a person's concept of something from the correct concept, which for Aristotle includes knowledge of its essence (McKirahan, 2024, p. 119). For a platform category, I would separate what a user takes the label to mean, the procedure by which the platform assigns it, and the question of whether the item was grouped correctly." Line 107 makes the same two points.
- Fix: replace the first three sentences of line 173 with: "A single platform label can make several different things look like one, and I use McKirahan's and Brown's distinctions to keep them apart (Brown, 2024, p. 101; McKirahan, 2024, p. 119). For a platform category, I would separate what a user takes the label to mean, the procedure by which the platform assigns it, and the question of whether the item was grouped correctly." Keep the rest of line 173.

**s2. Line 155. Repetitive introduction to the table.**
- Original: "Table 1 compares nine topics from representative accounts from the volume with the questions I ask under algorithmacy." and "Each row takes one topic, such as naming or definition, and states the question that arises for that topic when a platform sorts records."
- Fix: "Table 1 sets nine accounts from the volume beside the questions I ask about platform classification under algorithmacy." Delete the sentence beginning "Each row takes one topic". Keep the sentences stating that the right-hand column contains the author's inferences and that the rows do not attribute knowledge of algorithms to Greek authors.

**s3. Lines 81, 83, 85. Repeated summary closers in consecutive chapter paragraphs.**
- Original: line 81, "The chapter shows one school borrowing another's terminology while changing the grounds on which that terminology rested." Line 83, "Calling a conception common was itself a claim that schools disputed." Line 85, "His account concerns the intellect of an individual person."
- Fix: delete the closing sentence of line 83, because that paragraph already reports that rival schools accused one another of violating common conceptions. On line 81, rewrite the closing sentence with the author as its subject: "Bonazzi thus presents one school borrowing another's terminology while changing the grounds on which that terminology rested." Keep line 85, which adds the point that Alexander's account concerns an individual person's intellect.

## 11. Unverified Items

- Peters et al. (2006): full article not available; only the abstract was checked.
- The ancient primary texts underlying the chapters were not checked independently. The audit checked the manuscript against the contributors' chapters.
- Duncombe's reconstruction of Sextus (line 75, C12.6) was checked against Duncombe only.
- Rapp's unresolved cross-reference on p. 149, n. 1, remains unresolved and is absent from the manuscript.
- Hedrick's exact publication day: the page metadata gives July 23, 2025 only as the modification date.
- The intended Bekker numbers on Rapp p. 170 were checked against another citation within the same book (p. 159), not against an edition of Aristotle.
- No earlier full manuscript exists, so restyling could be compared only with the upstream stages and outline.

## 12. Items for Roger's Sign-Off

1. Replace the disclosure placeholder on line 195 with a statement of his own review and changes.
2. Decide whether line 147 should interpret zero integration as a possible exit from the triad.
3. Accept line 175, which treats refactoring as a proposal that needs evidence from people, alongside the different transitions in the lab models.
4. Confirm the mapping of adjectives to conditions on line 15, or leave it marked as an interpretive reading.
5. Confirm the narrower statement of retained terms on line 127, where the operator alone can change the set.
6. Accept Peters et al. (2006) as an abstract-only source.
7. Accept the present attribution on line 75 and the paraphrased Möbius description on line 125, or apply m4 and m5.
8. Decide whether to keep the full length of 7,347 words before References for Substack.

## Verdict

REVISE.
