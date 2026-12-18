# Gap D: stakes check (D_STAKES)

Run `cmr-lib-2026-12`. Checked 2026-12-18 by a stakes checker (Claude), after the kill rounds left
gap D open in the wording below (`D1.md`, `D2a.md`, `D2b.md`, `D3b.md`). This file is a set of
research notes. It contains no manuscript prose. I did not re-test novelty. I tested whether the gap
is worth an article in *California Management Review* (CMR), and I looked for reasons it is not.

**Gap as it survived.** "No published work takes Okhuysen and Bechky's account of coordination
(mechanisms that work by creating accountability, predictability and common understanding) or
relational coordination theory as its source, diagnoses worker strain (burnout, exhaustion, overload)
in AI-assisted knowledge work as a failure of those conditions, and derives organizational levers
from that diagnosis." (Searched 2026-12-18.)

**Terms**, held fixed below.

- *Coordination conditions*: the three integrating conditions in Okhuysen and Bechky (2009):
  accountability, predictability and common understanding.
- *Strain*: burnout, exhaustion, fatigue, overload or stress, as a source measures or reports it.
- *Coordination diagnosis*: the claim that strain in AI-assisted knowledge work comes from failed
  coordination conditions.
- *Levers*: what an organization can change.

**Guards.** Every figure, title, author, date, DOI and quotation below comes from a record or text
retrieved on 2026-12-18. Each names the object read and a locator. Items I could not check are in
section 7, labelled UNVERIFIED. Items taken from a sibling report are marked *via D1*, *via D2a* or
*via D3b*: that agent read the object, I did not. In this file, double quotation marks enclose only
wording copied from a source, the brief or one of my own search queries.

**Objects and locators.**

- *Line n* is a line of the text file I made from a page fetched with curl. Section 6 gives the first
  16 hex digits of the sha256 of the raw HTML.
- *Consensus record* is the abstract a Consensus search returned this session. *Consensus passage,
  position n* is a full-text passage returned in passage mode.
- *Crossref abstract* is the abstract field of the Crossref record for the DOI.
- Quotations keep the source's wording. I replaced typographic quotation marks, apostrophes, dashes
  and non-breaking hyphens with plain characters and collapsed runs of spaces. A spaced ellipsis marks
  an omission.
- I never quote a search-engine summary as source text.

**Tiers.** Peer-reviewed (journal or refereed proceedings); preprint; grey (magazine, university
news, survey run by a university with a firm); vendor (a firm that sells a related product or
service); journalism (a reporter's account of someone else's study); legal.

**Conflict between instructions.** The repository `CLAUDE.md` says to branch and push before
substantive work. The brief says "Do not commit or push". I followed the brief: no branch, no commit,
no push. This file is the only file I created or changed in the repository.

---

## 1. Serious?

Short answer: coordination breakdown around AI output is large on vendor figures (rework, low-quality
AI content passed to colleagues, review queues). Two refereed software studies and two preprints
confirm the direction. Peer-reviewed evidence that AI use raises strain is small and mixed. I found no
source that measures how much AI-related strain comes from failed coordination conditions. The
problem is serious for managers. The causal link the gap needs is not yet shown.

### 1.1 Coordination breakdown around AI output

| Figure, as the source reports it | Source and tier | Object read, locator | Sample, date |
|---|---|---|---|
| "40%" "Percentage of U.S. desk workers who received workslop last month." "2 hrs" "Average time it takes to resolve each incident." "$186" "Monthly cost per employee caused by these incidents." "$9M" "Annual cost for a 10,000-person company." | BetterUp Labs with the Stanford Social Media Lab, "Workslop" page. Vendor, with an academic lab | betterup.com/workslop, lines 8-15 | "an online survey of 1,150 full-time U.S. desk workers conducted in September 2025" (line 16). The page gives no method for the dollar figures |
| "Workslop spreads when AI work loses context and accountability." | Same page | line 32 | Same |
| "52.7% reported sending some amount of AI-generated workslop to others." "A substantial proportion (38%) also reported receiving work from their colleagues or teammates that they would consider to be workslop, and that the effort involved in processing, discussing, and revising - or even redoing - the work cost them around 3.4 hours per month on average." Receiving it "harmed their perceptions of their colleagues as trustworthy, reliable collaborators". | Liebscher, Lee, Rapuano, Kellerman, Niederhoffer & Hancock 2026, PsyArXiv, DOI 10.31234/osf.io/5f78h_v1. Preprint | Crossref abstract | "a representative survey of American full-time desk-workers (n = 962)"; posted 2026-02-05. The abstract does not say how it relates to the 1,150-person survey |
| "Of the 1,150 U.S.-based full-time employees across industries who participated in our survey, 41% of participants could recall receiving a specific instance of workslop that affected their work." | Niederhoffer, Robichaux & Hancock, HBR, 16 Jan 2026. Grey. **Via D1** | D1 read an EBSCO printout, p. 4, and warns about its provenance (`D1.md`, P4) | 1,150; survey date not in D1's quotation |
| "Nearly 40% of AI time savings are lost to rework, including correcting errors, rewriting content, and verifying outputs from one-size-fits-all AI tools. Only 14% of employees consistently get clear, positive net outcomes from AI." | Workday press release, 14 Jan 2026. Vendor | newsroom.workday.com page, line 139 | "a survey conducted by Workday and fielded by Hanover Research in November 2025. The study encompassed 3,200 respondents" (line 152); all "active users of AI technology" at firms with "$100M+ in annual revenue" |
| "77% review AI-generated work just as carefully as work done by humans, if not more." (said of employees who use AI every day) | Same | line 140 | Same |
| "coordination hasn't kept up, resulting in a fragmentation tax that costs the Fortune 500 $161B each year" "87% of knowledge workers say with everyone in execution mode, they lack the time or capacity to coordinate" "Just 24% of leaders focus on using AI to improve teamwork" | Atlassian, "The State of Teams 2026", 27 Apr 2026. Vendor | atlassian.com/blog/state-of-teams-2026, lines 108, 119, 113 | "Double-blind survey data was collected in January and February 2026 from 12,035 global knowledge workers and 173 Fortune 1000 executives." (line 150) |
| "89% of executives say AI has increased the speed of work, but only 6% feel confident they can point to specific organization-wide AI ROI." The $161B comes from "a gap of about 6.4 hours per person per week" in "coordination overhead" between "high-tax and low-tax teams", "extrapolated ... across average Fortune 500 salaries and head counts". | Atlassian, "The AI efficiency paradox", 15 May 2026. Vendor | atlassian.com blog page, lines 126, 146 | Same survey. The $161B is an extrapolation, not a measurement |
| "62% of knowledge workers see AI agents as unreliable" "More than half (54%) said that instead of saving time, AI agents would create extra work and force teams to correct or redo outputs." | HR Dive, 2 Oct 2025, reporting an Asana survey. Journalism on a vendor survey | hrdive.com page, line 64 | "An August survey of 2,025 knowledge workers in the U.S. and U.K." Asana's own report not read |
| "Developers on teams with high AI adoption complete 21% more tasks and merge 98% more pull requests, but PR review time increases 91%" "a 9% increase in bugs per developer and a 154% increase in average PR size" | Faros AI, "The AI Productivity Paradox Research Report", 23 Jul 2025. Vendor | faros.ai blog page, lines 131, 139 | "telemetry ... from 1,255 teams and over 10,000 developers across multiple companies" (line 158) |
| "the adoption of GitHub Copilot is associated with a 5.9% increase in the number of project-level code contributions but also an 8% increase in coordination time for code integration" "the number of merged PRs of active repositories increased by 5.9%, while the average time required to merge a single PR increased by 8%" | Song, Agarwal & Wen 2026, *Information Systems Research*, DOI 10.1287/isre.2024.1361. Peer-reviewed | Consensus passages, positions 10 and 42 | Open-source projects on GitHub; sample size not in the passages I read |
| "ExpLow PRs, when compared to ExpHigh, receive 4.52 × more review comments, and have 31% lower acceptance rates, and remain open 5.16 × longer before resolution." "shifting verification burden onto reviewers" | Asdaque, Haider and 3 others 2026, Mining Software Repositories conference, DOI 10.1145/3793302.3793597. Peer-reviewed (proceedings) | Consensus record | "22,953 Pull Requests (PRs) from 1,719 vibe coders" |
| "review latency increases rather than decreases (+3.5x), while inline comment volume decreases (-22%, p=0.0014)" | Yu, Liu and 5 others 2026, arXiv, DOI 10.48550/arxiv.2606.22721. Preprint | Consensus record | "400 repeat reviewers who collectively submitted 11,429 reviews over a seven-month observation period" |
| Reviewers made effort "conditional on whether an AIPR arrived as an accountable contribution"; the authors name "reviewability debt, the work reviewers must absorb when generated code lacks sufficient human grounding". | Rahman, Alam and 2 others 2026, arXiv, DOI 10.48550/arxiv.2610.11179. Preprint | Consensus record | "239 practitioners from 31 countries" |
| "Many rely on AI output without evaluating accuracy (66%) and are making mistakes in their work due to AI (56%)." | Gillespie, Lockey, Ward, Macdade & Hassed 2025, University of Melbourne and KPMG, DOI 10.26188/28822919. Grey | kpmg.com summary page, line 173; citation at line 244 | "more than 48,000 people across 47 countries" (line 160); the page does not give the employee subsample |
| "participants consistently attributed more responsibility to the human decision maker when the human was paired with AI than when paired with another human (by an average of 10 points on a 0-100 scale across studies)" | Nyilasy, Bastian and 2 others 2026, arXiv, DOI 10.48550/arxiv.2604.08866. Preprint | Consensus record | "four experiments (N = 1,801) in an AI-assisted lending context" |
| "The results show that the primary driver of AI complacency is the lack of accountability in monitoring AI-generated outputs." | Le & Kunz 2026, *Journal of Service Management*, DOI 10.1108/josm-05-2025-0262. Peer-reviewed | Consensus record | "six experimental studies (N = 1,370 participants)" |

