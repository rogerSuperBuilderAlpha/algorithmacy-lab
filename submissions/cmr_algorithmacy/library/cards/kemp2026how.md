---
key: kemp2026how
apa: "Kemp, A. (2026, November 16). *How AI is changing the way employees spend time at work*. Gallup. https://www.gallup.com/workplace/716585/ai-changing-employees-spend-time-work.aspx"
authors: "Kemp, Andy"
year: 2026
title: "How AI Is Changing the Way Employees Spend Time at Work"
venue: "Gallup Workplace"
volume: ""
issue: ""
pages: ""
doi: ""
url: "https://www.gallup.com/workplace/716585/ai-changing-employees-spend-time-work.aspx"
type: web
facets: [F2, F12]
claims: [c1, c2]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: Gallup web article as served 2026-12-18 (byline 'by Andy Kemp', dated November 16, 2026); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/kemp2026how/kemp2026how.html (raw page) and kemp2026how.txt (tags stripped), fetched with one curl GET, robots.txt checked (provenance.txt); date read: 2026-12-18; sha256 (html): 847f7bc6af7ab59a9217749e79076c70ff1ea39e51970bc15300d986d041ab3a; sha256 (txt): 8aff59197061f169a30e3eb8adbc371b0dbe323a519c0de14c90ced438a0be12. Charts are embedded objects ('###Embeddable###'); their figures were not read beyond what the text states."
verified: corrected
verified_against: "Gallup page kemp2026how.txt (sha256 8aff5919…be12, rehashed) and .html (sha256 847f7bc6…ab3a, rehashed); 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full (body text and methods note; the embedded charts were not inspected).

Andy Kemp reports Gallup's quarterly workforce survey of 5–19 August 2026: 21,648 employed U.S.
adults from the probability-based Gallup Panel, web self-administered, weighted to Current Population
Survey targets, margin of error ±0.9 points (methods note). In Q3 2026, 32% of employees used AI "a few
times a week or more" (frequent users) and 16% used it daily. Among frequent users, 52% spend less time
gathering information and 47% less time writing. Time spent "reviewing and correcting work" moved both
ways: 21% spend more, 23% less. Asked about mental effort since they began using AI, 65% of frequent
users report no change, 21% less and 14% more; among infrequent users 77% report no change. 29% of
employees in AI-adopting organizations agree AI raised expectations for daily output; across all
employees, whether or not their organization adopted AI, 36% of frequent users and 16% of infrequent
users agree; 33% of frequent users feel pressure to use AI to keep up. Kemp
concludes that skills may shift toward "reviewing AI-assisted work" and that evidence that AI is
changing output expectations "remains limited".

**Strain-study record.**
- Design: cross-sectional probability-panel survey, one wave reported.
- Strain measure: none validated. Mental effort is a direction-of-change item (more, same, less);
  no burnout, exhaustion or technostress scale.
- Use volume: measured as frequency bands (daily; a few times a week; a few times a month; a few times
  a year).
- Supervision or checking: one direction-of-change item on time "reviewing and correcting work"; not
  limited to AI output, and not related to effort or strain in the text.
- Setting and sample: 21,648 employed U.S. adults; the page does not define "AI" or restrict it to
  generative AI.

## What the paper uses it for

- **c1 (the asymmetry exists).** Contrast. At population scale, most frequent users report no change
  in mental effort, and more report less effort than more. The article gives no cross-tabulation of
  effort by reviewing time, so it neither shows nor rules out an asymmetry within users; it shows the
  strained group is a minority.
- **c2 (supervision, not use volume, drives strain).** Contrast and data. Reviewing time rises for
  about one frequent user in five and falls for about as many, so "AI use means more checking" is not
  a population fact. The article cannot test c2: it relates neither reviewing time nor use frequency to
  strain. Citing it for c2 in either direction would stretch it.

## Loci

Matched against `kemp2026how.txt` (object_read). The page has no page numbers; locators are the
article's section headings.

- Story Highlights: "Frequent workplace AI use rose to 32% of U.S. employees in Q3 2026"
- Section 'AI Use at Work Continues to Edge Higher': "In the third quarter, 53% of U.S. employees say they use AI in their role at least a few times a year. That includes 32% of employees who use it frequently, meaning a few times a week or more"
- Section 'Frequent AI Users Spend Less Time on Some Tasks, but Most Tasks Stay the Same': "About one in five frequent users spend more time reviewing and correcting work (21%) or learning new skills and tools (21%), while similar shares spend less time on these activities, at 23% and 18%, respectively."
- Same section: "Among frequent users, nearly two-thirds (65%) report no change in mental effort since they began using AI, while 21% report less effort and 14% more."
- Section 'Most Don't Say AI Has Increased Expectations for Daily Output': "Among frequent users, 33% agree that they feel pressure to use AI to keep up with expectations, compared with 17% of infrequent users who say the same."
- Section 'Implications': "As work activities shift, the skills employees rely on may shift too, with more emphasis on reviewing AI-assisted work, applying information in context and working well with others."
- Methods note: "These results for the quarterly Gallup workforce studies are based on self-administered web surveys conducted with a random sample of adults aged 18 and older drawn from the Gallup Panel who are working full or part time for organizations in the United States."

## Caution

- **Tier.** Grey literature from a polling firm; probability sample but not peer-reviewed. Item
  wording for "mental effort" and "reviewing and correcting work" is not printed on the page; the
  embedded charts may carry it and were not read.
- **Scope of "AI".** The page speaks of "AI" without defining it or limiting it to generative AI, and
  "reviewing and correcting work" is not restricted to AI output on the page.
- **DECISIONS §7 conflict 24 (Gallup unverified in A2, read in A_STAKES).** Resolved for this card: the
  page was fetched and read today. The figures the ledger reports from A_STAKES (21,648; 21% more
  reviewing, 23% less; 65% no change in mental effort) match the page.
- **Date of record.** Survey fielded 5–19 August 2026 (methods table: "WF Q3 2026, Aug. 5-19, 2026");
  article dated 16 November 2026.

## Verification

- 2026-12-18, verifier V3 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 7 of 7 quotations verbatim in the .txt; 22 numbers (32%, 53%, 16%, 21,648, Aug 5–19 2026,
  ±0.9, 88%, 52%, 47%, 21%/23%, 21%/18%, 65%/21%/14%, 77%, 29%, 36%/16%, 33%/17%, 16 Nov 2026);
  bibliographic fields (author, date, title, venue, URL). No DOI or Crossref record exists for a web
  page.
- Changed: (1) the 36%/16% figures were placed as a subset of "employees in AI-adopting organizations";
  the page gives them "Across all employees, regardless of whether their organization has adopted AI".
  Reworded. (2) Three Loci locators named sections the page does not have ("Lead", "Opening",
  "Closing"); replaced by the page's own headings ('Story Highlights', 'AI Use at Work Continues to Edge
  Higher', 'Implications'). (3) "not only generative AI" and "asks about AI in general" were inferences;
  reworded to what the page shows (it does not define "AI").
