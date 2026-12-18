# Gap A: stakes check (A_STAKES)

Run `cmr-lib-2026-12`. Checked 2026-12-18 by a stakes checker (Claude), after three kill rounds left
gap A open (`A1.md`, `A2.md`, `A3.md`). This file is a set of research notes. It contains no manuscript
prose. I did not re-test novelty. I tested whether the gap is worth a paper in *California Management
Review* (CMR), and I looked for reasons it is not.

**Gap as it survived.** "Found no peer-reviewed field study that enters both (a) the amount of
generative-AI use and (b) a measured amount of checking of its output (minutes, share of work time, or
share of outputs checked) as predictors in one model of a validated multi-item burnout, fatigue or
technostress scale in the same employed knowledge workers and reports both coefficients."

**Terms**, held as A2 and A3 define them: *use amount*, *checking amount*, *strain scale*.

**Guards.** Every figure, title, author, date and quotation below comes from a record or text
retrieved on 2026-12-18. Each names the object read and a locator. "Line n" is a line of the text file
I made from the fetched HTML (sha256 prefixes in section 6). Items taken from a sibling report are
marked "via A1/A2/A3": that agent read the object, I did not. Items I could not check are in section 7,
labelled UNVERIFIED.

**Tiers.** Peer-reviewed (journal or refereed proceedings); preprint; grey (magazine, pollster, think
tank); vendor (a firm that sells a related product or service); legal.

---

## 1. Serious?

Short answer: the problem area is large. The part of it that gap A isolates, checking amount, is
large only in vendor data. The one probability sample I found shows reviewing time moving in both
directions, with no net increase.

### 1.1 Generative-AI use at work

| Figure, as the source reports it | Source and tier | Object read, locator | Sample, date |
|---|---|---|---|
| "Among employed respondents, 27% used genAI for work at least once in the previous week: 10% used it every workday and 17% on some but not all workdays." "Between 1% and 7% of all work hours are currently assisted by genAI, and respondents report time savings equivalent to 1.4% of total work hours." | Bick, Blandin & Deming 2026, *Management Science* 72(10), 8440–8456. Peer-reviewed | Crossref record for 10.1287/mnsc.2025.02523, abstract | "nationally representative U.S. surveys"; "As of late 2024" |
| "In the third quarter, 53% of U.S. employees say they use AI in their role at least a few times a year. That includes 32% of employees who use it frequently, meaning a few times a week or more ... Half of frequent users use AI daily, which equals 16% of all U.S. employees." Remote-capable roles: "Nearly half (49%) use AI at least a few times a week, including 26% who use it daily." | Kemp, "How AI Is Changing the Way Employees Spend Time at Work", Gallup, 16 Nov 2026. Grey (pollster, probability panel) | gallup.com page 716585, lines 27 and 29 | "Aug. 5-19, 2026, survey of 21,648 U.S. employees" (line 25). "AI", not only generative AI |
| "Today, 21% of U.S. workers say at least some of their work is done with AI ... up from 16% roughly a year ago." "Most American workers (65%) still say they don't use AI much or at all in their job." | Pew Research Center short read, 6 Oct 2025. Grey (pollster, probability panel) | pewresearch.org page, lines 31–32, 39 | 5,010 U.S. workers, American Trends Panel, "Sept. 2-8, 2025" |
| "A majority of workers (55%) rarely or never use AI chatbots at work." "9% say they use them every day or a few times a week" | Lin & Parker, "Workers' experience with AI chatbots in their jobs", Pew, 25 Feb 2025. Grey | pewresearch.org page, lines 38–39 | Sample size and field dates not in the lines I read |
| "84% of respondents are using or planning to use AI tools in their development process ... 51% of professional developers use AI tools daily." | Stack Overflow Developer Survey 2025, AI section. Vendor (self-selected respondents) | survey.stackoverflow.co/2025/ai, line 20 | 33,662 responses to this item (line 28); 2025 |
| "Of the over 70% of respondents who use AI daily, 31% use it over four hours per day." | Stack Overflow Developer Survey 2026, AI section. Vendor | survey.stackoverflow.co/2026/ai, line 9 | 3,378 of the respondents shown chose "4+ hours/day"; 2026 |

Reading: among U.S. workers, weekly use for work sits between roughly a quarter and a third, and daily
use near one in six. The probability samples (Bick et al., Gallup, Pew) are far below the vendor
samples of developers.

### 1.2 Time spent checking, verifying or editing AI output

