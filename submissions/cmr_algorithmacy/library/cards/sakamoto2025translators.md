---
key: sakamoto2025translators
apa: "Sakamoto, A., Van Laar, D., Moorkens, J., & do Carmo, F. (2025). *Translators' work-related quality of life survey report 2025*. Kansai University, University of Portsmouth, Dublin City University, University of Surrey, with the Institute of Translation and Interpreting. https://www.iti.org.uk/resource/twrqol-iti-final-report.html"
authors: "Sakamoto, Akiko; Van Laar, Darren; Moorkens, Joss; do Carmo, Félix"
year: 2025
title: "Translators' Work-Related Quality of Life Survey Report 2025"
venue: "Institute of Translation and Interpreting (ITI)"
volume: ""
issue: ""
pages: "28"
doi: ""
url: "https://www.iti.org.uk/resource/twrqol-iti-final-report.html"
type: report
facets: [F13, F1]
claims: [c3, c4]
role: data
load: exists
read_depth: full_text
object_read: "version: the report PDF dated November 2025 (28 pp.; PDF created 2026-01-04); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/sakamoto2025translators/sakamoto2025translators.pdf and .txt, from https://www.iti.org.uk/asset/099555C6-D927-4380-B517DD0B844D2B13 (redirects to …/T-WRQoL-ITI-Final-Report.pdf; provenance.txt); sha256 6aedd6255f9c5245707cd6a18bccca83e2d2c8736443b9819fd53ef267c80150; date read: 2026-12-18. Read in full except the appendices; the landing-page URL is the one DECISIONS records and was not opened by me."
verified: corrected
verified_against: "sakamoto2025translators.pdf (sha256-matched; PyMuPDF page text with printed footers); V5, 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full (report body). Page numbers are the report's printed page numbers (PDF page minus one).

Sakamoto, Van Laar, Moorkens and do Carmo surveyed members of the UK Institute of Translation and
Interpreting between 15 August and 16 September 2024; after removing in-house translators and
non-members, 381 freelance responses remain (p. 5). Sixty five-point Likert items measure work-related
quality of life (T-WRQoL, an adaptation of the WRQoL scale, six factors including a four-item "Stress
at Work" factor), translator satisfaction (T-SAT) and attitudes to machine translation post-editing
(MTPE) (pp. 5, 11–13). Analysis is t-tests, ANOVA and Pearson correlations (p. 5, note 4).

The share of a translator's work that is post-editing averages 23.5%; 33% do none (p. 17). More MTPE
goes with more positive views of translation technology and of machine translation, and with lower
job fit, work-provider engagement, control at work, overall T-WRQoL, professional network, general
wellbeing and perceived fairness of pay (pp. 19–20). The authors read this as translators feeling
overqualified, excluded from decisions and disconnected from peers as MTPE grows (p. 20). Stress at
Work is not among the factors associated with MTPE share in either list (pp. 19–20). Compared with UK
academics, translators report less stress at work and less control at work (p. 12).

## What the paper uses it for

- **c3 (checking AI output is labour).** Data from a profession where checking machine output is now
  a measured share of work. The burden shows up as loss of control, fit and wellbeing, not as stress.
- **c4 (human factors knew; what transfers).** Data for F13: an earlier profession that moved from
  producing to checking machine output. Its finding cuts two ways. Post-editing share relates to
  lower wellbeing and control, which supports a cost of checking. Yet the stress factor does not
  move with it, which counts against a simple "checking causes stress" claim.
- **Gap A.** A near miss, as A3 said: it measures a checking amount (MTPE share) and a strain-related
  scale in the same people but reports only pairwise correlations, enters no use-volume variable,
  concerns machine translation rather than generative AI, and is not peer-reviewed. It does not fill
  gap A.

## Loci

Matched against `sakamoto2025translators.txt` (sha256 above); printed page numbers.

- "The findings below come from the remaining 381 responses." (p. 5, 'The Questionnaire')
- "The question asked respondents to specify the percentage figure of the proportion of MTPE work out of all their translation work." (p. 17, 'MTPE work amount')
- "The average figure was 23.5%." (p. 17)
- "Nine out of 13 factors were found to be significantly associated, with two positively and seven negatively." (p. 19, 'What effects does MTPE have on translators?')
- "These results indicate that with more MTPE work, translators increasingly feel overqualified (thus find less job stimulation), have strained relationships with work providers, feel excluded from decisions on work conditions/tasks, disconnect from peers, and perceive their pay as unfair." (p. 20)

## Caution

- **Executive summary and body differ.** The executive summary's seven negative aspects include
  "overall translator work satisfaction" (p. 3); the body's list has T-WRQoL instead (p. 20). Cite the
  body.
- **Machine translation, not generative AI.** The report concerns MTPE. It does not mention large
  language models; it mentions ChatGPT once, in the narrative-answers section, noting that the survey
  ran about a year and a half after ChatGPT's launch and that translators blamed "the rise of AI" for
  dwindling workload or lower rates (p. 24) [corrected by V5; the writer's text search had reported no
  mention]. The executive summary notes narrative answers that blame
  "insufficient workload caused by the emerging influence from artificial intelligence (AI)" (p. 3).
- **Correlations only.** Pearson correlations between MTPE share and each factor; no model, no
  controls, no coefficients printed in the passages I read.
- **Strain study fields.** Design: cross-sectional online survey. Strain measure: Stress at Work, a
  four-item factor of an adapted WRQoL scale (WRQoL is a published scale; the adaptation's validation
  is described only as consultations and two pilots, p. 5, note 3). Use volume: not measured as such;
  MTPE share is the exposure. Checking: yes, self-reported share of work that is post-editing. Setting
  and sample: 381 freelance ITI members, mostly UK-based (70%), mean age 54.4, 76.4% female (pp. 6, 9).
- **Tier.** Grey: a university–association survey report, no DOI, "All rights reserved" (p. 1).

## Verification

2026-12-18, verifier V5 (Fable subagent). Verdict: **corrected**.

- Bibliographic fields checked (6): four authors and institutions (printed p. 1: Kansai, Portsmouth,
  Dublin City, Surrey), title, ITI partnership, date November 2025, 28 pp., "All rights reserved". No
  DOI or Crossref record exists; the card says so. PDF sha256 matches. Printed page = PDF page − 1,
  checked from the footers.
- Loci: 5 of 5 occur verbatim at printed pp. 5, 17, 17, 19, 20.
- Numbers checked (14): survey dates 15 Aug–16 Sep 2024; 495 responses, 410 complete, 381 after
  exclusions; sixty 5-point items; Stress at Work 4 items (Table 1, p. 11); 23.5% mean; 33% none
  (p. 17); 9 of 13 factors, 2 positive and 7 negative (pp. 19–20; Stress at Work absent from both
  lists); translators against academics, Control 2.91 v 3.45 and reversed Stress 3.35 v 3.11
  (p. 12); 70% UK (p. 9); mean age 54.4 and 76.4% female (p. 6).
- **Change:** the card said the report does not mention ChatGPT. It does, once, at p. 24. Corrected
  in Caution.
- Uses: c3 and c4 are fair; the point that Stress at Work does not move with MTPE share is supported.
  The gap A near-miss reading is right. `read_depth: full_text` (body) is honest.