Reading of the table. The costs that sources name are rework by the user, review and repair by a
colleague, and queues at the reviewer. These are coordination costs in the plain sense: one person's
AI-assisted output becomes another person's work. Four sources bear on accountability (BetterUp,
line 32; Rahman et al.; Le & Kunz; Nyilasy et al.). No source in the table measures predictability
or common understanding as such, and none names Okhuysen and Bechky.

### 1.2 Strain associated with AI use

| Figure, as the source reports it | Source and tier | Object read, locator | Sample, date |
|---|---|---|---|
| "The weighted prevalence of burnout was significantly higher in the AI group compared with the non-AI group (40.9% vs 38.6%; P < .001). After adjusting for covariates, AI use was significantly associated with increased odds of burnout (odds ratio [OR], 1.20; 95% CI, 1.10-1.30)" "The associations were more pronounced among radiologists with high workload and lower AI acceptance." | Liu, Ding and 9 others 2024, *JAMA Network Open*, DOI 10.1001/jamanetworkopen.2024.48714. Peer-reviewed | Consensus record | 6,726 radiologists, 1,143 hospitals, China; survey "between May and October 2023"; cross-sectional; not generative AI |
| "Frequent AI use at work was not associated with work exhaustion, whereas social comparison tendency showed robust associations with greater exhaustion" | Savolainen, Osma and 3 others 2026, *SSM - Population Health*, DOI 10.1016/j.ssmph.2026.101945. Peer-reviewed | Consensus record | "Baseline data were collected in fall 2024 (N = 2109; 50% men; mean age 42·6 years), with biannual follow-ups."; Finnish employees; three waves |
| "AI usage positively predicted subsequent job burnout and negatively predicted subsequent intrinsic motivation" Also: "higher job burnout positively predicted subsequent AI usage" | Wang & Li 2026, *Behavioral Sciences*, DOI 10.3390/bs16091587. Peer-reviewed | Consensus record | "The final sample consisted of 313 employees."; two waves |
| "GenAI use frequency is significantly and negatively associated with overall burnout and, specifically, the inefficacy burnout sub-dimension" | Coker, Shin and 2 others 2026, *Behavioral Sciences*, DOI 10.3390/bs16112180. Peer-reviewed | Consensus record | "survey data from 382 full-time workers" |
| "Artificial intelligence is not inherently harmful or beneficial; its associations with burnout depend on its functional role, implementation, and employee appraisal." | Fang, Han & Ma 2026, *Frontiers in Psychology*, DOI 10.3389/fpsyg.2026.1922281. Peer-reviewed review | Consensus record | "Forty-three peer-reviewed primary empirical studies were included"; search to 31 March 2026 |
| Ambient AI documentation: "burnout prevalence (OR 0.47, 95% CI 0.25-0.86; k=3; I2=0%; 95% PI 0.06-3.82)". "Diagnostic imaging AI and CDSS showed mixed or paradoxically increased workload." | Gong, Bang & Lee 2026, *Journal of Medical Internet Research*, DOI 10.2196/93618. Peer-reviewed meta-analysis | Consensus record | "21 studies representing 2885 health care professionals across 7 countries" |
| "AI adoption does not directly influence employee burnout but exerts its impact through the mediating role of job stress" | Kim & Lee 2024, *Humanities and Social Sciences Communications*, DOI 10.1057/s41599-024-04018-w. Peer-reviewed | Consensus record | "416 professionals in South Korea"; three waves |
| "they expended 14% more mental effort at work. High AI oversight was also associated with 12% greater mental fatigue and 19% greater information overload." "among workers who reported AI brain fry, 34% showed active intention to leave the company" against "25% among those who did not" | Bedard et al., HBR, 5 Mar 2026 (a Boston Consulting Group survey), **read only through** Fortune, 10 Mar 2026. Journalism; UNVERIFIED against the HBR body | fortune.com page, lines 50 and 48 | "a survey of 1,488 full-time U.S.-based workers" (line 47) |
| "77% of full-time employees report that AI tools have added to their workload rather than reduced it (Monahan & Burlacu, 2024)." "Those seeing an impressive 40% productivity boosts were 88% more likely to experience burnout" | Upwork Research Institute reports, **read only through** Choi, Kenin & Jamison 2026, CMR Insights. Vendor at second hand; UNVERIFIED at source | cmr.berkeley.edu page, line 165 | Not given on the page; upwork.com returned 403 |
| "PAIPE is positively associated with employee burnout through the mediating role of performance pressure." (PAIPE: perceived AI-driven performance expectations) | Peng, Yu & He 2026, SSRN, DOI 10.2139/ssrn.7460686. Preprint | Consensus record | "two-wave survey data from 393 employees who regularly use GenAI at work" |
| Lab result: AI lowered measured workload and task time overall, and a "verification-load index (failures, time-to-first-compile, churn, pauses, switches) that partially mediates rising stress/fatigue across tasks". | Fan, Liu and 2 others 2026, CHI conference, DOI 10.1145/3772318.3791176. Peer-reviewed (proceedings) | Consensus record | "N = 60 participants solve three Python tasks" |

Reading of the table. Where AI use is the only predictor, the association with burnout is small
(odds ratio 1.20), null (Savolainen et al.) or negative (Coker et al.). Two reviews say the effect
depends on what the AI does and how it is implemented. This pattern is what the editor's sentence
predicts ("AI does not exhaust workers simply because they use it too much", `EDITOR_REPLY.md`, line
11), so the weak main effect does not count against the gap. It does mean the paper cannot open by
stating, as a settled fact, that AI is burning workers out.

### 1.3 What joins coordination conditions to strain

Evidence inside AI-assisted work is thin and indirect.

- Wei, Zheng & Zhang 2026, *Frontiers in Psychology*, DOI 10.3389/fpsyg.2026.1950622 (peer-reviewed;
  Consensus record; "1,074 complete matched cases"; three waves; university teachers): "Time 1 role
  ambiguity was associated with lower Time 2 meaningful work (β = -0.193, p < 0.001; ΔR 2 = 0.031)".
  The authors add: "These incremental effects were statistically reliable but small." and "clarity
  about who does what, who decides, and who remains accountable also matters". The outcomes are
  meaningful work and professional identity, not strain. Author names follow the Consensus record;
  the copyright line in the same record reads "Tao, Li and Zhang", so the family names may be Tao,
  Li and Zhang.
- Bedard et al. (through Fortune, line 50): fatigue and overload rose with "higher levels of
  oversight". Oversight is the supervising pole of the editor's contrast. UNVERIFIED against the
  HBR body.
- Pisano, Caligaris and 3 others 2026 (Consensus record; no DOI; the record names the venue as
  "Transforming management in the era of post-globalization and agentic economy"; tier unclear):
  Accenture consultants worked alone or in pairs with generative AI. "Participants working in teams
  reported lower increases in frustration and stress compared to individuals, for whom both measures
  rose substantially." The authors list "one-day virtual collaborations" and "small, two-person
  teams" as limits.
- Kozuka 2026, Academy of Management Proceedings, DOI 10.5465/amproc.2026.17571abstract (abstract
  only; "a simulated work experiment involving 40 participants"): performance and well-being both
  decline in a configuration in which "autonomy, fairness, role order, and cognitive resources are
  disrupted".

Outside AI, the link from coordination quality to strain is established in health care, which is
relational coordination theory's home setting.

- Gittell, Logan and 5 others 2018, *Health Care Management Review*, DOI
  10.1097/hmr.0000000000000192 (Consensus record; 11 outpatient surgical clinics; cross-sectional):
  "Relational coordination among all workgroups was significantly associated with staff outcomes,
  including job satisfaction, work engagement, and burnout."
- House, Wilmoth & Kitzmiller 2021, *Journal of Interprofessional Care*, DOI
  10.1080/13561820.2021.1965101 (Consensus record; scoping review, "Eleven empirical studies"): "RC
  was reported as positively associated with higher job satisfaction, better work engagement, lower
  burnout, lower turnover, and reciprocal learning among healthcare professionals."
- Cao & Naruse 2018, *Japan Journal of Nursing Science*, DOI 10.1111/jjns.12233 (Consensus record;
  93 home-visiting nurses): relational coordination with managers moderated the effect of time
  pressure on exhaustion, but "its main effect on exhaustion was non-significant".
- Mihalca, Ratiu and 4 others 2021, *Oeconomia Copernicana*, DOI 10.24136/oc.2021.010 (Consensus
  record; "701 Romanian employees at a large information technology company"): "role clarity
  partially mediates the relation between work overload and emotional exhaustion".

Two consequences follow. First, the association between coordination quality and lower burnout is not new. The gap's
novelty is the AI setting and the Okhuysen and Bechky source, as D3b concluded. Second, the health
care evidence is cross-sectional and concerns coordination among people in roles. It does not show
that building the three conditions around an AI tool lowers strain.

