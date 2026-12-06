---
citekey: emberson2026plunging
title: The plunging price of thought
authors: Emberson, Luke; Roodman, David
year: 2026
doi: null
source_basis: partial-text
pages_read: summary line; Key takeaways; Overview; Previous work; Data; Results ("Average rates of decline" and the first paragraphs of "Variation in the rate of cost decline"); Limitations; Discussion and conclusion; Updates. Not read: Modeling, On bootstrapping, Extracting estimates, the cells of Tables 1 and 2, Appendices A and B, the figures and the linked data
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12/D1/emberson2026plunging/page.html
sha256: d430185213ca3c98783f539ee859d286042470ebe9b0ca314b4cc1e6ebe84111
verified: corrected
structure_sections: counter; F1
type: report
venue: Epoch AI, report published 22 September 2026, updated 23 September 2026
source_url: https://epoch.ai/publications/the-plunging-price-of-thought
record_check: publisher page fetched 2026-12-02; byline "By Luke Emberson and David Roodman", label "Report", date "Sep. 22, 2026"; the page's structured data give datePublished 2026-09-22; the page's own citation line gives the same authors, title and year; no DOI on the page. Scout row epoch2026plunging
facet: D1
supersedes: none
written: 2026-12-02
---

## Summary

Read: the takeaways, overview, previous work, data, the opening of the results, the limitations and the conclusion;
the modelling sections, table cells and appendices were not read. The authors estimate how fast the cost of reaching
a fixed score on five benchmarks (two in mathematics, one in science, two game-puzzle sets) has fallen since 2023,
taking at each date the cheapest model that reaches the score. Their central figure is a fall of about 47 per cent a
quarter, or 13 times a year, which they call faster than any other transformative technology on record: by their
comparison four times faster than DNA sequencing, six times faster than compute, 18 times faster than lithium
batteries and 54 times faster than electricity. Their example is a 75 per cent score on a graduate-level science
test that cost 30 cents a question in January 2025 and four hundredths of a cent under 18 months later. On three of
the five benchmarks the decline is fastest just after a performance level is first reached and slows afterwards; the
authors say the pattern is not universal. The authors list major caveats: benchmarks are not useful work, no real
user stays on the cheapest frontier, three years is a short series, the average depends on choices that move it
between 42.9 and 58.0 per cent, and the comparison with other technologies is apples and oranges. The report
measures the cost of a benchmark run at API prices or, for open-weight models not sold through an API, at
rented-hardware rates. It does not study consumer prices, who uses the models or who benefits.

## Key facts it relies on

