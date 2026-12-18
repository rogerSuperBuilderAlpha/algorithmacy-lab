---
key: hinds2026work
apa: "Hinds, R., Hoffman, M., Baladi, S., Cao, H., Lee, Y. S., Leonardi, P., Ranganathan, A., Rhymer, J., Rogelberg, S., & Sutton, B. (n.d.). *The Work AI Index 2026: Global. Botsitting, botshitting, and the hidden human labor of AI at work*. Glean Work AI Institute. Retrieved December 18, 2026, from https://www.glean.com/work-ai-institute/reports/work-ai-index"
authors: "Hinds, Rebecca; Hoffman, Mark; Baladi, Stephanie; Cao, Hancheng; Lee, Yong Suk; Leonardi, Paul; Ranganathan, Aruna; Rhymer, Jen; Rogelberg, Steven; Sutton, Bob"
year: 2026
title: "The Work AI Index 2026: Global. Botsitting, botshitting, and the hidden human labor of AI at work"
venue: "Glean Work AI Institute (web report)"
volume: ""
issue: ""
pages: ""
doi: ""
url: "https://www.glean.com/work-ai-institute/reports/work-ai-index"
type: report
facets: [F1, F2]
claims: [c2, c3]
role: data
load: load-bearing
read_depth: partial
object_read: "version: web page of the report as served on 2026-12-18 (no date on the page; the PDF behind 'Download the PDF' not fetched or read); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/hinds2026work/page.html (sha256 a37ab1ceecac874a0a4b768332b3a626f3c2798b1da5684c83425fd1d1a341a6) and its text layer hinds2026work.txt (sha256 c5f337162d5afcfb1a37d7b042453e8d8fa23270594a22e824d11054e609b8fa), files dated 2026-12-18 10:05 local, no provenance file; date read: 2026-12-18; read: author list, executive summary, methodology and caveats, 'The Anatomy of Botsitting', the worn-out comparison, country and function summaries; the footnotes are referenced by number on the page but their text is not in the saved HTML"
verified: corrected
verified_against: "saved web page page.html (sha256 a37ab1ce…d1a341a6, rehashed) via hinds2026work.txt (sha256 c5f33716…e609b8fa, rehashed); 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Partial read of the web page (sections named in `object_read`). The PDF and the footnote texts were not
read, so the definition of the "exhaustion multiplier" and of "frequent botsitters" is not seen.

Hinds and nine co-authors (three from Glean's Work AI Institute; seven academics from Emory, Notre Dame,
UC Santa Barbara, UC Berkeley, UCL, UNC Charlotte and Stanford, as listed on the page) report a survey
of 6,000 full-time "digital workers" in the US (n = 3,000), UK (1,500) and Australia (1,500), December
2025 to January 2026, plus interviews and Glean platform telemetry. They name **botsitting**: "the
labor of making AI usable — feeding it context, supervising its output, debugging its mistakes, and
cleaning up after it". Workers report 6.4 hours a week of botsitting, 37% of their AI time (36% using
the tool to produce work, 27% learning and building agents).

The report splits botsitting into four activities, each with weekly hours, share of AI time and an
"exhaustion multiplier": feeding context 2.3 h, 1.2×; **supervising outputs 2.2 h, 1.1×**; debugging
1.7 h, 1.4×; other (cleanup, switching tools) 0.2 h, 1.1×. It reports that for every 10% more time
spent feeding context, workers are 25% more likely to report feeling "worn out" by AI. Workers who say
they are worn out by AI spend 43% of AI time botsitting against 34% for those who do not. Main findings
"hold after adjusting for role, industry, demographics, employment status, organization size, and AI
usage intensity", using logistic regression. "Frequent botsitters" are 73% more likely to be job
hunting. The authors argue that untracked, unrewarded botsitting turns into **botshitting** (shipping
unreviewed AI work; 69% of AI users admit to it) and prescribe a "human infrastructure of AI" at three
levels.