What is missing, per D2a and D3b (I did not re-test): a study that measures or varies
accountability, predictability and common understanding, holds the AI tool constant, and reports a
validated strain scale.

### 1.4 A figure in the authors' outline that does not match what I read

`SOURCE.md`, line 443, lists for Bedard et al. (2026): "14% brain fry, 33% higher decision fatigue,
39% higher turnover intent". The Fortune report gives 14% more mental effort, 12% greater mental
fatigue, 19% greater information overload, and 34% against 25% intending to leave (lines 48 and 50).
The strings "decision fatigue" and "39%" do not occur in the Fortune text, and its one "33%" is a
Federal Reserve Bank of St. Louis productivity estimate. Neither set is verified against the HBR
body, which is behind a paywall. The authors should check the outline's three figures against the
HBR article before any enters a draft.

### 1.5 Judgment on seriousness

Serious enough for CMR as a managerial problem: several large surveys put rework and review burden
at a material share of the time AI saves, and CMR's readers are the people who pay for it. Three
cautions apply.

1. Every large number is a vendor's (BetterUp, Workday, Atlassian, Asana, Faros). The peer-reviewed
   magnitudes are small: 8% more time to merge code; an odds ratio of 1.20 for burnout.
2. The strain figures and the coordination-cost figures come from different studies. No source joins
   them with a measured coordination condition in between.
3. The strongest strain figures tied to supervising (Bedard et al.) are unverified at source.

---

## 2. Interesting?

### 2.1 Three received views, and evidence that each is held

**V1. AI strain is a workload problem: too much, too fast. Fix expectations, limits and recovery.**

- Researchers writing for managers, in CMR itself: Choi, Kenin & Jamison 2026 (CMR Insights, 1 Dec
  2026; page line 171): "Poorly managed AI adoption can contribute to burnout through a process of
  expectation creep (Ye & Ranganathan, 2026)." Their levers include an "AI Workload Impact Review"
  (line 186).
- Researchers: Ranganathan and Ye, described in a Haas newsroom interview of 18 Feb 2026 (grey;
  lines 51 and 66): "Employees worked at a faster pace, took on a broader scope of tasks, and extended
  work into more hours of the day, often without being asked to do so"; the remedy is an "AI
  practice", "being intentional about the rhythm and boundaries of AI-enabled work". Peng, Yu & He
  2026 (preprint; section 1.2) model burnout through performance expectations.
- Via D1: Gruda & Aeon 2025 (CMR Insights) prescribe rotation, boundaries and "explicit recovery
  periods"; Nishimura et al. 2026 (CMR Insights) prescribe "workflows that protect both focused work
  and opportunities for rest".

**V2. It is an individual skill problem. Train people; build AI literacy and self-efficacy.**

- Managers: "66% of leaders cite skills training as a top priority" (Workday, line 142).
- Vendors: "reinvesting in people is the fastest way to reduce rework" (Workday, line 147). "Set the
  expectation that every employee develops AI literacy" (Microsoft Work Trend Index 2025, line 131;
  31,000 workers, 31 markets, fielded 6 February to 24 March 2025, line 169). "82% of knowledge
  workers said proper training is essential to using AI agents effectively, but only 38% of
  organizations have provided it." (HR Dive on Asana, line 65).
- Regulator: EU AI Act, Article 4: "Providers and deployers of AI systems shall take measures to
  support the development of AI literacy" of their staff (artificialintelligenceact.eu, article 4
  page, line 289; the page marks the paragraph "amended"; EUR-Lex not read).
- Researchers: Kim & Lee 2024: "self-efficacy in AI learning was found to moderate the relationship
  between AI adoption and job stress, with higher self-efficacy weakening the positive
  relationship". Wankhede & Khandelwal 2026 (*Discover Artificial Intelligence*, DOI
  10.1007/s44163-026-01855-3; review of 36 studies; Consensus record): "training, coaching,
  upskilling of employees and supportive organizational practices improve their digital competence,
  mitigate technological anxiety". Liu, Lei & Li 2026 (*Humanities and Social Sciences
  Communications*, DOI 10.1057/s41599-026-09184-7; "1,108 employees"; three waves; Consensus record):
  AI literacy predicts later work engagement partly through "the independent mediating effect of T2
  job burnout".
- CMR: Kolbjørnsrud 2023 (CMR 66(2), 44-64; Consensus passage, position 23): "It calls for AI
  literacy among most workers and managers." Ho & Yeung 2026 (CMR; Crossref abstract):
  "organizations must implement policy changes on how they develop workers and incentivize them to
  use AI effectively". Choi et al. 2026 (line 189) have a lever headed "Invest in AI Literacy and
  Support".
- Journalism on Bedard et al. (Fortune, line 61): "when managers provided training and support on
  using AI tools, brain fry decreased."

**V3. Keep a human in the loop. The worker's new job is to supervise the AI.**

- Regulator: EU AI Act, Article 14(1): "High-risk AI systems shall be designed and developed in such
  a way, including with appropriate human-machine interface tools, that they can be effectively
  overseen by natural persons during the period in which they are in use." Article 26(2): "Deployers
  shall assign human oversight to natural persons who have the necessary competence, training and
  authority, as well as the necessary support." (article 14 page, line 289; article 26 page, line
  291; both pages say the article comes into force on 2 December 2027 for Annex III systems or 2 August 2028
  for Annex I systems.) These articles
  cover high-risk systems, not office assistants. I cite them as evidence of the norm.
- Vendor: Microsoft Work Trend Index 2025 (lines 94-95): "Every employee becomes an agent boss",
  "someone who builds, delegates to, and manages agents".
- CMR: Ho & Yeung 2026 (Crossref abstract): "each knowledge worker is both a task architect and an AI
  agent orchestrator". Grimes and co-authors 2026 (CMR Insights, 21 Oct 2026; line 155): "Proper
  oversight requires both evaluative judgment and generative judgment, which probes for options AI
  might have left out."
- Practice: Workday (line 140), on daily users: "77% review AI-generated work just as carefully as
  work done by humans, if not more."

### 2.2 What the gap does to these views

- Against V2, most directly: the coordination diagnosis moves the lever from the person to the
  arrangements between people. One abstract supports the move: "Algorithmic literacy is not a
  resource that relieves pressure, but rather functions as a branching condition that reorganizes
  the pathway by which the burden of verification spreads to psychological breakdown" (Kozuka 2026;
  40 participants, simulated; abstract only).
- Against V3: the diagnosis says assigning oversight to a person creates one coordination condition
  (accountability) and leaves the other two unbuilt. This reading is mine; section 4c tests it.
- Against V1, partly: the diagnosis does not deny workload. It says part of the workload (rework,
  review, repair) is produced by coordination failures, so limits and recovery treat the symptom.

The diagnosis also contests a model CMR published four months ago. Ho and Yeung's "principal worker"
is an individual orchestrator, and their abstract's remedy is to develop and incentivize workers.
CMR's content guidelines say it publishes articles that extend knowledge "either by contesting or building upon existing theories"
(submission page, line 205). I read only the abstract of Ho and Yeung, so this hook is conditional
(section 7).

### 2.3 Why the gap is less surprising than it looks

The reframing of AI strain as a work-system problem, as opposed to an individual or technology
problem, is already in print, in CMR and elsewhere.

- CMR Insights, 1 Dec 2026 (Choi et al., line 168): "The core problem is that leaders are treating a
  human systems challenge as if it were an IT upgrade." The same piece quotes Seth and Edmondson
  (line 188): "Most leaders don't recognize [issues with the use of AI] as team integration
  challenges."
- Zhou & Liu 2026, *International Journal of Human-Computer Interaction*, DOI
  10.1080/10447318.2026.2688931 (conceptual; Consensus record): "this framework reframes AI-related
  strain from a technological issue to a work-systems challenge, pointing to responsibility
  allocation, user control, system visibility, and work pacing as central design concerns". Its
  mechanism: "AI accelerates upstream production while humans retain downstream verification,
  explanation, sign-off, and responsibility for consequences".
- Gera 2026, *International Journal of Organizational Analysis*, DOI 10.1108/ijoa-06-2026-7275
  (conceptual; Crossref abstract): "Managers should assess hidden work, align decision authority
  with accountability".
- Vendors already sell the coordination diagnosis for productivity: "the constraint is coordination,
  and the cost of ignoring it is measurable" (Atlassian, line 157); "Workslop spreads when AI work
  loses context and accountability." (BetterUp, line 32).
- The editor already states the headline (`EDITOR_REPLY.md`, line 11). The surprise the paper adds
  must therefore lie in the mechanism and the levers.

What stays new after these: a named organization-theory source with three conditions; a diagnosis of
strain, not productivity, through those conditions; and levers derived condition by condition. That
contribution is real but narrower and more scholarly than "unexpected, counterintuitive" (CMR AI
guidance, line 161). Its practical edge depends on the levers being different from the ad hoc lists
already in CMR Insights (rotation, pauses, workload reviews, literacy).

---

## 3. Against the coordination diagnosis (strongest first)

**3.1 Coordination is itself a demand that exhausts.**

