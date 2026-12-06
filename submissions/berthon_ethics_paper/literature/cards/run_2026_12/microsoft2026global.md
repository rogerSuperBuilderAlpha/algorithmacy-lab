---
citekey: microsoft2026global
title: Global AI Adoption in 2025 — A Widening Digital Divide
authors: Microsoft
year: 2026
doi: null
source_basis: full-text
pages_read: pp. 1-18 (whole report, including the appendix table on pp. 14-17 and the references on pp. 12-13)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12/D1/microsoft2026global/report.pdf
sha256: 4f841408823012e8052143b83968b155d4f5acdb61017cf57412a7b13e50b267
verified: corrected
structure_sections: diffusion; F1; F5; E14; counter
type: report
venue: Microsoft (the text names the Microsoft AI Economy Institute), AI diffusion report for the second half of 2025, dated January 2026
source_url: https://www.microsoft.com/en-us/research/wp-content/uploads/2026/01/Microsoft-AI-Diffusion-Report-2025-H2.pdf
record_check: publisher file fetched from microsoft.com on 2026-12-02; title page reads "Global AI Adoption in 2025", "A Widening Digital Divide", "January, 2026"; pdfinfo gives author Microsoft, created 8 Jan 2026, 18 pp.; no DOI
facet: D1
supersedes: none
written: 2026-12-02
---

## Summary

Read in full. The report gives Microsoft's estimate, for 147 economies, of the share of the working-age population
that used a generative AI product in the second half of 2025, and compares it with the first half. It puts the world
at 16.3 per cent, the Global North at 24.7 per cent and the Global South at 14.1 per cent, and calls the divide
widening because the North gained 1.8 percentage points and the South 1.0. The United Arab Emirates (64.0 per cent)
and Singapore (60.9 per cent) lead, the United States is 24th at 28.3 per cent, and the lowest row in the appendix is
Cambodia at 5.1 per cent. The report credits the leaders' early investment in infrastructure, skilling and government
adoption, and does not test that claim. Three passages cut the other way: a free, open-source chatbot (DeepSeek) is
said to have removed financial and technical barriers and to have surged in China, Russia, Iran, Cuba, Belarus and
across Africa, where the report estimates its use at 2 to 4 times that of other regions and ties the spread to
restricted US services and to promotion by Chinese firms; better Korean-language model performance is said to have
lifted South Korea; and an image feature needing no technical skill is said to have brought in millions of
first-time users. The measure is built from Microsoft's own telemetry and scaled by adjustments set out in a
separate technical paper (Misra et al. 2025, saved and read for method, not carded).

## Key facts it relies on

