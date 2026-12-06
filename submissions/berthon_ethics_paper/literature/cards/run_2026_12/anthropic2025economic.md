---
citekey: anthropic2025economic
title: Anthropic Economic Index report: Uneven geographic and enterprise AI adoption
authors: Appel, Ruth; McCrory, Peter; Tamkin, Alex; Stern, Michael; McCain, Miles; Neylon, Tyler
year: 2025
doi: null
source_basis: partial-text
pages_read: Introduction with its sub-sections; Chapter 1 overview, "Directive automation is accelerating", "Looking ahead" and the chapter's notes; Chapter 2 overview, "Claude diffusion across the globe", "Zooming into leading and emerging countries", "Geographic patterns in human-AI collaboration", Conclusion and notes; Chapter 3 "Cost per task and substitution patterns across tasks", Conclusion and notes; Concluding remarks; citation block. Not read: Chapter 1 task sub-sections, Chapter 2 United States and task-pattern sub-sections, most of Chapter 3, the figures
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12/D1/anthropic2025economic/page.html
sha256: e877f0089bace3e5bd874a03c255e74d531020bdf8ae6f22e6c68485a62dff09
verified: corrected
structure_sections: diffusion; F1; counter
type: report
venue: anthropic.com, Anthropic Economic Index, published 15 September 2025
source_url: https://www.anthropic.com/research/anthropic-economic-index-september-2025-report
record_check: publisher page fetched 2026-12-02; the page header reads "Published Sep 15, 2025" and its own citation block gives six authors, the title and date 2025-09-15; no DOI on the page
facet: D1
supersedes: none
written: 2026-12-02
---

## Summary

Read: the introduction, the automation section of Chapter 1, the cross-country sections of Chapter 2, the cost
section and conclusion of Chapter 3, and the concluding remarks; the task, United States and most enterprise
sections were not read. The report analyses one million Claude.ai conversations from one week in August 2025 by
country, and one million API transcripts. It defines an index, a country's share of Claude use divided by its share
of the world's working-age population, and finds use concentrated in small, rich, technically advanced economies:
Israel at 7 and Singapore at 4.57 against India at 0.27 and Nigeria at 0.2, with a cross-country elasticity of use
to GDP per head of 0.7. The authors say this repeats the early concentration of past technologies and warn that
benefits may concentrate in already-rich regions. They also report that conversations in which the user hands over
a whole task rose from 27 to 39 per cent in eight months, and that lower-use countries delegate more while
higher-use countries use the tool more collaboratively. On the enterprise side they find 77 per cent of API use
automated and little sensitivity of use to cost. The introduction states the counter-case in one line: adoption
is fast because the tool is useful, runs on existing infrastructure and needs no specialised training.

## Key facts it relies on

