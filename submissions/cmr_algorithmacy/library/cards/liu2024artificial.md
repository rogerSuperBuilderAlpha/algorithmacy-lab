---
key: liu2024artificial
apa: "Liu, H., Ding, N., Li, X., Chen, Y., Sun, H., Huang, Y., Liu, C., Ye, P., Jin, Z., Bao, H., & Xue, H. (2024). Artificial intelligence and radiologist burnout. *JAMA Network Open*, *7*(11), Article e2448714. https://doi.org/10.1001/jamanetworkopen.2024.48714"
authors: "Liu, Hui; Ding, Ning; Li, Xinying; Chen, Yunli; Sun, Hao; Huang, Yuanyuan; Liu, Chen; Ye, Pengpeng; Jin, Zhengyu; Bao, Heling; Xue, Huadan"
year: 2024
title: "Artificial Intelligence and Radiologist Burnout"
venue: "JAMA Network Open"
volume: "7"
issue: "11"
pages: "e2448714"
doi: "10.1001/jamanetworkopen.2024.48714"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11584928/"
type: article
facets: [F2, F12, F13]
claims: [c1, c2, c6]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: PMC JATS XML of the version of record (PMC11584928; CC BY; published 22 Nov 2024); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/liu2024artificial/PMC11584928.xml (sha256 a604dec8ee1dacd33a4c6ea6293fb6321bcdf7f67599fb815f81efd3ab05874c) and text layer liu2024artificial.txt (sha256 11e8aee3967b7ca5362a5db6b21441b4a1434101b32b16e8c4d1696cd3210558), fetched 2026-12-18 by the earlier W2 agent from NCBI eutils (provenance.txt); date read: 2026-12-18; read in full (key points, abstract, methods, results, discussion, limitations); tables read as flattened text; Supplement 1 not read"
verified: corrected
verified_against: "PMC JATS XML PMC11584928 (sha256 a604dec8…ab05874c, rehashed) via liu2024artificial.txt; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full from the PMC XML; Supplement 1 (eAppendices, eTables) not read. Locators are section
headings.

Liu and ten co-authors (Chinese Academy of Medical Sciences, Peking Union Medical College Hospital,
national radiology quality-control centre and others) surveyed radiologists in 1,143 secondary and
higher hospitals across mainland China, May–October 2023: 7,520 invited, 6,726 responded (89.4%)
(Methods; Results). They classed radiologists who used AI for image interpretation "Regularly" or
"Consistently" in the past year as the AI group (3,017) and the rest as non-AI (3,709). Burnout was
the 22-item Chinese MBI-HSS, scored as emotional exhaustion ≥27 or depersonalization ≥10.

Findings (Results). Weighted burnout prevalence was 40.9% in the AI group vs 38.6% (P = .006 in Results; the Abstract prints P < .001). With
inverse probability weighting, AI use was associated with higher odds of burnout (OR 1.20, 95% CI
1.10–1.30), driven by emotional exhaustion (OR 1.21) and not depersonalization. Frequency showed a
dose-response (regularly OR 1.17; consistently OR 1.39; P for trend < .001). The association was
stronger with high workload (joint PR 1.66) and low AI acceptance (PR 1.27 vs 1.16 with high
acceptance; negative additive and multiplicative interaction for acceptance). It did not reach
significance in subgroups with low workload, high AI acceptance, higher education or secondary
hospitals. The authors explain the result mainly through workload: AI can lengthen reading time when
abnormalities are present and adds "postprocessing and interpretation times" (Discussion). They call
for "effective coordination strategies between radiologists and AI" (Discussion).

**Strain-study record.** Design: cross-sectional national survey; propensity-score (IPW) mixed-effects
logistic regression with province random effects. Strain measure: MBI-HSS, 22 items, dichotomized;
validated. Use volume: one self-report frequency item for AI in image interpretation (four levels),
dichotomized for the main contrast and used as continuous for dose-response. Supervision or checking:
**not measured**; "role in the reporting workflow" (first vs second opinion) enters only the workload
score. Setting and sample: 6,726 radiologists in China, 2023; the AI is diagnostic image-interpretation
AI, not generative AI.

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Contrast. Use frequency alone shows a
  dose-response with burnout in a large sample, which counts against any claim that use volume does
  not matter. It has no checking measure, so it cannot separate use from supervision. In radiology
  every AI finding is read and judged by the radiologist, so "use" here largely is checking; the card
  records this as an inference, not something the paper measures.