- Adami, Mülder and 3 others 2026, *Journal of Occupational and Organizational Psychology*, DOI
  10.1111/joop.70174 (peer-reviewed; Consensus record; two diary studies, "N = 92; n = 585" and
  "N = 78; n = 476"; not about AI): demands for coordinating with others "were associated with
  higher daily and weekly exhaustion, lower weekly detachment and higher weekly cognitive
  flexibility". A passage query returned no text, so I have the abstract only.
- Windeler, Chudoba & Sundrup 2017, *Journal of Organizational Behavior*, DOI 10.1002/job.2176
  (Consensus record; Study 2, 258 U.S. workers): "work exhaustion decreased as interaction quality
  increased; in contrast, work exhaustion increased as interaction quantity increased".
- Song et al. 2026 (section 1.1): AI raised coordination time by 8%. More AI output means more
  coordination work, whatever its quality.
- Farach, Cambon, Tankelevitch, Hsueh & Janssen 2026, arXiv 2604.08678v2 (preprint; arXiv abstract
  page, line 17; "388 employees at a Fortune 500 retailer"): "a structured protocol requiring joint
  AI use within pairs ... was associated with lower document quality relative to unstructured use
  and substantially lower document production". The authors list "an AM/PM session confound,
  differential attrition, and LLM grading sensitivity to document length". Via D2a: 23 of 62
  treatment pairs (37%) were "Stranded", and the paper says "the protocol imposed real coordination
  costs". No strain scale.
- León 2026, *The Journal of Supercomputing* 82(12), DOI 10.1007/s11227-026-08760-7 (peer-reviewed;
  Crossref abstract; 20 teams, 28 weeks): guardrails that raised predictability and auditability
  came "at a 12% task-time cost and a temporary satisfaction decline. At least 35% of teams
  circumvented guardrails perceived as opaque or disproportionate".
- Marupudi, Zheng, Zahedi, Akash & Mehrotra 2026, *Proceedings of the Human Factors and Ergonomics
  Society Annual Meeting* 70(1), 1866-1871, DOI 10.1177/10711813261475191 (Crossref abstract;
  autonomous systems, not generative AI): "Multi-operator supervision did not degrade normalized
  accuracy, but operators reported lower perceived performance and greater effort."
- Gera 2026 (conceptual): "human-AI interdependence can intensify coordination and role-boundary
  demands".

How damaging: serious for any version of the thesis that reads as *coordinate more*. It does not
defeat a version that says strain depends on whether the conditions hold while people coordinate.
Two findings fit that version. In Adami et al., "weekly role ambiguity amplified the positive
associations of DCWOs with both exhaustion and cognitive flexibility" (DCWOs: demands for
coordinating with others). In Windeler et al., quality and quantity of interaction pull in opposite
directions. Neither study concerns AI. The authors must state the thesis as *which conditions hold*,
and must say that building the conditions has a cost (León; Farach et al.).

**3.2 Accountability, one of the three conditions, is a documented stressor.**

- Hall, Royle and 4 others 2006, *Journal of Occupational Health Psychology*, DOI
  10.1037/1076-8998.11.1.87 (Consensus record): "Felt accountability, conceptualized as a workplace
  stressor"; "autonomy neutralized the dysfunctional effects of accountability for each outcome".
- Li, Liu & Yu 2022, *Frontiers in Psychology*, DOI 10.3389/fpsyg.2022.904946 (Consensus record;
  "a three-wave sample of 294 employees"): "felt accountability is positively related to both task
  performance and emotional exhaustion".
- Han, Hwang and 2 others 2025, *Public Management Review*, DOI 10.1080/14719037.2025.2483328
  (Consensus record; "584 public employees"): "performance- and transparency-based accountability
  aggravate job stress and health, whereas ethics-based accountability does not, and that role
  clarity and job autonomy buffer these negative effects".
- Colder, Schmidt and 2 others 2025, *Review of Public Personnel Administration*, DOI
  10.1177/0734371x251390513 (Consensus record; "3,691 frontline professionals in Dutch healthcare"):
  "different dimensions of employee accountability have contradictory, albeit small, effects on
  emotional exhaustion and engagement".

How damaging: serious if the paper tells managers to "create accountability" for AI output without
qualification. Okhuysen and Bechky's accountability is about who is responsible for which element of
the task being visible (text layer, lines 908-918), which is closer to role clarity than to
answerability. Han et al. find that role clarity buffers the stress that accountability systems
cause. The authors need that distinction in the text, with the felt-accountability literature cited
against themselves. Nyilasy et al. (section 1.1) show the risk: a human paired with AI already
carries about 10 points more blame.

**3.3 Intensification needs no coordination failure.**

Ranganathan and Ye's account (Haas interview, line 51; "eight-month ethnography", "more than 40
semi-structured interviews", line 56; a "200-person company", line 50) is that workers speed up,
widen their scope and extend their hours "often without being asked to do so". Peng et al. and Choi
et al. give the employer-side version, expectation creep. A solo worker with perfect coordination
conditions can still be drawn into more work.

How damaging: moderate. It limits the diagnosis to a share of the strain. One of the three forms of
intensification does touch a coordination condition: "people began taking on work that previously
would have belonged to someone else" (line 58), which blurs who is responsible for what. The authors
can claim that part and must concede the rest.

**3.4 The population-level effect of AI use on strain is small, null or negative.**

See section 1.2 (Liu et al.; Savolainen et al.; Coker et al.; Fang et al.). A general caution
applies to any stressor-based diagnosis: Guthier, Dormann & Voelkle 2020, *Psychological Bulletin*,
DOI 10.1037/bul0000304 (Consensus record; "k = 48 longitudinal studies (N = 26,319)"): "The
stressor-effect is small, whereas the strain-effect is larger and moderated by job control and job
support." Wang & Li 2026 find a path from burnout to later AI use.

How damaging: moderate. The weak main effect fits the editor's premise, but it removes the right to
describe an epidemic, and reverse causation is live for any survey the authors cite.

**3.5 Supervising may not be the stressful pole.**

Klonek & Parker 2025, *Journal of Organizational Behavior* 47(8), 1423-1437, DOI 10.1002/job.70000
(peer-reviewed; Crossref abstract and Consensus passages, positions 45 and 46; "over 2700 tweets"):
"Results confirm that high AI control was associated with increased stress, whereas human-AI team
processes were associated with decreased stress." Coefficients: AI control "β = 0.24, p < 0.001";
transition processes "β = -0.13, p < 0.001"; action processes "β = -0.16, p < 0.001". Stress was low
overall: "(M = 1.32, SD = 0.61)".

How damaging: mixed. Stress rose where the AI, not the human, held control, which cuts against
the editor's "subordinate machine that must be constantly supervised" as the stressful arrangement.
The team-process result supports the editor's other pole, the "coordinated human-algorithmic work
system". The data are tweets scored by a language model, so I would not rest
either reading on it. The paper should cite it for both.

**3.6 AI can replace coordination with people, and workers may like that.**

Dell'Acqua, Ayoubi and 9 others 2026, *Organization Science* 37(4), 1217-1242, DOI
10.1287/orsc.2025.20702 (peer-reviewed; Crossref abstract; "791 professionals at Procter & Gamble"):
"individuals with AI matched the performance of teams without AI, suggesting that AI can effectively
replicate certain benefits of human collaboration"; "AI's language-based interface prompted more
positive self-reported emotional responses among participants". Pisano et al. (section 1.3) point
the other way on stress.

How damaging: moderate. In a one-task field experiment, the uncoordinated arrangement (one person
with AI) produced positive emotion. The outline already cites this group's work for the
centaur-cyborg distinction (`SOURCE.md`, line 468), so a reviewer will know it.

**3.7 The individual-skill view has longitudinal support that the coordination diagnosis lacks.**

Kim & Lee 2024 (three waves), Liu, Lei & Li 2026 (three waves, one year) and Savolainen et al. 2026
(three waves; workers with "higher perceived AI readiness reported lower exhaustion") each tie an
individual resource to lower strain. I found no longitudinal study that ties a coordination
condition to strain in AI-assisted work.

How damaging: serious for any sentence that says training does not work. The defensible claim is the one in
the authors' proposal: "Deployment and training are necessary but insufficient" (`SOURCE.md`, line
59).

**Overall.** The coordination diagnosis survives only in a qualified form: strain rises when AI
increases the coordination work between people while the conditions that make that work cheap are
missing. It cannot claim that more coordination or more accountability lowers strain, that training
fails, or that coordination failure is the main cause of AI-related strain. In that form it is a
proposition with supporting analogies, not a finding.

---

## 4. CMR fit

### 4a. Does filling the gap answer the editor's two asks?

The editor asks for two things (`EDITOR_REPLY.md`, line 13): "what your research reveals about
organizing human-AI work differently, and what managers could do as a consequence".

- Second ask: yes. Levers derived from three conditions answer "what managers could do", and CMR
  requires them: "Every manuscript should be practitioner-oriented, including prescriptive advice
  for managers" (submission page, line 206).
- First ask: only in part. The phrase "what your research reveals" presumes findings. The gap supplies a
  diagnosis from theory and secondary evidence. It can say how to organize differently (build the
  conditions between the people around the AI output); it cannot say the authors observed that this
  works.
- The outline as it stands gives the second ask little room: about 700 of about 8,500 projected
  words go to "Acquisition and managerial implications" (`SOURCE.md`, lines 458 and 492-506), and
  about 3,600 go to sections 2, 3 and 5 (the fourth coordination mechanism, the dyadic foreclosure,
  the new property), which neither ask requests.

### 4b. Can authors with no data use the gap honestly? What test can they not provide?