- The claim in one line: "Over the past three years, the cost of a given level of AI performance has fallen about 47% per quarter, faster than for any other transformative technology in history." summary line under the title [quote]
- The central figure and the comparison: "The cost of achieving a given level of AI performance has fallen about 47% per quarter since 2023, or 13× per year. That price drop is four times faster than DNA sequencing, six times faster than compute, 18 times faster than lithium batteries, and (in the century up to 1973) 54 times faster than electricity." Key takeaways [quote]
- The comparison series: "The average residential price of electricity in the US fell by an amount equivalent to a compounded 1.05× per year between 1892 and 1973. The corresponding numbers are 1.16× per year over 1991–2024 for lithium-ion batteries, 1.51× per year over 1940–2001 for compute, and 1.84× per year over 2001–25 for DNA sequencing." Discussion and conclusion [quote]
- The worked example, start: "We estimate that for an average cost of 30 cents per question, it could achieve a 75% score on GPQA Diamond, a multiple-choice exam covering PhD-level physics, chemistry, and biology." Overview [quote]
- The worked example, end: "It scored just as well — for four hundredths of a penny per question ($0.0004). That is a 725-fold drop in the price of thought in under 18 months." Overview [quote]
- By benchmark: "Among the five primary benchmarks, the decline rates are fairly close, ranging from 43% per quarter for Chess Puzzles to 53% per quarter for FrontierMath, tiers 1–3. Their simple average is 47% per quarter." Results, "Average rates of decline" [quote]
- By domain: slower on game-based puzzles, 39-43% a quarter; faster on mathematics, 50-52% a quarter. Key takeaways [paraphrase]
- The decline slows: "Averaging across all five, cost falls 66% per quarter (75× per year) for performance that has just debuted as SOTA. Two years later, prices fall half as fast, at 32% per quarter (4.7× per year)." Key takeaways [quote]
- How general the slowing is: "We see this pattern on three of our five main benchmarks of AI capability." Key takeaways [quote]; "though this pattern is not universal". Overview [quote]
- Method: for each benchmark and date the authors take the cheapest way to reach each score across available models (the cost frontier), tracing each model's cost-performance curve from benchmark transcripts by a budget-truncation procedure they credit to the federal Center for AI Standards and Innovation (CAISI); open-weight models not sold through an API are costed at rented-hardware prices. Data [paraphrase]
- Earlier estimates the report cites (none opened): about 10× a year (Appenzeller 2024); 9-900× a year across six benchmarks (Epoch AI, March 2025); 5-10× a year (Gundlach et al., March 2026); halving every 1.4-2 months on coding tasks (Ihle, September 2025). The March 2025 estimate is Epoch AI's own. A fifth work, Demirer, Fradkin and Tadelis (2026), is cited without a figure. Previous work [paraphrase]
- Caveat, the user: "Because we focus on the frontier — the absolute cheapest model capable of any given level of performance — we implicitly posit an AI user who relentlessly searches for the most cost-effective model for each task, when real users do not switch models so often, and therefore do not reap quite the same savings." Overview [quote]
- Caveat, the user again: "Essentially no user stays permanently on the cost frontier, checking all available models to find which can most cheaply execute each task up to a well-defined level of performance." Limitations [quote]
- Caveat, benchmarks: "benchmarks are an imperfect proxy for useful work. Thus our cost figures are imperfect proxies for the market value of LLM inference as a service." Limitations [quote]
- Caveat, what kind of price this is: "For those technologies, however, we have direct observations of market prices." Limitations [quote]; the authors add that they are chaining price drops for various services and not tracking one unitary price, a caveat added in the update of 23 September 2026. Limitations; Updates [paraphrase]
- Caveat, training to the test: on the one benchmark built to resist it (Mystery Game Puzzles) the decline is 44.0% (model-free) or 38.7% (modelled) a quarter against the 47.0% average, which the authors read as the critique being valid but not fatal. Limitations [paraphrase]
- Caveat, the average: "As shown in the plot, that leads to a bottom line of 47.0% per quarter. The other options yield 42.9–58.0%." Limitations [quote]
- Caveat, the comparison: "when comparing price drops for AI to drops for other technologies for which we have price series, we are comparing apples and oranges." Limitations [quote]
- The authors' own reading of precision: "Overall, while we believe that our bottom-line numbers are reasonably representative of reality, they should not be read as exact." Overview [quote]
- On the firms: "supra-normal profits in LLM service provision may be fleeting for any given model." Discussion and conclusion [quote]
- What the report does not cover, by term search of the saved text (counts in facets/D1.log.md): "subscription" 0, "consumer" 0, "income" 0, "countr" 0, "literacy" 0. whole page [paraphrase]
- COMPUTED check of the report's conversions (command in facets/D1.log.md): 47% a quarter compounds to 12.7× a year; 66% to 74.8×; 32% to 4.7×; ln 13 divided by ln of 1.84, 1.51, 1.16 and 1.05 gives 4.2, 6.2, 17.3 and 52.6; $0.30 divided by $0.0004 is 750. Key takeaways; Discussion and conclusion [paraphrase]

## Critical notes

- Source: Epoch AI is a research organisation that runs its own benchmarks. The page read does not state its
  funders (searched for "fund", "sponsor", "grant": no statement). It is not a seller of the models it prices. Not
  peer-reviewed; the page links code and data, not opened.
