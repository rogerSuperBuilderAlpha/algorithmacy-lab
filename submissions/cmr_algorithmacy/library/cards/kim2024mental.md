---
key: kim2024mental
apa: "Kim, B.-J., & Lee, J. (2024). The mental health implications of artificial intelligence adoption: The crucial role of self-efficacy. *Humanities and Social Sciences Communications*, 11(1), Article 1561. https://doi.org/10.1057/s41599-024-04018-w"
authors: "Kim, Byung-Jik; Lee, Julak"
year: 2024
title: "The mental health implications of artificial intelligence adoption: the crucial role of self-efficacy"
venue: "Humanities and Social Sciences Communications"
volume: "11"
issue: "1"
pages: "1561"
doi: "10.1057/s41599-024-04018-w"
url: ""
type: article
facets: [F2, F12]
claims: [c1, c6]
role: contrast
load: exists
read_depth: full_text
object_read: "version: publisher's version of record (open access, 15 pp., footer '(2024)11:1561'); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/kim2024mental/kim2024mental.pdf and .txt, fetched by S4 from nature.com (FETCH_LOG.tsv, route openalex_best_oa_pdf); sha256 f884f31f492294f3f44df6541de3dc4a98d927ec5cb882874864569424e03fa5; date read: 2026-12-18. Read: abstract, introduction, method and measures (pp. 6–7), results (pp. 8–9), discussion and limitations (pp. 9–12). Reference fields from crossref.json."
verified: corrected
verified_against: "kim2024mental.pdf (sha256-matched; PyMuPDF and pdftotext reading order, needed for the two-column layout), crossref.json and openalex.json; V5, 2026-12-18"
prior_cards: []
status: cited
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full (version of record). Page numbers are PDF pages of the article.

Kim and Lee test, in 416 South Korean employees surveyed in three waves five to six weeks apart,
whether organizational AI adoption raises burnout, through job stress, and whether self-efficacy in
AI learning weakens that path (pp. 1, 6). An online research firm recruited the sample; 803 took wave
1, 571 wave 2, 418 wave 3, and the 416 who completed all three form the sample (p. 6). AI adoption
(wave 1) is a five-item rating of how far the respondent's organization uses AI in HR, production,
marketing, strategy and finance systems (p. 7). Job stress (wave 2) uses six items adapted from earlier
scales; burnout (wave 3) uses six items from the Maslach Burnout Inventory (p. 7).

They find no direct effect of AI adoption on burnout (β = 0.010, n.s.); adoption raises job stress
(β = 0.286), job stress raises burnout (β = 0.568), and self-efficacy in AI learning weakens the
adoption–stress link (interaction β = −0.279) (pp. 8–9). They read this through the job demands–resources model and an appraisal account of stress
and recommend managing job stress and building AI-learning
self-efficacy (p. 1). They concede that the design is "fundamentally cross-sectional" and exposed to
common-method bias (p. 12).

## What the paper uses it for

- **c6 (existing accounts explain part of the asymmetry).** Contrast: this is the individual-difference
  rival. At the same level of organizational AI adoption, workers with higher AI-learning
  self-efficacy report less job stress. That predicts an asymmetry in strain without any reference to
  supervision or mode. SOURCE's mode account has to beat or absorb it.
- **c1 (the asymmetry exists).** Weak support at most. The study shows variance in the stress
  response to adoption, moderated by self-efficacy. Its exposure variable is how much the
  organization uses AI, not how much the worker uses it, so it does not show "comparable use volume,
  opposite strain".
- **Gap A.** It does not touch gap A: there is no individual use-volume measure and no checking
  measure, and the AI is not specifically generative.

## Loci

Matched against `kim2024mental.txt` (sha256 of the PDF above).

- "The results reveal that AI adoption does not directly influence employee burnout but exerts its impact through the mediating role of job stress." (p. 1, abstract)
- "Furthermore, self-efficacy in AI learning was found to moderate the relationship between AI adoption and job stress, with higher self-efficacy weakening the positive relationship." (p. 1, abstract)
- "The 416 participants (51.81% of the total) who filled out all three questionnaires comprised the study’s final sample (see Table 1)." (p. 6, 'Participants and procedure')
- "We used five items modified from scales established in earlier research to measure the level of AI adoption in an organization (Chen et al. 2023; Cheng et al. 2023; Pan et al. 2022)." (p. 7, 'Measures')
- "Hypothesis 1 was rejected since the partial mediation model revealed that AI adoption in an organization was not significantly related to burnout (β = 0.010, p > 0.05)." (p. 8, results)
- "First, although this study uses three-wave time-lagged data, it is fundamentally cross-sectional, which makes it difficult to draw any causality concerning AI adoption, job stress, and burnout." (p. 12, limitations)