Yes, as a conceptual article that does five things: states the gap as a dated *found no* statement with
the search behind it; names the theory source; states each causal claim as a proposition; ties each
lever to a condition; and reports the evidence in section 3 against itself.

CMR's own text sets the risk.

- "CMR typically publishes articles that extend our knowledge of a given topic, either by contesting
  or building upon existing theories or by presenting new empirical work." (line 205). A theory
  article is admissible.
- "Articles that present the results of original research and analysis are given priority" (line
  207). "In-Depth articles retain a strong empirical basis" (line 208). A no-data In-Depth article
  starts behind.
- Spotlight: "3,000-4,000 words (An original, previously unpublished article that is grounded in
  research but highly focused on practitioner relevance. ... Contains key recommendations that
  managers can implement immediately. Will be peer-reviewed.)" (line 175). Insight: "500-3,000 words
  ... Can be a perspective, concept, interview, or frontier piece." The same line says an Insight
  is often more theoretical than the other two types (line 177).

The outline projects about 8,500 words, which is In-Depth length (6,000 to 8,000 words, line 173).
I do not know which Manuscript Type the authors named in their inquiry. On the page's own wording, a
Spotlight suits a no-data paper built on this gap better than an In-Depth article does.

The test the authors cannot provide: a study that varies or measures the three coordination
conditions with the AI tool held constant and reports a validated strain scale, and evidence that
any proposed lever lowers strain. Without it, three sentences are off limits: that failed
coordination conditions cause the strain; that the levers reduce it; and that supervising, as
opposed to coordinating, is the costly mode as a matter of fact. Each must be written as a
proposition. I did not search for a public dataset that could supply a partial test.

### 4c. Do the three conditions map onto the editor's supervise-versus-coordinate contrast without strain?

What Okhuysen and Bechky say (local text layer of the 2009 article; pages from the lab card):

- "We identified three integrating conditions for coordination: accountability, predictability, and
  common understanding. These integrating conditions for coordination are the means by which people
  collectively accomplish their interdependent tasks in the workplace. Each of these conditions
  addresses some of the demands that the integration of specialized work imposes on the individuals
  performing the work and resolves some of the uncertainties created by interdependence." (p. 483;
  lines 892-898)
- "Accountability addresses the question of who is responsible for specific elements of the task."
  "By making responsibilities visible, parties become accountable for their own contribution while
  also making other parties accountable for theirs." (p. 483; lines 908-918)
- "Predictability, the second integrating condition, enables interdependent parties to anticipate
  subsequent task related activity by knowing what the elements of the task are and when they
  happen." (p. 486; lines 1007-1009)
- "Common understanding helps coordinate by providing a shared perspective on the whole task and how
  individuals' work fits within the whole." (p. 488; lines 1076-1077)
- "The integrating conditions of coordination are necessary, but are not always sufficient for
  coordination to occur. Normal, everyday dynamics in organizations intrude on coordination by
  eroding the integrating conditions." (p. 493; lines 1316-1319)
- The five mechanism types are plans and rules, objects and representations, roles, routines and
  proximity (lines 429-431).

Where the mapping holds, in my reading (flagged as mine, not a finding):

- The supervising arrangement gives the worker a role, overseer, and so creates accountability. It
  builds no predictability (the worker cannot anticipate what the tool will produce or when it
  changes) and no common understanding (colleagues who receive the output lack its context). The
  supervising worker holds one condition and lacks two.
- The sources in section 1.1 fit the two missing conditions on the human-to-human axis: workslop
  "loses context" (BetterUp); reviewers absorb "reviewability debt" (Rahman et al.); a human paired
  with AI draws more blame (Nyilasy et al.).
- The outline's four managerial moves (`SOURCE.md`, line 468) already read as Okhuysen and Bechky
  mechanisms. "shared logs, example libraries, failure-pattern documentation, and release-change
  notes" are objects and representations that build predictability and common understanding.
  "shared AI workspaces" work like proximity. "Assess coordination quality rather than output
  volume" bears on accountability. The outline cites Okhuysen and Bechky only in the proposal (line
  60) and in section 2 (line 304), not for these moves.

Where the mapping strains:

1. The article has no strain outcome. In the text layer, "stress", "burnout", "workload", "exhaust",
   "fatigue", "well-being" and "burden" each occur 0 times; "overload" occurs only in a reference
   title. The nearest hook is "the demands that the integration of specialized work imposes on the
   individuals performing the work". The bridge from an eroded condition to strain has to come from
   the role-stress and job-demands literatures, and one part of that literature (section 3.2) says
   accountability raises strain.
2. The conditions describe how "people collectively accomplish their interdependent tasks". The
   authors of the article set aside coordination between organizations as "substantially different
   from coordination within a single organization that is focused on performing its work" (p. 465
   per the lab card; lines 124-127). Treating an AI tool as a party to coordination extends the
   theory. A solo worker with a chatbot is not a coordination problem in the article's sense.
3. The article draws no contrast between supervising and coordinating. Hierarchy, roles, plans and
   rules are coordination mechanisms in it. The editor's contrast has to be restated as *one
   condition versus three*, which is a claim the authors make, not one the article makes.
4. Relational coordination theory reaches strain more easily, because the burnout association is
   documented (section 1.3). Its relational terms (shared goals, shared knowledge, mutual respect)
   describe people in roles, and mutual respect with a tool strains.

Judgment: the mapping works with one extension (an algorithmic party) and one bridge (from condition
to strain). It does not work without strain in the sense of citing Okhuysen and Bechky for the
diagnosis. The honest wording is *we extend*, with both moves named.

### 4d. Connection to "algorithmacy" and the triadic framing

- Tension. The proposal defines algorithmacy as "the competency required when two or more parties
  coordinate through an active, goal-pursuing algorithmic third party" (`SOURCE.md`, line 20), and
  says "What determines outcomes is whether workers develop the triadic coordination competency"
  (line 59). A competency belongs to a person. The coordination diagnosis locates the problem in
  conditions that belong to an arrangement, and its levers are organizational. If the article leads
  with a worker competency, a reviewer can file it under V2, the view the diagnosis is meant to
  overturn. The outline's sentence "Mode is the variable. Algorithmacy is the competency the
  participatory mode requires." (line 450) names a variable with no measure.
- Where the triad helps. The worker-counterpart axis through the AI is where sections 1.1 and 4c
  find the missing conditions (sender and recipient; author and reviewer). The outline's third move
  names that axis ("workers coordinate with each other through the AI rather than around it", line
  468). The triad gives the diagnosis its unit of analysis.
- What becomes unnecessary. With the three conditions doing the diagnostic work, an answer to the
  editor's two asks does not need the fourth coordination mechanism, the dyadic foreclosure or the
  new property (outline sections 2, 3 and 5). CMR's AI guidance points the same way: "Lead with the
  managerial issue rather than the technology." and "Prioritize enduring insights." (lines 159-160).
- A workable relation, for the authors to rule on: the coordination diagnosis is the argument;
  algorithmacy names what workers and teams must be able to do when the three conditions have to be
  built through an algorithmic party. That gives the construct a place without making it the frame.
  Whether to demote the construct this far is the authors' decision, not mine.

### 4e. What CMR already carries nearby, and whether the gap differs

| Item | What I read | Diagnosis and levers | Differs from the gap? |
|---|---|---|---|
| Choi, Kenin & Jamison, "The Burnout Tax on AI Productivity Gains", CMR Insights, 1 Dec 2026 | Full page | Expectation creep; "human systems challenge"; workload review, psychological safety, AI literacy. Opening case is "Although hypothetical" (line 157). No data of its own | Yes: no coordination theory; levers are a list. But it shares the headline that the problem is the system and not the tool, and it is 17 days old |
| Ho & Yeung, "Principal Workers: Orchestrating AI Agents Improves Productivity", CMR, published online 20 Aug 2026, DOI 10.1177/00081256261470827 | Abstract only (Crossref; CMR page line 153) | Worker as "task architect" and "AI agent orchestrator"; develop and incentivize workers | Yes at abstract depth: it is the supervising model. Body unread |
| Kolbjørnsrud, "Designing the Intelligent Organization: Six Principles for Human-AI Collaboration", CMR 66(2), 44-64, 2023, DOI 10.1177/00081256231211020 | Crossref abstract; Consensus passages, positions 1, 10, 12, 18, 21, 23, 25, 27 | Six principles; "It challenges managers to redefine the division of labor-to avoid making people do machine work." (position 27) | Yes in the passages read: no strain, no coordination conditions |
| Grimes and co-authors, "Blind Overseers: AI and the Erosion of Judgment", CMR Insights, 21 Oct 2026 | Page, lines 146-167 | Oversight needs two kinds of judgment | Yes: judgment, not strain |
| Trattner, "Your AI Productivity Gains May Be Hiding a Capability Gap", CMR Insights, 12 Nov 2026 | Page, lines 149-177 | Bainbridge's ironies of automation applied to capability | Yes: capability, not strain |
| Jarrahi and co-authors, "Governing AI Through Human-AI Symbiosis" (Insights, 12 Oct 2026); Ivaturi, "The Autonomy Calculus" (Insights, 29 Nov 2026); "Realizing Agentic AI Value: A Systems Approach to Autonomy and Risk" (CMR 69-2) | Title, date and byline lines only | Governance and delegation | Not judged: bodies not read for this question |
| Gruda & Aeon 2025; Shaik 2025; Nishimura et al. 2026; Mann 2026 (all CMR Insights) | **Via D1** (full pages, per D1) | Stress and overload levers: rotation, boundaries, recovery, digests, absorption thresholds. Gruda & Aeon name "unclear responsibility for AI-generated content" as a stress source | Yes per D1: none takes a coordination theory as source |