- Ties to the firms whose models it prices. The issuer's transparency page (https://epoch.ai/about/transparency,
  linked from the report page; fetched by the verifier on 2 December 2026 and by the Fable reader on 3 December
  2026; it is not part of the saved source at `local_path`) says: "Most of our funding comes from grants and
  donations. However, we also receive funding and maintain contractual relationships with a number of
  organizations that either work on or are affected by AI. These include large AI companies (e.g. Google)". Under
  "Collaborations and consultations" it lists OpenAI ("Developing the FrontierMath benchmark", 2024/25;
  "FrontierMath Data Audit" and "FrontierMath: Open Problems Verifier", 2026), Google DeepMind, xAI and Anthropic.
  Its FAQ says: "We partnered with OpenAI to create the leading AI benchmark in mathematics". FrontierMath, tiers
  1-3, is one of the five benchmarks used here and the one with the fastest decline (53% a quarter, Results). The
  page names Coefficient Giving as the funder with the largest listed grants. The plan's "Interested source"
  opener is for a firm reporting on its own programme and is not required here; the ties are recorded so that no
  reader takes the source to have no dealings with the vendors.
- Corroboration: the report cites four earlier estimates between 5× and several hundred × a year (Previous work),
  one of them the issuer's own, and names Demirer, Fradkin and Tadelis (2026) as "an independent analysis"
  (Discussion and conclusion). None was opened in this run. No independent card corroborates the 47 per cent
  figure; the direction is uncontested in the sources the report cites.
- What is priced is the cost of producing a benchmark score at the cheapest available model. It is a supply-side
  cost at the frontier, in API or rented-hardware terms. It is not the price of a consumer subscription, the cost of
  a device or a connection, or what a firm charges a user in a given country. The report says nothing about those.
- A falling cost of a fixed capability is compatible with a constant or rising price of the best capability: the
  report's own finding is that prices fall fastest for a level just after it stops being the best. Whether the
  people the paper is about get last year's capability cheaply or this year's at all is outside the report.
- anthropic2025economic reports, for one vendor's enterprise customers, that use across tasks responds weakly to
  cost (elasticity -0.29). The two cards together say prices are falling very fast and say little about whether
  falling prices widen use.
- The 13× and 54× figures rest on five benchmarks and three years; the authors give a range for the average
  (42.9-58.0% a quarter) and call the cross-technology comparison apples and oranges. The intervals from their
  bootstrap were not read.
- The computed check agrees with the report's rounding except at the edges: 12.7× rounds to their 13×; the log
  ratios 17.3 and 52.6 sit a little under their 18 and 54; 30 cents over $0.0004 is 750 against their 725, which
  fits rounded inputs.

Corrected by the Fable read (D1): no quotation or number was wrong. (1) Source note: the issuer's ties to the
firms whose models it prices added, as the verifier proposed. I confirmed each quoted string in my own fetch of
the transparency page (generic client, 3 December 2026; sha256 of the fetched HTML begins fa47fb6dee6f). The page
is not in the saved source folder, so the lead may wish to save it there. (2) Bearing: "so that so far as price
is the barrier to entry it erodes quickly" rested on a step the report does not measure, that the fall at the
cost frontier reaches what a user pays. The step is now stated as a condition, with the authors' own caution
(Overview). What falls is now named as the cost of a fixed benchmark score at the cheapest model. (3) Summary:
the slowing of the decline given its extent (three of five benchmarks; "not universal"), and "does not study
what users pay" corrected, since API prices are what API users pay; what the report leaves out is consumer
prices. (4) Two key facts added (extent of the slowing; the authors' contrast with directly observed market
prices) and two small corrections of attribution (CAISI is called "federal" on the page; one of the four earlier
estimates is the issuer's own). Term counts and the conversion check were re-run and stand.

Bearing: contests (counter), at full strength: the cost of reaching a fixed benchmark score with the cheapest
available model is falling about 13× a year, faster by the authors' comparison than electricity, computing,
batteries or sequencing fell. So far as price is the barrier to entry, and so far as the fall at the cost frontier
reaches what a user pays, the barrier erodes quickly; the report measures neither condition, and the authors say
real users do not reap quite the same savings (Overview). Narrows F1: what remains after price (the device, the
connection, the language, the competence to use the thing) is not measured here. The report makes no comparison with
books, schooling or literacy; any such comparison would need its own source.
