# I_C — Human factors and human–AI collaboration: verification of outside-review claims

**Agent-written notes. Run 3, cluster C. 4 Dec 2026.**

Guards applied in this file:
1. Nothing from model memory. Every fact, quote and number below comes from a source fetched and read in this task.
2. Every quotation carries a locator (page, section, figure or table).
3. Anything not verified is labelled UNVERIFIED, with the reason.
4. Quotations are verbatim, with their surrounding sentence, for later hand-checking. Hyphenation from line breaks in PDF extraction has been rejoined; nothing else is altered. Ellipses are not used inside quotes.

Downloads: `/private/tmp/claude-501/s/162770708013/scratchpad/src/runI_C/` (scratch; may be cleared).

---

## 1. Vaccaro, Almaatouq & Malone 2024

**Reference.** Vaccaro, M., Almaatouq, A., & Malone, T. (2024). When combinations of humans and AI are useful: A systematic review and meta-analysis. *Nature Human Behaviour, 8*(12), 2293–2303. https://doi.org/10.1038/s41562-024-02024-1 (CC BY 4.0; PMC11659167, confirmed via Europe PMC record).

**Copy read.** Publisher PDF from nature.com (29 pp. incl. methods and references). The Europe PMC PDF render returned HTML, so the nature.com PDF was used.

**Read depth.** Full main text, Figs 1–2 and Discussion read (pp. 2293–2298). Methods skimmed only by grep for numbers. Supplementary Information not read.

### Verdicts

| Claim | Verdict |
|---|---|
| 106 experiments, 370 effect sizes, published 2020–2023 | CONFIRMED (window is 1 Jan 2020 – 30 Jun 2023) |
| Combinations worse than best of human or AI alone, g = −0.23, 95% CI [−0.39, −0.07] | CONFIRMED |
| ~85% of effect sizes from decision tasks; synergy there significantly negative | CONFIRMED as text states it, but see the flag on counts below |
| Creation tasks ~10%, g = 0.19, 95% CI [−0.09, 0.48], p = 0.180; decision vs creation contrast significant | CONFIRMED |
| Where humans outperformed AI alone, g = 0.46, 95% CI [0.28, 0.66] | CONFIRMED |
| Human augmentation | CONFIRMED: g = 0.64, 95% CI [0.53, 0.74] |

**Sample and window (abstract, p. 2293):** "Here we addressed this question by conducting a preregistered systematic review and meta-analysis of 106 experimental studies reporting 370 effect sizes. We searched an interdisciplinary set of databases (the Association for Computing Machinery Digital Library, the Web of Science and the Association for Information Systems eLibrary) for studies published between 1 January 2020 and 30 June 2023."

