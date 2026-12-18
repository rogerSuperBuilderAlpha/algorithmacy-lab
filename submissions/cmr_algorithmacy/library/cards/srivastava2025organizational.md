---
key: srivastava2025organizational
apa: "Srivastava, A., Ayyalasomayajula, S., Bao, C., Ayabakan, S., & Delen, D. (2025). An organizational routines theory of employee well-being: Explaining the love-hate relationship between electronic health records and clinicians. *Journal of the Association for Information Systems*, *26*(3), 589–632. https://doi.org/10.17705/1jais.00940"
authors: "Srivastava, Ankita; Ayyalasomayajula, Surya; Bao, Chenzhang; Ayabakan, Sezgin; Delen, Dursun"
year: 2025
title: "An Organizational Routines Theory of Employee Well-Being: Explaining the Love-Hate Relationship Between Electronic Health Records and Clinicians"
venue: "Journal of the Association for Information Systems"
volume: "26"
issue: "3"
pages: "589–632"
doi: "10.17705/1jais.00940"
url: "https://aisel.aisnet.org/jais/vol26/iss3/9"
type: article
facets: [F6, F13]
claims: [c8, c12]
role: support
load: exists
read_depth: partial
object_read: "version: Consensus full-text Markdown of the AIS eLibrary copy, record w:5c1ec022-a568-400c-8e26-ceb6932521bb (21,926 words; 220,999 characters), all six parts read on 2026-12-18; parts 1–3 (chars 0–118,915: front matter to Section 7, Acknowledgments, start of Appendix B) saved before W3 started at ~/iit-playground/cmr_algorithmacy_local/pdfs/srivastava2025organizational/srivastava2025organizational_consensus_part1.md, _part2.md, _part3.md (sha256 59c55ef10c54fb7d56b6356fd1c5b14ca72fd59e3d09caba38194cd671ba320e, fda8c1285b38f5e565e9437d3ca4222a5ef61684e56c1fb396525c2f4255c1f6, c6649bc3ec3a66ea4a74fe1b5fcec0b21a1a79c1b5f0b222b71f252ab6fd6d22); parts 4–6 (Appendices B–F, author biographies) read by W3 through the Consensus cursor on 2026-12-18 and not saved. The Consensus copy has no reference list and no page numbers; locators are section numbers."
verified: corrected
verified_against: "Consensus record w:5c1ec022-a568-400c-8e26-ceb6932521bb re-queried live via get_full_text (passage mode) 2026-12-18; saved parts 1–3 (sha256 rehashed, match); Crossref record"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read as the Consensus Markdown of the published article: all body sections and appendices. The
reference list is absent from that copy and page numbers are lost.

Srivastava and colleagues study clinician burnout through 55,441 Glassdoor reviews by clinicians
(3% physicians, 60% nurses, 37% other clinicians), 2012–2020 (Section 1). Topic mining showed that
clinicians wrote more about routine operations (staffing, workflow, efficiency, coordination) than
about IT or EHRs (Sections 3.4–3.5). From this they build a midrange "routines theory of employee
well-being" (RTW) on organizational routines theory (Feldman & Pentland, 2003) and application
integration theory (Angst et al.): burnout may come less from EHRs as such than from their failure to
streamline routines (Section 3.5). They test it with hospital-level measures of integration, built
from vendor single-sourcing of workflow applications (WI) and documentation applications (DI), and
find that WI raises clinician sentiment toward routines while DI has no significant effect; work-life
balance amplifies the effects and a high patient-to-nurse ratio weakens them (Sections 4–5). Their
practical message: administrators should integrate diverse applications, foster work-life balance and
keep staffing adequate (Section 5), and integration does not substitute for staff (Section 6).

The dependent variable is not a burnout scale. It is an aspect-based sentiment score (SentiWordNet)
for routine-related sentences in each review, divided by word count (Section 4.3). The authors say
they did not use validated instruments such as the MBI or Mini-Z (Section 5) and treat review
sentiment as a proxy for the performative side of routines (Section 5).

**The lead's three questions (coordination-theory neighbour).**
- *Cites Okhuysen & Bechky (2009) or relational coordination?* **Not in the text read.** Neither
  Okhuysen, Bechky, Gittell nor "relational coordination" occurs in the body or appendices. The source
  theories are organizational routines theory, application integration theory and technostress theory
  (Section 6, Table 7). The reference list was not available to check.