**Strain-study record.** Design: cross-sectional online survey; logistic regression "driver analyses";
self-report; attention checks. Strain measure: whether the worker feels "worn out" by AI (wording seen
only as the report's paraphrase; a single item as far as the page shows; no validated scale named).
Use volume: measured as AI time and adjusted for as "AI usage intensity"; how it was measured is not on
the page. Supervision or checking: measured as self-reported hours per week supervising outputs and
debugging; their link to being worn out is reported only as "multipliers" whose computation is not on
the page. Setting and sample: 6,000 full-time digital workers, US, UK, Australia; the authors say the
sample "skews higher on AI adoption, seniority, and digitally intensive sectors".

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Data that cuts both ways. For: the survey
  measures checking hours, use intensity and a strain item together and reports that strain rises with
  botsitting time. Against the claim as worded: of the botsitting activities, "supervising outputs"
  carries the lowest exhaustion multiplier (1.1×); debugging (1.4×) and feeding context (1.2×) carry
  more. If supervision means reviewing output, this report puts it last among the strains of AI
  upkeep. It does not fill gap A: it is a vendor report, the strain item is not a validated scale, and
  the models are not shown.
- **c3 (checking AI output is labour).** Support. The report gives a number for the labour (2.2 hours
  a week supervising outputs; 6.4 hours of botsitting in all) and calls it "unrecognized, unbudgeted,
  and untracked".

## Loci

All matched against `hinds2026work.txt` (text layer of the saved page, sha256 above). The page has no
page numbers; locators are the page's section headings.

- "The largely unrecognized, unbudgeted, and untracked labor of making AI usable — feeding it context, supervising its output, debugging its mistakes, and cleaning up after it." (Definition box, 'Botsitting (n.)')
- "The Work AI Index draws on a survey of 6,000 full-time (30+ hours per week) digital workers across the United States (n=3,000), the United Kingdom (n=1,500), and Australia (n=1,500), conducted between December 2025 and January 2026." (Methodology and caveats)
- "The main findings, however, hold after adjusting for role, industry, demographics, employment status, organization size, and AI usage intensity. Driver analyses use logistic regression to control for these factors." (Methodology and caveats)
- "Supervising outputs / Time spent: 2.2 hrs/week · 13% of total AI time · 1.1× exhaustion multiplier" (Section 03, 'Botsitting by the numbers'; slash marks a line break)
- "Debugging / Time spent: 1.7 hrs/week · 10% of total AI time · 1.4× exhaustion multiplier" (Section 03, 'Botsitting by the numbers')
- "For every 10% more time workers spend feeding AI context, they are 25% more likely to report feeling worn out by it." (Section 03)
- "Workers who report feeling worn out by AI spend more of their time botsitting, and are nearly twice as likely to admit to botshitting" (Section 03, chart title; chart values 43% vs 34% of AI time botsitting, 95% vs 55% botshitting)

## Caution

- **Vendor tier (DECISIONS §7, conflict 18).** Glean sells the platform whose telemetry the report
  uses. Tier is vendor/grey whatever the academic co-authors. The release date (10 June 2026, per the
  conflict note) is not on the saved page and stays unverified; the APA entry uses "n.d.".
- **Page changes.** DECISIONS §7 records that the page hash differed between two fetches on 18 Dec.
  This card names the copy it read by hash. Quotations must be rechecked against the PDF.
- **Placeholder text on the saved page (added by verifier V2).** The saved text layer contains "Lorem
  ipsum" placeholder text 40 times, in collapsible or interactive blocks (one sits under
  "Individual" in the three-levels summary). The prose sections the card quotes are real text, but
  the page is a live web build, not a fixed report. Another reason to read the PDF.
- **Sample representativeness.** The page also says "The sample is nationally representative by age,
  gender, and income", beside the skew caveat the card quotes. Report both.
- **Multiplier undefined here.** The "exhaustion multiplier" carries footnote 5; its text is not in the
  saved HTML. Whether 1.1× is an odds ratio, a ratio of shares or something else is unknown. Do not
  compare the multipliers as effect sizes until the PDF is read. PDF goes to BROWSER_LIST if it cannot
  be fetched openly.
- **"Worn out" item wording** is seen only as the report's own paraphrase.
- The page says "An ongoing longitudinal study is planned"; A_STAKES lists it as a way gap A may
  close before publication.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 7 of 7 quotations in the text layer (HTML and text-layer sha256 recomputed and match):
  five verbatim; the two "Supervising outputs" and "Debugging" loci match once the card's " / " is
  read as the line break it marks. 26 numbers (6,000 = 3,000 + 1,500 + 1,500; Dec 2025 – Jan 2026;
  6.4 h; 37 / 36 / 27%; 2.3 h 14% 1.2×; 2.2 h 13% 1.1×; 1.7 h 10% 1.4×; 0.2 h 2% 1.1×; 10% → 25%;
  43 vs 34%; 95 vs 55%; 73%; 69%); 10 author names and affiliations against the page's author
  block. No Crossref record (web report).
- Changed: two Caution bullets added: placeholder "Lorem ipsum" text on the saved page, and the
  page's "nationally representative" sentence that sits beside the skew caveat. The c2 reading
  ("supervising outputs" has the lowest multiplier) is a fair reading of the page; the multiplier's
  definition is still unseen (footnote text not in the HTML).