| Figure, as the source reports it | Source and tier | Object read, locator | Sample, date |
|---|---|---|---|
| "About one in five frequent users spend more time reviewing and correcting work (21%) or learning new skills and tools (21%), while similar shares spend less time on these activities, at 23% and 18%, respectively." | Gallup (Kemp 2026). Grey, probability panel | page 716585, line 36 | Frequent users within 21,648 U.S. employees; Aug 2026. A direction of change, not an amount |
| "Workers spend 6.4 hours a week botsitting — most of a full workday, every week." "Of the total time workers spend interacting with AI each week, 37% goes to botsitting, 36% to actually using the tool to produce work, and 27% to learning the tools and building agents." "Supervising outputs / Time spent: 2.2 hrs/week · 13% of total AI time · 1.1× exhaustion multiplier" | Glean Work AI Institute, *Work AI Index 2026*. Vendor report with academic co-authors (author list via A1) | glean.com report page, lines 118, 120, 169–170 | 6,000 full-time "digital workers", US 3,000, UK 1,500, Australia 1,500, "December 2025 and January 2026" (line 107). "Our sample skews higher on AI adoption, seniority, and digitally intensive sectors" (line 109) |
| "Nearly 40% of AI time savings are lost to rework, including correcting errors, rewriting content, and verifying outputs from one-size-fits-all AI tools. Only 14% of employees consistently get clear, positive net outcomes from AI." | Workday press release, 14 Jan 2026, on "Beyond Productivity: Measuring the Real Value of AI". Vendor | newsroom.workday.com page, line 35 | 3,200 respondents, fielded by Hanover Research "in November 2025"; all "active users of AI technology" (line 48) |
| "we find that when AI is allowed, developers spend approximately 9% of their time reviewing and cleaning AI generated outputs when working with AI." "75% report that they read every line of AI generated code" | Becker, Rush and two others 2025, arXiv 2507.09089 (METR). Preprint, randomized trial | Consensus `get_full_text` passages, §C.1.4 (position 46) | 16 developers, 246 tasks; screen recordings for 44 issues; Feb–June 2025 tools |
| "users reported verifying 70.3% (95% CI 65.6–75.0) of GenAI outputs line by line before entering them into the record" | Stoiacovici et al. 2026, *Healthcare* 14(21), 3660. Peer-reviewed | NCBI JATS XML for PMC13762670, §3.2 (same object as A2, sha `0dcfd108…`) | 56 regular users among 126 clinicians, one Romanian centre |
| "The median editing time was 93 seconds, and it did not decrease significantly over continued use." | Sanmark et al. 2026, *JMIR Medical Informatics* 14, e90052. Peer-reviewed | via A2 (abstract, Results) | 236,153 notes, 1,295 clinicians, Sweden, 2024–2025 |
| "66% of developers" cite "AI solutions that are almost right, but not quite"; "Debugging AI-generated code is more time-consuming" (45%). "More developers actively distrust the accuracy of AI tools (46%) than trust it (33%)" | Stack Overflow Developer Survey 2025. Vendor | 2025 AI page, lines 249 and 101 | Self-selected developers; 2025 |
| "40% / Percentage of U.S. desk workers who received workslop last month." "2 hrs / Average time it takes to resolve each incident." | BetterUp Labs with Stanford Social Media Lab, "Workslop" page. Vendor | betterup.com/workslop, tile text and footnote | "online survey of 1,150 full-time U.S. desk workers conducted in September 2025". This is checking other people's AI output, not one's own |
| GenAI "shifts the nature of critical thinking toward information verification, response integration, and task stewardship." | Lee, Sarkar and five others 2025, CHI '25, 10.1145/3706598.3713778. Peer-reviewed | Consensus record, abstract only | 319 knowledge workers, 936 examples. No time measure |
| "new tasks in content generation, AI oversight, and AI integration"; "precise null effects on earnings and recorded hours" | Humlum & Vestergaard 2025, NBER WP 33777. Working paper | Consensus record, abstract only | Danish adoption surveys linked to administrative records |

Reading: the two large figures (6.4 hours a week; nearly 40% of savings lost) both come from firms that
sell AI products, both sampled AI users, and one says its sample skews toward heavy adopters. Gallup's
probability sample asks a weaker question (more or less time, not how much) and finds reviewing time
rising for 21% of frequent users and falling for 23%. The measured amounts in peer-reviewed or
experimental work are modest: 9% of task time (16 developers), 93 seconds per note (clinicians). I
found no peer-reviewed estimate of checking hours for knowledge workers in general. That absence is
gap A's premise, and it also means the size of the problem is not established.

### 1.3 AI-related burnout, fatigue, technostress

| Figure, as the source reports it | Source and tier | Object read, locator | Sample, date |
|---|---|---|---|
| "The weighted prevalence of burnout was significantly higher in the AI group compared with the non-AI group (40.9% vs 38.6%; P < .001) ... AI use was significantly associated with increased odds of burnout (odds ratio [OR], 1.20; 95% CI, 1.10-1.30) ... A dose-response association was observed between the frequency of AI use and burnout (P for trend < .001)." | Liu, Ding and nine others 2024, *JAMA Network Open*, 10.1001/jamanetworkopen.2024.48714. Peer-reviewed | Consensus record, abstract | 6,726 radiologists, 1,143 hospitals, China, May–Oct 2023. "AI use in radiology practice"; the abstract does not say generative |
| "T1 AI usage significantly and positively predicted T2 job burnout (β = 0.110, p = 0.002)" and "T1 job burnout significantly and positively predicted T2 AI usage (β = 0.142, p = 0.011)" | Wang & Li 2026, *Behavioral Sciences* 16(9), 1587. Peer-reviewed | via A3 (full text, §4.5) | 313 employees, China, two waves |
| "Frequent AI use at work was not associated with work exhaustion" | Savolainen, Osma and three others 2026, *SSM - Population Health*, 10.1016/j.ssmph.2026.101945. Peer-reviewed | Consensus record, abstract | N = 2109 employed adults, Finland, three waves from fall 2024 |
| "GenAI frequency was associated negatively with burnout (b = −0.061, SE = 0.038, p < 0.05)." | Coker et al. 2026, *Behavioral Sciences* 16(11), 2180. Peer-reviewed | via A2 (full text, §4) | 382 U.S. full-time workers |
| "they expended 14% more mental effort at work. High AI oversight was also associated with 12% greater mental fatigue and 19% greater information overload." | Bedard et al., HBR, 5 Mar 2026 (BCG survey). Grey, read at second hand | Fortune page of 2026-03-10, line 48 (SECONDARY; the HBR body is paywalled) | "1,488 full-time U.S.-based workers" (Fortune line 45) |
| "43% of Australian workers feel worn out by AI tools at work, compared with 33% in the US and 30% in the UK." | Glean *Work AI Index 2026*. Vendor | report page, line 1502 | As in 1.2. One item, no validated scale |
| "77% of full-time employees report that AI tools have added to their workload rather than reduced it (Monahan & Burlacu, 2024)." "Those seeing an impressive 40% productivity boosts were 88% more likely to experience burnout" | Upwork Research Institute 2024 and 2025. Vendor, read at second hand | Choi, Kenin & Jamison, CMR Insights, 1 Dec 2026, raw HTML, line 167 (SECONDARY; upwork.com returned HTTP 403) | Not stated in the CMR piece |
| Technostress "displayed significant and positive relationships with ... job burnout (ρ = .31)" | Gerdiken, Reinwald & Kunze 2021, *Academy of Management Proceedings*, 10.5465/ambpp.2021.11807abstract. Proceedings abstract | Consensus record, abstract | Meta-analysis, "96 empirical studies (N = 34,350)". Technostress in general, before generative AI |

Reading: peer-reviewed associations between AI use and strain are small and do not agree in sign
(OR 1.20; β = 0.110; null; b = −0.061). Prevalence figures for "AI burnout" as such come only from
grey and vendor surveys with single items or coined constructs.

### 1.4 Consequences

