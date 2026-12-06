---
citekey: brynjolfsson2025generative
title: Generative AI at Work
authors: Brynjolfsson, Erik; Li, Danielle; Raymond, Lindsey R.
year: 2025
doi: 10.1093/qje/qjae044
source_basis: partial-text
pages_read: the authors' arXiv copy (v2, 6-7 Nov 2024), not the version of record. Title page and abstract; printed pp. 1-5, 7-8, 10-22, 34-36; Table 2 (p. 55), Table 3 (p. 56), Table A.6 (p. 84); printed pp. 24-26 (§5.2, outages) opened by the Fable read. Not read: §5.3-§6 in full, the figures, the other appendix tables
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12/D1/brynjolfsson2025generative/arxiv_2304.11771.pdf
sha256: 146dcc7459824f0f1fe4a1f9ac7e8be06ee098b8b34e686a75131b77e42ce951
verified: corrected
structure_sections: counter; diffusion; F2; E13
type: article
venue: The Quarterly Journal of Economics 140(2), 889-942 (version of record, not opened); read as arXiv:2304.11771v2
source_url: https://arxiv.org/pdf/2304.11771
record_check: crossref https://api.crossref.org/works/10.1093/qje/qjae044 (Brynjolfsson, Li, Raymond; QJE 140(2), 889-942); OpenAlex lists arXiv 2304.11771 as the submitted version; the publisher page returned a 403 challenge on 2026-12-02 and was not opened
facet: D1
supersedes: none
written: 2026-12-02
---

## Summary

Read: the authors' arXiv copy of November 2024 in part (introduction, setting, rollout, main results, heterogeneity
by skill and tenure, conclusion and three tables); the journal version was blocked and was not opened, so page
numbers are the preprint's. The paper studies the staggered rollout, in late 2020 and early 2021, of a GPT-based
assistant that suggests replies to 5,172 customer-support agents of one software firm, 89 per cent of them outside
the United States, mainly in the Philippines. Difference-in-differences estimates put the gain at 0.30 resolutions an hour, about 15 per cent. The
gain is concentrated at the bottom: the lowest skill quintile gains about 0.5 resolutions an hour, the highest
gains nothing and loses a little quality, and agents with two months' tenure and the tool match untreated agents
with more than six. The authors set this against the skill-biased pattern of earlier computer technology and
explain it as the tool passing the best agents' practice to the rest. The agents received one three-hour onboarding
session and no further training. The authors limit the claim to one tool, one firm and one occupation, observe no
wages, and say the longer-run response may favour higher-skill workers.

## Key facts it relies on