Three points follow.

1. Topic crowding. CMR Insights has run at least five pieces that touch AI and strain or overload
   between October 2025 and December 2026 (four known here via D1; Choi et al. read here and by D1).
   A sixth with a new list of levers would not differ. The gap differs in kind only if the article
   derives its levers from the three conditions and shows the derivation.
2. No CMR item I read, and none D1 read, uses Okhuysen and Bechky or relational coordination theory.
   D3b's forward-citation screen supports the wider claim. I did not re-run it.
3. The unread items that could close the distance are in section 7: the body of Ho and Yeung, and
   three CMR Insights pieces whose titles name accountability, attention and agentic productivity.

---

## 5. Verdict: usable-with-conditions

The gap can carry a CMR article, but only as a theory-derived diagnosis with levers, written as
propositions, and only if the authors reorganize the outline around it. The problem is serious for
managers on vendor figures and directionally confirmed in peer-reviewed software studies. The gap
contests the best-attested received view (individual skill and literacy) and the model of the worker
as orchestrator that CMR published in August 2026. It answers the editor's second ask directly. Four
things hold it short of a *strong* verdict. The headline reframing is already in print (Choi et al.
in CMR Insights; Zhou & Liu; Atlassian and BetterUp for productivity). The counter-evidence is
substantial: coordination is a demand, accountability is a stressor, and intensification needs no
coordination failure. Okhuysen and Bechky have no strain outcome and no algorithmic party, so the
diagnosis is the authors' extension. And the authors have no data for an editor who asks "what your
research reveals".

Conditions.

1. State the thesis as *which conditions hold*, not *coordinate more*, and cite Adami et al., the
   felt-accountability studies, León and Farach et al. against it.
2. Write every causal claim as a proposition, and name the test that would settle it (section 4b).
3. Say that the article extends Okhuysen and Bechky, and name both moves: the algorithmic party and
   the bridge to strain.
4. Distinguish clarity of who is responsible from felt answerability before prescribing
   accountability.
5. Derive each lever from a condition, so the levers differ from the lists in CMR Insights.
6. Settle the relation between algorithmacy (a competency) and the coordination diagnosis (an
   arrangement) before drafting, and decide whether outline sections 2, 3 and 5 keep their planned
   length. The decision is the authors'.
7. Reconsider the Manuscript Type against CMR's wording on In-Depth articles (section 4b).
8. Read the body of Ho and Yeung (2026) and of Bedard et al. (2026) before relying on either, and
   check the outline's Bedard figures (section 1.4).

---

## 6. Sources (reference as retrieved; tier; read depth)

Pages fetched with curl. The hex string is the first 16 digits of the sha256 of the raw HTML.