- *Names worker strain?* **Yes.** Clinician burnout is the stated problem (Abstract; Section 1), and a
  footnote defines strain as burnout, job dissatisfaction, exhaustion, turnover intention and cognitive
  load, citing Ayyagari et al. (2011) (footnote 1, marked in Section 2.1 at "Burnout"; the Consensus copy prints the note's text inside Section 1). The measured outcome is review sentiment, not
  strain.
- *Derives levers?* **Yes**, at the organization level, from routines theory: integrate workflow
  applications (single-sourcing), support work-life balance, keep staffing adequate (Sections 5–6).

**Strain-study record.** Design: observational panel of online reviews, hospital and time fixed
effects. Strain measure: none validated; sentiment toward routines as a proxy for well-being. Use
volume: not measured (integration is a hospital-level configuration). Supervision or checking: not
measured. Setting and sample: U.S. hospitals, 55,441 clinician reviews, 2012–2020; EHRs, not AI.

## What the paper uses it for

- **c8 (coordination and work-design theory supply levers).** Support by analogy. A peer-reviewed IS
  paper derives organization-level levers against clinician burnout from routines, one of Okhuysen and
  Bechky's coordination mechanisms, for an earlier technology. It shows the move gap D proposes has a
  precedent, through routines theory rather than through the integrating conditions.
- **c12 (the gap).** Nearest-neighbour theory. It narrows gap D: the "routines explain technology
  strain, so fix the routines" argument is in print for EHRs. Gap D must say what differs for
  generative AI (the output to be checked is the worker's own product; colleagues depend on it) and
  must name Okhuysen & Bechky's conditions as source to stay apart from this paper. The use stretches
  the source if the manuscript says the paper measured burnout: it measured review sentiment.

## Loci

Matched against the Consensus Markdown (object_read), parts 1–3 as saved. Section numbers are the
article's. Verifier V3 re-obtained the Consensus record (w:5c1ec022-a568-400c-8e26-ceb6932521bb,
DOI 10.17705/1jais.00940) through get_full_text passage queries on 2026-12-18: the Abstract and both
Section 5 quotations were returned live and match; the Section 3.5, 4.3 and 6 quotations were not
returned by the passage search and are checked against the saved parts only (they match there after
whitespace normalisation).

- Abstract: "We study the problem of clinician well-being, through the lens of burnout, using an alternate source of data-a large, unstructured, publicly available dataset comprising 55,441 reviews written by clinicians on Glassdoor.com from 2012 to 2020."
- Section 3.5: "Thus, we posit that clinician burnout may not be directly caused by EHRs per se but may rather be due to their inability to improve hospital routines and streamline workflows, leading to stress and burnout among clinicians."
- Section 4.3: "Our dependent variable is the sentiment of individual clinician reviews, calculated using a modified version of aspect-based sentiment analysis (ABSA) (Chang et al., 2022; Tao & Fang, 2020)."
- Section 5: "While several survey-based studies have measured clinician burnout using popular and validated instruments (such as Maslach burnout inventory, NASA-task load index, and American Medical Association's Mini Z wellbeing surveys), we took a different approach."
- Section 5: "our findings underscore the need for healthcare administrators to make strategic decisions, such as integrating diverse applications, fostering work-life balance, and maintaining appropriate staffing levels, that enhance hospital routines and, in turn, improve clinician well-being."
- Section 6: "Given the growing adoption of AI applications in healthcare, we anticipate a revival in technostress as well as burnout among IT users."

## Caution

- **Copy.** The Consensus Markdown collapses double spaces and loses the reference list, page numbers
  and some table layout. Quotations above were matched after normalising whitespace; check them
  against the AIS eLibrary copy (address in the copy's front matter; access not tested) before use.
- **Reference list unread.** "Does not cite Okhuysen & Bechky or Gittell" holds for the body and
  appendices only. Crossref holds no reference list for this DOI (reference-count 0).
- **Outcome.** The "well-being" in the title is sentiment toward routines in public reviews, with the
  usual limits of self-selected online reviews; no clinician was surveyed.
- **Not AI.** The technology is EHR application integration. The authors mention AI only as a future
  concern (Sections 1, 6, 7).
- **D3b's description** ("routines, a coordination mechanism, explain clinician well-being under
  another technology") fits what I read.

## Verification

- 2026-12-18, verifier V3 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Re-obtained: the brief asked for a fresh Consensus read. V3 ran two get_full_text passage queries on
  DOI 10.17705/1jais.00940. The Abstract quotation and both Section 5 quotations came back live and
  match the card verbatim (Consensus's double spaces aside). The Section 3.5, 4.3 and 6 quotations were
  not surfaced by the passage search; they match the saved parts 1–3 (sha256 of all three rehashed and
  equal to object_read), which the live passages show to be the same text. Marked so in Loci.
- Checked: 6 of 6 quotations (3 live, 3 saved copy only); 8 numbers (55,441; 2012–2020; 3%/60%/37%;
  vol 26, issue 3, pp. 589–632); 8 bibliographic fields against Crossref. Okhuysen, Bechky, Gittell and
  "relational coordination" are absent from the saved body (grep); Crossref holds no reference list.
- Changed: (1) the strain footnote is marked in Section 2.1 at "Burnout", not in Section 1; locator
  fixed. (2) Topic-mining finding located in Sections 3.4–3.5, not 3.5 alone. (3) Loci note on which
  quotations were re-checked live.
