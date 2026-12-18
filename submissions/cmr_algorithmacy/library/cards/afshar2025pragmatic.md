---
key: afshar2025pragmatic
apa: "Afshar, M., Baumann, M. R., Resnik, F., Hintzke, J., Sullivan, A. G., Wills, G., Lemmon, K., Dambach, J., Mrotek, L. A., Quinn, M., Abramson, K., Kleinschmidt, P., Brazelton, T. B., Leaf, M. A., Twedt, H., Kunstman, D., Patterson, B., Liao, F., Rasmussen, S., … Gordon, J. (2025). A pragmatic randomized controlled trial of ambient artificial intelligence to improve health practitioner well-being. *NEJM AI*, *2*(12). https://doi.org/10.1056/aioa2500945"
authors: "Afshar, Majid; Baumann, Mary Ryan; Resnik, Felice; Hintzke, Josie; Sullivan, Anne Gravel; Wills, Graham; Lemmon, Kayla; Dambach, Jason; Mrotek, Leigh Ann; Quinn, Mariah; Abramson, Kirsten; Kleinschmidt, Peter; Brazelton, Thomas B.; Leaf, Margaret A.; Twedt, Heidi; Kunstman, David; Patterson, Brian; Liao, Frank; Rasmussen, Stacy; Burnside, Elizabeth S.; Goswami, Cherodeep; Gordon, Joel"
year: 2025
title: "A Pragmatic Randomized Controlled Trial of Ambient Artificial Intelligence to Improve Health Practitioner Well-Being"
venue: "NEJM AI"
volume: "2"
issue: "12"
pages: ""
doi: "10.1056/aioa2500945"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12858090/"
type: article
facets: [F2, F7, F13]
claims: [c1, c2, c9]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: NIH author manuscript deposited in PMC (PMC12858090; NIHMS2132550; PMC flags it as manuscript, not the NEJM AI typeset version; epub 26 Nov 2025, issue Dec 2025); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/afshar2025pragmatic/PMC12858090.xml (sha256 a50551c2a340c107e3d6fddf9b6c524d0c5af90c2fe8d636603e56ee7f354e95) and text layer afshar2025pragmatic.txt (sha256 6fabbd0ce07373b147639344e0f9ade8178844b7b4da16635c8f56fd2382c994), fetched 2026-12-18 by the earlier W2 agent from NCBI eutils (provenance.txt); date read: 2026-12-18; read in full (abstract to discussion); Supplementary Appendix not read"
verified: corrected
verified_against: "PMC author manuscript XML PMC12858090 (sha256 a50551c2…7f354e95, rehashed) via afshar2025pragmatic.txt (sha256 6fabbd0c…2c994, rehashed); Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full from the PMC author manuscript; the supplementary appendix was not read. Locators are
section headings.

Afshar and 21 co-authors (University of Wisconsin) ran a 24-week, stepped-wedge, individually
randomized pragmatic trial of the Abridge ambient AI scribe in ambulatory clinics in Wisconsin and
Illinois, 21 Aug 2024 to 27 Mar 2025 (Methods). Sixty-six practitioners (72.7% physicians; 78.8%
female; 45.5% family medicine) were randomized 1:1:1 into three six-week waves moving from usual
practice to the scribe. Registered as NCT06517082 on 9 Aug 2024. The co-primary outcomes were the two
Stanford Professional Fulfillment Index (PFI) subscales: professional fulfillment (6 items) and work
exhaustion/interpersonal disengagement (10 items), each a 1–5 item mean, measured at baseline and
weeks 6, 12, 18, 24.

Findings (Results). Of 71,487 notes, 27,092 (38%) were drafted with the scribe; note-weighted
utilization was 71.0%. With the scribe, **work exhaustion/interpersonal disengagement fell by 0.44
points** (robust 95% CI −0.62 to −0.25; P<0.001); professional fulfillment rose 0.14 (P=0.04, not
significant against the split α of 0.025). The share above the high-exhaustion threshold (≥2.33) fell
from 56.1% at baseline to 35.4% at the end; NNT 1.68. Task load fell (−6.72), time on notes fell
(−0.36 h per 8-h day), work outside work fell (−0.50 h) but lost significance when the top 3% of
observations were removed. The authors attribute the relief to documentation efficiency and, from
interviews, to "reduced cognitive burden" (Discussion).

**Strain-study record.** Design: stepped-wedge randomized trial, open label, intention to treat,
linear mixed models with period fixed effects. Strain measure: Stanford PFI work exhaustion /
interpersonal disengagement (10 items); validated; plus a task-load measure (instrument not named in
the parts read). Use volume: utilization logged (share of notes drafted with the scribe; 71.0%
note-weighted); used to define a per-period complier sensitivity analysis, not as a predictor of
strain. Supervision or checking: **not measured**. The text mentions practitioner review once
("Notes were analyzed in their unedited form before practitioner review"); no editing or review time
is reported. Setting and sample: 66 attending physicians and advanced practice practitioners at one
academic health system, early adopters who volunteered.

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Contrast, rated "High" against the
  premise in A_STAKES. A generative-AI tool whose drafts the clinician reviews before they enter the
  record lowered exhaustion in a randomized trial. This counts against any claim that supervising
  generative-AI output is in itself exhausting. It does not refute the narrower claim, because the
  tool replaced a heavier task (writing the note) with a lighter one (reviewing a draft); the trial
  compares scribe to no scribe, not supervising to coordinating, and never measures the review.