| Figure, as the source reports it | Source and tier | Object read, locator | Note |
|---|---|---|---|
| "among workers who reported AI brain fry, 34% showed active intention to leave the company (ie, quit). That's compared to 25% among those who did not report AI brain fry." | BCG survey via Fortune. Grey, SECONDARY | Fortune page, line 46 | n = 1,488; cross-sectional |
| "Frequent botsitters are 73% more likely to be actively hunting for another job." | Glean. Vendor | report page, line 184 (a footnote marker "6" follows "botsitters") | Regression tables not shown |
| Technostress and "turnover intentions (ρ = .13)", "job performance (ρ = –.07)" | Gerdiken et al. 2021. Proceedings abstract | Consensus record, abstract | General technostress |
| AI job complexity and AI awareness "increase emotional exhaustion, which in turn mediates their effects on turnover intention" | Pham and four others 2026, *Acta Psychologica*, 10.1016/j.actpsy.2026.107428. Peer-reviewed | Consensus record, abstract; no coefficients there | 456 employees, time-lagged |
| "Thirty-six users (64.3%; 95% CI 51.2–75.5) had encountered at least one clinically relevant error in GenAI output." | Stoiacovici et al. 2026. Peer-reviewed | JATS XML, §3.2 | 56 regular users |
| "69% of AI users admit to botshitting at work." (Defined at line 46 as shipping AI-generated work "that workers haven't reviewed, don't fully understand, or couldn't defend if asked".) | Glean. Vendor | report page, line 224 | Self-report |
| "$186 / Monthly cost per employee caused by these incidents." "$9M / Annual cost for a 10,000-person company." | BetterUp Labs. Vendor | betterup.com/workslop tiles | From self-reported time and salary; others' output |
| "allowing AI actually increases completion time by 19%"; before the tasks developers forecast a 24% reduction, and afterwards "developers estimate that allowing AI reduced completion time by 20%" | Becker et al. 2025 (METR). Preprint | Consensus record, abstract; passage §1 (position 4) | 16 developers |
| Disengagement and burnout cost "an average of $3,999 ... for an average U.S. nonmanagerial hourly employee ... $10,824 ... for an average manager; and $20,683 ... for an average executive"; "$5.04 million" a year at a 1,000-person company | Martinez, O'Shea and 15 others 2025, *American Journal of Preventive Medicine*, 10.1016/j.amepre.2025.01.011. Peer-reviewed | Consensus record, abstract | A simulation model of burnout in general. Nothing in it is specific to AI |
| "approximately $4.6 billion in costs related to physician turnover and reduced clinical hours is attributable to burnout each year"; "approximately $7600 per employed physician each year" | Han, Shanafelt and six others 2019, *Annals of Internal Medicine*, 10.7326/m18-1422. Peer-reviewed | Consensus record, abstract | Model; physicians; before generative AI |

Reading: no source prices AI-related strain. The cost figures that exist are for burnout in general
(models) or for rework time (vendor self-report). A paper can say the burnout base is costly. It cannot
yet say what share of that cost checking AI output adds.

### 1.5 Judgment on "serious"

Serious as a topic: yes. Use is widespread and growing, burnout is costly, and two surveys (BCG, at
second hand; Glean) tie oversight to fatigue and to intent to leave. Serious as measured for the gap's
own variable: not shown. Checking amount is large in vendor samples of AI users. In Gallup's
probability sample reviewing time shows no net increase (line 36), and mental effort shows none
either (line 38: "nearly two-thirds (65%) report no change in mental effort since they began using AI,
while 21% report less effort and 14% more").

---

## 2. Interesting?

### 2.1 Three received views, and evidence that each is held

**View 1: AI saves time, so it relieves workers.**

- Vendor. Microsoft, *Work Trend Index 2025* (worklab page, lines 24–25): "80% of the global
  workforce—both employees and leaders—say they're lacking enough time or energy to do their work",
  under the heading "Intelligence on tap fills the capacity gap". Workday (line 33): "85% of employees
  report saving one to seven hours per week using AI".
- Management press. Ranganathan & Ye, HBR, 9 Feb 2026, public teaser: "One of the promises of AI is
  that it can reduce workloads so employees can focus more on higher-value and more engaging tasks."
- Researchers. Noy & Zhang 2023, *Science* (Consensus abstract): "The average time taken decreased by
  40% and output quality rose by 18%." Olson et al. 2025, *JAMA Network Open* (abstract, conclusions):
  "AI may help reduce administrative burdens for clinicians and allow more time for meaningful work and
  professional well-being." Lukac et al. 2025, *NEJM AI* (abstract): scribes are "a promising solution
  to documentation burden and physician burnout". Dillon et al. 2025 (arXiv 2504.11436, preprint,
  Microsoft authors; abstract): regular users "spent 3.6 fewer hours, or 31% less time on email each
  week".

**View 2: strain scales with how much AI a worker uses.**

- CMR itself. Choi, Kenin & Jamison, "The Burnout Tax on AI Productivity Gains", CMR Insights, 1 Dec
  2026 (raw HTML, lines 167 and 181): "45% of employees who frequently use AI experience burnout"; those
  with the largest productivity boosts "were 88% more likely to experience burnout". The piece locates
  the cause in "expectation creep", a volume and pace account. It has no checking variable.
- Researchers. Liu et al. 2024 (dose-response, above). Wang & Li 2026 (use at T1 predicts burnout at
  T2, via A3).
- Vendor. Glean (report page, lines 189–201): "The more workers use AI, the more they botsit";
  frequent botsitting 35% for light, 65% for moderate, 74% for heavy users.
- Grey. BCG's construct bundles the two: "mental fatigue from excessive use or oversight of AI tools"
  (The Decoder, via A1).

**View 3: more human oversight is the safe default.**

- Legal. EU AI Act, Article 14(1): "High-risk AI systems shall be designed and developed in such a way
  ... that they can be effectively overseen by natural persons during the period in which they are in
  use." Article 14(5) requires that some identifications be "separately verified and confirmed by at
  least two natural persons". Object read: artificialintelligenceact.eu/article/14/, an unofficial
  reproduction (EUR-Lex returned an empty HTTP 202).
- Vendor. Microsoft WTI 2025 (lines 80–81): "Every employee becomes an agent boss ... someone who
  builds, delegates to, and manages agents".
- Researchers. Stoiacovici et al. 2026 treat incomplete checking as the hazard (Discussion, text line
  67): "A mean verification rate of 70% implies that, on average, nearly a third of GenAI-drafted
  content entered the drafting workflow without line-by-line review". Stack Overflow 2025 (line 101) reads
  distrust as "a widespread need for human verification for those in roles with accountability".