| Reference as retrieved | Tier | Read depth and object |
|---|---|---|
| CMR, "Submission Guidelines", https://cmr.berkeley.edu/resources/submit/ | Venue | Full page; `8d1e53cf8d0109b5` |
| Choi, Y., Kenin, D., & Jamison, J. (1 Dec 2026). The Burnout Tax on AI Productivity Gains. CMR Insights. https://cmr.berkeley.edu/2026/12/the-burnout-tax-on-ai-productivity-gains/ | Grey (practitioner venue) | Full page; `eedce1aa7e130d95` |
| Ho, T.-H., & Yeung, C. (2026). Principal Workers: Orchestrating AI Agents Improves Productivity. *California Management Review*. DOI 10.1177/00081256261470827 | Peer-reviewed | Abstract only: Crossref record and CMR page `d4c8dd6a46546ca2`. SAGE returned 403 |
| Kolbjørnsrud, V. (2023). Designing the Intelligent Organization: Six Principles for Human-AI Collaboration. *California Management Review*, 66(2), 44-64. DOI 10.1177/00081256231211020 | Peer-reviewed | Crossref abstract; eight Consensus passages; CMR page `bff1d421c1cedbf1` |
| Grimes, M., and co-authors (21 Oct 2026). Blind Overseers: AI and the Erosion of Judgment. CMR Insights | Grey | Page, part; `29cb2eea90f92fef` |
| Trattner, C. (12 Nov 2026). Your AI Productivity Gains May Be Hiding a Capability Gap. CMR Insights | Grey | Page, part; `119b0a07bf23c920` |
| Jarrahi, M. H., and co-authors (12 Oct 2026). Governing AI Through Human-AI Symbiosis. CMR Insights | Grey | Title and date lines; `965d8caa51ac53b3` |
| Ivaturi, K. (29 Nov 2026). The Autonomy Calculus: Building Discipline in Delegating Authority to AI Agents. CMR Insights | Grey | Title and date lines; `cb835201ad875caa` |
| "Realizing Agentic AI Value: A Systems Approach to Autonomy and Risk", CMR 69-2 | Peer-reviewed | Title line; `eda2bb13ee95fbba` |
| Okhuysen, G. A., & Bechky, B. A. (2009). Coordination in organizations: An integrative perspective. *Academy of Management Annals*, 3(1), 463-502. DOI 10.5465/19416520903047533 | Peer-reviewed | Local text layer outside this repository (txt sha256 `e2372155a8aced3b`); passages and keyword counts; Crossref record |
| BetterUp Labs and Stanford Social Media Lab, "Workslop: The Hidden Cost of AI-Generated Busywork", https://www.betterup.com/workslop | Vendor | Full page; `b87aa10e0e417ab9` |
| Liebscher, A., Lee, A. Y., Rapuano, K., Kellerman, G., Niederhoffer, K., & Hancock, J. (2026). Workslop: Examining the prevalence, antecedents and consequences of low-quality AI-generated content at work. PsyArXiv. DOI 10.31234/osf.io/5f78h_v1 | Preprint | Crossref abstract |
| Workday (14 Jan 2026). New Workday Research: Companies Are Leaving AI Gains on the Table. https://newsroom.workday.com/2026-01-14-New-Workday-Research-Companies-Are-Leaving-AI-Gains-on-the-Table | Vendor | Full page; `9436848bd3b2f98b` |
| Atlassian (27 Apr 2026). The State of Teams 2026. https://www.atlassian.com/blog/state-of-teams-2026 | Vendor | Full page; `10333f4dbc46ec60`. Report PDF not read |
| Atlassian (15 May 2026). The AI efficiency paradox: What to do when AI boosts productivity but not results. https://www.atlassian.com/blog/ai-at-work/the-ai-efficiency-paradox-what-to-do-when-ai-boosts-productivity-but-not-results | Vendor | Full page; `4cb2f0343965c642` |
| HR Dive (2 Oct 2025). 6 in 10 knowledge workers say AI agents are unreliable, survey finds. https://www.hrdive.com/news/knowledge-workers-say-ai-agents-are-unreliable/801783/ | Journalism | Full page; `2f69c3169d03901a` |
| Faros AI (23 Jul 2025). The AI Productivity Paradox Research Report. Fetched at https://www.faros.ai/blog/ai-productivity-paradox-report-2025 (canonical https://www.faros.ai/blog/ai-software-engineering) | Vendor | Blog page; `b332205727ddc352`. Report PDF not read |
| Gillespie, N., Lockey, S., Ward, T., Macdade, A., & Hassed, G. (2025). Trust, Attitudes and Use of Artificial Intelligence: A Global Study 2025. The University of Melbourne and KPMG. DOI 10.26188/28822919 | Grey | KPMG summary page; `1dd4868f40b33a68`. Report not read |
| Microsoft (23 Apr 2025). 2025: The year the Frontier Firm is born (Work Trend Index). https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born | Vendor | Full page; `ab8b32b3bec4c825` |
| Fortune (page says "A version of this story was published on Fortune.com on March 10, 2026"). 'AI brain fry' is real and making workers more exhausted, not more productive, study finds. Fetched at https://fortune.com/2026/03/10/ai-brain-fry-workplace-productivity-bcg-study/ | Journalism | Full page; `2f7bdd39ad376d9a`. Secondary for Bedard et al. |
| Bedard, J., Kropp, M., Hsu, M., Karaman, O. T., Hawes, J., & Kellerman, G. R. (5 Mar 2026). When Using AI Leads to "Brain Fry". HBR. https://hbr.org/2026/03/when-using-ai-leads-to-brain-fry | Grey | Teaser only; `c2b262182b441fb8` |
| UC Berkeley Haas newsroom (18 Feb 2026). AI promised to free up workers' time. UC Berkeley Haas researchers found the opposite. | Grey | Full page; `edbb26c431704652`. Secondary for Ranganathan & Ye |
| Ranganathan, A., & Ye, X. M. (9 Feb 2026). AI Doesn't Reduce Work-It Intensifies It. HBR | Grey | Teaser only; `8416120de9f228ee` |
| Seth, J., & Edmondson, A. C. (4 Feb 2026). How to Foster Psychological Safety When AI Erodes Trust on Your Team. HBR | Grey | Teaser only; `c0af2cbc980740d9`. Quoted through Choi et al. |
| EU AI Act, Articles 4, 14, 26, at artificialintelligenceact.eu (third-party explorer) | Legal, at second hand | Article pages; `8ea54e9e27b318d5`, `675591d46f20d540`, `43a9a527b576db9e`. EUR-Lex not read |
| Song, F., Agarwal, A., & Wen, W. (2026). The Impact of Generative AI on Collaborative Open-Source Software Development: Evidence from GitHub Copilot. *Information Systems Research*. DOI 10.1287/isre.2024.1361 | Peer-reviewed | Consensus record; six passages |
| Asdaque, S. A., Haider, I., and 3 others (2026). Novice Developers Produce Larger Review Overhead for Project Maintainers while Vibe Coding. MSR. DOI 10.1145/3793302.3793597 | Peer-reviewed (proceedings) | Abstract (Consensus record) |
| Yu, H., Liu, L., and 5 others (2026). Habituation at the Gate: Rising Approval and Declining Scrutiny in Human Review of AI Agent Code. arXiv. DOI 10.48550/arxiv.2606.22721 | Preprint | Abstract |
| Rahman, M. S., Alam, K., and 2 others (2026). Who Pays the Review Cost? Triage, Fairness, and Accountability in AI-authored Pull Requests. arXiv. DOI 10.48550/arxiv.2610.11179 | Preprint | Abstract |
| Nyilasy, G., Bastian, B. B., and 2 others (2026). AI-Induced Human Responsibility (AIHR) in AI-Human teams. arXiv. DOI 10.48550/arxiv.2604.08866 | Preprint | Abstract |
| Le, K. B. Q., & Kunz, W. H. (2026). When humans stop thinking: tackling the silent threat of AI complacency in service operations. *Journal of Service Management*. DOI 10.1108/josm-05-2025-0262 | Peer-reviewed | Abstract |
| Liu, H., Ding, N., and 9 others (2024). Artificial Intelligence and Radiologist Burnout. *JAMA Network Open*. DOI 10.1001/jamanetworkopen.2024.48714 | Peer-reviewed | Abstract |
| Savolainen, I., Osma, T., and 3 others (2026). Social comparison contributes to work exhaustion in the context of workplace AI use: A three-wave follow-up study of Finnish workers. *SSM - Population Health*. DOI 10.1016/j.ssmph.2026.101945 | Peer-reviewed | Abstract |
| Wang, K., & Li, Y. (2026). Workplace AI Usage, Intrinsic Motivation, and Job Burnout: Evidence from a Longitudinal Study. *Behavioral Sciences*. DOI 10.3390/bs16091587 | Peer-reviewed | Abstract |
| Coker, M. C., Shin, I., and 2 others (2026). Generative Artificial Intelligence Use Related to Worker Wellbeing. *Behavioral Sciences*. DOI 10.3390/bs16112180 | Peer-reviewed | Abstract |
| Fang, Z., Han, L., & Ma, T. (2026). Artificial intelligence-driven work systems and employee burnout: a systematic review. *Frontiers in Psychology*. DOI 10.3389/fpsyg.2026.1922281 | Peer-reviewed | Abstract |
| Gong, E. J., Bang, C. S., & Lee, J. J. (2026). Cognitive Workload and Mental Burden in Health Care Professionals Interacting With AI: Systematic Review and Meta-Analysis. *Journal of Medical Internet Research*. DOI 10.2196/93618 | Peer-reviewed | Abstract (cut off in the record after the main results) |
| Kim, B.-J., & Lee, J. (2024). The mental health implications of artificial intelligence adoption: the crucial role of self-efficacy. *Humanities and Social Sciences Communications*. DOI 10.1057/s41599-024-04018-w | Peer-reviewed | Abstract |
| Peng, Y., Yu, X., & He, J. (2026). Cyber whip effect. SSRN. DOI 10.2139/ssrn.7460686 | Preprint | Abstract |
| Fan, G. F., Liu, D., and 2 others (2026). When Help Hurts: Verification Load and Fatigue with AI Coding Assistants. CHI. DOI 10.1145/3772318.3791176 | Peer-reviewed (proceedings) | Abstract |
| Wei, T., Zheng, L., & Zhang, A. (2026), names as in the Consensus record. Human-AI collaboration role ambiguity and university teachers' professional identity: the mediating role of meaningful work. *Frontiers in Psychology*. DOI 10.3389/fpsyg.2026.1950622 | Peer-reviewed | Abstract |
| Pisano, P., Caligaris, M., and 3 others (2026). A "dual-purpose" teammate: working with GenAI. In "Transforming management in the era of post-globalization and agentic economy" | Unclear (no DOI in the record) | Abstract |
| Kozuka, K. (2026). When AI Supervises and is Supervised: The Algorithmic Sandwich Model of Work. *Academy of Management Proceedings*. DOI 10.5465/amproc.2026.17571abstract | Proceedings abstract | Abstract |
| Zhou, H., & Liu, S. (2026). The Efficiency-Accountability Tension in High-Accountability AI-Augmented Work. *International Journal of Human-Computer Interaction*. DOI 10.1080/10447318.2026.2688931 | Peer-reviewed | Abstract |
| Wankhede, V., & Khandelwal, K. (2026). A systematic review of AI induced technostress and human resource development interventions. *Discover Artificial Intelligence*. DOI 10.1007/s44163-026-01855-3 | Peer-reviewed | Abstract |
| Liu, Q., Lei, Y., & Li, J. (2026). Does AI literacy enhance employee work engagement by boosting work self-efficacy or reducing job burnout? *Humanities and Social Sciences Communications*. DOI 10.1057/s41599-026-09184-7 | Peer-reviewed | Abstract |
| Gittell, J. H., Logan, C. K., and 5 others (2018). Impact of relational coordination on staff and patient outcomes in outpatient surgical clinics. *Health Care Management Review*. DOI 10.1097/hmr.0000000000000192 | Peer-reviewed | Abstract |
| House, S. L., Wilmoth, M. C., & Kitzmiller, R. R. (2021). Relational coordination and staff outcomes among healthcare professionals: a scoping review. *Journal of Interprofessional Care*. DOI 10.1080/13561820.2021.1965101 | Peer-reviewed | Abstract |
| Cao, X., & Naruse, T. (2018). Effect of time pressure on the burnout of home-visiting nurses. *Japan Journal of Nursing Science*. DOI 10.1111/jjns.12233 | Peer-reviewed | Abstract |
| Mihalca, L., Ratiu, L. C. I., and 4 others (2021). Exhaustion while teleworking during COVID-19. *Oeconomia Copernicana*. DOI 10.24136/oc.2021.010 | Peer-reviewed | Abstract |
| Adami, G., Mülder, L. M., and 3 others (2026). Cognitive demands of flexible work and role stressors: Daily and weekly links with strain and positive adaptation. *Journal of Occupational and Organizational Psychology*. DOI 10.1111/joop.70174 | Peer-reviewed | Abstract (passage query returned no text) |
| Windeler, J. B., Chudoba, K. M., & Sundrup, R. Z. (2017). Getting away from them all: Managing exhaustion from social interaction with telework. *Journal of Organizational Behavior*. DOI 10.1002/job.2176 | Peer-reviewed | Abstract |
| Farach, A., and 4 other authors (2026). Scaffolding Human-AI Collaboration: A Field Experiment on Behavioral Protocols and Cognitive Reframing. arXiv 2604.08678v2 | Preprint | arXiv abstract page `bd463fb1209f9478`; details via D2a |
| Leon, M. (2026). Governing generative AI in organizations: a design theory and quasi-experimental field study of sociotechnical guardrails. *The Journal of Supercomputing*, 82(12). DOI 10.1007/s11227-026-08760-7 | Peer-reviewed | Crossref abstract; details via D2a |
| Marupudi, V., Zheng, Z., Zahedi, Z., Akash, K., & Mehrotra, S. (2026). Hidden Cost of Re-Engagement: Workload in Dynamic Multi-Operator Supervision of Autonomous Systems. *Proceedings of the Human Factors and Ergonomics Society Annual Meeting*, 70(1), 1866-1871. DOI 10.1177/10711813261475191 | Peer-reviewed (proceedings) | Crossref abstract |
| Gera, M. (2026). When AI value creation becomes value erosion: work reconfiguration and the risk of employee fatigue. *International Journal of Organizational Analysis*. DOI 10.1108/ijoa-06-2026-7275 | Peer-reviewed | Crossref abstract |
| Klonek, F., & Parker, S. (2025). Does AI at Work Increase Stress? Text Mining Social Media About Human-AI Team Processes and AI Control. *Journal of Organizational Behavior*, 47(8), 1423-1437. DOI 10.1002/job.70000 | Peer-reviewed | Crossref abstract; six Consensus passages |
| Dell'Acqua, F., Ayoubi, C., and 9 others (2026). The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork. *Organization Science*, 37(4), 1217-1242. DOI 10.1287/orsc.2025.20702 | Peer-reviewed | Crossref abstract |
| Hall, A. T., Royle, M. T., and 4 others (2006). Relationships between felt accountability as a stressor and strain reactions. *Journal of Occupational Health Psychology*. DOI 10.1037/1076-8998.11.1.87 | Peer-reviewed | Abstract |
| Li, Y., Liu, W., & Yu, G. (2022). Dancing in Shackles: The Double-Edged Sword Effect of Felt Accountability on Work Outcomes and Individual Wellbeing. *Frontiers in Psychology*. DOI 10.3389/fpsyg.2022.904946 | Peer-reviewed | Abstract |
| Han, Y., Hwang, K., and 2 others (2025). The impact of accountability systems on public employee well-being and the moderating effects of role clarity and job autonomy. *Public Management Review*. DOI 10.1080/14719037.2025.2483328 | Peer-reviewed | Abstract |
| Colder, L., Schmidt, E., and 2 others (2025). Accountability at Work. *Review of Public Personnel Administration*. DOI 10.1177/0734371x251390513 | Peer-reviewed | Abstract |
| Guthier, C., Dormann, C., & Voelkle, M. C. (2020). Reciprocal effects between job stressors and burnout: A continuous time meta-analysis of longitudinal studies. *Psychological Bulletin*. DOI 10.1037/bul0000304 | Peer-reviewed | Abstract |
| Project files: `EDITOR_REPLY.md`, `SOURCE.md`, `library/GAP_LEDGER.md`, `library/README.md`, `library/gaps/D3b.md` (lines 1-296), parts of `D1.md` and `D2a.md` | Internal | Read; not changed |