- **c1 (the asymmetry exists).** Contrast for the premise that AI strains; support only in the weak
  sense that this is the "relief" pole of the asymmetry, in a group whose AI use is mostly reviewing
  drafts.
- **c9 (managers lack evidence-based levers).** Partial contrast: a randomized test of an AI tool
  with a validated strain outcome exists. The lever tested is the tool itself, not a work-design
  change (D2a: "each arm differs in the tool, and nothing among people is assigned"), so D3a stays
  open.
- **Gap A.** Does not close it: no checking amount, and use is not entered as a predictor.

## Loci

All matched against `afshar2025pragmatic.txt` (text layer of PMC12858090.xml, sha256 above).

- "A 24-week, stepped-wedge, individually randomized pragmatic trial was conducted across ambulatory clinics in two states. Sixty-six health care practitioners were randomly assigned to three 6-week sequences of ambient AI." (Abstract, Methods)
- "Ambient AI use had a significant reduction in work exhaustion/interpersonal disengagement (−0.44 points; 95% confidence interval [CI], −0.62 to −0.25; P<0.001), and a nonsignificant increase in professional fulfillment (+0.14 points; 95% CI, 0.004 to 0.28; P=0.04) on a five-point Likert scale." (Abstract, Results)
- "By the end of the study, the proportion above the high work exhaustion/interpersonal disengagement threshold decreased to 35.4%, while the proportion crossing the high professional fulfillment threshold increased to 41.5%." (Results, Primary Outcome)
- "Notes were analyzed in their unedited form before practitioner review." (Methods, Diagnosis Billing Compliance and Note Quality)
- "Qualitative interviews revealed that health care practitioners experienced reduced cognitive burden, enhanced patient engagement, and alleviated evening charting, most likely contributing further to work exhaustion/interpersonal disengagement reduction." (Discussion)
- "Given the open-label design, expectancy or Hawthorne effects are possible, as administration of the PFI may increase practitioners’ awareness of particular work domains and thereby influence their self-reported experiences." (Discussion)

## Caution

- **Version.** The read copy is the NIH author manuscript in PMC, not the NEJM AI typeset article;
  check quotations against the journal version before use. No page numbers.
- **Author names (DECISIONS §7, conflict 19).** The two records disagree on where two surnames begin.
  The PMC XML gives surname "Baumann", given names "Mary Ryan", and surname "Sullivan", given names
  "Anne Gravel". The Crossref deposit gives family name "Ryan Baumann" (given "Mary") and "Gravel
  Sullivan" (given "Anne"). The APA line follows the XML; check both names against the journal page
  before citing. D1's "Ryan" is a fragment either way. The ninth author: the XML prints surname "Ann
  Mrotek", given "Leigh"; Crossref gives "Leigh Ann" Mrotek, which confirms the card's rendering.
  [Verifier V2 rewrote this bullet; the earlier text said "M. R. Baumann" was settled.]
- **"Every note checked" is not in the paper.** A_STAKES's point that clinicians must review the
  scribe's notes is consistent with the one sentence quoted above, but the trial reports no review
  rate or time. Do not attribute a review requirement to this paper beyond that sentence.
- **Self-selection.** Volunteers willing to adopt the tool; authors flag early-adopter bias.
- A concurrent trial (Lukac et al., `lukac2025ambient`) is described here as finding nonsignificant
  burnout reductions on the same PFI with about 30% utilization (Discussion); that is this paper's
  account of Lukac, not a reading of Lukac.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 6 of 6 quotations verbatim in the text layer under the stated headings (XML and text-layer
  sha256 recomputed and match); 31 numbers against the text (24 weeks, 21 Aug 2024 – 27 Mar 2025,
  Wisconsin and Illinois, 66, 1:1:1, 72.7%, 78.8%, 45.5%, NCT06517082 and 9 Aug 2024, 6 and 10 items,
  weeks 6/12/18/24, 71,487, 27,092, 38%, 71.0%, −0.44 with CI and P, +0.14 with P = 0.04, α 0.025,
  ≥2.33, 56.1% → 35.4%, NNT 1.68, task load −6.72, −0.36 h, −0.50 h, top 3%, Lukac ~30% utilization);
  10 bibliographic fields against Crossref (22 authors, year, title, venue, volume 2, issue 12, no
  pages, DOI, issued 2025-11-26, publisher).
- Changed: the author-name Caution bullet. Crossref and the PMC XML split two surnames differently
  (Baumann / Ryan Baumann; Sullivan / Gravel Sullivan); the card had treated "M. R. Baumann" as
  settled. Crossref confirms "Leigh Ann Mrotek". Everything else in the card matches the source; the
  c2 reading (relief result, review not measured) is fair to the text.