- Design and headline: "We study the staggered introduction of a generative AI-based conversational assistant using data from 5,172 customer support agents. Access to AI assistance increases worker productivity, as measured by issues resolved per hour, by 15% on average, with substantial heterogeneity across workers." abstract [quote]
- Who gains: "Less experienced and lower-skilled workers improve both the speed and quality of their output while the most experienced and highest-skilled workers see small gains in speed and small declines in quality." abstract [quote]
- The tool: built on OpenAI's GPT family; it gives agents real-time suggested replies, and agents "are free to ignore or edit the AI’s suggestions". printed p. 2 [quote]
- Main estimate: "the deployment of AI increases RPH by 0.30 chats or 15.2%". printed p. 16 [quote]. Table 2, column 3 (agent, year-month and tenure fixed effects): 0.301, standard error 0.0329, 12,295 agent-months, DV mean 2.176; column 1 (time and location effects only) 0.469 (0.0325); column 2 (adding agent effects) 0.371 (0.0318). Table 2, printed p. 55 [paraphrase]
- Base for the percentages: outcomes are in levels and the authors "report percentage changes off the baseline pre-treatment means"; the pre-treatment mean for column 1 is 1.97. printed pp. 15-16 [quote]
- Other outcomes, Table 3: average handle time -3.746 minutes (0.369); chats per hour 0.365 (0.0345); resolution rate 0.0132 (0.00882), not significant; net promoter score -0.119 (0.524), not significant. Table 3, printed p. 56 [paraphrase]
- By skill: "the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a 0.5 increase or 36% increase in resolutions per hour. In contrast, AI assistance does not lead to any productivity increase for the most skilled workers (rightmost side)." printed p. 19 [quote]
- By skill, the coefficients: Q1 (lowest) 0.527 (0.049); Q2 0.315 (0.056); Q3 0.302 (0.043); Q4 0.261 (0.055); Q5 (highest) 0.015 (0.065); 12,295 agent-months. Table A.6, column 1, printed p. 84 [paraphrase]
- By tenure at deployment: under 1 month 0.707 (0.067); 1-2 months 0.388 (0.042); 3-6 months 0.361 (0.067); 7-12 months 0.337 (0.054); over 12 months 0.028 (0.059); 8,148 agent-months. Table A.6, column 2, printed p. 84 [paraphrase]
- COMPUTED 95% intervals, estimate ± 1.96 standard errors (command in facets/D1.log.md): overall 0.301 [0.237, 0.365]; Q1 0.527 [0.431, 0.623]; Q5 0.015 [-0.112, 0.142]; tenure under 1 month 0.707 [0.576, 0.838]; over 12 months 0.028 [-0.088, 0.144]; resolution rate 0.0132 [-0.004, 0.030]. Tables 2, 3 and A.6 [paraphrase]
- The top loses quality: for the highest-skilled workers the authors find "small but statistically significant decreases in resolution rates and customer satisfaction". printed p. 19 [quote]
- The experience curve: "treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure." printed p. 2 [quote]
- Against skill bias: "These results contrast, in spirit, with studies that find evidence of skill-biased technical change for earlier waves of computer technology and robotics". printed p. 2 [quote]
- Mechanism offered: "generative AI tools may function by exposing lower-skill workers to the best practices of higher-skill workers." printed p. 19 [quote]
- Learning: "we provide evidence that exposure to AI leads to durable changes in worker skills. We find that workers exposed to AI recommendations continue to perform better during outages". printed p. 22 [quote]; of the outage estimates the authors say "our estimates are noisy" and that "AI outages are rare and not necessarily random". printed pp. 25-26 [quote]; the conclusion says the gains "in part reflect durable worker learning rather than rote reliance on AI suggestions". printed p. 34 [quote]
- Training given: "Agents gained access to the AI tool only after completing a three-hour online onboarding session conducted by the AI firm." printed p. 12 [quote]; "After their initial onboarding session, workers were not given any additional training on how to use the AI software." printed p. 13 [quote]
- Who the workers are: "Most of the agents in our sample, 89%, are located outside of the United States, mainly in the Philippines." printed p. 13 [quote]
- Not an experiment: access followed "a small randomized pilot involving a small number of agents"; its timing "was influenced by two key factors: bottlenecks in the onboarding process due to limited training resources, and the firm’s overall budget for AI assistance." printed p. 12 [quote]. The pilot covered about 50 workers and the authors lack its control group. printed p. 17 [paraphrase]
- Limit, scope: "our findings apply for a particular AI tool, used in a single firm, within a single occupation, and should not be generalized across all occupations and AI systems." printed p. 34 [quote]
- Limit, wages: "Unfortunately, our data do not allow us to observe changes in wages, overall labor demand, or the skill composition of workers hired at the firm." printed p. 4 [quote]
- Limit, who keeps the gain: "workers may eventually be subject to a ratchet effect if AI assistance leads performance targets to be readjusted upwards." printed p. 35 [quote]; "the firm could field the same number of customer support issues with 12% fewer worker-hours." printed p. 35 [quote]; the authors state the 12% for the case in which "customer demand for assistance is inelastic", call it a "back-of-the-envelope calculation", and give the opposite case (better service may raise demand for support and so for labour) in the next sentence. printed p. 35 [quote]
- Limit, the longer run: the authors say demand for lower-skill labour may rise within the occupation while the equilibrium response shifts demand across occupations toward higher-skill workers. printed pp. 3-4 [paraphrase]
- On training and uptake, citing another study: "workers’ willingness to use AI depends critically on access to training and on regulations such as those related to data confidentiality." printed p. 35 [quote]

