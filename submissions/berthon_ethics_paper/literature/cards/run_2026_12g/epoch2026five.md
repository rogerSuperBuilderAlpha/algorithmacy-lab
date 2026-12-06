---
citekey: epoch2026five
title: Five hyperscalers now own over two-thirds of global AI compute
authors: Emberson, Luke; You, Josh; Somala, Venkat
year: 2026
doi: null
source_basis: full-text
pages_read: the whole data-insight page (headline, chart data table 2024 Q1 to 2026 Q1, "Learn more about this graph", Data, Assumptions and limitations, citation block)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12g/GD/epoch2026five/page.html
sha256: 0e758be4b46a13052f29c88186eb49b6e97c6c13950f218d8e569cebd9fe9cdd
verified: corrected
structure_sections: F3; E7
type: data insight (web)
venue: Epoch AI, Data Insights, 14 April 2026 (CSV "Updated Apr. 16, 2026")
source_url: https://epoch.ai/data-insights/hyperscalers-control-most-compute
record_check: publisher page fetched 3 Dec 2026; title, authors and date (Apr. 14, 2026) as printed on the page and in its citation block; no DOI
facet: GD
supersedes: none
written: 2026-12-03
---

## Summary

Read in full. A short Epoch AI data insight by three authors estimates the share of the world's cumulative AI
compute, in H100-equivalents, owned by Amazon, Google, Meta, Microsoft and Oracle. It puts the five at 71 per cent
as of Q4 2025, up from 63 per cent in Q1 2024. The estimate rests on Epoch's AI Chip Owners dataset, covering Nvidia,
Google, AMD, Huawei and Amazon chips, and the page says the dataset does not capture all global chip ownership. The
page adds that many AI labs, OpenAI and Anthropic among them, largely depend on these hyperscalers for compute. The
data table on the page also lists a 2026 Q1 row (75.8 per cent), although the text says Q1 2026 data were excluded as
not yet final.

## Key facts it relies on

- Headline: "Amazon, Google, Meta, Microsoft, and Oracle collectively hold an estimated 71% of the world’s cumulative AI compute as of Q4 2025, measured in H100-equivalents of computing power. This is up from 63% in Q1 2024." lead paragraph [quote]
- Restated: "These five largest hyperscalers own a combined 71% of compute as of Q4 2025, rising from 63% in Q1 2024." "Learn more about this graph" [quote]
- Table, 2025 Q4 (end date 2025-12-31): top five combined 1.4e+7 H100e, 70.7%; Google 24.8, Microsoft 16.8, Amazon 12.1, Meta 11.3, Oracle 5.6. Table, 2024 Q1: combined 1.5e+6 H100e, 62.5%; Google 20.8, Microsoft 18.9, Meta 10.5, Amazon 8.4, Oracle 3.9. chart data table [paraphrase]. COMPUTED: the five 2025 Q4 shares sum to 70.6 and the 2024 Q1 shares to 62.5 (python, GD.log.md), matching the combined rows within rounding.
- Table, 2026 Q1 (end date 2026-03-31): combined 1.3e+7 H100e, 75.8%; Google 31.0. chart data table [paraphrase]
- Dependence: "Many AI labs (including OpenAI and Anthropic) largely depend on these hyperscalers for access to R&D and inference compute." note under the chart [quote]
- Data: "Chip ownership data comes from Epoch AI’s AI Chip Owners dataset, which tracks chip acquisitions by major entities from Q1 2022 through Q4 2025." Data [quote]; it covers Nvidia, Google, AMD, Huawei and Amazon chips. Data [paraphrase]
- Limits: "Our Chip Ownership data does not capture all global chip ownership, and has weaker coverage prior to 2023. Q1 2026 data is excluded as it was not yet finalized at time of analysis." Assumptions and limitations [quote]; H100-equivalents use peak 8-bit specifications, "so H100e does not perfectly reflect real-world performance differences across chip types." Assumptions and limitations [quote]

## Critical notes

- Interested source; corroborate (partly): Epoch AI is not one of the five firms, but the estimate is its own model
  of its own dataset. The page does not state Epoch's status or funding ("independent" is UNVERIFIED). Corroboration: worldbank2026world (this run) states that the most
  advanced models, chips and data centres "are controlled by a small number of companies in just a few economies"
  (p. 1) and charts the five firms' projected 2026 capital expenditure against national GDPs (Figure O.5, p. 12); it
  gives no compute-share figure, so the 71% itself has no independent corroboration found.
- The measure is ownership of compute, not control of models or access. It counts chips the dataset tracks;
  untracked owners (and any chips the five lease to others) are not resolved on the page.
- The page is internally inconsistent on Q1 2026: the text excludes it as not final, the table lists it at 75.8%,
  and the table's Q1 2026 combined total (1.3e+7) is lower than Q4 2025 (1.4e+7) although the measure is
  cumulative. The CSV was updated two days after publication. Use only the Q4 2025 figure, as the text does.
- Title wording ("over two-thirds") and body (71%) agree: 71% is over two-thirds.
- Corrected by the read (R-2): (1) Summary "three staff authors" narrowed to "three authors" (V-1's wording): the
  page and its citation block name the three and say nothing of their position. (2) "an independent research group"
  removed from the first note: the saved page gives no description of Epoch AI beyond its tagline and links.

Bearing: supports F3 and E7 (custody of the medium): five firms own an estimated 71% of tracked AI compute as of Q4
2025, up from 63% in Q1 2024, and leading labs depend on them. The figure is an estimate from one dataset with the
coverage limits the page states.