- The measure: "we measure AI diffusion as the share of people worldwide who have used a generative AI product during the reported period. This measure is derived from aggregated and anonymized Microsoft telemetry and then adjusted to reflect differences in OS and device-market share, internet penetration, and country population." p. 2 [quote]
- The report's own caveat: "No single metric is perfect, and this one is no exception." p. 2 [quote]
- Headline table: Global North 22.90% in H1 2025 and 24.70% in H2 2025 (+1.8); Global South 13.10% and 14.10% (+1.0); World 15.10% and 16.30% (+1.2). p. 2, table [paraphrase]
- The headline claim: "adoption in the Global North grew nearly twice as fast as in the Global South. As a result, 24.7 percent of the working age population in the Global North is now using these tools, compared to only 14.1 percent in the Global South." p. 2 [quote]
- The gap: "Adoption in the Global North grew almost twice as fast as in the Global South, widening the gap from 9.8 to 10.6 percentage points." p. 5 [quote]
- Where the gains were: "Of the ten countries with the largest increases in AI adoption share, all are high-income economies." p. 5 [quote]
- The leaders and the credited cause: "Countries that have invested early in digital infrastructure, AI skilling, and government adoption, such as the United Arab Emirates, Singapore, Norway, Ireland, France, and Spain, continue to lead." p. 3 [quote]
- Top of the table: the UAE "with 64.0 percent of the working age population using AI at the end of 2025, compared to 59.4 percent earlier in the year"; Singapore "in second place with 60.9 percent adoption". p. 3 [quote]
- The United States: "it fell from 23rd to 24th place in AI usage among the working age population, with a 28.3 percent usage rate." p. 3 [quote]
- Appendix rows, H1 2025 then H2 2025: United States 26.30%, 28.30% (p. 14); China 15.40%, 16.30% and India 14.20%, 15.70% (p. 15); Nigeria 8.70%, 9.30% and Kenya 7.80%, 8.10% (p. 16); Ethiopia, Tanzania and Uganda each 6.40%, 6.80%, and Cambodia 4.60%, 5.10% (p. 17). appendix, pp. 14-17 [paraphrase]
- COMPUTED from the appendix (command in facets/D1.log.md): 147 rows; highest 64.0% (UAE), lowest 5.1% (Cambodia), a ratio of 12.55; 18 economies at 30% or more and 55 below 10%; 36 rows share an identical H1 and H2 pair with at least two other rows (12 rows at 8.7% then 9.3%; 8 at 6.4% then 6.8%; 5 at 7.0% then 7.8%; 4 at 8.9% then 9.7%; 4 at 8.3% then 9.0%; 3 at 5.1% then 5.6%); Jamaica and Ukraine fall by 0.1. appendix, pp. 14-17 [paraphrase]
- COMPUTED from the p. 2 table (command in facets/D1.log.md): the gap is 9.8 then 10.6 points; the point gains stand at 1.8 to 1.0; relative growth is 7.86% in the North, 7.63% in the South and 7.95% for the world; the North-to-South ratio is 1.748 then 1.752. p. 2, table [paraphrase]
- The case against, price and access: "By releasing its model under an open-source MIT license and offering a completely free chatbot, DeepSeek removed both financial and technical barriers that limit access to advanced AI." p. 3 [quote]
- The case against, Africa: "In Africa in particular, DeepSeek usage is estimated to be 2 to 4× higher than in other regions." p. 10 [quote]
- The case against, what the report gives as the reasons: DeepSeek's "strongest adoption" is in "China, Russia, Iran, Cuba, and Belarus", and its popularity across Africa "is aided by strategic promotion and partnerships with firms such as Huawei." p. 3 [quote]; adoption surged in "places where U.S. services face restrictions or where foreign tech access is limited." p. 10 [quote]; "Chinese technology companies, including DeepSeek and infrastructure partners like Huawei, actively promoted and deployed the platform in African markets through partnerships, outreach, and integration with telecom services." p. 11 [quote]
- The case against, the forecast: "DeepSeek has clearly lowered entry barriers for millions, suggesting that the next billion AI users may emerge not from traditional tech hubs but from the Global South, enabled by open-source innovation." p. 11 [quote]
- The same page's qualification: "The rapid spread of an open model also raises questions about standards and safety, as open-source systems can propagate widely with limited oversight." p. 11 [quote]
- The case against, language: on a Korean university-entrance benchmark, "GPT-3.5 (the best model available on the free tier at the time) scored 16, GPT-4o reached 75, and GPT-5 achieved 100." p. 8 [quote]; the report draws the lesson for under-represented languages that "as models expand and deepen linguistic coverage, usage is likely to follow". p. 8 [quote]
- The case against, skill: the image feature that went viral in Korea in April 2025 needed "no technical skills required, instantly shareable results", and the report says it brought AI to millions of first-time users. p. 9 [quote]
- Method behind the measure, from the technical paper the report cites as [1] (Misra et al., arXiv 2511.02781, saved at D1/misra2025measuring/ and read for method only; page numbers are that paper's): the count starts from telemetry of Windows desktop and tablet users (p. 2); only users with at least 90 minutes of use of the listed AI sites in a month are counted (p. 3); where many users opt out of telemetry the country's value is blended with the global average, more heavily the lower the opt-in rate (p. 3); desktop penetration and a mobile-to-desktop ratio scale the count up, and the denominator is the population aged 15-64 (pp. 2, 4); economies with little traffic or under 2 million people are pooled into regions, for example an East Africa region of Burundi, Eritrea, Ethiopia, Somalia, South Sudan, Sudan, Tanzania and Uganda (p. 5); 111 economies have economy-specific estimates (p. 9); telemetry is limited in Russia, Iran and partly China (p. 5); the authors call the metric inherently biased toward desktop platforms and the Microsoft user demographic (p. 12). Misra et al. 2025, pp. 2-5, 9, 12 [paraphrase]
- From the same technical paper, on the barrier: in the 15 economies with the lowest internet penetration the AI user share among the connected population averages 23%, against 20% for the other economies with country-specific data, while their overall share averages 9% against 17%; the authors conclude the main barrier there is access, not lack of demand among those online. Misra et al. 2025, p. 9 [paraphrase]

## Critical notes

Interested source; corroborate. Microsoft sells products the measure counts and runs skilling programmes of the kind
the report credits. Corroboration, figure by figure:

- Direction of the gradient (richer economies use more): corroborated by liu2026who (World Bank staff, web-traffic
  data to March 2024; median ChatGPT visits per internet user in high-income economies 5.3 times those in
  lower-middle-income economies, its printed p. 28) and, from another firm's own data, by anthropic2025economic
  (interested; a 1% rise in GDP per head goes with a 0.7% rise in Claude use per head, its Chapter 2).
  chatterji2025how is not counted: its text reports growth by income band (its printed p. 27) and states no levels
  by income.
- Levels (world 16.3%, North 24.7%, South 14.1%; UAE 64.0%; Singapore 60.9%; every country row): no corroboration
  found.
- United States 28.3%: not corroborated. bick2024rapid's survey has 39.6 per cent of US adults aged 18-64 using
  generative AI in its August and November 2024 waves (its p. 10), by self-report and for any use. The two figures
  measure different things and neither checks the other.
- DeepSeek in Africa (2 to 4 times): no corroboration found; the report's own source is a news item (its ref. [3]),
  not opened.
- Korean benchmark scores: the report's source is a public leaderboard (its ref. [8]), not opened; no corroboration
  found.

Limits, from the files read:

- "Widening" holds in percentage points only. In proportional terms the two regions grew alike (7.86% and 7.63%) and
  the North-to-South ratio did not move (1.748, 1.752). "Nearly twice as fast" is 1.8 points against 1.0. Two
  half-years are compared; the report gives no interval or error for any figure.
- What is counted is narrower than "have used a generative AI product": a desktop user with at least 90 minutes a
  month, scaled to the population by Microsoft's factors (Misra et al., pp. 2-4). People who reach AI only by phone
  enter through a scaling ratio, not by observation.
- The appendix prints 147 economy rows; 36 of them repeat a value shared with at least two others (computed above),
  which fits the technical paper's pooling of low-traffic economies into regions. The report does not mark these
  rows (searched report_flow.txt for "grouped": none; "regional": two hits, neither about the table).
- The denominator shifts: "working age population" (pp. 2, 3) and "the world's population" (p. 5) are used for the
  same series. "Global North" and "Global South" are not defined in the report.
- Slips: the UAE's change is 4.6% on p. 4 and 4.50% on pp. 6 and 14; the US change is 2.0% on p. 4 and 2.10% on
  p. 14; p. 7 says "In just three months" of a half-year comparison; p. 18 carries "©2022".
- Nothing by gender, age, education, occupation, language spoken or income within a country.
- The causes it names (skilling and government adoption for the leaders; Korean-language quality and a viral feature
  for South Korea; a free open model for Africa) are narrative. No comparison or test backs them.
- The DeepSeek passage is not a plain case of a free tool spreading unaided. The same pages put its strongest use
  where US services are restricted (p. 10) and say Chinese firms promoted and deployed it in African markets with
  telecom partners (pp. 3, 11). The report offers price, restriction and promotion together and separates none of
  them.
- The technical paper, in its own words, on access and skill: the comparison "strongly suggests that the primary
  barrier to wider AI use in these nations is access, not a lack of demand among those already online" (Misra et
  al., p. 9); "it is difficult to use AI without having basic digital skills" (p. 8); "newly connected users may
  differ from early adopters in digital skills or access quality, potentially moderating the pace of AI uptake",
  so that investment should include "digital literacy programs tailored to these future users" (p. 11). The same
  page reports a Spearman correlation of 0.83 between GDP per capita and AI user share (p. 11). These quotations
  are from `D1/misra2025measuring/arxiv_2511.02781.txt`, not from the file at `local_path`.

