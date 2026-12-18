---
key: coker2026generative
apa: "Coker, M. C., Shin, I., Riforgiate, S. E., & Godager, E. A. (2026). Generative artificial intelligence use related to worker wellbeing: An exploration of GenAI use frequency, GenAI use functions, and burnout dimensions across workers. *Behavioral Sciences*, *16*(11), Article 2180. https://doi.org/10.3390/bs16112180"
authors: "Coker, Michael C.; Shin, Inyoung; Riforgiate, Sarah E.; Godager, Emily A."
year: 2026
title: "Generative Artificial Intelligence Use Related to Worker Wellbeing: An Exploration of GenAI Use Frequency, GenAI Use Functions, and Burnout Dimensions Across Workers"
venue: "Behavioral Sciences"
volume: "16"
issue: "11"
pages: "2180"
doi: "10.3390/bs16112180"
url: "https://mdpi-res.com/d_attachment/behavsci/behavsci-16-02180/article_deploy/behavsci-16-02180.pdf"
type: article
facets: [F2, F12]
claims: [c1, c2, c6]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: MDPI publisher PDF, version of record (Behav. Sci. 2026, 16, 2180; received 1 Oct, accepted 13 Nov, published 18 Nov 2026; CC BY; 21 pp.); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/coker2026generative/coker2026generative.pdf (sha256 2e2b8e9ed5c9e4e25787eb5cd62b3bfc05cb0a6aaa931fb29c021ee3bf61a0b0) and text layer coker2026generative.txt (sha256 edb4db125513929f51234483365d74906d4fc01289f308a89b64e68739cb8ce0), fetched by S4 from mdpi-res.com (FETCH_LOG.tsv); date read: 2026-12-18; read: abstract, §3 (methods and measures), §4 results with Tables 1–3, discussion passages on task assistance; literature review pp. 2–5 skimmed"
verified: verified
verified_against: "MDPI publisher PDF (sha256 2e2b8e9e…bf61a0b0, rehashed), per-page text extracted with pdftotext; coker2026generative.txt; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Full text held; read in the parts listed in `object_read`. Page numbers are the PDF's "n of 21".

Coker, Shin, Riforgiate and Godager (Boise State, UC Riverside, UW–Milwaukee) surveyed US full-time
workers aged 23+ on Prolific in May 2025, in three batches by work modality (remote, hybrid, onsite):
824 began, 429 eligible, 382 retained after attention and quality checks (pp. 5–6). Burnout was an
11-item reduced Maslach Burnout Inventory on a 0–5 frequency scale (α = 0.870; inefficacy, emotional
exhaustion, cynicism subscales) (p. 6). GenAI frequency was one item: how often participants used
"GenAI-powered assistant technologies (e.g., ChatGPT, Claude, Grammarly) for work", 0 never to 5
several times a day (p. 7). Use functions were coded from two open-ended answers into five categories:
communication, research, problem solving, task assistance, education (pp. 8–10).

Findings. In OLS models with demographic, role, tenure, hours, industry and modality controls
(Table 2, p. 11), **GenAI frequency was negatively associated with overall burnout** (b = −0.061,
SE 0.028 in the table, p < 0.05) and with inefficacy (b = −0.076, SE 0.033 in the table, p < 0.05). It
was not significantly related to emotional exhaustion (b = −0.063, SE 0.039) or cynicism (b = −0.050,
SE 0.032). Adjusted R² for burnout was 0.064. Of the use functions, task assistance went with lower
inefficacy (b = −0.290, p < 0.05) and problem solving marginally (b = −0.224, p < 0.10) (p. 12). The
authors read this through job demands–resources: GenAI used to support workflow may act as a resource
that raises the sense of accomplishment (Abstract; Discussion).

**Strain-study record.** Design: cross-sectional online survey, mixed methods (OLS plus coded
open-ended answers). Strain measure: 11-item reduced MBI (Rutherford et al., 2015 version); validated
instrument, shortened. Use volume: one six-point frequency item for GenAI at work. Supervision or
checking: **not measured as the worker checking AI**. "Check work accuracy, fact check" appears inside
the task-assistance code, but there it is the worker using GenAI to check the worker's own work
(Table 1, p. 10). Setting and sample: 382 US full-time workers from 45 states and over 15 industries
(technology 24.9%), 41.4% remote, 29.6% hybrid, 29.1% onsite.

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Contrast. Using GenAI more often goes with
  slightly *less* burnout, on the efficacy dimension, and not with more exhaustion. This counts against
  a use-volume account of AI strain and against the bare premise that heavy GenAI use exhausts
  workers. It says nothing about supervision, which it did not measure.