(Ligatures "ﬁ"/"ﬂ" in the text layer are written out as "fi"/"fl" above.)

## Caution

- **SOURCE.md cites this work with wrong details (FACETS R2; DECISIONS §7, conflict 26).** SOURCE
  line 164 gives "Kim, B.-J., Park, J., & Lee, S. (2024) … *Humanities and Social Sciences
  Communications*, 11, 1058. https://doi.org/10.1057/s41599-024-03372-z", and the outline cites
  "Kim, Park, & Lee (2024)" (line 447). The article's byline and Crossref give two authors, Byung-Jik
  Kim and Julak Lee; the article number is 1561 (footer on every page; OpenAlex first_page 1561); the
  DOI is 10.1057/s41599-024-04018-w. FACETS R2 found that SOURCE's DOI resolves to an unrelated
  article; I did not re-resolve it. The title in SOURCE matches. The authors should correct the
  reference; SOURCE is not edited here.
- **What SOURCE uses it for.** SOURCE line 447 cites it for "self-efficacy moderation". The article
  supports that, for job stress, not burnout directly. SOURCE places it under the supervisory-mode
  burnout argument; the article measures neither supervision nor mode, nor generative AI.
- **An odd sentence.** A paragraph in the limitations and future-research part closes: "we conclude
  that AI adoption positively affects employee well-being" (p. 12), which contradicts the reported results. Do not quote it.
- **Strain study fields.** Design: three-wave time-lagged survey (self-described as fundamentally
  cross-sectional). Strain measure: six MBI items (α = 0.891), validated instrument, shortened. Use
  volume: not individual use; organizational AI adoption (five items, α = 0.949). Supervision or
  mode: not measured. Setting and sample: 416 employed adults in South Korean firms, online panel.
- **Dates.** Received 9 July 2024, accepted 28 October 2024 (p. 13); published 17 Nov 2024 (Crossref).

## Verification

2026-12-18, verifier V5 (Fable subagent). Verdict: **corrected**.

- **Bibliographic fields against the record (SOURCE.md is wrong):** authors Byung-Jik Kim and Julak
  Lee (Crossref, OpenAlex, byline); year 2024 (published 2024-11-17); title as in Crossref; *Humanities
  and Social Sciences Communications*; volume 11, issue 1 (Crossref); article 1561 (OpenAlex
  first_page; footer "(2024)11:1561" on every page); DOI 10.1057/s41599-024-04018-w. 9 fields checked;
  all match the card. SOURCE.md line 164 ("Kim, B.-J., Park, J., & Lee, S. … 11, 1058 …
  10.1057/s41599-024-03372-z") and line 447 ("Kim, Park, & Lee (2024)") are quoted correctly in the
  card's Caution. One correction to DECISIONS §7 conflict 26: it says SOURCE has a wrong *title* for
  this work, but SOURCE's title matches the record. Only the authors, article number and DOI are
  wrong. PDF sha256 matches.
- Loci: 6 of 6 occur verbatim. This was checked against the PDF in reading order (PyMuPDF and
  pdftotext), because the stored `.txt` interleaves the two columns. "cross-sectional" is broken
  across a line in the PDF ("cross-\nsectional").
- Numbers checked (12): 416, 803, 571, 418, 51.81%, five- and six-week intervals, β = 0.010, 0.286,
  0.568, −0.279, α = 0.891 (burnout), α = 0.949 (adoption); received 9 Jul 2024, accepted 28 Oct
  2024.
- **Changes:** (1) The APA string now carries the issue, "11(1)", to match the frontmatter.
  (2) The "odd sentence" does not end the discussion. It closes a paragraph in the
  limitations and future-research part (p. 12). Location corrected; the quotation is verbatim.
- Uses: c6 as the individual-difference rival and the limits on c1 are fair. `read_depth: full_text`
  is honest for the parts listed.