- Speed and ease, the firm's own statement: rapid adoption reflects usefulness, deployability on existing digital infrastructure, "and its ease of use—by just typing or speaking—without specialized training." Introduction, para. 1 [quote]
- Speed against earlier technologies: "Even the rapidly-adopted internet took around five years to hit adoption rates that AI reached in just two years." Introduction, para. 2 [quote]
- Concentration as the normal early pattern: "a hallmark of early technological adoption is that it is concentrated—in both a small number of geographic regions and a small number of tasks in firms." Introduction, para. 4 [quote]
- The index: "For each geography, we calculate its share of Claude usage, and its share of the working-age population (ages 15-64). We then calculate the AUI by dividing these shares" Chapter 2, "Per capita usage of Claude is concentrated in technologically advanced countries" [quote]
- The data: "Data in this section covers 1 million Claude.ai Free and Pro conversations from August 4 to 11, 2025"; "The unit of observation is a conversation with Claude on Claude.ai, not a user"; countries are assigned from the IP address of each conversation, and conversations from VPN, anycast or hosting services are excluded. Chapter 2, note 2 [quote]
- Totals: the United States has 21.6% of global use, India 7.2%, Brazil 3.7%. Chapter 2, "Total Claude usage is highest in the US" [paraphrase]
- Top of the index: "Israel leads global per capita Claude usage with an Anthropic AI Usage Index of 7"; "Singapore follows at 4.57, while Australia (4.10), New Zealand (4.05) and South Korea (3.73) round out the top five countries in terms of per capita Claude usage." Chapter 2, same sub-section [quote]
- Large rich economies: United States 3.62, Canada 2.91, United Kingdom 2.67, France 1.94, Japan 1.86, Germany 1.84. Chapter 2, "Zooming into leading and emerging countries in terms of per capita usage" [paraphrase]
- Bottom of the index as named: "This includes Bolivia (0.48), Indonesia (0.36), India (0.27), and Nigeria (0.2)." Chapter 2, "Zooming into leading and emerging countries in terms of per capita usage" [quote]
- COMPUTED from those index values (command in facets/D1.log.md): Israel to Nigeria 35.0; Singapore to India 16.9; United States to India 13.4; United States to Nigeria 18.1. Chapter 2 [paraphrase]
- Income: "with a 1% increase in GDP per capita being associated with a 0.7% increase in Claude usage per capita." Chapter 2, "Zooming into leading and emerging countries in terms of per capita usage" [quote]; the figure behind it includes only countries with at least 200 conversations in the sample. Chapter 2, Figure 2.4 caption [paraphrase]
- What the authors say the leaders have: "Overall, these economies can leverage their educated workforces, robust digital infrastructure, and innovation-friendly policies to create fertile conditions for AI." Chapter 2, "Zooming into leading and emerging countries in terms of per capita usage" [quote]
- Causes the authors list, untested: digital infrastructure, economic structure, regulatory environment, awareness and access, trust and comfort. Chapter 2, same sub-section [paraphrase]
- The warning: "If the productivity gains are larger for high-adoption economies, current usage patterns suggest that the benefits of AI may concentrate in already-rich regions—possibly increasing global economic inequality and reversing growth convergence seen in recent decades." Introduction, "The geography of AI adoption" [quote]
- Delegation is rising: "The share of directive conversations sampled from Claude.ai conversations jumped from 27% in V1 in late 2024 to 39% in V3." Chapter 1, "Directive automation is accelerating" [quote]; "This is the first report where automation usage exceeds augmentation usage." Chapter 1, same section [quote]
- Why, in the authors' first reading: "As models improve at anticipating user needs and producing high-quality outputs on first attempts, users may need fewer follow-up refinements." Chapter 1, same section [quote]
- The authors' other readings of the rise: "The jump in directive usage could also signal growing confidence in delegating complete tasks to AI, a form of learning-by-doing." Chapter 1, "Directive automation is accelerating" [quote]; "This could also be due to changes in the underlying user base." Chapter 1, "Looking ahead" [quote]. They do not choose between the readings and call the question "an important area of inquiry for future research". Chapter 1, same sections [paraphrase]
- A measurement caveat on that rise: the classifier model changed between reports; rerun with the older classifier the rise remains, at 45% automation against 49%. Chapter 1, note 4 [paraphrase]
- Who benefits, in the authors' second reading: "it may lead to higher wages for those with the greatest ability to adapt to technological change, even as those with lower ability to adapt face job disruption." Chapter 1, same section [quote]
- The argument that the tool supplies the skill, credited to Anton Korinek: "AI itself might accelerate the diffusion and economic impact of AI to the extent that it plays the role that skilled workers played in the past in figuring out how to effectively wield new technologies in novel settings." Chapter 1, note 5 [quote]
- The same note, on schooling: "Nelson and Phelps, 1966 Investment in Humans, Technological Diffusion, and Economic Growth is a classic reference for the value of education in equipping workers to adapt to change." Chapter 1, note 5 [quote]
- Who delegates: "As Claude usage per capita increases, countries shift from automation-focused to augmentation-focused usage." Chapter 2, "Geographic patterns in human-AI collaboration" [quote]; the authors call the result somewhat counter-intuitive and their explanations speculation. Chapter 2, same section [paraphrase]
- Policy line: "policymakers need to pay attention to local concentration of AI use and adoption, and address the risk of deepening digital divides." Chapter 2, Conclusion [quote]
- Price, across tasks: "each 1% cost increase is associated with a 0.29% reduction in usage frequency in our sample of API transcripts"; "a 10% cost reduction for a particular task would only increase usage by around 3%." Chapter 3, "Cost per task and substitution patterns across tasks" [quote]
- The authors' caution on that price finding: "With the important caveat that this should be viewed as a preliminary exploration, this is what we find." Chapter 3, "Cost per task and substitution patterns across tasks" [quote]
- The limit on that price finding: "This is different from studying whether overall Claude usage is sensitive to external competitive pricing pressures." Chapter 3, note 11 [quote]
- Enterprise use: "The 77% automation rate suggests enterprises use Claude to delegate tasks, rather than as a collaborative tool." Chapter 3, Conclusion [quote]
- The closing judgment: "And yet early AI adoption is strikingly uneven." Concluding remarks, para. 1 [quote]; "These patterns risk creating divergence. If AI's productivity gains concentrate in already-prosperous regions and automation-ready sectors, existing inequalities could widen rather than narrow." Concluding remarks, para. 3 [quote]
- And its qualification: "The patterns of highly concentrated use that we observe today may yet evolve towards a broader distribution" Concluding remarks, last paragraph [quote]

## Critical notes

Anthropic-authored; corroborate. Interested source as well: the firm reports on its own product from its own logs.
The drafter of this card is a Claude model, made by the same firm; so is the verifier, and so is the Fable reader
who checked the card against the saved page (Claude, made by Anthropic). The lead should weigh the card with that
in mind. Corroboration, claim by claim:

