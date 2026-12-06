---
citekey: statcan2026use
title: Use of generative artificial intelligence tools among Canadian workers, March 2026 (The Daily)
authors: Statistics Canada
year: 2026
doi: null
source_basis: full-text
pages_read: whole release (all sections, Note to readers on the Labour Force Survey supplement)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WM/statcan2026daily/dq260730b.html
sha256: 240facedeeb1adc7d1cc79ddec7733ec82c98f5d9e95e6246eabfcf0a4970df6
verified: true
structure_sections: F4; F7; R3; correction
type: official statistics release
venue: Statistics Canada, The Daily, released 30 July 2026 (TechStat series; Labour Force Survey supplement, March 2026)
source_url: https://www150.statcan.gc.ca/n1/daily-quotidien/260730/dq260730b-eng.htm
record_check: no DOI; Statistics Canada's own page, "Released: 2026-07-30", title as above; text extracted to dq260730b.txt
facet: WM
supersedes: none
written: 2026-12-05
---

## Summary

Read in full. Statistics Canada's first release from a planned regular series on workers' AI use, from supplementary
questions to the Labour Force Survey for workers aged 15 to 69 in March 2026. Of all workers, 35.9% used generative
AI tools in their main job in the previous 12 months. Among those users, 31.4% used them daily and 11.6% used them for
most or almost all tasks; most (63.5%) used them for some but not most tasks. Use runs with occupation and sector (from
16.3% in accommodation and food services to 65.6% in professional, scientific and technical services) and with
potential AI exposure, and men use it more than women in high-exposure occupations. Of non-users, most say the tools
do not apply to their work; 5.8% cite a lack of skills or knowledge. The release asks no question on training.

## Key facts it relies on

- Design: "Results presented today are based on supplementary questions to the Labour Force Survey collected for workers aged 15 to 69 years in March 2026." (para. 1) [quote]
- Any use: generative AI tools were the most common AI technology, "having been used by 35.9% of workers, or just over one in three workers" (para. 3) [quote]
- Daily use among users: "daily use was reported by just over 3 in 10 users (31.4%), while 38.3% used these tools a few times per week" (section on frequency) [quote]
- Intensity among users: "8.0% reported using them for most tasks and 3.6%, for almost all tasks, for a combined total of 11.6%" (section on intensity) [quote]; 63.5% used AI "for some but not most tasks" (same section) [paraphrase]
- By industry: highest in professional, scientific and technical services (65.6%), lowest in accommodation and food services (16.3%) (para. 4) [paraphrase]
- Non-users: "Barriers related to skills, training and access were reported by a smaller share of non-users." (section on non-users) [quote]; 5.8% cited a lack of skills or knowledge; 56.0% said the tools had no applicability to their work (same section) [paraphrase]
- COMPUTED (not in the source): 0.359 x 0.314 = 0.113, so about 11% of all workers aged 15-69 used generative AI daily at work, if the 31.4% is a share of the 35.9% (the release says "among users"). Command and output in facets/WM.log.md.

## Critical notes

- National statistics (Labour Force Survey supplement), independent of AI vendors; the strongest source found this
  run for "daily against any use". It is Canadian only, one month (March 2026), and self-reported; LFS estimates are
  subject to sampling variability and the release discusses only differences significant at 95% (Note to readers).
- Correction to lead 45: the summary's "15% daily against 52% any use" was not found in this or any peer-reviewed or
  national-statistics source; the 52% traces to a 2025 Elon University poll (not carded). This release gives the
  national-statistics analogue: 35.9% any use at work in 12 months, 31.4% of users daily (about 11% of workers,
  computed). bick2024rapid (US, NBER working paper, journal version in Management Science 2026 not read) gives 9.2%
  daily against 39.6% any use.
- No training question. The companion analysis (Insights on Canadian Society, 17 June 2026) was BLOCKED (challenge
  page); The Daily of 17 June 2026 (saved, statcan2026workplace/) gives use rising from 17% to 30% between September
  2024 and July 2025 but no training figure.
- Seeking the evidence against: most non-users say the tools do not apply to their work (56.0%), and only 5.8% cite
  missing skills, which cuts against reading non-use as a skills gap.
- Bearing: supports F4b in part (headline "use" counts mostly occasional, partial use; daily, broad use is a small
  share); supports F7 in its class form (use concentrated in professional and managerial occupations); supports R3
  (a national-statistics instrument that measures use by occupation and could carry a competence module, though it
  does not now); correction (lead 45).
- Draft lines: L418-426 (F4b), L743-747 (R3 slot), L484-503 (F7).
