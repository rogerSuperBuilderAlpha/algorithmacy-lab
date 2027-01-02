# Stage 6b Recheck: Woolf (2026) Review

- Target: pipeline/06_FINAL.md (e78ba480), matching the coordinator's hash prefix.
- Base: pipeline/04_MANUSCRIPT.md (87066e03). Previous audit: pipeline/05_AUDIT_AND_REDTEAM.md (03e3ffa7). Writer's handoff: pipeline/HANDOFF_06a.md (84954129). All confirmed.

## Verdict

**ACCEPT**: 0 CRITICAL, 0 MAJOR, 0 MINOR.

All four earlier findings are resolved. No required swaps remain.

## Diff

A direct comparison of 04_MANUSCRIPT.md and 06_FINAL.md shows exactly five changed lines: L23, L45, L71, L77 and L185. Both files have the same number of lines, and every other line is unchanged, matching the coordinator's list and HANDOFF_06a.md. Each of the five lines contains the exact revision specified in 05.

## Earlier Findings

| Finding | Lines | Status | Current text |
|---|---|---|---|
| m1 | L23, L185 | RESOLVED | L23: `(Cicero, 55 B.C.E./n.d., Book II, Section 36; Woolf, 2026, p. 12).` L185: `Cicero, M. T. (n.d.). *De oratore*. The Latin Library. https://www.thelatinlibrary.com/cicero/oratore2.shtml (Original work published 55 B.C.E.)` |
| m2 | L45 | RESOLVED | `For analogies, "their capacity to prove a hypothesis is negligible," and they instead "serve a principally heuristic function" (Woolf, 2026, p. 50).` |
| m3 | L71 | RESOLVED | `(Woolf, 2026, pp. 12, 65).` |
| m4 | L77 | RESOLVED | First sentence ends `(Cicero, 55 B.C.E./n.d., Book II, Section 36; Hegel, 1837; Reyna & Brainerd, 2023; Stark & Vanden Broeck, 2024; Woolf, 2026).` Second sentence ends `(Khong, 1992; Kleistra, 2025; MacMillan, 2008).` |

## Side Effects

- Cicero: The in-text citations at L23 and L77 use the same date and canonical locator, and both agree with the reference entry at L185. No occurrence of the old `(55 BCE)` or `55 BCE` form remains. The other mentions at L23 and L77 name Cicero in prose only. The Latin Library URL resolves, and *De Oratore* II.36 still reads "Historia vero testis temporum, lux veritatis, vita memoriae, magistra vitae, nuntia vetustatis, qua voce alia nisi oratoris immortalitati commendatur?" Woolf's p. 12 still gives "historia magistra vitae est". The capitalized title in prose and the sentence-case title in the reference list follow APA practice.
- L45: The revised sentence is grammatical. Woolf's own words on p. 50 are: "Analogies from history, like similes, build on metaphorical connections between discrete events; their capacity to prove a hypothesis is negligible. Rather, they are 'fuzzy' concepts and serve a principally heuristic function." The opening "For analogies" supplies the antecedent for "their" and "they". The view remains attributed to Woolf: both claims are direct quotations, the sentence ends with (Woolf, 2026, p. 50), and the two preceding sentences have Woolf as their subject. The sentence is slightly redundant because "For analogies" and "their" name the same subject, but it is clear in context. I count this as optional polish only, and the wording originated in my own 05 revision.
- L71: The Jordanova footnote on the gendering of *historia magistra* is on printed p. 12, and her bibliography entry is on printed p. 65. The sentence still reports History & Policy, Tosh, and Jordanova's *History in Practice* only as omissions.
- L77: Each sentence ends with its own citation cluster. The first cluster names the five works read in full: Cicero, Hegel, Reyna and Brainerd, Stark and Vanden Broeck, and Woolf. The second names Khong (1992), Kleistra (2025) and MacMillan (2008), the three corrected references. The eight works are each cited once in L77, and both clusters are in alphabetical order.

## Coverage and Lab Grounding

Coverage of Woolf's Introduction, Sections 1 through 14 and Conclusion is unchanged. The nine Algorithmacy Lab references and every passage reporting their results are unchanged from 04, which was checked against rogerSuperBuilderAlpha/algorithmacy-lab at commit 1e41b0c3. Those results are still described as in-silico analogies on small Boolean models, with no wave labels. Woolf's series editorship remains stated once, at L3. Numbered H2 headings remain, as permitted by STYLE_GUIDE.md L124.