- CMR itself. Grimes and four others, "Blind Overseers", CMR Insights, 21 Oct 2026 (raw HTML, line
  186): "Checking an output costs far more than generating one, so as volume rises, verification gets
  skipped."

All three views are held, by named vendors, a regulator, researchers and CMR's own contributors.

### 2.2 What the gap does to these views

A finding that checking amount predicts strain with use amount held constant would complicate view 2
(the lever is the kind of work, not the dose), qualify view 1 (time saved in drafting returns as time
spent checking) and put a cost on view 3 (each added check has a human price). That would be a
contribution to scholarship.

### 2.3 Why I am skeptical that it is interesting enough for CMR

1. **The gap is an absence, not a finding.** Until someone runs the model, the authors can say only
   that the field cannot tell the two apart. They cannot say which view is wrong.
2. **Practitioners already have the punchline.** BCG told HBR readers in March 2026 that high AI
   oversight goes with more mental effort, mental fatigue and information overload (as reported by
   Fortune, line 48; I could not read the HBR body). Glean published hours of checking with a
   stated control for "AI usage intensity" (line 109). What is missing is peer review and a validated
   scale. Scholars value that. A manager reading CMR will not see it as news.
3. **The argument is already in print**, without data, in two peer-reviewed journals (Zhou & Liu 2026;
   Dwivedi et al. 2026; via A1), and the measurement call is in print too. Fiala & Maier (ICIS 2026;
   AISeL page metadata, my fetch) "propose a two-phase design to refine the construct qualitatively and
   assess its discriminant validity and nomological position quantitatively". Oullier 2026 says the cost
   "must be measured" (via A1).
