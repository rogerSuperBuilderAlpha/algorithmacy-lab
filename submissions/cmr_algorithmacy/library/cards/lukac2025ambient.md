---
key: lukac2025ambient
apa: "Lukac, P. J., Turner, W., Vangala, S., Chin, A. T., Khalili, J., Shih, Y.-C. T., Sarkisian, C., Cheng, E. M., & Mafi, J. N. (2025). Ambient AI scribes in clinical practice: A randomized trial. *NEJM AI*, *2*(12). https://doi.org/10.1056/aioa2501000"
authors: "Lukac, Paul J.; Turner, William; Vangala, Sitaram; Chin, Aaron T.; Khalili, Joshua; Shih, Ya-Chen Tina; Sarkisian, Catherine; Cheng, Eric M.; Mafi, John N."
year: 2025
title: "Ambient AI Scribes in Clinical Practice: A Randomized Trial"
venue: "NEJM AI"
volume: "2"
issue: "12"
pages: ""
doi: "10.1056/aioa2501000"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12768499/"
type: article
facets: [F2, F7, F13]
claims: [c1, c2]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: NIH author manuscript in PubMed Central, PMC12768499 (NIHMS2132552; XML metadata pmc-prop-manuscript yes, pmc-prop-is-real-version no), not the NEJM AI typeset version; place: ~/iit-playground/cmr_algorithmacy_local/pdfs/lukac2025ambient/lukac2025ambient_PMC12768499.txt and .xml (fetcher not recorded; see provenance.txt in that folder); date read: 2026-12-18; sha256 (txt): 3a52980f597768f9414e4e53f681c8708af14f603509badd6588d96230ceb7a1; sha256 (xml): 76db0f664d3a8db9730963be150f34bae7d40b511add0594664a61d48895b9f1. Main text, Table 2 and the abstract read; supplementary appendix (Tables S1–S3, Fig. S1–S2) not read. Reference fields from crossref.json."
verified: verified
verified_against: "PMC author manuscript PMC12768499 .txt (sha256 3a52980f…0ceb7a1, rehashed) and .xml Table 2 (sha256 76db0f66…895b9f1, rehashed); Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full as the PMC author manuscript (main text and Table 2; supplement unread). The manuscript
has no page numbers; locators below are section headings.

Lukac and colleagues ran a three-arm pragmatic randomized trial at UCLA: 238 outpatient physicians in
14 specialties were assigned 1:1:1 to Microsoft DAX Copilot (n = 79), Nabla (n = 79) or usual care
(n = 80), from 4 November 2024 to 3 January 2025 (Methods, Trial design). The primary outcome was
time-in-note from an Epic Signal metric. Secondary outcomes were three validated survey instruments:
Mini-Z 2.0 (burnout, work environment, EHR stress), a four-item physician task load (PTL), and the
Professional Fulfillment Index work-exhaustion subscale (PFI-WE) (Methods, Measures).

Results. Nabla cut time-in-note by 9.5% against control (P = 0.02); DAX did not differ (−1.7%,
P = 0.66). Against control, both scribes raised the Mini-Z composite (DAX +2.83, 95% CI 1.28 to 4.37;
Nabla +2.69, 1.14 to 4.23), lowered PTL (DAX −39.89, −71.88 to −7.90; Nabla −31.69, −63.79 to 0.42) and
lowered PFI-WE (DAX −0.32, −0.55 to −0.08; Nabla −0.23, −0.46 to 0.01) (Table 2). The single-item
burnout odds ratio did not differ from 1 (DAX 0.78, 0.40 to 1.54; Nabla 0.67, 0.34 to 1.34) (Table 2).
The authors did no hypothesis tests on secondary outcomes and call them findings that "need
confirmation" (Abstract, Conclusions). Scribes were used at 33.5% (DAX) and 29.5% (Nabla) of visits;
about 15% of treatment physicians never used theirs (Results, Participants). Physicians reported
inaccuracies "occasionally" and the authors conclude that physician oversight remains necessary
(Discussion).

**Strain-study record.**
- Design: pragmatic randomized trial, three parallel arms, eight weeks; ITT for the primary outcome;
  survey outcomes from pre- and post-study surveys (post-study response 61/80 control, 65/79 per
  scribe arm).
- Strain measures: Mini-Z 2.0, PTL and PFI-WE, all described by the authors as validated (Methods,
  Measures); PFI-WE has convergent validity with MBI emotional exhaustion, per the authors.
- Use volume: measured as share of visits with the scribe (33.5%, 29.5%); not entered as a predictor
  in the main analysis (usage-rate analyses are in the unread supplement, Table S2, Fig. S1).
- Supervision or checking: not measured as an amount. Editing time inside the vendor platforms was
  not captured by the time metric (Methods, Measures; Limitations, fourth). Inaccuracy frequency was a
  Likert item.