## Critical notes

- Version: the file read is the authors' preprint (arXiv v2, dated 7 November 2024 on its title page). The journal
  article carries a CC BY-NC licence in the Crossref record, but the publisher's page answered with a challenge page
  and was not opened. Numbers and wording may differ in the version of record; check there before any figure is
  used. A library user finds it in QJE 140(2), 889-942.
- The estimates come from a staggered rollout analysed by difference-in-differences, not from random assignment.
  Rollout timing depended on onboarding capacity and budget (printed p. 12). The authors report robustness to other
  estimators (printed pp. 15 and 18; the appendix tables were not read).
- The effect by skill is for a suggestion tool trained on the firm's own best agents' chats, in a job with a stable
  set of problems. The authors themselves name a counter-case: their conclusion cites Otis et al. (2023) and Perry
  et al. (2022) for "instances in which AI adoption has limited or even negative effects" (printed pp. 34-35). The
  reference list gives Otis et al. as a December 2023 paper with the title of the study carded as otis2025uneven.
  That card rests on the October 2025 version, in which low performers lost; the 2023 version was not opened.
- "Low-skill workers gain most" here means output per hour of agents already hired, trained by the employer and
  given the tool by the employer. The paper has no pay data. The managers the authors spoke to "believed that
  workers may have received higher performance pay as a result of AI assistance", and cautioned that the gain "may
  not be long lived because it is common practice to adjust performance targets if too many agents were hitting
  the goals" (printed p. 35). Top agents' chats supply many of the tool's training examples, and the authors ask
  whether workers should be paid for that data (printed pp. 4, 35-36).
- The tool was deployed in 2020-21 and suggests text to a person who decides. It is not an agent acting alone, so
  the paper does not test whether agents lower the competence demanded.
- No comparison of trained and untrained users: every treated agent had the same three-hour session.
- The published abstract differs from the arXiv abstract quoted above. The Crossref record for the journal article
  (fetched by the Fable read, 2 Dec 2026) prints "AI–based", "customer-support agents", a comma after "output", and
  the added sentence "The effects vary significantly across different agents." between the card's first two
  quotations. The body of the version of record is UNVERIFIED: nobody in this run opened it.

Corrected by the Fable read (D1): (1) bearing, "the best-identified workplace study" removed: the pages read make
no such ranking, and the estimates come from a staggered rollout, not random assignment (printed pp. 12, 15);
wording taken from VERIFY_V-2 and confirmed. (2) Bearing, "finds the workers learning from the tool" narrowed to
what the authors claim (printed pp. 22, 34) with their own caution on the outage estimates (printed pp. 25-26).
(3) The note on pay left out the first half of the sentence it rests on (the managers believed workers may have
received higher performance pay, printed p. 35); now quoted in full. (4) The 12% quotation now carries its
condition (inelastic demand) and the opposite case the authors give next. (5) The learning quotation now starts at
"we provide evidence that", which the cut had dropped. (6) "did harm" replaced by the authors' words, "limited or
even negative effects". (7) Summary: "most of them in the Philippines" corrected to the source's 89 per cent
outside the United States, mainly in the Philippines (printed p. 13). (8) Locator for the robustness statement
corrected to printed pp. 15 and 18. All 21 quotations are exact against the arXiv copy; every number matches
Tables 2, 3 and A.6; the six computed intervals were recomputed and stand.

Bearing: contests (counter): a large single-firm study (5,172 agents; a staggered rollout analysed by
difference-in-differences, not randomised) finds the least skilled and newest workers gaining most (0.527 against
0.015 resolutions an hour by quintile), with a three-hour introduction and no further training. The authors report
evidence that the gains "in part reflect durable worker learning" (printed p. 34), from outage periods whose
estimates they call noisy (printed pp. 25-26). Narrows F2 and E13: the gain measured is output, the employer sets
the targets and holds the tool, the top quintile loses quality, and the authors refuse the generalisation. Tag
diffusion: evidence on who benefits once the tool is provided.