4. **The gap measures the wrong half of the editor's sentence.** The editor's insight is about how
   workers *relate* to AI, "as a subordinate machine that must be constantly supervised"
   (`EDITOR_REPLY.md`). Gap A is about how many minutes they check. The kill rounds excluded felt
   vigilance to keep the gap open, and that is where the nearest result sits: Zhang, Li & Chen 2026
   report vigilance related to emotional exhaustion (β = 0.180) with AI-use frequency controlled (via
   A1, which also flags that paper's reporting for a hand-check). The posture reading is partly filled.
   The amount reading is open, and it is the less interesting of the two.
5. **The one dataset that separates checking from its neighbours points away from checking.** In
   Glean's breakdown, "Supervising outputs" carries the lowest "exhaustion multiplier" (1.1×), below
   feeding context (1.2×) and debugging (1.4×) (lines 164–173). The report's own summary (line 163)
   is "Feeding AI context eats the most time, while debugging is the most exhausting".

---

## 3. Against the gap's premise (strongest first)

| # | Evidence | Tier | How damaging |
|---|---|---|---|
| 1 | Review-required generative AI lowers burnout in trials. Afshar et al. 2025, *NEJM AI* (abstract): "Ambient AI use had a significant reduction in work exhaustion/interpersonal disengagement (-0.44 points; 95% confidence interval [CI], -0.62 to -0.25; P<0.001)". Olson et al. 2025 (abstract): burnout "decreased significantly from 51.9% to 38.8%". Gong, Bang & Lee 2026, *JMIR* (abstract): "burnout prevalence (OR 0.47, 95% CI 0.25-0.86; k=3 ...)", GRADE certainty "low for burnout reduction". García et al. 2024, *JAMA Network Open* (abstract): drafted replies, "no change in reply action time, write time, or read time", yet "work exhaustion scores" fell (paired difference −0.33). | Peer-reviewed, randomized and pre-post | **High.** Clinicians must check every note, and strain still falls. Net strain depends on what the AI replaces. A model with only use and checking omits that term. Limits: voluntary early adopters; Gong et al. say "Net benefit ... remains an open empirical question". |
| 2 | In a probability sample, checking time and effort barely move. Gallup (lines 36, 38): reviewing and correcting, 21% more and 23% less; mental effort, 65% no change, 21% less, 14% more. | Grey, n = 21,648 | **High for "serious".** It suggests the vendor figures describe heavy users. Limits: direction-of-change items; "AI" broadly; no strain scale. |
| 3 | Checking is the least exhausting part of the work around AI (Glean, 1.1×; section 2.3 point 5). Fan et al. 2026 (CHI; via A1) attribute fatigue to "checking/repairing", a composite that mixes the two. | Vendor; peer-reviewed lab | **High for the variable.** If repair and re-prompting carry the strain, a "checking amount" predictor is mis-specified. Limit: Glean's multiplier is undefined in the text read. |
| 4 | Use amount predicts strain by itself: Liu et al. 2024 (OR 1.20, dose-response); Wang & Li 2026 (β = 0.110). Wang & Li also find the reverse path (burnout at T1 predicts use at T2, β = 0.142). | Peer-reviewed | **Moderate.** Supports view 2 and shows that direction is unsettled. Does not test checking, so it cannot refute the premise. |
| 5 | Use amount shows null or negative relations to strain elsewhere: Savolainen et al. 2026 (null, N = 2109); Coker et al. 2026 (b = −0.061; via A2); Afroz et al. 2026, frequent users "reported lower exhaustion" (via A1); Lutter & Grothe 2026 preprint, no association (via A1). | Peer-reviewed and preprint | **Moderate to high for "worth a paper".** The effect to be divided between use and checking is small and unstable. The joint model could return two coefficients near zero. |
| 6 | Felt vigilance already predicts exhaustion with use controlled (Zhang, Li & Chen 2026, β = 0.180; via A1). | Peer-reviewed; reporting flagged by A1 | **Moderate.** It supports the editor's posture reading and thereby shrinks what the amount-based gap adds. |
| 7 | Use and checking move together. Glean: frequent botsitting 35% (light), 65% (moderate), 74% (heavy) (lines 189–201). | Vendor | **Moderate, a design problem.** Collinear predictors give unstable coefficients, so a cross-section may not be able to separate checking amount from use amount. |
| 8 | Self-reported time is unreliable. METR: developers estimated a 20% speed-up when the measured effect was a 19% slow-down. Stoiacovici et al. call their own measure "a self-estimated percentage rather than an observed behavior" (via A2). Glean names "recall bias" (line 111). | Preprint; peer-reviewed; vendor | **Moderate.** A survey-only study of checking amount inherits this error. |
| 9 | West 2026, SSRN preprint meta-analysis: "Oversight burden showed no mean effect (d = −0.185, p = .381)" (via A1). | Preprint; not generative AI; "certainty VERY LOW" by its own rating | **Low.** |
| 10 | Sanmark et al. 2026: "Lower objective editing time was significantly associated with reduced administrative stress (β=−0.003 ...; P=.01)" (via A2). | Peer-reviewed | **Not against.** It is the one field result in the gap's direction, on a single item, per second of editing. |

Also relevant to the editor's second clause: the ledger records that coordinating around AI can raise
costs (E2 on Marupudi et al. and Farach et al.; D2a on León). I did not re-read those sources.

---

## 4. CMR fit

### 4a. Does filling the gap answer the editor's two asks?

Not directly. The editor asks "what your research reveals about organizing human–AI work differently,
and what managers could do as a consequence" (`EDITOR_REPLY.md`). Filling gap A would establish the
premise (checking, as distinct from use, carries strain). It would say nothing about how to organize
the work, and its only direct managerial consequence is to measure and budget checking separately
from use. That advice is already in print: CMR's "Burnout Tax" proposes an "AI Workload Impact Review" of
"both the amount and composition" of work (raw HTML, recommendations section), and the ledger records
Ajitha et al. 2026 and Jarrahi 2026 telling managers to count verification time (B2, B3).

CMR's own rules raise the bar further (cmr.berkeley.edu/resources/submit/, my fetch):

- Line 158: "the vast majority of our submissions now focus primarily on AI or AI-related subjects."
- Line 161: "Lead with the managerial issue rather than the technology."
- Line 163: research should offer "insights that are unexpected, counterintuitive, or challenge
  conventional thinking, and ... translate into meaningful and actionable recommendations with lasting
  value."
- Lines 209–210: "Articles that present the results of original research and analysis are given
  priority"; "In-Depth articles retain a strong empirical basis".
- Line 179: an Insight (500–3,000 words) is "Often more theoretical".

The authors' outline targets about 8,000 words as a "theoretical essay" (`SOURCE.md`, outline header),
which matches the In-Depth length and collides with "strong empirical basis".

### 4b. Can authors with no data use the gap honestly?

Yes, in one role, with conditions. No, in two others.

- **As the Concern in a 5C introduction: yes.** The honest form is the ledger's: the authors found no
  such study in named sources on a stated date. It needs an open acknowledgment that two non-refereed
  surveys (BCG in HBR; Glean) come close and that a 2026 systematic review states the same absence for
  clinicians (Gong et al., via A2). The managerial form of the Concern has a retrieved anchor: firms
  are "measuring and rewarding token consumption as a proxy for performance" (HBR teaser of Bedard et
  al.), that is, they count use. Whether they also count checking I did not establish; no source I
  read says they do.
- **As the paper's contribution: no.** A missing regression is a finding about the literature. It is
  not an insight a manager can act on, and it can expire during review (4c).
- **As a measurement proposal that carries the paper: no.** The proposal space is occupied (Fiala &
  Maier; Oullier; Pitto; Zhou & Liu's "operationalization pathways"; via A1 and A2 except Fiala &
  Maier). A proposal without data also sits badly with "strong empirical basis".
- **As a stated result (that supervision, and not use, exhausts workers): only with a study.** Without
  data the claim must stay a proposition resting on grey evidence, with section 3 disclosed. The editor's
  phrase "what your research reveals" presumes research.

### 4c. What study would close it, how fast, and is there a public dataset?

**Design that closes the gap as worded.** A survey of employed knowledge workers who use generative AI
that records use amount (hours a week or share of work time), checking amount (hours a week, share of
AI time, or share of outputs checked), a validated strain scale, and workload covariates, then reports
both coefficients from one model. To answer section 3 it should also split checking from repair and
re-prompting (item 3), record what the AI replaced (item 1), use two waves (item 4) and report the
correlation between use and checking (item 7). Logged checking time, as Sanmark et al. had, would beat
self-report (item 8).

**Sample size (computed, approximate).** For one coefficient among five predictors, two-sided α = .05,
by Fisher-z simulation: 80% power needs about 780 respondents for a partial r of .10, about 350 for
.15 and about 200 for .20. At n = 56, power is 0.12, 0.19 and 0.30 for those three effects. Script and
output: `/private/tmp/claude-501/s/109015803550/scratchpad/stakes/calc/power.py` (temporary folder;
scipy was unavailable, so the script simulates). Published effects in this literature are in the
.10–.20 range (β = 0.110, β = 0.180), so a study needs several hundred respondents.

**Feasibility in months (my estimate, with retrieved analogues).** A one-wave panel survey is a
matter of weeks to field: BetterUp surveyed 1,150 workers "in September 2025" and HBR ran the article
on 22 September 2025; Workday fielded "in November 2025" and released on 14 January 2026. Zhang, Li &
Chen ran two waves seven weeks apart (via A1). A two-wave design with ethics approval therefore fits
in roughly three to five months. CMR's clock allows it: "a preliminary publication decision within 8
to 12 weeks" once in review, and "Accepted articles are generally published within 6 to 10 months"
(guidelines, lines 203–204). I did not estimate cost. Scale licensing needs a check: Stoiacovici et al.
note of the MBI that "items are licensed and not reproduced" (via A2).

**Public datasets.** I found none that holds all three variables.

| Candidate | Holds | Status |
|---|---|---|
| Stoiacovici et al. 2026 | Use hours, % of outputs verified, MBI emotional exhaustion | Not public: "available from the corresponding author upon reasonable request" (Data Availability Statement, my read of the XML). Only 56 users, so power is 0.19–0.30 for plausible effects. Clinicians, one hospital. A reanalysis could close the gap as worded but would not settle it |
| Sanmark et al. 2026 | Logged editing time, note volume, one stress item | No strain scale (via A2). Data availability not checked |
| Bick, Blandin & Deming 2026 | Use amount, time savings | "data files are available" at the DOI (Crossref abstract). No checking amount or strain scale mentioned in the abstract |
| Stack Overflow Developer Survey | AI use, frustrations with AI output | Survey pages read; I did not check whether the raw files carry any strain measure |
| Gallup, Glean, BCG, Workday | Parts of all three | No microdata link in the pages I read |
| Zenodo, Harvard Dataverse | — | One query each; nothing relevant (section 8) |

**The gap may not stay open.** Glean says "An ongoing longitudinal study is planned" (line 115). Fiala
& Maier propose a quantitative phase. A1 lists an OSF-registered three-wave design (Götmann 2026). A2
notes that the two nearest studies appeared in July and October 2026. A Concern built on the absence
of a study could be false by the publication date.

---

## 5. Verdict: usable-with-conditions (as the Concern only; weak as the contribution)

The problem area is serious and the three received views are demonstrably held, so the gap can
honestly motivate a paper. It cannot carry one. As worded it is a missing regression, and the editor
asked what the authors' research reveals about organizing work and what managers should do; filling
the gap answers neither. The practitioner version of the insight has been public since March 2026
(BCG in HBR) and appears in more detail in Glean's *Work AI Index 2026*, and CMR's own site has run
two adjacent pieces.
The strongest contrary evidence is solid: generative AI that requires review lowers burnout in
randomized trials, a probability sample shows little net change in reviewing time or mental effort,
and the only breakdown available ranks checking as the least exhausting task around AI. The gap's
variable (amount of checking) is also not the editor's variable (how workers relate to the AI), and
the latter is partly filled. Conditions for use: (1) present gap A as the Concern, phrased as a
managerial measurement problem (firms are reported to reward use; I found no peer-reviewed study that
models checking amount beside use amount), never as the contribution; (2) word the gap as a dated search result, and name BCG, Glean,
Gong et al. and Fiala & Maier; (3) disclose section 3, above all
the scribe trials and Gallup; (4) take the contribution from the coordination account, which the
ledger shows as narrowed or unsettled (B, D, E), or run the study in 4c first; (5) re-run the kill
search just before submission.

---

## 6. Sources (reference as retrieved; tier; read depth)

"Raw HTML" means fetched with curl and converted to text by me; the sha256 prefix is of the HTML file.

| Reference as retrieved | Tier | Read depth and object |
|---|---|---|
| Bick, A., Blandin, A., & Deming, D. J. (2026). The Rapid Adoption of Generative AI. *Management Science*, 72(10), 8440–8456. 10.1287/mnsc.2025.02523 | Peer-reviewed | Abstract (Crossref record) |
| Kemp, A. (2026, November 16). How AI Is Changing the Way Employees Spend Time at Work. Gallup. gallup.com/workplace/716585/ai-changing-employees-spend-time-work.aspx | Grey | Raw HTML, `a72663494cad1793`; body and methods read |
| Pew Research Center (2025, October 6). 21% of US workers use AI on the job, up since 2024 (page title). pewresearch.org/short-reads/2025/10/06/… | Grey | Raw HTML, `64c0a5659375ab03`; lines 31–39 |
| Lin, L., & Parker, K. (2025, February 25). Workers' experience with AI chatbots in their jobs. Pew Research Center | Grey | Raw HTML, `e9025b8551022d94`; lines 38–75 |
| Stack Overflow. 2025 Developer Survey, AI section; 2026 Developer Survey, AI section. survey.stackoverflow.co | Vendor | Raw HTML, `c68783f84dfed8c1` and `8d4c91e212ce01c0`; lines cited |
| Glean Work AI Institute (2026). *The Work AI Index 2026*. glean.com/work-ai-institute/reports/work-ai-index | Vendor | Raw HTML, `a37ab1ceecac874a` (differs from A1's `d5684a87…`, so the page changed today); lines cited; 40 "lorem ipsum" strings still present; PDF not read |
| Workday (2026, January 14). New Workday Research: Companies Are Leaving AI Gains on the Table (press release) | Vendor | Raw HTML, `cd5cea0894baf069`; whole release read; the report itself not read |
| BetterUp Labs. Workslop: The Hidden Cost of AI-Generated Busywork. betterup.com/workslop | Vendor | Raw HTML, `b87aa10e0e417ab9`; whole page |
| Becker, J., Rush, N., and 2 others (2025). Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. arXiv 2507.09089 | Preprint | Abstract and five passages (Consensus `get_full_text`, query mode) |
| Lee, H.-P., Sarkar, A., and 5 others (2025). The Impact of Generative AI on Critical Thinking … CHI '25. 10.1145/3706598.3713778 | Peer-reviewed | Abstract (Consensus) |
| Humlum, A., & Vestergaard, E. (2025). Still Waters, Rapid Currents … NBER Working Paper 33777. 10.3386/w33777 | Working paper | Abstract (Consensus) |
| Stoiacovici, C. A., Tănase, A. D., Marin, K. C., & Ilie, A. C. (2026). Trusted but Not Fully Verified … *Healthcare*, 14(21), 3660. 10.3390/healthcare14213660 | Peer-reviewed | JATS XML, `0dcfd1083b457acf`; abstract, §3.2, §4 opening, back matter read by me; rest via A2 |
| Sanmark et al. (2026). *JMIR Medical Informatics*, 14, e90052. 10.2196/90052 | Peer-reviewed | via A2 (full text) |
| Liu, H., Ding, N., and 9 others (2024). Artificial Intelligence and Radiologist Burnout. *JAMA Network Open*. 10.1001/jamanetworkopen.2024.48714 | Peer-reviewed | Abstract (Consensus) |
| Wang & Li (2026), 10.3390/bs16091587; Coker et al. (2026), 10.3390/bs16112180; Zhang, Li & Chen (2026), 10.3389/fpsyg.2026.1914119; Fan et al. (2026), 10.1145/3772318.3791176; Afroz et al. (2026); West (2026); Lutter & Grothe (2026); Zhou & Liu (2026); Dwivedi et al. (2026); Oullier (2026) | Mixed, as A1–A3 label them | via A1, A2, A3 only |
| Savolainen, I., Osma, T., and 3 others (2026). *SSM - Population Health*. 10.1016/j.ssmph.2026.101945 | Peer-reviewed | Abstract (Consensus) |
| Fang, Z., Han, L., & Ma, T. (2026). *Frontiers in Psychology*, 17, 1922281. 10.3389/fpsyg.2026.1922281 | Peer-reviewed | Abstract (Consensus). Not used as evidence: in its abstract "monitoring and algorithmic-control exposures" seems to mean AI monitoring workers, not workers checking AI |
| Gong, E. J., Bang, C. S., & Lee, J. J. (2026). *Journal of Medical Internet Research*, 28, e93618. 10.2196/93618 | Peer-reviewed | Abstract (Consensus); limitation quotes via A2 |
| Afshar, M., Ryan, M. M., and 20 others (2025). *NEJM AI*. 10.1056/aioa2500945. Lukac, P. J., Turner, W. B., and 7 others (2025). *NEJM AI*. 10.1056/aioa2501000. Olson, K. D., Meeker, D., and 9 others (2025). *JAMA Network Open*. 10.1001/jamanetworkopen.2025.34976. You, J. G.-T., Dbouk, R. H., and 24 others (2025). *JAMA Network Open*. 10.1001/jamanetworkopen.2025.28056. García, P., Ma, S. P., and 14 others (2024). *JAMA Network Open*. 10.1001/jamanetworkopen.2024.3201 | Peer-reviewed | Abstracts (Consensus) |
| Gerdiken, E., Reinwald, M., & Kunze, F. (2021). Outcomes of Technostress at Work: A Meta-Analysis. *Academy of Management Proceedings*. 10.5465/ambpp.2021.11807abstract | Proceedings abstract | Abstract (Consensus) |
| Pham, N. T., Phan, T.-T.-H., and 3 others (2026). *Acta Psychologica*. 10.1016/j.actpsy.2026.107428 | Peer-reviewed | Abstract (Consensus) |
| Martinez, M. F., O'Shea, K. J., and 15 others (2025). *American Journal of Preventive Medicine*. 10.1016/j.amepre.2025.01.011. Han, S., Shanafelt, T. D., and 6 others (2019). *Annals of Internal Medicine*. 10.7326/m18-1422 | Peer-reviewed | Abstracts (Consensus) |
| Noy, S., & Zhang, W. (2023). *Science*. 10.1126/science.adh2586. Dillon, E. W., Jaffe, S., and 2 others (2025). Shifting Work Patterns with Generative AI. arXiv 2504.11436 | Peer-reviewed; preprint | Abstracts (Consensus) |
| Bedard, J., Kropp, M., Hsu, M., Karaman, O. T., Hawes, J., & Kellerman, G. R. (2026, March 5). When Using AI Leads to "Brain Fry". HBR | Grey | Public teaser only, raw HTML `91f8188eb53c18c9`; figures from Fortune (2026-03-10), raw HTML `6152a962e830ec69`, SECONDARY |
| Ranganathan, A., & Ye, X. M. (2026, February 9). AI Doesn't Reduce Work—It Intensifies It. HBR | Grey | Public teaser only, raw HTML `e2772440b397cdd7` |
| Niederhoffer, K., Kellerman, G. R., Lee, A., Liebscher, A., Rapuano, K., & Hancock, J. T. (2025, September 22; updated September 25). AI-Generated "Workslop" Is Destroying Productivity. HBR | Grey | Public teaser only, raw HTML `dcc1a561c49ef2f7`; used for its date |
| Choi, Y., Kenin, D., & Jamison, J. (2026, December 1). The Burnout Tax on AI Productivity Gains. CMR Insights | Grey (target venue) | Raw HTML, `eedce1aa7e130d95`; whole article |
| Grimes et al. (2026, October 21). Blind Overseers: AI and the Erosion of Judgment. CMR Insights (authors via A1) | Grey (target venue) | Raw HTML, `29cb2eea90f92fef`; lines 186 and 210 only |
| California Management Review. Submission Guidelines. cmr.berkeley.edu/resources/submit/ | Venue rules | Raw HTML, `8d1e53cf8d0109b5`; whole In-Depth view |
| Microsoft (2025). Work Trend Index 2025: The Year the Frontier Firm Is Born (worklab page) | Vendor | Raw HTML, `ab8b32b3bec4c825`; lines cited |
| "Article 14: Human Oversight", EU Artificial Intelligence Act (page title), as reproduced at artificialintelligenceact.eu/article/14/ | Legal, unofficial copy | Raw HTML, `5d159111068e5877`; paragraphs 1, 2, 4(b), 5 |
| Fiala, M., & Maier, C. (2026). Verification Burden in AI-Enabled Work … ICIS 2026 (authors on the AISeL page: Fiala, Marieke; Maier, Christian). aisel.aisnet.org/icis2026/fow/fow/23 | Proceedings, short paper | Abstract (page metadata), raw HTML `3cdd112bbdbff8cc` |

---

## 7. Unverified leads

- UNVERIFIED. The "45% of employees who frequently use AI experience burnout" figure. The CMR piece
  cites it in text to "McBride, 2024" (a survey of "more than 700,000 employees across 8,000
  organizations"), but its reference list has no McBride; it lists "Aaron Brown, 'Addressing Employee
  Burnout: 9 Trends Impacting Employee Success,' Quantum Workplace, May 9, 2024". Not traced to source.
- UNVERIFIED at source. All Upwork figures (upwork.com returned HTTP 403 to curl and to WebFetch; not
  bypassed). A web-search summary gives the report as Monahan & Burlacu, "From Burnout to Balance",
  July 2024, with "39%" spending more time reviewing or moderating AI content. A1's lead of "71%
  report burnout" was not confirmed by that summary.
- UNVERIFIED. Whether the BCG survey controlled for use amount, and its error and "14% brain fry"
  figures. Not in the Fortune lines I read; HBR body paywalled.
- UNVERIFIED. Pew's February 2026 figures (40% of employed men and 35% of employed women use chatbots
  for tasks at work), seen only in a web-search summary pointing to a topline PDF. Not fetched.
- UNVERIFIED. Workday's "37%" variant and its "for every 10 hours" line, seen only in a search summary.
- UNVERIFIED. Whether Stack Overflow's raw survey files, or the Bick et al. data files, contain any
  strain or checking item.
- NOT RE-READ. Everything marked "via A1/A2/A3", and the ledger items cited in sections 3 and 4.

---

## 8. Search log (all 2026-12-18)

User-Agent for curl: `algorithmacy-cmr-library/1.0`; no names or emails sent. Raw files are in
`/private/tmp/claude-501/s/109015803550/scratchpad/stakes/` (temporary).

**Context files read in full:** `EDITOR_REPLY.md`, `library/GAP_LEDGER.md`, `gaps/A1.md`, `gaps/A2.md`,
`gaps/A3.md`. `SOURCE.md`: Part A, the outline header, introduction, and §§6.2–7.

**Consensus `search` (7; no result carried a sign-up or upgrade message)**

| # | Query | Results | Used |
|---|---|---|---|
| 1 | Large Language Models, Small Labor Market Effects Humlum Vestergaard time savings new job tasks | 8 | Humlum & Vestergaard; Noy & Zhang |
| 2 | meta-analysis artificial intelligence use at work and employee burnout, exhaustion or technostress | 25 | Liu; Savolainen; Gong; Fang; Gerdiken; Pham |
| 3 | randomized trial ambient AI scribe clinician burnout reduction | 15 | Olson; Lukac; Afshar; You |
| 4 | health and economic burden of employee burnout to U.S. employers cost per employee | 8 | Martinez; Han |
| 5 | The Impact of Generative AI on Critical Thinking: self-reported reductions in cognitive effort … (title lookup) | 5 | Lee et al. |
| 6 | measuring the impact of early-2025 AI on experienced open-source developer productivity randomized controlled trial slowdown time reviewing AI outputs | 5 | Becker et al. |
| 7 | generative AI field experiment knowledge workers well-being burnout reduced time on email Copilot randomized | 12 | Dillon; García |

Consensus `get_full_text`: DOI 10.48550/arxiv.2507.09089, query "share of time developers spent
reviewing AI outputs, prompting, waiting on AI …", 5 passages.

**Crossref:** `query.bibliographic` "The Rapid Adoption of Generative AI Bick Blandin Deming" (8 rows);
`works/{doi}` for 10.1287/mnsc.2025.02523, 10.3386/w35677, 10.3386/w32966.

**NCBI `efetch`:** PMC13762670 (HTTP 200). **Europe PMC:** DOI lookups for Coker et al., Wang & Li and
Zhang, Li & Chen failed (non-JSON responses, then HTTP 503). I stopped retrying, so those three papers
are cited only as A1–A3 read them.

**Web search (6; summaries are model-written and were used only to locate pages):** Pew 2026 workers
and chatbots; Gallup 2026 AI use at work; Workday "Beyond Productivity"; Upwork "From Burnout to
Balance"; "workslop" HBR BetterUp Stanford; Pew September 2025 "21% of U.S. workers".

**Dataset search:** Zenodo API, datasets, query combining generative-AI, strain, checking and worker
terms: 2 hits, neither relevant. Harvard Dataverse API, `"generative AI" burnout verification employees
survey`: top 10 of 80,219 loose matches read by title, none relevant. Both searches are weak.

**Pages fetched with curl (robots.txt read first for each host):** cmr.berkeley.edu (guidelines; two
Insights articles; Spotlight page); gallup.com (716585; the indicator page 699797 was fetched and not
used); pewresearch.org (two pages); glean.com report page; newsroom.workday.com; betterup.com/workslop;
survey.stackoverflow.co (2025 and 2026 AI pages); fortune.com (one article); hbr.org (three public
teasers); microsoft.com worklab (WTI 2025); artificialintelligenceact.eu/article/14/; nber.org/papers/
w35677 (no abstract in the text extracted); aisel.aisnet.org (one page). I also read robots.txt for
metr.org, census.gov, oecd.org, mdpi.com and workday.com and used no page from them.

**Failed or not fetched**

| Source | What happened |
|---|---|
| upwork.com/research/ai-enhanced-work-models | HTTP 403 to curl and to WebFetch; not bypassed |
| eur-lex.europa.eu (AI Act) | HTTP 202, empty body; used the unofficial copy |
| bcg.com | robots.txt returned HTTP 403; nothing fetched |
| stlouisfed.org | robots.txt did not load; nothing fetched |
| Microsoft WTI 2023 and 2024 URLs I tried | Served the WorkLab home page; not used |
| CMR guideline views for Spotlight and Insight | The server returned the In-Depth text for both query strings; only the type table (lines 172–183) covers them |
| HBR article bodies; ScienceDirect; MIT SMR | Paywalled or disallowed; not attempted beyond public teasers |
| OpenAlex, Semantic Scholar, Scholar Gateway | Not called (reported rate-limited or denied) |

**Computation:** `stakes/calc/power.py` (Fisher-z simulation, 4,000 draws per cell; output quoted in
4c). One run; the sample sizes are approximate to within simulation noise.

**Checks run on this file after writing (scripts in `stakes/calc/`, results read by me):**

- Quotations. The final file has 121 quoted strings of 25 characters or more. 105 match the saved page
  texts, the sibling reports or the context files. Thirteen are quotations from Consensus records or
  passages and match this session's tool output. One (Glean, line 184) differs from the page only by
  a footnote marker, which the table notes. Two are my own search queries. A first run also caught
  five phrases of my own in quotation marks; I removed the marks so that only source text is quoted.
  Of the 50 shorter quoted strings, 45 match the same texts, one ("$5.04 million") matches the
  Consensus output, one ("for every 10 hours") comes from a web-search summary and sits under
  UNVERIFIED, and three are my own labels.
- Locators. 62 line locators checked against the saved texts; all 62 hold. Glean's chart at lines
  189–201 prints 35, 65 and 74 with the percent sign on the next line.
- References. Author names, dates, DOIs and titles in section 6 checked against the saved pages or
  this session's tool output. Two fixes followed: the regulation number of the EU AI Act was not in
  any text I retrieved, so I removed it; and the AISeL page itself confirms Fiala and Maier as authors.
- Crossref re-queried for Bick, Blandin & Deming: volume 72, issue 10, pages 8440–8456, October 2026.

---

## 9. Limits of this check

- Most peer-reviewed items were read at abstract level. I read full text only for the CMR pages, the
  vendor and pollster pages, and parts of Stoiacovici et al.
- I looked for the strongest contrary evidence with seven Consensus queries, not a systematic search.
  The scribe literature dominates section 3 because it is where trials exist; it is clinical, and its
  transfer to other knowledge work is an assumption.
- "Serious" rests on U.S., U.K., Australian, Chinese, Finnish and Romanian samples; nothing here
  speaks to other labour markets.
- Feasibility and fit judgments in 4b and 4c are mine. The figures that support them are cited; the
  conclusions are not.
- I edited no file other than this one, and committed nothing.