## Theory

- L83 retains the December 19 definitions: oracy is "an ostensive, parochial, directly dyadic environment", literacy is "a symbolic, representational, moderated dyadic environment", and algorithmacy is "an opaque, cooptive, irreducible (fully mediated) triadic environment".
- The change between modes follows the numeracy model (Peters et al., 2006; Reyna & Brainerd, 2023). Ong is not cited.
- L7, L103, L135 and L137 keep algorithmacy distinct from legibility.
- L7, L83 and L91 carry the exact credit (Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018), with no pins on Stark & Pais or Watkins & Stark. All three works are in the references.
- L7 and L151 disclaim claims about artificial consciousness and organizational minds. Cooptation is framed as the author's proposal at L7, L83 and L113.

## Parity (28:28)

28 distinct works are cited in the text and 28 entries are in the reference list, with no mismatch in either direction. All citations remain parenthetical and at the end of their sentences. No reference entry uses "et al.". The references to Stark & Pais (2020) and Watkins & Stark (2018) are grouped under their first authors below.

| Reference line | Work | Citation count | Cited at |
|---|---|---|---|
| L163 | Adelman (2016) | 1 | L71 |
| L165 | Algorithmacy Lab (2026a) | 4 | L107, L137 |
| L167 | Algorithmacy Lab (2026b) | 5 | L105, L107, L137, L153 |
| L169 | Algorithmacy Lab (2026c) | 3 | L105, L107, L137 |
| L171 | Algorithmacy Lab (2026d) | 4 | L111, L149 |
| L173 | Algorithmacy Lab (2026e) | 6 | L103, L135, L137, L153 |
| L175 | Algorithmacy Lab (2026f) | 4 | L109, L141, L153 |
| L177 | Algorithmacy Lab (2026g) | 1 | L101 |
| L179 | Algorithmacy Lab (2026h) | 4 | L101, L133, L141 |
| L181 | Algorithmacy Lab (2026i) | 5 | L115, L139 |
| L183 | Berridge (2008) | 1 | L73 |
| L185 | Cicero (n.d.) | 2 | L23, L77 |
| L187 | Green (2016) | 1 | L73 |
| L189 | Hegel (1837) | 2 | L59, L77 |
| L191 | Jervis (1976) | 1 | L57 |
| L193 | Khong (1992) | 2 | L65, L77 |
| L195 | Khong (2022) | 5 | L67, L69, L113, L143 |
| L197 | Kleistra (2025) | 4 | L57, L77, L143 |
| L199 | Kuukkanen (2015) | 3 | L69, L113 |
| L201 | MacMillan (2008) | 4 | L41, L77, L113, L139 |
| L203 | Maini (2020) | 3 | L75, L93, L135 |
| L205 | Peters (2006) | 6 | L5, L85, L87, L139, L143 |
| L207 | Reyna (2023) | 10 | L5, L77, L85, L87, L101, L133, L139, L141, L143 |
| L209 | Stark (2020) | 3 | L7, L83, L91 |
| L211 | Stark (2024) | 6 | L7, L77, L83, L91, L137, L155 |
| L213 | Turchin (2003) | 3 | L75, L93, L135 |
| L215 | Watkins (2018) | 3 | L7, L83, L91 |
| L217 | Woolf (2026) | 84 | L3 through L155 |

## Quotations (45)

All 45 double-quoted spans remain, with the same pins. Forty-four are identical to 04. Q37 at L45 now begins with Woolf's word "their" and adds the comma required before the closing quotation mark, as specified in 05. Printed page = PDF page - 6 at every numbered page marker. VERIFIED below: 45. SOFTENED: 0. WRONG: 0. NOT CHECKED: 0. Access: full text of Woolf in local source/, plus the Latin Library for Cicero.