Where the table says *Abstract*, the object is the Consensus record unless a Crossref abstract is
named. Where the record lists only two authors and a count of others, I give those two and the
count.

## 7. Unverified leads

Each item is UNVERIFIED. None carries weight in the verdict except where section 5 names it as a
condition.

1. UNVERIFIED. Bedard et al. (2026), HBR, body. All figures in this file come from Fortune. The
   outline's figures differ (section 1.4). bcg.com returned 403.
2. UNVERIFIED. Ho & Yeung (2026), CMR, body. Only the abstract was open. The body may treat
   orchestration load, team coordination or accountability.
3. UNVERIFIED. Upwork Research Institute reports of 2024 and 2025 (the 77% and 88% figures).
   upwork.com and investors.upwork.com returned 403. Known here only through Choi et al.
4. UNVERIFIED. Asana's own report behind the HR Dive article.
5. UNVERIFIED. Niederhoffer et al., the first HBR workslop article, 22 Sep 2025
   (https://hbr.org/2025/09/ai-generated-workslop-is-destroying-productivity), body (teaser only, raw
   HTML `7cc2ba017de299f1`); and the January 2026 follow-up, which
   D1 read from a copy of doubtful provenance.
6. UNVERIFIED. Three CMR Insights pieces named in related-article lists and not read: Chung & Spisak,
   "AI Cuts Costs, Until It Doesn't: Why Accountability Still Belongs to Senior Leadership" (July
   2026); Warin, "The Coasean Fragility of Agentic Productivity: Shadow AI, Internal Power, and the
   New Boundaries of the Firm" (20 Aug 2026); Grenville, "The Leadership Attention Trap" (14 Aug
   2026). The first could bear on accountability for AI output.
7. UNVERIFIED. McKinsey, "The state of AI" (2025 edition): a web-search summary says 27% of
   respondents at organizations using generative AI report that employees review all generated
   content before use. The page did not load (two attempts). I do not use the figure.
8. UNVERIFIED. D3b's lead U2: an abstract for the 2026 Relational Coordination Roundtable that
   proposes relational coordination as a moderator of AI's effect on worker well-being. If it exists
   as a paper, it is the nearest competitor on the relational coordination side.
9. UNVERIFIED. Seth & Edmondson (4 Feb 2026), HBR, body. Its team-integration argument may overlap
   the coordination diagnosis for trust, if not for strain.
10. UNVERIFIED. A cost-of-burnout figure in money. I did not retrieve one; none is used.

## 8. Search log (all 2026-12-18)

Consensus searches (11), with filters and results returned:

1. "generative AI use at work and employee burnout or emotional exhaustion: longitudinal or field
   evidence, workload and work intensification as mechanism"; year_min 2024; 25.
2. "relational coordination and burnout or emotional exhaustion among workers: shared goals, shared
   knowledge, mutual respect"; 20.
3. "coordination demands, collaboration overload and interdependence as job demands that increase
   employee exhaustion or strain"; 20.
4. "AI literacy training or self-efficacy as remedy for AI technostress and burnout among
   employees"; year_min 2024; 20.
5. "unclear accountability and responsibility for AI-generated work output among employees and
   teams: responsibility gaps, role ambiguity, strain"; year_min 2024; 20.
6. "AI-generated code increases code review burden on reviewers and maintainers: pull request
   volume, review time, workload shifted to colleagues"; year_min 2024; 20.
7. "Okhuysen Bechky coordination in organizations integrative perspective accountability
   predictability common understanding"; 8.
8. "field experiment generative AI individuals versus teams: AI as cybernetic teammate,
   professionals working alone with AI match teams without AI; emotions, stress"; year_min 2025; 10.
9. "verification burden of generative AI output and knowledge worker fatigue or cognitive load:
   checking AI output as source of strain"; year_min 2025; 15.
10. "felt accountability and job strain, tension or emotional exhaustion: meta-analysis or review of
    accountability as a stressor"; 12.
11. "role clarity or role ambiguity and burnout meta-analysis: role stressors predict emotional
    exhaustion"; 10.

Search 7 confirmed the Okhuysen and Bechky record only.

Consensus passage queries (5): Song et al. 2026 (6 passages); Klonek & Parker 2025 (6); Adami et
al. 2026 (no text returned); Ho & Yeung 2026 (no text held); Kolbjørnsrud 2023 (8).

Crossref record fetches (11 DOIs): 10.1177/00081256261470827; 10.1177/00081256231211020;
10.1108/ijoa-06-2026-7275; 10.1177/10711813261475191; 10.1002/job.70000; 10.1007/s11227-026-08760-7;
10.31234/osf.io/5f78h_v1; 10.5465/19416520903047533; 10.1287/orsc.2025.20702;
10.1287/orsc.2025.21838; 10.1145/3706598.3713778. The last two were retrieved and not used.

Web searches (10; summaries are model-mediated and never quoted): Upwork 2024 "77%" workload press
release; BCG "brain fry" 1,488 workers; Atlassian State of Teams 2026; Asana AI agents report 2025
accountability; Faros AI Productivity Paradox 91%; KPMG University of Melbourne 2025 global study;
Ho & Yeung full text; Kolbjørnsrud full text in a repository; site:cmr.berkeley.edu 2026 AI
coordination, supervision, burnout; McKinsey State of AI 2025 human review of outputs.

Pages fetched with curl (User-Agent "algorithmacy-cmr-library/1.0"; robots.txt read first for each
host): the 26 pages with a hex string in section 6; the HBR workslop teaser named in section 7; one
page read and not used (a George Mason University news page on Bedard et al.); and CMR listing pages
(`/insights/`, `/browse/latest/`, `/spotlight/`; `/browse/in-depth/` returned 404), from which I
listed 86 article addresses dated 2025 or 2026 and read the titles for AI-adjacent items.

Refused or failed, not bypassed: upwork.com and investors.upwork.com (403); bcg.com (403);
axios.com (403); journals.sagepub.com (403); mckinsey.com (no response to curl or to the fetch
tool); arXiv API (empty feed twice; I read the arXiv abstract page instead); EUR-Lex (robots request
returned 202; not fetched). cmr.berkeley.edu disallows its PDF paths; I fetched none.

Not searched: OpenAlex, Semantic Scholar, Europe PMC and Scholar Gateway. The questions here were
about figures and fit, and Consensus, Crossref and the open web answered them.

## 9. Limits of this check, and checks run

- Most scholarly items are read at abstract depth. Section 6 says which.
- The large figures are vendor figures. I report them as the vendors state them and did not audit
  any method.
- I read sibling reports for D only in part (D3b lines 1-296; D1 and D2a in sections). I did not
  read `FACETS.md` or the reports for gaps A, B, C and E beyond the ledger and three grep excerpts.
- The mapping in section 4c and the relation proposed in section 4d are my readings. They are
  inputs to the authors' decision, not findings.

Checks run after writing (2026-12-18), with results:

- Quotation match. I extracted every string in double quotation marks of 12 characters or more
  (244 strings, after splitting at ellipses) and searched for each in the objects read: 109 matched
  in saved page text, 73 in Consensus results (40 in saved result files, 33 in results returned
  inline), 13 in Crossref abstracts, 10 in the Okhuysen and Bechky text layer, 25 in project files
  (`EDITOR_REPLY.md`, `SOURCE.md`, `D1.md`, `D2a.md`, `D3b.md`), 2 in the brief, and 12 are my own
  search queries in section 8. Unmatched: 0. A first run found 19 unmatched strings; all were my own
  labels set in quotation marks, and I reset them in italics or plain words. Limit: the match shows
  that a string occurs in some object of the right kind, not that I attributed it to the right
  object. I attributed by hand when I collected each quotation.
- Locators. I checked 83 line locators for fetched pages and 10 for `EDITOR_REPLY.md` and
  `SOURCE.md` by testing that a phrase from the quotation sits on the stated line: 0 mismatches.
  Positions of Consensus passages are as the tool reported them.
- Hash prefixes. All 28 sha256 prefixes named in this file equal the prefix recomputed from the file
  on disk.
- Keyword counts in the Okhuysen and Bechky text layer (case-insensitive): stress 0, burnout 0,
  workload 0, exhaust 0, fatigue 0, well-being 0, burden 0, overload 1 (line 1546, a reference
  title).
- Not checked: quotations marked *via D1* or *via D2a* against their original objects (I matched
  them to the sibling reports only); any figure against a vendor's full report.