- **c1 (the asymmetry exists).** Weak contrast: the association is negative on average; the paper
  reports no subgroup for whom frequent use raised strain.
- **c6 (existing accounts each explain part).** Support. A JD-R account in which the *function* of
  use (task assistance vs others) decides whether GenAI is a resource or a demand is a rival to the
  supervision account.
- **Gap A.** Does not close it.

## Loci

All matched against `coker2026generative.txt` (text layer of the MDPI PDF, sha256 above).

- "Quantitative results indicate that GenAI use frequency is significantly and negatively associated with overall burnout and, specifically, the inefficacy burnout sub-dimension." (p. 1, Abstract)
- "Adapted from a measure of social media use (Shin & Hampton, 2023), monthly GenAI use at work was assessed by asking participants how frequently they used GenAI-powered assistant technologies (e.g., ChatGPT, Claude, Grammarly) for work." (p. 7, §3.2.2)
- "GenAI frequency was associated negatively with burnout (b = −0.061, SE = 0.038, p < 0.05)." (p. 11, §4; see Caution on the SE)
- "We did not find any significant relationship between GenAI frequency and other burnout sub-dimensions (i.e., emotional exhaustion, depersonalization/cynicism)." (p. 11)
- "Using GenAI for task assistance was significantly associated with lower inefficacy (b = −0.290, p < 0.05), such that participants who reported using GenAI for task assistance tended to report reduced sense of inefficacy (i.e., greater efficacy)." (p. 12)
- "Completing tasks (i.e., check work accuracy, fact check, predict data trends, complete surveys, locate industry pricing, create marketing or report visuals), creating computer programming code" (p. 10, Table 1, definition of Task Assistance; line breaks of the table cell joined)

## Caution

- **DECISIONS §7, conflict 25: resolved from the text.** The running text (p. 11) prints b = −0.061,
  SE = 0.038, p < 0.05; that SE gives t ≈ 1.6, which would not be significant. Table 2 (p. 11) prints
  the same b with SE 0.028 (t ≈ 2.2), which agrees with the reported p < 0.05. The table is internally
  consistent; the 0.038 in the text is most likely a typo. The inefficacy SE differs slightly too
  (text 0.032, table 0.033), and the text's inefficacy b (−0.072) differs from the table's (−0.076).
  Cite the table values, and flag the mismatch if the paper is used.
- **A2's reading needs a correction.** A2 wrote that "checking is not among" the coded functions.
  Checking does appear, under task assistance, but as GenAI checking the worker's work, not the worker
  checking GenAI's output. For gap A the conclusion stands: the worker's checking of AI is not measured.
- **Small effect.** About 0.06 on a 0–5 scale per frequency step; adjusted R² 0.064 for the whole
  model.
- **Odd software versions.** The methods name Python 3.15, pandas 3.1.1 and statsmodels 0.15.0 (pp.
  7–8). Recorded as printed; not checked.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **verified**.
- Checked: 6 of 6 quotations. Five are verbatim in the text layer and on the stated PDF pages (1, 7,
  11, 11, 12). The sixth (Table 1, Task Assistance definition) is a table cell on p. 10 whose words
  match when the cell's line breaks are joined, as the card says; the same wording recurs as running
  prose on p. 15. 27 numbers against the PDF pages (824 / 429 / 382; May 2025; age ≥ 23; 11-item MBI,
  0–5, α 0.870; 45 states, 15+ industries, technology 24.9%; 41.4 / 29.6 / 29.1%; Table 2 b and SE
  for all four AI-frequency cells; adjusted R² 0.064; running text SE 0.038, inefficacy b −0.072 and
  SE 0.032; Table 3 task assistance −0.290 and problem solving −0.224; Python 3.15, pandas 3.1.1,
  statsmodels 0.15.0); 9 bibliographic fields against Crossref (4 authors, year, title, venue,
  volume 16, issue 11, article 2180, DOI, issued 2026-11-18).
- Changed: nothing. The card's reading of conflict 25 (table SE 0.028 vs text SE 0.038) is right;
  the table's −0.061 (0.028) gives t ≈ 2.2, consistent with its asterisk.