- **c1 (the asymmetry exists).** Weak support from a contrast work: in the stratified analysis the
  association is not significant among radiologists with low workload or high AI acceptance, so the
  same use carries different strain for different people. It weakens rather than vanishes: in the
  joint analysis the prevalence ratio among high-acceptance radiologists is still 1.16 (95% CI
  1.06–1.27), against 1.27 with low acceptance (Results). [Verifier V2 softened "vanishes".]
- **c6 (existing accounts each explain part).** Support. The authors' own account is workload plus
  acceptance (a technology-acceptance and job-demands story), which is one of the rival accounts the
  article must meet.
- **Gap A.** Does not close it: no checking amount, and not generative AI.

## Loci

All matched against `liu2024artificial.txt` (text layer of PMC11584928.xml, sha256 above).

- "The frequency of AI use in radiology was gauged by asking, 'How frequently have you employed AI for image interpretation within the past year?' Response options included 'Never,' 'Infrequently,' 'Regularly,' and 'Consistently.'" (Methods, Measures; inner curly double quotation marks changed to single per README)
- "In the primary analysis with IPW, AI use was significantly associated with higher odds of burnout (OR, 1.20; 95% CI, 1.10-1.30). AI use was significantly associated with EE (OR, 1.21; 95% CI, 1.10-1.34), but not with DP." (Results)
- "Dose-response analysis indicated that the odds of burnout increased with the frequency of AI use (regularly: OR, 1.17; 95% CI, 1.04-1.32; consistently: OR, 1.39; 95% CI, 1.09-1.75)." (Results)
- "Stratified analysis (Table 4; eFigure 2 in Supplement 1) revealed significant associations between AI use and burnout or EE in most subgroups, except those with higher education levels, secondary hospital, low workload score, and high AI acceptance." (Results)
- "Furthermore, the increased workload attributed to AI often results from elevated postprocessing and interpretation times.16" (Discussion)
- "While we suggest that AI use is a risk factor for burnout, it is plausible that burnout could drive the adoption of AI in practice." (Discussion, Limitations)

## Caution

- **Not generative AI; 2023 data.** Diagnostic imaging AI in Chinese hospitals. Transfer to
  knowledge workers using generative AI is the paper's use, not the source's.
- **Small absolute difference.** 40.9% vs 38.6% weighted prevalence. The source gives two P values
  for this contrast: P < .001 in the Abstract and P = .006 in Results (with EE 35.4% vs 33.2%,
  P = .006). Cite the Results value or flag the mismatch.
- **Cross-sectional.** The authors allow reverse causation.
- **Locator quirk in the XML.** The record carries elocation-id e2448714 and a second block with
  fpage e2448720; the card uses e2448714, which matches the DOI suffix (48714). Check against the
  JAMA page.
- DECISIONS lists the burnout instrument as "A2 names the MBI"; the text confirms the 22-item MBI-HSS.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 6 of 6 quotations verbatim in the text layer under the stated headings (XML and text-layer
  sha256 recomputed and match); 26 numbers (1,143 hospitals; May–October 2023; 7,520 / 6,726 /
  89.4%; 3,017 / 3,709; 22-item MBI-HSS; EE ≥ 27, DP ≥ 10; 40.9% vs 38.6% with both P values; OR 1.20
  and CI; EE OR 1.21; dose-response 1.17 and 1.39; P for trend < .001; joint PR 1.66; acceptance PR
  1.27 vs 1.16 and the negative interaction; province random effects; role in the reporting workflow
  inside the workload score); 10 bibliographic fields against Crossref (11 authors, year, title,
  venue, volume 7, issue 11, e2448714, DOI, issued 2024-11-22, publisher).
- Changed: (1) the prevalence P value: the card gave only the Abstract's P < .001; Results give
  P = .006, now both recorded. (2) The c1 bullet's "vanishes" softened: the joint analysis still
  shows PR 1.16 (1.06–1.27) among high-acceptance radiologists. (3) Inner curly quotation marks in
  the first locus changed to single per README.