Results, p. 2294: "Our initial literature search yielded 5,126 papers, and, per the review process described in the Methods (see 'Literature review'), we identified 74 that met our inclusion criteria (Supplementary Fig. 1). These papers reported the results of 106 unique experiments, and many of the experiments had multiple conditions, so we collected a total of 370 unique effect sizes measuring the impact of human–AI collaboration on task performance." (Note: 74 papers, 106 experiments. A review that says "106 studies" is using the abstract's wording.)

**Overall synergy (p. 2295, "Overall levels of human–AI synergy"):** "We found that the human–AI systems performed significantly worse overall than this baseline. The overall pooled effect was negative (g = −0.23; t92 = −2.89; two-tailed P = 0.005; 95% confidence interval (CI), −0.39 to −0.07) and considered small according to conventional interpretations."

**Human augmentation (p. 2295):** "The human–AI systems performed significantly better than humans alone, and this pooled effect size was positive (g = 0.64; t98 = 11.87; two-tailed P = 0.000; 95% CI, 0.53 to 0.74) and medium to large." Definitions (p. 2294): "(1) human–AI synergy, where the human–AI group performs better than both the human alone and the AI alone, which is analogous to strong synergy in human groups; and (2) human augmentation, where the human–AI group performs better than the human alone". Fig. 1 (p. 2294): augmentation positive in "n = 314, 85%" of effect sizes; synergy negative in "n = 213, 58%".

**Task type (p. 2295, "Heterogeneity of human–AI synergy"):** "First, we found that the type of task significantly moderated human–AI synergy (F1,104 = 7.84, two-tailed P = 0.006). Among decision tasks—those in which participants decided between a finite set of options—the pooled effect size for human–AI synergy was significantly negative (g = −0.27; t104 = −3.20; two-tailed P = 0.002; 95% CI, −0.44 to −0.10), which indicates performance losses from combining humans and AI. In contrast, among creation tasks—those in which participants created some sort of open-response content—the pooled effect size for human–AI synergy was positive (g = 0.19; t104 = 1.35; two-tailed P = 0.180; 95% CI, −0.09 to 0.48), pointing to synergy between humans and AI. Even though the average performance gains for creation tasks were not significantly different from 0 (presumably because of the relatively small sample size of n = 34), the difference between losses for decision tasks and gains for creation tasks was statistically significant."

**Shares (p. 2298, "Develop generative AI for creation tasks"):** "In our broad sample of recent experiments, the vast majority (about 85%) of the effect sizes were for decision-making tasks in which participants chose among a predefined set of options. But in these cases we found that the average effect size for human–AI synergy was significantly negative. In contrast, only about 10% of the effect sizes researchers studied were for creation tasks—those that involved open-ended responses."

> FLAG (computed, not asserted): Fig. 2 (p. 2296) gives n = 344 for "Decide" and n = 34 for "Create". 344/370 = 93.0%; 34/370 = 9.2%. Every moderator block in Fig. 2 sums to 378, not 370 (e.g. AI 251 + Human 127; Decide 344 + Create 34). 344/378 = 91.0%. So the text's "about 85%" does not match Fig. 2's counts on either denominator; the "about 10%" does. The 85% figure that does appear in Fig. 1 is the share of effect sizes with positive augmentation (n = 314). Cite the 85% as "the authors report about 85%" or use the Fig. 2 counts; do not compute from both. Cause of the 378 vs 370 gap not determined (Supplementary not read): UNVERIFIED.

**Relative performance (p. 2295):** "As shown in Fig. 2, when the human alone outperformed the AI alone, the combined human–AI system outperformed both alone with an average pooled effect size for human–AI synergy of g = 0.46 (t104 = 5.06; two-tailed P = 0.000; 95% CI, 0.28 to 0.66), a medium-sized effect. But when the AI alone outperformed the human alone, performance losses occurred in the combined system relative to the AI alone, with a negative effect size for human–AI synergy of g = −0.54 (t104 = −6.20; two-tailed P = 0.000; 95% CI, −0.71 to −0.37), a medium-sized effect." Augmentation when AI better (p. 2295): "g = 0.74; t104 = 13.50; two-tailed P = 0.000; 95% CI, 0.63 to 0.85".

**Who decides (p. 2297, "Moderating effect of relative human/AI performance"):** "Most (>95%) of the human–AI systems in our dataset involved humans making the final decisions after receiving input from AI algorithms. In these cases, one potential explanation of our result is that, when the humans are better than the algorithms overall, they are also better at deciding in which cases to trust their own opinions and in which to rely more on the algorithm's opinions."

**Decision-task structure (p. 2297):** "With most of the decision tasks studied in our sample, however, both the human and the AI system make a complete decision, with the humans usually making the final choice." Same page: "Only 3 of the 100+ experiments in our analysis explore such processes with a predetermined delegation of separate subtasks to humans and AI."

**Non-significant moderators (p. 2295):** "The remaining moderators we investigated were not statistically significant for human–AI synergy or human augmentation (explanation, confidence, participant type and division of labour)."

**Limitations relevant to scope (p. 2297):** "To evaluate human–AI synergy, we required that papers report the performance of (1) the human alone, (2) the AI alone and (3) the human–AI system. We can, however, imagine tasks that a human and/or AI cannot perform alone but can when working with the other. Our analysis does not include such studies."

### Bearing on Paper 2
- **Supports §9.** The dominant tested configuration is the one §9 describes: the AI hands a complete candidate to a human who makes the final call (">95%", p. 2297; "both the human and the AI system make a complete decision", p. 2297). The literature's own evidence base is built on "finished Y reaches the human".
- **Supports the sensitivity argument, conditionally.** Synergy is negative where the AI outperforms the human (g = −0.54) and positive where the human outperforms the AI (g = 0.46). The authors' explanation is that the weaker party is worse at knowing when to trust the AI. That is consistent with the claim that checking adds less as models improve. But this is a cross-sectional moderator across studies, not a within-task trend over model capability; it does not show sensitivity falling over time.
- **Supports "decision authority with AI as advice" only partly.** That configuration gives augmentation (g = 0.64 over the human alone) but not synergy (g = −0.23 against the better party). So the human-authority residue is defensible on accountability grounds, not on performance grounds where the AI is the stronger party.
- **Complicates class D.** The positive cell is creation tasks (open response). Those are the tasks least likely to have a cheap certificate. The meta-analysis does not measure checking cost at all, so it cannot test Premise E directly.

---

## 2. Bainbridge 1983

**Reference.** Bainbridge, L. (1983). Ironies of automation. *Automatica, 19*(6), 775–779. https://doi.org/10.1016/0005-1098(83)90046-8 (Crossref confirms volume, issue, pages). Crossref also lists a conference version: Analysis, Design and Evaluation of Man–Machine Systems (1983), pp. 129–135, https://doi.org/10.1016/b978-0-08-029348-6.50026-9 (not read).

**Copy read.** Scanned PDF of the Automatica "Brief Paper" at ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf. Five pages, printed pp. 775–779, complete through the reference list. Paywalled at the publisher; this is a personal-site copy.

**Read depth.** Full paper read.

### Verdicts

| Claim | Verdict |
|---|---|
| Removing humans from routine execution erodes the manual and cognitive skills needed for abnormal takeover | CONFIRMED (§1.1.1, §1.1.2, p. 775–776) |
| Reliable systems undermine vigilance | CONFIRMED (§1.1.3, p. 776; §2.1, p. 776; "final irony", p. 777) |

**Two task categories (§1.1, p. 775):** "To take over and stabilize the process requires manual control skills, to diagnose the fault as a basis for shut down or recovery requires cognitive skills."

**Manual skill decay (§1.1.1, p. 775):** "Unfortunately, physical skills deteriorate when they are not used, particularly the refinements of gain and timing. This means that a formerly experienced operator who has been monitoring an automated process may now be an inexperienced one." Same section: "When manual take-over is needed there is likely to be something wrong with the process, so that unusual actions will be needed to control it, and one can argue that the operator needs to be more rather than less skilled, and less rather than more loaded, than average."

**Cognitive skill decay (§1.1.2, p. 775):** "One is that efficient retrieval of knowledge from long-term memory depends on frequency of use (consider any subject which you passed an examination in at school and have not thought about since). The other is that this type of knowledge develops only through use and feedback about its effectiveness." Continues on p. 776: "There is some concern that the present generation of automated systems, which are monitored by former manual operators, are riding on their skills, which later generations of operators cannot be expected to have."

**Working storage (§1.1.2, p. 776):** "The implication of this for manual take-over from automatically controlled plant is that the operator who has to do something quickly can only do so on the basis of minimum information, he will not be able to make decisions based on wide knowledge of the plant state until he has had time to check and think about it."

**Vigilance (§1.1.3, p. 776):** "We know from many 'vigilance' studies (Mackworth, 1950) that it is impossible for even a highly motivated human being to maintain effective visual attention towards a source of information on which very little happens, for more than about half an hour." Same paragraph: "Again, the operator will not monitor the automatics effectively if they have been operating acceptably for a long period."

**Checking a better system (§1.1.3, p. 776):** "A more serious irony is that the automatic control system has been put in because it can do the job better than the operator, but yet the operator is being asked to monitor that it is working effectively." And: "There is therefore no way in which the human operator can check in real-time that the computer is following its rules correctly. One can therefore only expect the operator to monitor the computer's decisions at some meta-level, to decide whether the computer's decisions are 'acceptable'. If the computer is being used to make the decisions because human judgement and intuitive reasoning are not adequate in this context, then which of the decisions is to be accepted? The human monitor has been given an impossible task."

**Low failure rate and attention (§2.1, p. 776):** "The operator will not watch the VDU if there is a very low probability of the computer control failing."

**Checking adds workload (§2.1, p. 777):** "Ephrath (1980) has reported a study in which system performance was worse with computer aiding, because the operator made the decisions anyway, and checking the computer added to his workload."

**Final irony (§2.3, p. 777):** "Perhaps the final irony is that it is the most successful automated systems, with rare need for manual intervention, which may need the greatest investment in human operator training."

**Easy parts removed (§3, p. 777):** "By taking away the easy parts of his task, automation can make the difficult parts of the human operator's task more difficult."

**Advice and practice (§3.1, p. 777):** "When following advice the operator's reactions will be slower, and less integrated than if he can generate the sequence of activity himself; and he is getting no practice in being 'intelligent'."

### Bearing on Paper 2
- **Supports the sensitivity argument directly.** The "impossible task" passage (p. 776) is the 1983 form of Paper 2's claim: the human is asked to check a system installed because it outperforms the human. Bainbridge reduces the human role to judging acceptability "at some meta-level".
- **Complicates Premise E over time.** Skill decay (pp. 775–776) and "riding on their skills" (p. 776) imply that the checker's competence depends on continued generation. If AI takes over generation, the cost of checking rises (or its accuracy falls) across operator generations. Premise E may hold at t₀ and fail later. This is an argument Bainbridge makes for process control; extending it to LLM outputs is Paper 2's inference, not hers.
- **Supports the cost side.** Ephrath (1980), as reported on p. 777, is direct testimony that checking can cost more than doing ("checking the computer added to his workload"). It is second-hand (a verbal presentation); cite as "reported by Bainbridge", UNVERIFIED at source.
- **Complicates "AI as advice".** §3.1 (p. 777) says advice-following yields slower, less integrated action and no practice. Human authority with advice does not escape the deskilling problem.

---

## 3. Buçinca, Malaya & Gajos 2021

**Reference.** Buçinca, Z., Malaya, M. B., & Gajos, K. Z. (2021). To trust or to think: Cognitive forcing functions can reduce overreliance on AI in AI-assisted decision-making. *Proceedings of the ACM on Human-Computer Interaction, 5*(CSCW1), Article 188, 21 pp. https://doi.org/10.1145/3449287

**Copy read.** arXiv:2102.09692v1 (19 Feb 2021). Its pagination (188:1–188:21) and ACM reference block match the published article. Differences from the version of record not checked.

**Read depth.** Abstract, introduction, conditions (§3.2), results (§4.1–4.2) and discussion and conclusion (§6–7) read in full. Need-for-Cognition section (§5) read in part.

### Main findings (with locators)

**Design (abstract, 188:1):** "We conducted an experiment (N=199), in which we compared our three cognitive forcing designs to two simple explainable AI approaches and to a no-AI baseline." Simulated AI accuracy (§3.3, 188:7): "We designed a simulated AI for the experiment, which had 75% accuracy of correctly recognizing the ingredient with the highest carbohydrate impact in the image of the meal." Participants were on Amazon Mechanical Turk (188:2).

**Conditions (§3.2.2, 188:7):** On demand: "the AI suggestion was not shown to the users by default." Update: "Participants in the update condition had to make the initial decision without the help of an AI (i.e., like in the no AI condition). Having made the initial decision, they were shown the AI's suggestion and explanation and could update their decision." Wait: shown "AI is processing the image" "for 30 seconds before being shown the AI suggestion and the explanation".

**Premise (introduction, 188:2):** "Because evaluating every explanation requires substantial cognitive effort, which humans are averse to [38], this assumption is likely incorrect. Instead, people appear to develop heuristics about the competence of the AI partner overall."

**Finding 1: overreliance reduced, not eliminated (§6, 188:16):** "Our results demonstrate that cognitive forcing functions reduced overreliance on AI compared to the simple explainable AI approaches: When the simulated AI model was incorrect, participants disregarded the AI suggestions and made the optimal choices significantly more frequently in the cognitive forcing function conditions than in the simple explainable AI conditions." Then: "However, even with the cognitive forcing functions, the human+AI teams in our study continued to perform worse than the AI model alone: the cognitive forcing functions reduced, but not yet eliminated, overreliance on the AI."

**Finding 2: no overall team gain (§6, 188:16):** "Our results did not provide support for the hypothesis (H1b) that cognitive forcing functions will improve the performance of human+AI teams. There was no significant difference in performance between simple explainable AI approaches and cognitive forcing functions."

**AI-wrong cases versus no AI (§4.1, 188:10–11):** "When the top AI predictions were incorrect, however, cognitive forcing functions improved the objective metrics (i.e., overall performance, carb source detection performance, carb reduction and flavor similarity) significantly more compared to simple explainable AI. Yet, performance of participants that completed the task with no AI assistance—no AI category—was significantly higher than that of participants' in either cognitive forcing functions or simple explainable AI categories when they saw incorrect model predictions."

**Decomposition on AI-wrong instances (§4.1, 188:11):** "Distributions of overreliance, human error, and correctness were significantly different across categories for overall performance (χ2(2, N = 663) = 13.30, p = .0013). As shown in Table 2, participants in cognitive forcing functions made significantly more correct decisions than participants in simple explainable AI. They also overrelied less, but not significantly so." Carb-source detection: "(χ2(2, N = 663) = 44.35, p ≪ .0001)" with significantly less overreliance under CFF.

**Finding 3: trade-off (§6, 188:16):** "When the AI model was making incorrect predictions, people performed best in conditions that they preferred and trusted the least, and that they rated as the most difficult."

**Finding 4: inequality (§6, 188:17):** "The significant improvements in performance stemming from cognitive forcing functions, when disaggregated, held mostly for people with high NFC."

**Limitation (§6, 188:17):** "A key limitation of our work is that it was conducted in the context of a single non-critical decision-making task."

### Bearing on Paper 2
- **Supports the sensitivity argument.** When the AI was wrong, AI-assisted participants did worse than unassisted ones (188:10–11). Showing the human a finished candidate lowered detection of wrong answers. That is a direct instance of falling sensitivity on wrong answers.
- **Complicates Premise E.** The paper's mechanism is that real checking is effortful ("evaluating every explanation requires substantial cognitive effort", 188:2), so people substitute a heuristic. Forcing real checking costs effort and user acceptance (188:16). Cheap checking may be cheap because it is not checking.
- **Complicates §9.** The "update" condition makes the human generate a decision before seeing Y. It is a tested design where a finished Y does not reach the human first. Paper 2's §9 claim should allow for it, or argue that it is still a version in which Y arrives finished.
- **Scope caution.** One task, crowdworkers, simulated AI at 75%. It cannot speak to expert checkers or to certificate-bearing tasks.

---

## 4. Wagner 2019

**Reference.** Wagner, B. (2019). Liable, but not in control? Ensuring meaningful human agency in automated decision-making systems. *Policy & Internet, 11*(1), 104–122. https://doi.org/10.1002/poi3.198 (Special issue: Internet Architecture and Human Rights).

**Open?** Yes. Open access, CC BY (OpenAlex: hybrid OA; Unpaywall: publisher version, cc-by). Repository copy at WU Vienna (research.wu.ac.at/files/19834294/Wagner-2019-Policy_Internet.pdf) and a CORE mirror exist, but both refused automated download (HTML / 403), as did Wiley's PDF link.

**Copy read.** Wiley full-text HTML (onlinelibrary.wiley.com/doi/full/10.1002/poi3.198), read in the browser. The HTML has no page numbers, so locators below are section headings. Page numbers need the PDF: UNVERIFIED for page locators.

**Read depth.** Full article body read (abstract through conclusion and notes). Reference list not read.

### Verdict: "quasi-automation" concept — CONFIRMED

**Definition (Abstract):** "This article defines "quasi-automation" as inclusion of humans as a basic rubber-stamping mechanism in an otherwise completely automated decision-making system. Three cases of quasi-automation are examined, where human agency in decision making is currently debatable: self-driving cars, border searches based on passenger name records, and content moderation on social media. While there are specific regulatory mechanisms for purely automated decision making, these regulatory mechanisms do not apply if human beings are (rubber-stamping) automated decisions."

**Rule-based form (section "Quasi-Automation as a Challenge"):** "However, existing legal rules that, for example, forbid or allow certain forms of automation do so on the assumption that a "human in the loop" means that an actual human "check" will take place of the results of the automated system. If the person is able to only rubber-stamp the results produced by the algorithm, then these systems should perhaps more accurately be called "quasi-automated.""

**Criteria (same section).** Wagner proposes seven criteria to identify quasi-automation: time, qualification, liability, support, adaption, access to information, agency. Two verbatim:
- "Amount of time which the individual human operator has in relation to the task: the lower the amount of time assigned to the human operator, the more likely it is to be quasi-automated."
- "Agency: the human operator should have sufficient "authority […] to change the decision" (Article 29 Data Protection Working Party, 2017, p. 10) and should actually do so on a regular basis. If the only function of the human operator is to regularly agree with the machine and only very rarely disagrees with it, it is highly likely that the human operator's agency is insufficient."

**Liability criterion (same section):** "Degree of liability which will be assigned to the human operator if it fails: the greater the amount of legal liability a human operator is assigned for failure, the more likely that humans are engaged in the process merely to ensure they can take liability if the automated system fails (Dannenbaum, 2010; Maurino, Reason, Johnston, & Lee, 2017)."

**Time figures (section "Police Searches Based on Passenger Name Records and Social Media Data"):** "For example, the European Union (EU) Border agency Frontex suggests that an "EU border guard has on average just 12 seconds to decide whether the traveler in front of them is legitimate or not" (Fergusson, 2014, p. 15)." Self-driving takeover (section "Self-Driving Cars"): "typically taking around 10 seconds for basic reassertion of control (Kyriakidis et al., 2017; Lu, Coster, & de Winter, 2017; Merat, Jamson, Lai, Daly, & Carsten, 2014), and around 30–40 seconds "to resume adequate control" (Merat et al., 2014, p. 281)." These are Wagner's secondary citations: UNVERIFIED at source.

**Content moderators (section "Outsourced Facebook Content Moderation"):** "So while algorithms have automatically identified pieces of content of concern, the people tasked with confirming this barely have time to make a meaningful decision."

**Conclusion (section "Conclusion and Paths Ahead"):** "At worst, keeping a human being in the loop may serve as a human fig-leaf for automated decisions made by algorithms and, thus, may even be detrimental to developing human rights Internet architecture (Wagner, 2018b)."

### Bearing on Paper 2
- **Complicates the residue in Paper 2.** Wagner's "agency" criterion asks that the operator "should actually do so on a regular basis" (change the decision). If checker sensitivity falls as models improve, override rates fall, and by Wagner's test the arrangement drifts into quasi-automation. Human decision authority with AI as advice can become rubber-stamping without any change in formal authority.
- **Supports the cost side.** Time is Wagner's first criterion. The 12-second border check and the "few seconds" moderation cases are settings where checking is cheaper than generating only because it is not real checking.
- **Supports §9.** All three of Wagner's cases have the machine deliver a finished output (a search flag, a takedown candidate, a driving state) to a human who confirms. They match "finished Y reaches the human".
- **New angle.** Wagner's liability criterion suggests a non-epistemic reason the human checker survives: to carry liability. Paper 2 could note that this explains the checker's persistence even when the checker adds no accuracy.

---

## 5. Collins et al. 2024

**Reference.** Collins, K. M., Sucholutsky, I., Bhatt, U., Chandra, K., Wong, L., Lee, M., Zhang, C. E., Zhi-Xuan, T., Ho, M., Mansinghka, V., Weller, A., Tenenbaum, J. B., & Griffiths, T. L. (2024). Building machines that learn and think with people. *Nature Human Behaviour, 8*(10), 1851–1863. https://doi.org/10.1038/s41562-024-01991-9 (Crossref confirms volume, issue, pages; first four authors confirmed via Crossref, full author list from the arXiv PDF).

**Copy read.** arXiv:2408.03943v1 (22 Jul 2024; 26 pp.). Wording of the published Perspective not checked; page locators are to arXiv v1.

**Read depth.** §1–§3 (pp. 1–7), Table 1 (p. 5) and §5.3 risks (p. 11) read. §4 case studies not read in full.

### Verdict

| Claim | Verdict |
|---|---|
| They propose AI as "thought partners" | CONFIRMED |
| …that share evolving world models | PARTLY CONFIRMED. They ask for a "shared representation of the world" and models that "continually evolve". The models they describe are the machine's models of the human and the world, not a single model shared between the two. |
| …rather than handing over finished answers | NOT LOCATED. No "finished answers" contrast was found. Their stated contrast is "tools for thought" versus "partners in thought", and mimicry-scaled foundation models versus systems with explicit structured models. Treat this as the outside review's gloss. |

**Thought partners (abstract, p. 1):** "We envision machines that are not just tools for thought, but partners in thought: reasonable, insightful, knowledgeable, reliable, and trustworthy systems that think with us." And: "In this Perspective, we show how the science of collaborative cognition can be put to work to engineer systems that really can be called "thought partners," systems built to meet our expectations and complement our limitations."

**Models of human and world (abstract, p. 1):** "Drawing on motifs from computational cognitive science, we motivate an alternative scaling path for the design of thought partners and ecosystems around their use through a Bayesian lens, whereby the partners we construct actively build and reason over models of the human and world."

**Three criteria (p. 2):** "We argue that good thought partners are systems (1) which can understand us, (2) which we can understand, and (3) which have sufficient understanding of the world that we can engage on common ground."

**Shared representation (§2.3 Desiderata, p. 4):** "3. We understand the world: We would like our thought partners to be tethered to reality. This means being accurate and knowledgeable, but also working with a shared representation of the world, domain, or task. Further, our use of 'we' emphasizes that thought partnerships are fundamentally about synergy, moving beyond the sum of its parts."

**Evolving models (§3.3, p. 7):** "If Bayesian thought partners are to reason over models of their human thought partner and the world, these models need to continually evolve as new facts come to light and as the human thought partner themselves grows in their expertise, beliefs, and needs."

**Modes (Table 1, p. 5):** collaborative planning, collaborative learning, collaborative deliberation (incl. "Critical review & discussion"; challenge "Verifiable reasoning"), collaborative sensemaking, and collaborative creation & ideation.

**Risk of over-reliance (§5.3, p. 11):** "First, AI thought partners could induce over-reliance and impair the development of critical thinking skills, potentially acting as "steroids" for the mind." Mitigation named on the same page: "motivating further design of infrastructure modifications like cognitive forcing functions".

### Bearing on Paper 2
- **Complicates §9, but weakly.** Collins et al. describe an alternative design aim (partnership in planning, deliberation, sensemaking) in which the unit is not a finished Y. It is a vision and an engineering agenda, not evidence that such systems exist or work. It shows that "every version takes a finished Y" is a claim about current practice and studies, not about all possible designs.
- **Supports the skill-atrophy concern.** They name over-reliance and impaired critical thinking as the first risk (p. 11). This is consistent with the Bainbridge point that checker skill decays.
- **Does not bear on Premise E directly.** The paper does not discuss the cost of checking versus generating.
- **Citation caution.** Do not attribute "rather than handing over finished answers" to Collins et al.

---

## 6. Horvitz 1999

**Reference.** Horvitz, E. (1999). Principles of mixed-initiative user interfaces. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '99)* (pp. 159–166). ACM. https://doi.org/10.1145/302979.303030 (Crossref confirms pages).

**Copy read.** OCR'd scan at interruptions.net/literature/Horvitz-CHI99-p159-horvitz.pdf (8 pp., printed pp. 159–166). The Microsoft Research PDF (microsoft.com/en-us/research/wp-content/uploads/2016/11/chi99horvitz.pdf) and erichorvitz.com/chi99horvitz.pdf did not download (timeout / no file). The OCR has minor scan errors and some column-order scrambling in principles (6) and (11); wording below is reconstructed only by rejoining the split lines.

**Read depth.** Abstract, introduction and the principles section read in full (pp. 159–160). The Lookout testbed and decision-theoretic sections not read in detail.

### Key principles

Problem statement (p. 159): "Key problems with the use of agents in interfaces include poor guessing about the goals and needs of users, inadequate consideration of the costs and benefits of automated action, poor timing of action, and inadequate attention to opportunities that allow a user to guide the invocation of automated services and to refine potentially suboptimal results of automated analyses."

Twelve "Critical factors for the effective integration of automated services with direct manipulation interfaces" (pp. 159–160): (1) Developing significant value-added automation; (2) Considering uncertainty about a user's goals; (3) Considering the status of a user's attention in the timing of services; (4) Inferring ideal action in light of costs, benefits, and uncertainties; (5) Employing dialog to resolve key uncertainties; (6) Allowing efficient direct invocation and termination; (7) Minimizing the cost of poor guesses about action and timing; (8) Scoping precision of service to match uncertainty, variation in goals; (9) Providing mechanisms for efficient agent-user collaboration to refine results; (10) Employing socially appropriate behaviors for agent-user interaction; (11) Maintaining working memory of recent interactions; (12) Continuing to learn by observing. Principles (1)–(4) are on p. 159, (5)–(12) on p. 160.

Verbatim, most relevant:
- (8), p. 160: "We can enhance the value of automation by giving agents the ability to gracefully degrade the precision of service to match current uncertainty. A preference for "doing less" but doing it correctly under uncertainty can provide user's with a valuable advance towards a solution and minimize the need for costly undoing or backtracking."
- (9), p. 160: "We should design agents with the assumption that users may often wish to complete or refine an analysis provided by an agent."
- (4), pp. 159–160: "Automated actions taken under uncertainty in a user's goals and attention are associated with context-dependent costs and benefits. The value of automated services can be enhanced by guiding their invocation with a consideration of the expected value of taking actions."

### Bearing on Paper 2
- **Complicates §9.** Principles (8) and (9) describe a design in which the agent deliberately returns a partial result ("doing less") for the user to complete or refine. That is an explicit alternative to a finished Y reaching the human.
- **Supports a cost framing.** Principle (7), minimizing "the cost of poor guesses", and (4), expected value of action, frame human handling of agent output as a cost to be designed for. Horvitz does not compare checking cost with generation cost.
- **Limited direct bearing** on checker sensitivity or skill atrophy.

---

## 7. Passi & Vorvoreanu 2022

**Reference.** Passi, S., & Vorvoreanu, M. (2022). *Overreliance on AI: Literature review* (Technical Report MSR-TR-2022-12). Microsoft. Landing page: https://www.microsoft.com/en-us/research/publication/overreliance-on-ai-literature-review/. PDF: https://www.microsoft.com/en-us/research/wp-content/uploads/2022/06/Aether-Overreliance-on-AI-Review-Final-6.21.22.pdf. No DOI found. The report number and June 2022 date come from the landing page; neither is printed in the PDF text, as far as grep shows.

**Read depth.** Cover page and introduction read; §2.2 "Mechanisms" and §3.2 "During regular use" passages read. Not read in full (24 pp.).

### Verdict: "last line of defense" — CONFIRMED (present)

**Cover page (unnumbered; PDF p. 1):** "An important goal of AI system design is to empower users to develop appropriate reliance on AI. This is important given that policymakers and practitioners call for greater human oversight—making users the last line of defense against AI failures. This report shows how and why overreliance on AI makes it difficult for users to meaningfully leverage the strengths of AI systems and to oversee their weaknesses."

Definition (same page): "Overreliance on AI occurs when users start accepting incorrect AI outputs." Scope (same page): "Based on a literature review of ~60 papers from different research areas".

**Skill and evaluation (§2.2 "Automation bias", p. 6):** "Users thus over-rely on AI when they do not have enough knowledge and skills to properly evaluate AI recommendations."

**Complacency over time (§3.2 "Employ cognitive forcing functions", p. 13):** "Over time users get complacent about AI systems; they start using mental shortcuts and spend less effort evaluating AI recommendations."

### Bearing on Paper 2
- **Supports the framing.** "Users the last line of defense" (cover page) states the verificationist premise that Paper 2 examines: human oversight as the final check on AI output.
- **Supports the time-trend concern.** "Over time users get complacent" (p. 13) means evaluation effort, and so sensitivity, falls with exposure. This is the report's synthesis claim; the primary studies behind it are not cited in that sentence: UNVERIFIED at primary source.
- **Supports the skill condition on Premise E.** Over-reliance tracks lack of "knowledge and skills to properly evaluate" (p. 6). Checking is cheap only for those with the skill, which links to Bainbridge's atrophy point.

---

## 8. Suchman 1987

**Reference.** Suchman, L. A. (1987). *Plans and situated actions: The problem of human-machine communication.* Cambridge University Press.

**Open full text?**
- Internet Archive item `planssituatedact0000such` (the 1987 CUP book, 230 page images) is `access-restricted-item: true` (collections inlibrary, printdisabled). Controlled lending only; needs a logged-in loan. Not read.
- Internet Archive item `bitsavers_xeroxparctandSituatedActions_9080138` holds an open scan of the precursor Xerox PARC report: "PLANS AND SITUATED ACTIONS: The problem of human-machine communication", Lucy A. Suchman, "February 1985", "ISL-6", with "Copyright Lucy A. Suchman 1985. All rights reserved." (title page, per the djvu text). Only the title page and first lines of the abstract were viewed, to identify it. It is the 1985 tech report, not the 1987 book, and its text may differ.
- Also present: `humanmachinereco0000such`, the 2007 second edition *Human-machine reconfigurations*, also access-restricted.

**Status: book: not read.** No summary given.

### Bearing on Paper 2
- None assessed (not read). If Paper 2 cites Suchman, it must be read first: via library loan, or the 1985 ISL-6 report with a note that it is the precursor text.

---

## Cross-source notes for Paper 2

- **Premise E over time.** Bainbridge (pp. 775–777) and Passi & Vorvoreanu (p. 13) both bear on whether checking stays cheap. Bainbridge gives a mechanism: skills decay without generation practice. Passi & Vorvoreanu report complacency growing with use. Neither measures the cost of checking against the cost of generating. "The checking cost rises over time" is Paper 2's inference from these sources, not their finding.
- **Decision-task synergy is negative.** Vaccaro et al. give g = −0.27 for decision tasks (p. 2295). Buçinca et al. show AI-assisted users doing worse than unassisted ones when the AI is wrong (188:10–11). Both are cases where the human holds final authority over a finished AI output.
- **Designs that are not "finished Y".** Buçinca's "update" condition, Horvitz's principles (8)–(9), Collins et al.'s collaborative modes, and Vaccaro's 3 "predetermined delegation" experiments (p. 2297; g = 0.22, n.s.) are the counter-cases §9 needs to address.
- **Rubber-stamping.** Wagner's agency criterion (regular override) gives Paper 2 an operational test for when "human decision authority" has collapsed into quasi-automation.