- Setting and sample: one academic health system (UCLA), English-only encounters, 238 physicians,
  60.5% female.

## What the paper uses it for

- **c1 (the asymmetry exists).** Contrast. A randomized trial in which a generative-AI tool whose
  every output a physician must check lowered work exhaustion and raised a burnout-related composite
  against usual care. It counts against any claim that checking AI output, as such, raises strain.
- **c2 (supervision, not use volume, drives strain).** Contrast, with a limit. The trial randomizes
  the tool, not the amount of checking, so it cannot separate supervision from use. What it shows is
  that a supervise-every-output tool can lower validated strain scores. The paper must meet this, not
  cite around it. The use stretches the source if the manuscript says the trial measured checking: it
  did not, and the authors say the editing time went uncounted.

## Loci

Matched against `lukac2025ambient_PMC12768499.txt` (object_read). Inner double quotation marks are
written as single quotes.

- Abstract, Methods: "Secondary end points measured by surveys included the Mini-Z 2.0, a four-item physician task load (PTL), and Professional Fulfillment Index — Work Exhaustion (PFI-WE) scores to evaluate aspects of burnout; work environment; stress; and targeted questions addressing safety, accuracy, and usability."
- Abstract, Conclusions: "Both DAX and Nabla resulted in potential improvements in burnout, task load, and work exhaustion, but these secondary end point findings need confirmation in larger, multicenter trials."
- Abstract, Conclusions: "occasional inaccuracies observed in either scribe require ongoing vigilance."
- Methods, Measures: "Notably, the time-in-note metric does not account for time spent editing the AI scribe–generated draft within the vendor platforms."
- Methods, Statistical methods: "For all other outcomes, we did not perform hypothesis testing and only report estimated differences and 95% confidence intervals."
- Results, Participants: "Approximately 15% of treatment-group physicians never used their assigned scribe."
- Discussion: "suggesting that ongoing physician oversight will be necessary to ensure documentation fidelity and to prevent unintended downstream consequences, such as clinically significant omissions."
- Discussion: "relying on frequent user feedback for quality assurance is both unrealistic and may itself exacerbate task load."
- Strengths and limitations: "we learned midway through the trial that Epic’s Signal metrics do not account for platform time. Hence, reported time savings for time-in-note may represent an overestimation."

## Caution

- **Version.** Author manuscript, not the typeset NEJM AI article. Wording and numbers must be checked
  against the journal version before quotation in the manuscript.
- **Sign slip in the manuscript abstract.** The abstract gives PFI-WE for DAX as "0.32 [95% CI,−0.55 to
  −0.08]"; Table 2 gives −0.32. Use Table 2.
- **Secondary outcomes only.** The strain findings are secondary, untested and confidence intervals
  for Nabla's PTL and PFI-WE cross zero. The single-item burnout measure shows no clear effect. Do not
  write that the trial "showed" lower burnout.
- **Registration.** The authors say institutional urgency "precluded the study's timely
  preregistration"; registration was submitted 9 December 2024, after the trial began (Methods, Trial
  design).
- **Tier and tool.** The tool is the treatment. For gap D3a the trial does not vary a coordination
  mechanism among people, so it does not fill D3a; DECISIONS lists it as a near miss for that reason.
- **Supplement unread.** Usage-rate associations with outcomes (Table S2, Fig. S1) may bear on c2 and
  were not read. The medRxiv preprint (`lukac2025ambient.pdf`) was not compared with this version.

## Verification

- 2026-12-18, verifier V3 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **verified**.
- Checked: 9 of 9 quotations verbatim in the .txt under the stated headings; 27 numbers (238; 79/79/80;
  14 specialties; 4 Nov 2024 – 3 Jan 2025; 9.5%, P = 0.02; −1.7%, P = 0.66; Mini-Z composite 2.83 and
  2.69 with CIs; PTL −39.89 and −31.69 with CIs; PFI-WE −0.32 (−0.55 to −0.08) and −0.23 (−0.46 to
  0.01); burnout OR 0.78 and 0.67 with CIs; 33.5%, 29.5%; ~15%; 61/80, 65/79; 60.5%; registration
  9 Dec 2024) against the text and Table 2 rebuilt from the XML; 9 bibliographic fields against
  Crossref (9 authors, year, title, venue, volume 2, issue 12, no pages, DOI, issued 2025-11-26).
- **Sign of −0.32:** Table 2 in the XML prints PFI-WE DAX vs control as −0.32 (95% CI −0.55 to −0.08);
  the manuscript abstract prints "0.32 [95% CI,−0.55 to −0.08]" with the minus sign missing. The card's
  Caution is right; the CI shows the negative sign is correct.
- Changed: nothing. The c1/c2 readings are fair: secondary, untested outcomes; checking not measured.