| # | Line | Quotation | Pin | Printed page found | Status |
|---|---|---|---|---|---|
| Q1 | L11 | "More people probably assume that the past holds potential less..." | Woolf, 2026, p. 1 | 1 | VERIFIED |
| Q2 | L11 | "Over the last two centuries, 'history' has become a profession..." | Woolf, 2026, p. 2 | 2 | VERIFIED |
| Q3 | L11 | "Consequently, the notion of learning specific practical or eve..." | Woolf, 2026, p. 2 | 2 | VERIFIED |
| Q4 | L13 | "there is a wide gap between offering 'no' lessons whatsoever a..." | Woolf, 2026, p. 4 | 4 | VERIFIED |
| Q5 | L15 | "the discursive result of historiographic research as construct..." | Woolf, 2026, p. 6 | 6 | VERIFIED |
| Q6 | L15 | "Through much of recorded history, the past has held extraordin..." | Woolf, 2026, pp. 6-7 | 6 | VERIFIED |
| Q7 | L19 | "the idea of historia as a storehouse of examples typifies Roma..." | Woolf, 2026, p. 7 | 7 | VERIFIED |
| Q8 | L19 | "Thucydides never actually describes history as 'philosophy tea..." | Woolf, 2026, p. 8 | 8 | VERIFIED |
| Q9 | L21 | "generating rather than merely illustrating concepts" | Woolf, 2026, p. 9 | 9 | VERIFIED |
| Q10 | L21 | "lessons are less to be found in history than bestowed on it th..." | Woolf, 2026, p. 11 | 11 | VERIFIED |
| Q11 | L23 | "Cicero's formulation was distinctive, but the ideas behind it ..." | Woolf, 2026, p. 12 | 12 | VERIFIED |
| Q12 | L23 | "est" | Cicero, 55 B.C.E./n.d., Book II, Section 36; Woolf, 2026, p. 12 | 12; Latin Library II.36 | VERIFIED |
| Q13 | L23 | "est" | Cicero, 55 B.C.E./n.d., Book II, Section 36; Woolf, 2026, p. 12 | 12; Latin Library II.36 | VERIFIED |
| Q14 | L23 | "magistra vitae" | Cicero, 55 B.C.E./n.d., Book II, Section 36; Woolf, 2026, p. 12 | 12; Latin Library II.36 | VERIFIED |
| Q15 | L25 | "the antithesis, or nearly, of historia magistra vitae" | Woolf, 2026, p. 13 | 13 | VERIFIED |
| Q16 | L25 | "the belief in history as both a source of and an instructor in..." | Woolf, 2026, pp. 14-16 | 14 | VERIFIED |
| Q17 | L25 | "they typically turn on the commonality and unchangeability of ..." | Woolf, 2026, p. 18 | 18 | VERIFIED |
| Q18 | L27 | "The position of the Enlightenment as to history's didactic val..." | Woolf, 2026, pp. 20-21 | 20 | VERIFIED |
| Q19 | L27 | "The change was by no means abrupt and never complete" | Woolf, 2026, p. 21 | 21 | VERIFIED |
| Q20 | L27 | "historicism stressed the 'unique' qualities of individual hist..." | Woolf, 2026, p. 22 | 22 | VERIFIED |
| Q21 | L31 | "In this manner, Laonikos exposes the danger of assigning predi..." | Woolf, 2026, pp. 23-24 | 23 | VERIFIED |
| Q22 | L31 | "each of which represents a constraint on the potential to lear..." | Woolf, 2026, p. 25 | 25 | VERIFIED |
| Q23 | L33 | "Yet solutions from the past are rarely scalable" | Woolf, 2026, p. 27 | 27 | VERIFIED |
| Q24 | L33 | "none fully forecloses its possibility" | Woolf, 2026, p. 28 | 28 | VERIFIED |
| Q25 | L35 | "Yet in practice, analogies and comparisons are inescapable for..." | Woolf, 2026, p. 31 | 31 | VERIFIED |
| Q26 | L35 | "It is reasonable to suggest that analogies are neither good no..." | Woolf, 2026, p. 32 | 32 | VERIFIED |
| Q27 | L37 | "the classical magistra vitae evolved into an ancilla vitae, an..." | Woolf, 2026, p. 33 | 33 | VERIFIED |
| Q28 | L37 | "a self-defeating argument since by using historical examples t..." | Woolf, 2026, pp. 33-34 | 34 | VERIFIED |
| Q29 | L39 | "Another word for that practical past might simply be 'experien..." | Woolf, 2026, p. 36 | 36 | VERIFIED |
| Q30 | L41 | "confining those analogies to a narrow set drawn exclusively fr..." | Woolf, 2026, p. 37 | 37 | VERIFIED |
| Q31 | L41 | "the Bolingbrokean preference for recent history far too closely" | Woolf, 2026, p. 37 | 37 | VERIFIED |
| Q32 | L41 | "normalizing or defanging the new, and anaesthetizing its shock" | MacMillan, 2008; Woolf, 2026, pp. 39-40 | 39 | VERIFIED |
| Q33 | L43 | "The verb 'can' also imposes limitations by virtue of requiring..." | Woolf, 2026, p. 42 | 42 | VERIFIED |
| Q34 | L43 | "lessons are subjective reactions to an event and are never imm..." | Woolf, 2026, p. 46 | 46 | VERIFIED |
| Q35 | L43 | "locations and social settings wherein we are able to learn abo..." | Woolf, 2026, pp. 47-48 | 48 | VERIFIED |
| Q36 | L45 | "contiguity in time between events in a series" | Woolf, 2026, p. 51 | 51 | VERIFIED |
| Q37 | L45 | "their capacity to prove a hypothesis is negligible," | Woolf, 2026, p. 50 | 50 | VERIFIED |
| Q38 | L45 | "serve a principally heuristic function" | Woolf, 2026, p. 50 | 50 | VERIFIED |
| Q39 | L47 | "These systems are dynamic: but again, they forecast rather tha..." | Woolf, 2026, pp. 52-53 | 53 | VERIFIED |
| Q40 | L47 | "Ultimately, whether to derive lessons from the past is not a y..." | Woolf, 2026, p. 55 | 55 | VERIFIED |
| Q41 | L47 | "The past can be a valuable resource, but the raw material it y..." | Woolf, 2026, p. 55 | 55 | VERIFIED |
| Q42 | L53 | "However, this now seems to me something of a false distinction..." | Woolf, 2026, p. 41 | 41 | VERIFIED |
| Q43 | L55 | "our third-hand comprehension of a historian's account" | Woolf, 2026, p. 35 | 35 | VERIFIED |
| Q44 | L59 | "pushes hard against just such presumptions" | Woolf, 2026, pp. 42-45 | 45 | VERIFIED |
| Q45 | L89 | "The memory of disaster survives in the minds of witnesses, but..." | Woolf, 2026, p. 47 | 47 | VERIFIED |

