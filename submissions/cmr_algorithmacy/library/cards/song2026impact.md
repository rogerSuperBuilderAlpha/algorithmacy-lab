---
key: song2026impact
apa: "Song, F., Agarwal, A., & Wen, W. (2026). The impact of generative AI on collaborative open-source software development: Evidence from GitHub Copilot. *Information Systems Research*. Advance online publication. https://doi.org/10.1287/isre.2024.1361"
authors: "Song, Fangchen; Agarwal, Ashish; Wen, Wen"
year: 2026
title: "The Impact of Generative AI on Collaborative Open-Source Software Development: Evidence from GitHub Copilot"
venue: "Information Systems Research"
volume: ""
issue: ""
pages: ""
doi: "10.1287/isre.2024.1361"
url: "https://arxiv.org/abs/2410.02091"
type: article
facets: [F4, F5]
claims: [c10]
role: data
load: exists
read_depth: partial
object_read: "version: arXiv preprint 2410.02091 headed 'Forthcoming in Information Systems Research' (85 pp.), not the INFORMS version of record; place: ~/iit-playground/cmr_algorithmacy_local/pdfs/song2026impact/song2026impact.pdf and .txt, fetched by S4 from https://arxiv.org/pdf/2410.02091 (FETCH_LOG.tsv, route openalex_best_oa_pdf); sha256 15a2ddc0f03808d72c9533193c9a49c7ffb4f58f77f1311b8954b0584c270904; date read: 2026-12-18. Parts read: abstract, introduction (pp. 1–4), section 3.2 on coordination time (p. 10), data and measures (pp. 15–17) [page numbers corrected by V5 to the printed numbers; the writer had given PDF pages for these three]; text layer searched for burnout, stress, strain, well-being, fatigue and workload. Results tables and robustness sections not read. Reference fields from crossref.json."
verified: corrected
verified_against: "song2026impact.pdf (sha256-matched; page text and printed footers) and crossref.json; V5, 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in part, as the arXiv preprint marked forthcoming in ISR; page numbers are the preprint's printed page numbers (printed page = PDF page − 1; the abstract is on the unnumbered title page).

Song, Agarwal and Wen study what GitHub Copilot does to collaborative open-source development. They
combine GitHub's proprietary Copilot usage data with public project data and compare projects whose
developers used Copilot and a supported IDE (5,687 treated projects) with projects on unsupported IDEs
that did not use Copilot (3,557 controls), with staggered adoption timing (pp. 16–17). They report that Copilot use raises
project-level code contributions by 5.9%, developer coding participation by 3.4% and individual
contributions by 2.1%, and is associated with an 8% increase in coordination time and more code
discussion; the net effect on timely merged contributions stays positive (abstract). Peripheral developers
gain less in contributions and see larger rises in coordination time than core developers (abstract).

"Coordination time" is a project-month measure: the average time from a pull request's submission to
its acceptance, averaged per project-month (p. 17). It is elapsed time to merge, not hours that developers spend coordinating. The
paper has no strain measure: the text layer has no hits for burnout, stress, strain, well-being,
fatigue or workload in its own analysis.

## What the paper uses it for

- **c10 (coordinated work is triadic).** Data, at a stretch. It shows that a generative-AI tool used
  by individuals changes the coordination load among people working on a shared product: more
  contributions arrive and more discussion is needed to integrate them. That supports gap D's framing
  that AI adds coordination work among people. It does not show strain, and its coordination measure
  is merge latency, so the D stakes figure "+8% coordination time" must not be read as 8% more
  working time.
- **Gap D (seriousness).** Peer-reviewed evidence, from a large observational panel, that
  generative AI shifts cost from production to integration among people. Not evidence about workers'
  exhaustion. The version-of-record abstract (Crossref) also draws a managerial lesson: organizations
  should complement AI adoption with governance structures and coordination processes that ease code
  integration. That is a coordination lever aimed at throughput, not strain, so it does not touch
  gap D's strain clause.

## Loci

Matched against `song2026impact.txt` (arXiv preprint; sha256 above).

- "we find that Copilot use increases project-level code contributions by 5.9%." (abstract, unnumbered title page)
- "However, Copilot use is also associated with an 8% increase in coordination time and more code discussions." (abstract, unnumbered title page)
- "In this study, we focus on coordination time, defined as time spent discussing code to align efforts and resolve conflicts among developers so that individual contributions can be effectively integrated into the existing codebase" (p. 10, section 3.2; four citations follow in the sentence)
- "by measuring the duration between the submission and acceptance of each PR." (p. 17, section 5.1)
- "In total, our sample includes 5,687 projects in the treatment group and 3,557 projects in the control group." (p. 16, section 4)

## Caution

- **Version.** The preprint says "Forthcoming in Information Systems Research". Crossref gives the
  journal article online 2026-09-24 with no volume or pages, and its Crossref abstract words the
  coordination result as an "increase in time to coordinate, review and integrate code", without the
  8% figure. Check figures and wording against the INFORMS version before quoting.
- **Definition gap.** The conceptual definition (time spent discussing code, p. 10) and the measure
  (time from PR submission to acceptance, p. 17) differ. Elapsed time to merge includes waiting.
- **Setting.** Open-source volunteers, not employed knowledge workers inside one organization;
  project-level data, no individual outcomes.
- **Strain study fields.** Design: observational panel, staggered treatment against controls. Strain
  measure: none. Use volume: treatment is Copilot use in a project (proportion of developers using it
  enters the treatment definition, p. 16). Supervision or checking: not measured; code review appears
  only inside merge time. Sample: 9,244 GitHub projects (5,687 + 3,557, p. 16).
- **DECISIONS** listed depth partial via six Consensus passages and no copy; an open copy now exists.

## Verification

2026-12-18, verifier V5 (Fable subagent). Verdict: **corrected**.

- Bibliographic fields checked (7): authors, title, *Information Systems Research*, no volume, issue
  or pages (Crossref, published online 2026-09-24), year 2026, DOI, arXiv URL. PDF sha256 matches;
  85 pp.
- **Definition of coordination time:** checked. Section 3.2 defines it conceptually as "time spent
  discussing code to align efforts and resolve conflicts among developers so that individual
  contributions can be effectively integrated into the existing codebase". Section 5.1 measures it
  as "the duration between the submission and acceptance of each PR", averaged per project per
  month. The card's reading (elapsed time to merge, not developer hours; the definition and the
  measure differ) is correct. I completed the truncated quotation to the end of the clause.
- Loci: 5 of 5 occur verbatim. Numbers checked (7): 5.9%, 3.4%, 2.1%, 8%, 5,687, 3,557, 9,244 (sum). A
  search for burnout, stress, strain, well-being, fatigue and workload finds only substrings such
  as "constraint"; none is in the paper's own analysis.
- **Changes:** (1) The page locators mixed PDF pages with printed pages. Printed page = PDF page − 1,
  and the abstract is on an unnumbered title page. Fixed to printed numbers throughout: section 3.2
  is p. 10 (was 11), the measure p. 17 (was 18), the sample p. 16 (was 17), data and measures
  pp. 15–17 (was 17–19); abstract locators now read "abstract". (2) Treatment definition: treated
  projects had developers who used Copilot *and* a supported IDE; controls used unsupported IDEs
  and not Copilot (p. 16). Wording fixed. (3) The quotation from section 3.2 was completed.
- Uses: c10 is labelled "at a stretch", and the warning against reading +8% as working time is
  right. `read_depth: partial` is honest.