- Use rises with national income: corroborated in direction by liu2026who (independent; web traffic to March 2024)
  and by microsoft2026global (another vendor's telemetry). The elasticity of 0.7 itself: no corroboration found;
  liu2026who's baseline coefficient on log GDP per head for ChatGPT visits is 0.538 (its Table 3, column 1, with
  internet-user share, population and the 20-34 age share already in the regression), on a different measure.
- The index values by country: no corroboration found. They describe one product with a small market share in
  many countries, so a low value can mean that people there use another product. microsoft2026global reports a
  free competitor (DeepSeek) whose use in Africa it estimates at 2 to 4 times that of other regions (its p. 10);
  this report finds many African countries below an index of 1. The product is also not offered everywhere: the
  map note speaks of countries marked "Claude not available" (Chapter 2, note 5).
- Rise of directive use from 27 to 39 per cent: no corroboration found. The report's own note 4 says the
  classifier changed between waves.
- Lower-use countries delegate more: no corroboration found; the authors offer speculation only.
- Price elasticity of -0.29 across tasks: no corroboration found. emberson2026plunging covers what prices did,
  not how use responded.
- Adoption faster than the internet and the PC: the report's source for the 40 per cent figure is a Gallup survey
  (its introduction, note 1, not opened); for the comparison it cites Bick, Blandin and Deming (note 2), carded as
  bick2024rapid, which is the independent card. The "around five years" for the internet is this report's reading:
  the pages of Bick et al. read give internet adoption of 20 per cent in year two and 60 per cent in year seven
  (its printed p. 14) and do not state a five-year figure.

Limits, from the sections read:

- One week of one product's consumer traffic (Free and Pro); a conversation is the unit, not a person; location by
  IP address. Countries with fewer than 200 sampled conversations are left out of the income figure, which removes
  the lowest-use countries from the estimate.
- The index divides by working-age population, not by people online; it mixes access to the internet, access to
  this product and choice of this product.
- Nothing by gender, age, education or occupation of the user in the sections read.
- Slips: Singapore is 4.6x in the introduction, 4.5 times in the Chapter 2 overview and 4.57 in the Chapter 2 text;
  the tier definition gives "Lower Middle (25%-75%)".
- The causes of the country pattern are listed, not tested. The divergence warning is conditional ("If the
  productivity gains are larger for high-adoption economies").

Corrected by V-2: the quotation of the warning under Key facts now starts at the sentence's opening clause,
"If the productivity gains are larger for high-adoption economies," which the earlier cut left out (Introduction,
"The geography of AI adoption"). The rest of the quotation is unchanged. The verifier is also a Claude model, made
by the firm that wrote this source.

Corrected by the Fable read (D1): (1) Bearing: "the firm itself warns of divergence" now carries the condition, in
the verifier's wording, which I confirmed on the page: the Introduction's sentence begins with "If", and Concluding
remarks, para. 3, says the patterns "risk creating divergence" and goes on with an "If". (2) Bearing: "whole-task
delegation is rising as models improve, which lowers what the user must do" stated one of the authors' three
readings as the finding and added an inference of the drafter's. The page offers better models, learning-by-doing
and a changed user base, and chooses none (Chapter 1, "Directive automation is accelerating" and "Looking ahead");
the bearing now says so, and the two other readings are added as key facts. (3) Bearing: "credits the argument that
the tool can stand in for the skilled worker" hardened note 5, which says AI "might" do this "to the extent that" it
plays that part; reworded, and the note's opening sentence on the value of education added as a key fact. (4)
Bearing: the price clause now carries the authors' "preliminary exploration" and note 11. (5) Cross-card wording:
"unconditional coefficient" for liu2026who's 0.538 corrected to the baseline column with its three controls (checked
in Liu and Wang, Table 3, printed p. 33); "large shares in several low-index regions" replaced by what the Microsoft
report says (its p. 10). (6) Summary: the introduction's first reason (usefulness) restored. (7) Note added that
"around five years" is not a figure in the pages of Bick et al. read. Every number and the four ratios were
re-checked (35.0, 16.9, 13.4, 18.1). The Fable reader is a Claude model made by Anthropic.

Bearing: supports F1 and diffusion: a model firm's own data show use tracking national income (an elasticity of
0.7 among countries with at least 200 sampled conversations), a 35-fold spread between the top and a named bottom
country, and the firm itself warns that divergence is a risk, on the condition that gains are larger where
adoption is higher. Contests (counter), at strength: the firm states that the tool needs no specialised training;
whole-task delegation rose from 27 to 39 per cent, and one of the three readings the authors offer is that better
models need fewer follow-up refinements (the others are learning-by-doing, which in their account favours those
most able to adapt, and a changed user base; they choose none); and its note records, as a possibility credited
to Anton Korinek, that AI might speed its own diffusion to the extent that it plays the part skilled workers once
played. The same note cites the value of education in equipping workers to adapt. Narrows the price argument:
across tasks, cheaper did not mean much more used, in what the authors call a preliminary exploration that does
not test sensitivity to overall prices (Chapter 3, note 11).
