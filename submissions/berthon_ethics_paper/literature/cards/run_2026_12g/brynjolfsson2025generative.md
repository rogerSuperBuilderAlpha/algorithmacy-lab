---
citekey: brynjolfsson2025generative
title: Generative AI at Work
authors: Brynjolfsson, Erik; Li, Danielle; Raymond, Lindsey
year: 2025
doi: 10.1093/qje/qjae044
source_basis: partial-text
pages_read: version of record (publisher's PDF), pp. 889-893, 899-912 (text and Tables I-III, Figure III note), 913-914, 919-922, 926, 933-936; p. 941 (reference entry for Otis et al. 2023, opened by the R-2 read). Not read: pp. 894-898, 915-918, 923-925, 927-932, the other references, and the Online Appendix (not part of the article PDF and not saved locally; Table A.VI, column (1) and four rows of column (2), was read on the page image by the lead, LIBRARY_L.md)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12g/GD/brynjolfsson2025generative/qjae044.pdf
sha256: 48784538b4bb3ce871cfe0cd3d9050476144a5ed5c982f743c4cca8f1bbecb87
verified: corrected
structure_sections: counter; diffusion; F2; E13
type: article
venue: The Quarterly Journal of Economics 140(2), 889-942 (Advance Access 4 Feb 2025); CC BY-NC 4.0
source_url: https://economics.mit.edu/sites/default/files/2026-11/GenerativeAIatWork_qjae044.pdf
record_check: crossref https://api.crossref.org/works/10.1093/qje/qjae044 (Brynjolfsson, Li, Raymond; QJE 140(2), 889-942; licence CC BY-NC 4.0; published online 2025-02-04, print 2025-04-08). The file is the OUP-typeset PDF (Creator OUP; footer "The Quarterly Journal of Economics (2025), 889–942"), hosted on the MIT Economics department site; the publisher's own PDF links answered with a challenge page (two attempts, 3 Dec 2026)
facet: GD
supersedes: literature/cards/run_2026_12/brynjolfsson2025generative.md
written: 2026-12-03
---

## Summary

Read: the version of record in part (introduction, setting, rollout, main results, heterogeneity by skill and
tenure, adherence, the outage analysis, customer treatment, attrition and conclusion); the Online Appendix is not in
the article PDF and was not opened. This card supersedes the run_2026_12 card, which read the arXiv preprint. The
paper studies the staggered rollout, in fall 2020 and winter 2021, of a GPT-3-based assistant that suggests replies
to 5,172 customer-support agents of a Fortune 500 business-software firm, 89 per cent of them outside the United
States, mainly in the Philippines. With agent and tenure fixed effects the gain is 0.30 resolutions an hour, 15.2 per
cent. The lowest skill quintile gains 0.5 resolutions an hour (36 per cent); the highest shows no significant change
in productivity and small, significant declines in resolution rate and customer satisfaction. Agents with two months'
tenure and the tool match untreated agents with more than six. The version of record adds findings the preprint
card did not carry: English fluency, gains largest for moderately rare problems, better customer treatment, lower
attrition among new agents, and top workers raising their adherence although it lowers their quality. Agents had one
three-hour onboarding session and no further training. The authors limit the claim to one tool, one firm and one
occupation, observe no wages, and warn of a ratchet in performance targets.

## Key facts it relies on

- Design and headline: "We study the staggered introduction of a generative AI–based conversational assistant using data from 5,172 customer-support agents. Access to AI assistance increases worker productivity, as measured by issues resolved per hour, by 15% on average, with substantial heterogeneity across workers." abstract, p. 889 [quote]; the next sentence, absent from the arXiv abstract: "The effects vary significantly across different agents." p. 889 [quote]
- Who gains: "Less experienced and lower-skilled workers improve both the speed and quality of their output, while the most experienced and highest-skilled workers see small gains in speed and small declines in quality." abstract, p. 889 [quote]
- Added in the version of record: "We also find evidence that AI assistance facilitates worker learning and improves English fluency, particularly among international agents." abstract, p. 889 [quote]; gains largest for moderately rare problems; customers more polite and less likely to ask for a manager. abstract, p. 889 [paraphrase]
- The firm and the tool: "a Fortune 500 firm that sells business-process software" p. 891 [quote]; the tool builds on GPT-3, fine-tuned on the firm's chats. pp. 891, 900 [paraphrase]; "The AI system is designed to augment agents, who remain responsible for the conversation and are free to ignore or edit the AI’s suggestions." p. 891 [quote]
- Whose practice trains it: "Our AI firm also up-weights the value of training chats if the chat was conducted by a top performer when training the AI." p. 900 [quote]
- Pay: "the managers we interviewed estimated that performance bonuses accounted for 20% to 40% of a typical agent’s total take-home pay." p. 900 [quote]
- Robustness: "Online Appendix Tables A.III and A.IV show that our results are robust to alternative weightings and clustering." p. 906 [quote]; "Our main difference-in-differences and event-study estimates are similar using robust estimators introduced in de Chaisemartin and D’Haultfœuille (2020), Sun and Abraham (2021), Callaway and Sant’Anna (2021), and Borusyak, Jaravel, and Spiess (2024), as well as using traditional two-way fixed effects OLS." p. 906 [quote]; the same statements with the appendix tables named, p. 910 [paraphrase]; the appendix tables A.II-A.V were not opened
- Base for the percentages: "We measure these outcomes in levels, and report percentage changes off the baseline pretreatment means." p. 904 [quote]
- Main estimate: "we find that the AI deployment increases RPH by 0.30 chats or 15.2%" p. 907 [quote]; without agent effects, "access to AI recommendations increases RPH by 0.47 chats, up 23.9% from their pretreatment mean of 1.97" p. 907 [quote]. Table II: column 3 0.301 (0.0329), 12,295 agent-months, DV mean 2.176; column 2 0.371 (0.0318); column 1 0.469 (0.0325), 13,192 agent-months, DV mean 2.123. Table II, p. 907 [paraphrase]
- Other outcomes, Table III: average handle time -3.746 (0.369); chats per hour 0.365 (0.0345); resolution rate 0.0132 (0.00882), not significant; NPS -0.119 (0.524), not significant. Table III, p. 909 [paraphrase]
- Instrumented check: when adoption dates are instrumented with company, office and team adoption, "resolutions increase by 0.55 CPH, compared with 0.30 in our main finding" p. 910 [quote]
- By skill: the lowest quintile, "who see an increase of 0.5 in RPH, or 36%. In contrast, AI assistance does not lead to any significant change in productivity for the most skilled workers (rightmost side)." p. 911 [quote]; for the highest-skilled, "small but statistically significant decreases in RRs and customer satisfaction" p. 911 [quote]. The quintile coefficients are reported in Online Appendix Table A.VI (Figure III note, p. 912) [paraphrase]
- By skill, the coefficients (lead's reading, not this card's drafter's or reader's): Table A.VI, "Heterogeneity of AI Impact by Skill and Tenure, Resolutions per Hour", column (1) By Skill at AI: Q1 (Lowest Skill) 0.527*** (0.049); Q2 0.315*** (0.056); Q3 0.302*** (0.043); Q4 0.261*** (0.055); Q5 (Highest Skill) 0.015 (0.065). Online appendix, Table A.VI, PDF p. 16, read on the page image by the lead (LIBRARY_L.md); the appendix file is not saved locally [paraphrase]
- By tenure, the coefficients (lead's reading, as above): column (2), < 1 mo. 0.707*** (0.067); 1-2 mos. 0.388*** (0.042); 3-6 mos. 0.361*** (0.067); 7-12 mos. 0.337*** (0.054). Online appendix, Table A.VI, PDF p. 16, read on the page image by the lead (LIBRARY_L.md) [paraphrase]. The fifth group (over 12 months, 0.028 (0.059)) and the agent-month counts (12,295 skill; 8,148 tenure) are on the superseded card at arXiv Table A.6, printed p. 84; LIBRARY_L.md does not record them, so they are UNVERIFIED against the version of record
- COMPUTED 95% intervals, estimate ± 1.96 standard errors (recomputed by the R-2 read, `python3` one-liner, 3 Dec 2026): overall 0.301 [0.237, 0.365] (Table II col. 3, p. 907); resolution rate 0.0132 [-0.004, 0.030] (Table III, p. 909); Q1 0.527 [0.431, 0.623]; Q5 0.015 [-0.112, 0.142]; tenure under 1 month 0.707 [0.576, 0.838] (the last three from the lead's reading of Table A.VI, above). The over-12-months interval on the superseded card rests on the unverified 0.028 and is not carried [paraphrase]
- Introduction's figure for the less skilled and less experienced together: "Less skilled and less experienced workers improve significantly across all productivity measures, including a 30% increase in the number of issues resolved per hour." p. 891 [quote]
- By tenure: agents with under one month of tenure improve by 0.7 resolutions an hour; no effect for those with more than a year. p. 914 [paraphrase]
- The experience curve: "treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure" p. 891 [quote]
- Against skill bias: "These results contrast, in spirit, with studies that find evidence of skill-biased technical change for earlier waves of computer technology and robotics" p. 891 [quote]
- Mechanism offered: "generative AI tools may function by exposing lower-skill workers to the best practices of higher-skill workers" p. 911 [quote]
- Top workers lean on the tool: "In our data, top workers increase their adherence to AI recommendations, even though those recommendations marginally decrease the quality of their conversations." p. 893 [quote]; the authors raise the possibility that some agents "may be overrelying on AI recommendations" (p. 920) [paraphrase]
- Learning: "We also find that experience with AI recommendations can lead to durable learning." p. 891 [quote]; of the outage estimates: "Because AI outages are rare, our estimates are noisy and could reflect differences in the types of chats that are seen during outage periods than during non-outage periods." p. 921 [quote]; the conclusion: "These productivity gains in part reflect durable worker learning rather than rote reliance on AI suggestions." p. 934 [quote]
- Training given: agents gained access after a three-hour "online session conducted by the AI firm" p. 901 [quote]; "After their initial onboarding session, workers received no additional training on using the AI software." p. 902 [quote]
- Who the workers are: "Most of the agents in our sample (89%) are located outside the United States, mainly in the Philippines." p. 902 [quote]
- Not an experiment: "AI assistance was introduced after a randomized control trial (RCT) involving a small number of agents." p. 901 [quote]; "Implementation varied among sites because of limited training resources and the firm’s overall budget for AI assistance." p. 901 [quote]; "In August 2020, our data firm conducted a pilot analysis involving approximately 50 workers, with about half randomized into treatment." p. 909 [quote]; the control-group data are missing. p. 909 [paraphrase]
- Attrition: "access to AI assistance is associated with the strongest reductions in attrition among newer agents, those with less than six months of experience." p. 934 [quote]; "These results should be taken with more caution relative to our main results because attrition occurs once per worker" p. 934 [quote]
- Limit, scope: "our findings apply for a particular AI tool, used in a single firm, in a single occupation, and should not be generalized across all occupations and AI systems." p. 935 [quote]
- Limit, wages: "Unfortunately, our data do not allow us to observe changes in wages, overall labor demand, or the skill composition of workers hired at the firm." p. 893 [quote]
- Counter-cases the authors name: "Indeed, recent work by Perry et al. (2023) and Otis et al. (2023) have found cases in which AI adoption has limited or even negative effects." p. 935 [quote]
- Pay, the managers' view: "Although we do not have access to compensation data, the managers we spoke to believed that workers may have received higher performance pay as a result of AI assistance, since these bonuses were typically tied to targets related to AHT and RRs." p. 935 [quote]
- Who keeps the gain: "it is common practice to adjust performance targets if too many agents were reaching the goals" p. 935 [quote]; "workers may eventually be subject to a ratchet effect if AI assistance leads performance targets to be readjusted upward." p. 935 [quote]
- Labour demand: "If customer demand for assistance is inelastic, then the productivity gains we document will likely translate into less demand for human labor." p. 935 [quote]; a "back-of-the-envelope" calculation gives the same volume with 12% fewer worker-hours, and the authors give the opposite case (demand for support rising) next. p. 935 [paraphrase]
- Training data and pay: "Top performers, in particular, contribute many of the examples used to train the AI system we study." p. 936 [quote]; "compensation policies that provide incentives for people to contribute to model training could be important" p. 936 [quote]
- Limit, the longer run: firms may hire more novices or seek AI that replaces labour; the equilibrium response may shift demand across occupations toward higher-skill workers. pp. 892-893 [paraphrase]

## Critical notes

- Changes from the preprint card (arXiv v2) to the version of record, found in the pages read:
  (1) agents 5,172 and the average gain 15% are unchanged; the NBER working paper w31161 (April 2023, revised
  November 2023; abstract page saved at `GD/brynjolfsson2025generative/nber/`) gives 5,179 agents, 14% on average and
  34% for novice and low-skilled workers, so the change in sample and headline is between NBER w31161 and the later
  versions, not between arXiv v2 and the journal. (2) Tables II and III: every coefficient and standard error on the
  old card is the same in the version of record; Table II column 1 has 13,192 agent-months and DV mean 2.123 (not
  given on the old card). (3) Table A.6 became Online Appendix Table A.VI (p. 912), which is not in the article PDF. The lead read it on
  the page image (LIBRARY_L.md): Q1-Q5 and four of the five tenure coefficients are the same as the old card's; the
  over-12-months row and the agent-month counts were not recorded and stay UNVERIFIED. The text figures they support (0.5
  and 36% for the lowest quintile, p. 911; 0.7 for under one month's tenure, p. 914) are in the version of record.
  (4) Wording changed: "does not lead to any productivity increase" became "does not lead to any significant change
  in productivity" (p. 911); "resolution rates" became "RRs" (p. 911); "readjusted upwards" became "upward"; "hitting
  the goals" became "reaching the goals"; Perry et al. is dated 2023, not 2022 (p. 935); the three-hour session is
  "online session conducted by the AI firm" without "onboarding" (p. 901); the pilot is now an "RCT" of about 50
  workers, about half treated (pp. 901, 909). (5) Dropped: the preprint's sentence that "workers' willingness to use
  AI depends critically on access to training and on regulations such as those related to data confidentiality"
  (arXiv printed p. 35) was not found in the version of record's text. (6) Locators: every page on this card is the
  journal's.
- The estimates come from a staggered rollout analysed by difference-in-differences, with a small pilot whose
  control group is missing (pp. 901, 909). Managers chose who was onboarded when (p. 910); the instrumented estimate
  is larger, not smaller (p. 910).
- The gain measured is output per hour of employed agents given the tool by the employer. The paper has no pay data;
  managers "believed that workers may have received higher performance pay as a result of AI assistance" but
  cautioned that targets may be adjusted "if too many agents were reaching the goals" (p. 935); bonuses are 20-40%
  of pay (p. 900). Top agents' chats are up-weighted in training
  (p. 900), and top agents raise their adherence while their quality falls (p. 893).
- Every treated agent had the same three-hour session and nothing more (pp. 901-902), so the paper does not compare
  trained and untrained users.
- The tool suggests text to a person who decides (p. 901); it is not an agent acting alone.
- Robustness: the authors report the main estimates robust to other weightings, clustering and difference-in-
  differences estimators (pp. 906, 910); the appendix tables behind this were not opened.
- The counter-case the authors name: their conclusion cites Otis et al. (2023) for "cases in which AI adoption has
  limited or even negative effects" (p. 935). The reference list gives it as "The Uneven Impact of Generative AI on
  Entrepreneurial Performance", Working Paper no. 24-042, Harvard Business School, 2023 (p. 941), the study carded
  as `otis2025uneven` (literature/cards/run_2026_12/), which rests on the October 2025 OSF version, in which low
  performers lost; the 2023 working paper was not opened.

Corrected by the read (R-2): the five items V-1 found not carried from the superseded card, each restored as far as
the version of record or the lead's appendix reading supports it. (1) Table A.VI coefficients restored as the
lead's reading (LIBRARY_L.md): Q1-Q5 and four tenure rows; the over-12-months row and the agent-month counts stay
UNVERIFIED. (2) COMPUTED intervals restored and recomputed; the over-12-months interval dropped. (3) The managers'
belief in higher performance pay restored from p. 935, as a Key fact and in the pay note, in V-1's wording (the run_2026_12
Fable read had restored the same half-sentence on the old card). (4) The robustness note restored from p. 906 (and
p. 910). (5) The Otis link restored, with the reference entry read at p. 941. pages_read and Critical note (3)
updated to match.

Bearing: contests (counter) and narrows F2 and E13. In the version of record, a single-firm, non-randomised rollout
across 5,172 agents finds the least skilled and newest workers gaining most (0.5 resolutions an hour, 36%, for the
lowest quintile; no significant change for the highest, p. 911) after a three-hour session and no further training
(pp. 901-902). Narrowed by the authors' own limits: one tool, one firm, one occupation (p. 935), no wage data
(p. 893), targets the firm can ratchet (p. 935), top workers' quality falling as their adherence rises (p. 893), and
noisy learning estimates (p. 921). Tag diffusion: evidence on who benefits once an employer provides the tool.