Corrected by the Fable read (D1): (1) Bearing, last clause: "which puts the barrier at connection, not competence"
replaced by the verifier's wording, which I confirmed at Misra et al. pp. 8, 9 and 11. The paper's contrast is
access against demand; it says AI is hard to use without basic digital skills and asks for digital-literacy
programmes. (2) Summary: "to have spread most in Africa" was wrong. The report puts DeepSeek's strongest adoption
in China, Russia, Iran, Cuba and Belarus (p. 3) and says use in Africa is 2 to 4 times that of other regions
(p. 10). (3) Key fact and note added: the report's own reasons for the spread include restricted US services and
promotion by Chinese firms (pp. 3, 10, 11), so the counter-case in the bearing now carries them. (4) Bearing: "use
tracks national income" is not a sentence of the report; it is now given to the technical paper's correlation
(p. 11) and to the report's North and South figures. (5) Corroboration: chatterji2025how removed from the cards
said to corroborate the gradient; the figures from liu2026who and anthropic2025economic were checked in those
cards' saved sources and are now stated. All computed figures were re-run and stand.

Bearing: supports F1 and diffusion (the Global North is 10.6 points above the Global South; the ten largest gains
are all in high-income economies; the lowest rows are a twelfth of the highest; the technical paper reports a rank
correlation of 0.83 between GDP per head and AI user share, Misra et al., p. 11). Supports E14 and F5 from the
present side: a vendor's progress figure whose "widening" depends on the unit chosen, whose count is narrower than
its wording and whose table repeats pooled rows. Contests (counter), with limits: the firm's own report says a
free product removed financial and technical barriers, that use follows language coverage, and that a feature
needing no skill brought in first-time users; the same report ties the free product's spread to restricted US
services and to promotion by Chinese firms (pp. 3, 10, 11) and tests none of these causes. Its technical paper
finds people online in the least-connected economies using AI at or above the average rate and reads this as a
barrier of access, not of demand (Misra et al., p. 9); the same paper says AI is hard to use without basic
digital skills (p. 8) and asks for digital-literacy programmes for the newly connected (p. 11), so it does not set
connection against competence.