## Hygiene (Separate)

- Em dashes: 0. En dashes: 0.
- Body bold: 0.
- `python3 /home/box/writing-shared/clean_prose.py pipeline/06_FINAL.md --inspect`: 0 flagged items.
- score_review.py reports 0 formulaic "not X, but Y" constructions and 0 spaced hyphens used as dashes. The title has no subtitle.

## Style (Separate)

- score_review.py: 6,685 body words (band 6,190 to 7,171), up from 6,663.
- Authorial "I": 1.94 per 1,000 words (band 0.14 to 2.75), previously 1.95.
- Average sentence: 26.5 words. Average paragraph: 103.5 words. Headings: 10. All metrics remain in band, with a band score of 100.0%.
- The changed passages add no praise or grading language, process narration, ordinal chains, editorial "we", negation setups or access jargon. The minor awkwardness at L45 is noted above and is not a defect.
- No concessions, citations, quotations or substantive content were dropped.
- The score_review figure-caption check still fails because there are no Figure 1-3 or Table 1 captions. This known failure was already present in 04. This review has no figures, so it is not a defect.

## Disclosure

L159 is byte-identical to the disclosure paragraph in /workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md: 312 bytes, SHA-256 prefix 619be834. It sits directly under the Disclosure heading, with no AI-assistance prefix.

## Sign-Off Items for Roger (Not Defects)

1. Approve the disclosure statement before publishing.
2. Confirm the decision to publish without figures, or add any figures in the final pass.
3. Confirm retention of the numbered H2 headings, which the writer kept under the permitted rule.
4. Confirm the cooptation framing.
5. Confirm the scope note on secondary sources at L77.

## Optional Wording (Not Required)

- L45, current: `For analogies, "their capacity to prove a hypothesis is negligible," and they instead "serve a principally heuristic function" (Woolf, 2026, p. 50).`
- L45, optional smoother form: `In discussing analogies, Woolf observes that "their capacity to prove a hypothesis is negligible," and that they instead "serve a principally heuristic function" (Woolf, 2026, p. 50).`

## Unverified Items

As in 05, the secondary works used through abstracts or publisher synopses were not read in full. L77 states that limit. The lab files were not reread in this recheck because every lab passage is unchanged.
