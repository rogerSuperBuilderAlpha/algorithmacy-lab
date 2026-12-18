# S2A notes: facets F1, F2, F3, F9, F12, F13 and G

Run `cmr-lib-2026-12`, stage S2 (search), part A. Written by hand on 2026-12-18 from the records in
`S2A.jsonl`. The queries, seeds and counts are in `S2A_LOG.md`.

## How to read these notes

- **Depth.** I read abstracts only, as Consensus returned them. I read no full text. Every quotation
  below is marked "(abstract)" and comes from the abstract field of the record named beside it. For hits
  that came from a citing list, Consensus often returned a one-line summary it wrote itself in place of
  the abstract; I do not quote those, and I mark such hits "title only".
- **Identifiers.** Every title, author, year, venue and DOI is copied from a record retrieved today.
  Author strings are as returned ("and 3 others" is Consensus's truncation). I shorten twelve titles
  to the part before the colon or to the record's first words; `S2A.jsonl` holds each full title.
- **Tier.** `peer-reviewed`, `proceedings`, `preprint` and `grey` follow the rule in `S2A_LOG.md`. The
  rule reads the venue string and the DOI prefix; it does not confirm peer review. I note the cases
  where the venue string misleads.
- **Registry.** A key in backticks after a hit is its `registry.tsv` key. No key means the work is not
  in the three libraries.
- **Strain record.** For each strain study I give the five fields of Rules §4: design; strain measure;
  use volume; supervision or mode; setting and sample. "Not in abstract" means the abstract I saw does
  not say.
- **Terms.** Supervision, coordinated work, strain, use volume and the asymmetry are used as FACETS.md
  fixes them. Where a study's own construct differs (for example "AI control", meaning the AI's control
  over decisions), I keep the study's word and say so.

## Possible gap-killers

No hit meets a kill test in full. Twenty-one hits come close enough that S3 should read them before
anyone writes c12. I list each under the gap it threatens most, with what the abstract shows and what
it leaves open.

### Gap A (explanation). Kill test: a peer-reviewed study that measures oversight load and use volume together and attributes strain to oversight.

1. **Tripp 2026**, "The Supervisory Paradox: How AI Delegation Transforms Productive Labor into
   Cognitive Vigilance", SSRN, 10.2139/ssrn.6503239. Preprint, theory only. The abstract states the
   explanation outright: it develops "a theory of supervisory cognitive load to explain why delegating
   productive work to AI agents generates a qualitatively distinct form of cognitive exhaustion"
   (abstract). Its boundary conditions include "a co-production/delegation spectrum that distinguishes
   collaborative human-AI work from delegated supervision" (abstract), which is the asymmetry in other
   words. It positions the construct as "qualitatively distinct from technostress, vigilance fatigue,
   and the classical ironies of automation" (abstract). Leaves open: no data; nine propositions; the
   abstract names no organizational lever. Returned first for G question 1.
2. **Coqueret 2026**, "From Burnout to Bot-out: AI Supervision and Isolation in Managerial Exhaustion",
   SSRN, 10.2139/ssrn.7743840. Preprint, theory only. This is the FACETS lead; I retrieved its record
   from the list of works citing Warm et al. 2008. The abstract argues that "delegating tasks to AI
   converts execution into supervision" (abstract) and that "The human factors literature on the ironies
   of automation and on vigilance long anticipated this pattern" (abstract). It derives "six
   propositions, a measurement agenda and organizational interventions" (abstract), among them
   "recognizing verification as demanding cognitive work, protecting collaborative time and setting
   explicit delegation boundaries" (abstract). It threatens Gaps A, B and D together. Leaves open: no
   data; the subject is managers; the second half of the construct is isolation, not supervision. The
   abstract as returned is cut off in its last sentence.
3. **Zhang, Li and Chen 2026**, "When AI works, employees worry: the vigilance cost of AI delegation in
   hybrid work", *Frontiers in Psychology*, 10.3389/fpsyg.2026.1914119. Peer-reviewed. The nearest
   empirical hit. It measures a supervision construct, "AI process vigilance (AIPV), a second-order
   construct capturing sustained cognitive attachment to delegated AI-assisted work through progress
   monitoring, output quality concern, error anticipation, and loss of control" (abstract), and ties it
   to rumination, detachment and recovery. Leaves open: use volume enters only as the inclusion rule
   (weekly users); the outcome is recovery, not exhaustion or burnout; hybrid workers only.
4. **Klonek and Parker 2025**, "Does AI at Work Increase Stress? Text Mining Social Media About
   Human–AI Team Processes and AI Control", *Journal of Organizational Behavior*, 10.1002/job.70000.
   Peer-reviewed. "Results confirm that high AI control was associated with increased stress, whereas
   human–AI team processes were associated with decreased stress" (abstract). It also threatens Gaps D
   and E: the authors "discuss implications for work design theory and the importance of regulating
   levels of AI control" (abstract). Leaves open: "AI control" is the AI's control over decisions, not
   the person's supervision of the AI; the data are tweets coded by a language model; use volume is not
   in the abstract.
5. **Fan, Liu and 2 others 2026**, "When Help Hurts: Verification Load and Fatigue with AI Coding
   Assistants", CHI, 10.1145/3772318.3791176. Proceedings. A laboratory study (N = 60) in which AI
   lowered workload and time overall, yet a verification-load index "partially mediates rising
   stress/fatigue across tasks" (abstract). Task volume is fixed by design, so the study separates
   verification from amount inside one session. Leaves open: one sitting, coding only, no organizational
   setting, proceedings.
6. **Kozuka 2026**, "When AI Supervises and is Supervised: The Algorithmic Sandwich Model of Work",
   *Academy of Management Proceedings*, 10.5465/amproc.2026.17571abstract. Proceedings abstract. It
   defines "verification burden" and concludes that AI adoption is "a matter of the configuration design
   of evaluation and verification responsibility rather than technological selection" (abstract).
   Leaves open: a simulated work experiment with 40 participants, analysed with fsQCA; abstract only.
7. **Lee, Yin and 2 others 2026**, "Relying on AI at work reduces self-efficacy, ownership, and meaning
   while active collaboration mitigates the effects", *Scientific Reports*, 10.1038/s41598-026-42312-6.
   Peer-reviewed. Makes the mode-not-amount claim: "the key issue may not be whether AI is used, but how
   it is used" (abstract). Leaves open: the outcomes are self-efficacy, ownership and meaning, not
   strain; the contrast is passive copying against drafting first, not supervision against coordinated
   work.
8. **Afroz, Feng and 5 others 2026**, "The Fast and Spurious: Developer Productivity with GenAI",
   ESEC/FSE, 10.1145/3803437.3806710. Proceedings. Among 415 practitioners, frequent users' gains "were
   offset by increased code review burden, persistent cognitive load from output verification, and
   unchanged collaboration patterns" (abstract). Use frequency and verification burden appear together.
   Leaves open: perceptions, cross-sectional, no strain scale named.
9. **Liu, Song and Terwiesch 2026**, "The First Draft Problem: Productivity, Quality, and Physiological
   Strain in LLM-Assisted Writing", SSRN, 10.2139/ssrn.7309400. Preprint. "Physiological markers
   indicate that fatigue accumulates faster when editing an LLM-generated draft than when writing from
   scratch" (abstract), although self-reported workload falls. Leaves open: students in Study 2;
   16 clinicians in Study 1; preprint.
10. **Sosiński and Piasecka 2026**, "AI Fatigue and Mental Health Implications: A Comprehensive
    Literature Review", *Quality in Sport*, 10.12775/qs.2026.54.70890. A review of 22 studies that
    states the explanation as a finding: "The biggest reason for AI fatigue is that it increases the
    workload, creating new tasks like monitoring the system instead of removing work" (abstract).
    Leaves open: weak venue for this topic; method not stated beyond the count; S3 should check what
    the 22 studies are.

Two reviews say the question is still open, which is evidence for the gap: **Gong, Bang and Lee 2026**
(10.2196/93618) writes that "the cognitive demands placed on clinicians supervising these systems
remain understudied" (abstract), and **Pak, Rovira and McLaughlin 2026** (10.1080/00140139.2026.2686284)
calls the transfer of classical automation effects to GenAI "an open empirical question" (abstract).

### Gap B (transfer). Kill test: F9 or F13 shows organizational remedies with strain outcomes already in print.

11. **Faas, Kerstan and 3 others 2026**, "Design Considerations for Human Oversight of AI: Insights from
    Co-Design Workshops and Work Design Theory", IUI, 10.1145/3742413.3789100. Proceedings. Applies the
    SMART model of work design to oversight work and derives twelve design considerations. Its
    companion, **Faas et al. 2026**, "What UI Design Can Do For "Good" Oversight Work: A Three-Month
    Action Research Study", arXiv, 10.48550/arxiv.2610.16410 (preprint), says oversight tasks "can be
    demanding and often make for poor work" (abstract) and follows eight tutors for three months.
    Leaves open: the remedy is interface design; the outcomes are work characteristics (stimulation,
    mastery, relatedness), not strain; N = 8.
12. **Lawal and Putans 2026**, "Assessing Organisational Capability for Meaningful Human Oversight of
    AI-Supported Work: A Human Factors Framework", AHFE International, 10.54941/ahfe1008363. An
    organization-level human factors framework with four areas: "understanding, intervention authority,
    working conditions, and organisational support" (abstract). Leaves open: conceptual; the outcome is
    whether oversight works, not whether the overseer is strained. The script tiers it peer-reviewed
    from the venue string; the venue reads as a conference series, so S3 should confirm.
13. **Tsamados, Floridi and Taddeo 2024**, "Human control of AI systems: from supervision to teaming",
    *AI and Ethics*, 10.1007/s43681-024-00489-4. Peer-reviewed review. Argues for "an understanding of
    control as the product of collaborative agency in a multi-agent system rather than of exclusive
    human supervision" (abstract). It offers the alternative to supervision that Gaps B and C say is
    missing. Leaves open: defence and security examples; the cost it counts is effectiveness, not
    worker strain. Returned first for G question 2.

I found no F13 hit that reports an organizational remedy with a strain outcome. The translation hits
report effort, time, preference and pay; the clinical hits report time and burnout under a tool, not
under a change in how the work is organized.

### Gap C (prescription paradox). Kill test: the oversight literature already counts the overseer's strain as a cost and offers an alternative.

14. **Ohde, Rost and Overgaard 2025**, "The Burden of Reviewing LLM-Generated Content", *NEJM AI*,
    10.1056/aip2400979. Peer-reviewed perspective. It counts the cost: human review "creates a new and
    tedious burden on physicians" (abstract). It offers an alternative: "a shared accountability
    structure" (abstract). In clinical documentation this meets both halves of the kill test at the
    level of argument. Leaves open: one profession; no data; the alternative is a liability
    arrangement, not coordinated work.
15. **Naito 2026**, "The Supervision Paradox: AI Capability Growth Necessitates Usage Contraction in
    High-Loss Domains", Preprints.org, 10.20944/preprints202603.1507.v5. Preprint. Argues that
    verification-based oversight fails when "reviewer capacity is bounded" (abstract) and proposes
    "bounding inflow to reviewer capacity (flow design)" (abstract). Leaves open: governance argument;
    no strain measure.
16. **Jovanovic 2026**, "The AI Oversight Tax: Why AI Makes Work Look More Productive While Making
    Humans More Exhausted", Zenodo, 10.5281/zenodo.20309158. Preprint with no institution on the record.
    Conceptual; names "review fatigue" (abstract). A lead only, but its title is the paradox.

Faas et al. (11), Tripp (1), Coqueret (2), Kozuka (6) and Gong et al. also count the overseer's burden.
Two citing-list hits I saw by title only may bear on Gap C: Frank 2026, "Why a 'human-in-the-loop' is
not an adequate safety strategy: the case for vendor accountability in clinical AI safety", *BMJ Quality
& Safety*, 10.1136/bmjqs-2026-020713; and Passi 2025, "Agentic AI has a Human Oversight Problem", SSRN,
10.2139/ssrn.5529058. Both belong to F10 (part B).

### Gap D (levers). Kill test: intervention studies, or a management-venue coordination playbook aimed at strain.

17. **Su and Tsai 2026**, "AI Brain Fry in Hospitality and Events: Designing Tech Smart Work That
    Protects Employee Well-Being", *ICHRIE Research Reports*, 10.61701/491015.469. A practitioner
    report that reads as a playbook aimed at strain. "AI brain fry appears most likely when staff must
    monitor, verify, and correct outputs from multiple AI tools" (abstract). Its guidelines: "limit AI
    tool sprawl, clarify which tasks are automated versus human-owned, rotate staff through
    AI-intensive roles, and provide role-specific AI training and guardrails" (abstract; hyphens
    normalized). Leaves open: secondary evidence only; hospitality; not a general management venue.
18. **Karunakaran, Kellogg and Wiesenfeld 2026**, "Experimentalist Intensification Governance: Managing
    Worker Negative Consequences Associated with Generative AI Experimentalist Work", SSRN,
    10.2139/ssrn.7088100. Preprint. A comparative qualitative field study in an academic medical center
    and a law firm. Negative consequences for workers "varied according to different forms of what we
    call experimentalist intensification governance structures" (abstract). This is an organizational
    lever with a worker outcome, from organization scholars. Leaves open: the strain is work
    intensification around building shared solutions, not supervision; preprint.
19. **Westover 2026**, "When AI Acceleration Meets Human Limits: Understanding and Managing Workload
    Creep in the Age of Generative AI", *Human Capital Leadership Review*,
    10.70175/hclreview.2020.33.4.4. Offers "intervention strategies grounded in job design theory and
    change management research" (abstract). Leaves open: a synthesis; peer review not confirmed; the
    mechanism is task expansion, not supervision.
20. **Yu et al. 2026**, "Optimizing AI adoption through HR practices: Systematic review and theoretical
    framework for improved employee well-being", *Human Resource Management Review*,
    10.1016/j.hrmr.2026.101152. Title only (citing list). By its title, HR levers for well-being in a
    management review journal. S3 should read it.

Also relevant: Coqueret (2) proposes interventions; Klonek and Parker (4) recommend regulating AI
control; Afshar, Ryan and 20 others 2025 (10.1056/aioa2500945) is a randomized trial in which a tool,
not a change in organization, lowered exhaustion. I found no intervention study that varies supervision
against coordinated work and measures strain.

### Gap E (triad). Kill test: "teammate versus tool" already covers it, or team-level genAI studies already report strain.

21. **Naikar et al. 2025**, "Should we Make AI More Tool-like or Teammate-Like?", *Journal of Cognitive
    Engineering and Decision Making*, 10.1177/15553434251346904. Title only (citing list for Calhoun
    2021). By its title it is the "teammate versus tool" debate that the kill test names. S3 should read
    it with Klonek and Parker (4).

Team-level hits that report costs to other people: **Liebscher, Lee and 4 others 2026** (workslop;
10.31234/osf.io/5f78h_v1; preprint), where receiving low-quality AI output from colleagues cost
"around 3.4 hours per month on average" (abstract) and lowered mood; **Nderemani et al. 2026**
(10.1145/3843148.3843166; proceedings; n = 29), where "non-using members carried an uncounted burden of
reviewing and integrating AI output" (abstract); and **Hall, Gardner and Wright 2026**
(10.1177/10591478251407777), team experiments on AI and relational coordination with performance, not
strain, as the outcome.

Nineteen further leads bear on these gaps by title alone. They came from the extra keyword queries and
from the seeds' reference lists; see G, item 8, and "From the reference lists". I saw no abstract for
any of them, so none is counted among the twenty-one.

## F1 Checking generative-AI output as labour

1. Fan, Liu and 2 others 2026, "When Help Hurts", CHI, 10.1145/3772318.3791176, proceedings. The one
   hit that quantifies verification load and links it to stress and fatigue.
   *Strain record.* Design: laboratory experiment, N = 60, three AI interface modes and a no-AI control,
   three Python tasks. Strain measure: NASA-TLX workload; stress and fatigue (instrument not in
   abstract). Use volume: fixed by design, not a variable. Supervision or mode: a behavioural
   verification-load index (failures, time to first compile, churn, pauses, switches). Setting and
   sample: coding tasks; who the participants were is not in abstract.
2. Afroz, Feng and 5 others 2026, "The Fast and Spurious", ESEC/FSE, 10.1145/3803437.3806710,
   proceedings. Review and verification burden offset speed gains.
   *Strain record.* Design: cross-sectional survey, SPACE framework. Strain measure: perceived cognitive
   load from verification; no strain scale named. Use volume: frequency of GenAI use (frequent users
   compared). Supervision or mode: perceived code-review burden and verification load. Setting and
   sample: 415 software practitioners; country not in abstract.
3. Tai-Seale, Baxter and 20 others 2024, "AI-Generated Draft Replies Integrated Into Health Records and
   Physicians' Electronic Communication", *JAMA Network Open*, 10.1001/jamanetworkopen.2024.6565,
   peer-reviewed. A randomized waiting-list study: drafts were associated with "a 21.8% increase in read
   time" (abstract) and no change in reply time. Checking took back the time. No strain measure.
4. Selwyn, Ljungqvist and Sonesson 2025, "When the prompting stops", *Learning, Media and Technology*,
   10.1080/17439884.2025.2537959, peer-reviewed. Interviews with 57 teachers on "reviewing, repairing
   and sometimes completely reworking AI-produced outputs" (abstract). Returned first for question 1.
5. Memmert, Soroko and Bittner 2025, "From Effort Reduction to Effort Management", *Business &
   Information Systems Engineering*, 10.1007/s12599-025-00960-4, peer-reviewed. Twenty-one interviews:
   most "strategically reallocate or even increase effort" (abstract) and see themselves as "process
   administrators" (abstract). Returned for seven of my seventeen questions.
6. Lee, Sarkar and 5 others 2025, "The Impact of Generative AI on Critical Thinking", CHI,
   10.1145/3706598.3713778, proceedings, `lee2025impact`. Already held at full text. Returned first for
   question 2.
7. Liebscher, Lee and 4 others 2026, "Workslop: Examining the prevalence, antecedents and consequences
   of low-quality AI-generated content at work", PsyArXiv, 10.31234/osf.io/5f78h_v1, preprint. Checking
   as a burden passed between colleagues.
   *Strain record.* Design: cross-sectional representative survey. Strain measure: mood (instrument not
   in abstract); time lost. Use volume: not in abstract. Supervision or mode: receiving and reworking
   colleagues' AI output. Setting and sample: 962 full-time desk workers, United States.
8. Zhou and Zhao 2026, "Review Makes Workers Less Likely to Revise AI Output", SSRN,
   10.2139/ssrn.6325399, preprint. Seven experiments (N = 2,895): workers who expected review "modified
   AI-generated content significantly less" (abstract). Bears on c7: the oversight prescription changes
   behaviour upstream. No strain measure.
9. Hümmer, Durner and 2 others 2026, "AI, Metacognition, and the Verification Bottleneck", HAXD
   conference, 10.1109/haxd70072.2026.11621047, proceedings. Three waves over six months, 80
   participants; the constraint shifts "from solution generation toward solution verification"
   (abstract). The authors call it a pilot and warn against causal reading. No strain measure.
10. Kelley, Feldmann and 3 others 2026, "Why and How People Check Generative AI Output for Mistakes",
    AIES, 10.1609/aies.v9i2.43242, proceedings. Survey of 1,503 United States adults; the public, not
    workers. Base rate of checking only.
11. Silva 2026, "Beyond the click: validation fatigue and cognitive challenges in AI-enabled electronic
    resource management", *Journal of Electronic Resources Librarianship*,
    10.1080/1941126x.2026.2703114, peer-reviewed. Conceptual; coins "validation fatigue, defined as the
    progressive depletion of cognitive resources caused by ongoing verification of AI-generated content"
    (abstract). A naming rival for the strain of checking.
12. Zary 2026, "Human Attention as the Bottleneck When AI Tools Multiply in Clinical Work: A Rapid
    Review and Meta-analysis", Research Square, 10.21203/rs.3.rs-11894548/v1, preprint (citing list).
    Forty-three studies, screened by one reviewer; the one pooled outcome is graded low certainty.
13. Taş, Memmert and Bittner 2026, "Episodic oversight in generative AI workflows: A nine-step protocol
    for preserving human agency (OP-9)", *Electronic Markets*, 10.1007/s12525-026-00915-x,
    peer-reviewed. A checklist for oversight in GenAI workflows from 15 interviews; aimed at agency and
    accountability, not strain. Bears on Gap D as a nearby playbook.
14. Leyden and Scur 2026, "Everyone Is a Manager: AI Use as an Act of Management", CESifo Working
    Papers, 10.65864/iozbn1w8ld, preprint. Models direction and verification as managerial abilities.
    F11 material for part B.

## F2 Strain under generative AI

1. Savolainen, Osma and 3 others 2026, "Social comparison contributes to work exhaustion in the context
   of workplace AI use: A three-wave follow-up study of Finnish workers", *SSM - Population Health*,
   10.1016/j.ssmph.2026.101945, peer-reviewed. Best support for c2: "Frequent AI use at work was not
   associated with work exhaustion" (abstract).
   *Strain record.* Design: three-wave longitudinal national survey, within-between models. Strain
   measure: work exhaustion, Maslach Burnout Inventory. Use volume: AI use at work measured; no
   association. Supervision or mode: not measured. Setting and sample: employed adults aged 18 to 65,
   Finland, N = 2,109 at baseline.
2. Liu, Ding and 9 others 2024, "Artificial Intelligence and Radiologist Burnout", *JAMA Network Open*,
   10.1001/jamanetworkopen.2024.48714, peer-reviewed. Contrast for c2: "A dose-response association was
   observed between the frequency of AI use and burnout" (abstract).
   *Strain record.* Design: cross-sectional national survey, propensity-score models. Strain measure:
   Maslach Burnout Inventory (emotional exhaustion or depersonalization). Use volume: regular or
   consistent AI use against none, and frequency. Supervision or mode: not measured; "role in the
   workflow" enters as a workload covariate. Setting and sample: 6,726 radiologists, 1,143 hospitals,
   China, 2023.
3. Wang and Li 2026, "Workplace AI Usage, Intrinsic Motivation, and Job Burnout: Evidence from a
   Longitudinal Study", *Behavioral Sciences*, 10.3390/bs16091587, peer-reviewed. Contrast for c2: use
   predicts later burnout.
   *Strain record.* Design: two-wave cross-lagged panel. Strain measure: job burnout (instrument not in
   abstract). Use volume: AI usage is the predictor. Supervision or mode: not in abstract. Setting and
   sample: 313 employees; country not in abstract.
4. Coker et al. 2026, "Generative Artificial Intelligence Use Related to Worker Wellbeing: An
   Exploration of GenAI Use Frequency, GenAI Use Functions, and Burnout Dimensions Across Workers",
   *Behavioral Sciences*, 10.3390/bs16112180, peer-reviewed (citing list). Opposite sign: "GenAI use
   frequency is significantly and negatively associated with overall burnout" (abstract).
   *Strain record.* Design: cross-sectional mixed-methods survey. Strain measure: burnout dimensions
   (cynicism, inefficacy, emotional exhaustion). Use volume: use frequency. Supervision or mode: five
   use functions coded from open answers; supervision not among them. Setting and sample: 382 full-time
   workers; country not in abstract.
5. Guo, Zhao and 3 others 2026, "Generative AI Use, Perceived Usefulness, Perceived Risk, and Physician
   Burnout and Fulfillment Among Chinese Physicians", *Journal of Medical Internet Research*,
   10.2196/94155, peer-reviewed. Null for use volume: "no direct correlation between GenAI usage
   frequency and burnout" (abstract); the conclusion names "verification fatigue" (abstract).
   *Strain record.* Design: cross-sectional survey with 10 interviews. Strain measure: burnout and
   professional fulfillment (instrument not in the part I saw). Use volume: usage frequency. Supervision
   or mode: not measured in the survey; raised in interviews. Setting and sample: 961 physicians, four
   regions of China.
6. Kim and Lee 2024, "The mental health implications of artificial intelligence adoption: the crucial
   role of self-efficacy", *Humanities and Social Sciences Communications*,
   10.1057/s41599-024-04018-w, peer-reviewed. Adoption raises burnout through job stress.
   *Strain record.* Design: three-wave time-lagged survey, structural equation model. Strain measure:
   job stress and burnout (instruments not in abstract). Use volume: organizational AI adoption, not
   personal use volume. Supervision or mode: not in abstract. Setting and sample: 416 professionals,
   South Korea.
7. Shao, Huang and 4 others 2024, "Using Augmentation-Based AI Tool at Work: A Daily Investigation of
   Learning-Based Benefit and Challenge", *Journal of Management*, 10.1177/01492063241266503,
   peer-reviewed. Management-venue evidence that frequent use costs recovery through information
   overload.
   *Strain record.* Design: daily diary. Strain measure: information overload; end-of-day recovery. Use
   volume: daily frequency of use is the predictor. Supervision or mode: not in abstract. Setting and
   sample: not in abstract.
8. Feng, Afroz and Sarma 2026, "From Gains to Strains: Modeling Developer Burnout with GenAI Adoption",
   ICSE Companion, 10.1145/3786581.3786934, proceedings. "GenAI adoption heightens burnout by increasing
   job demands" (abstract). Returned first for question 1.
   *Strain record.* Design: survey with open answers, PLS-SEM. Strain measure: burnout (instrument not
   in abstract). Use volume: GenAI adoption (measure not in abstract). Supervision or mode: not in
   abstract. Setting and sample: 442 developers.
9. Fang, Han and Ma 2026, "Artificial intelligence-driven work systems and employee burnout: a
   systematic review of mechanisms, moderators, and a dynamic meta-system framework", *Frontiers in
   Psychology*, 10.3389/fpsyg.2026.1922281, peer-reviewed. Forty-three studies, 20 measuring burnout.
   Burnout depends on the AI's "functional role, implementation, and employee appraisal" (abstract);
   "monitoring" here means AI monitoring the worker. A review that could hold the studies the gap test
   needs; S3 should scan its included list.
10. Gong, Bang and Lee 2026, "Cognitive Workload and Mental Burden in Health Care Professionals
    Interacting With AI: Systematic Review and Meta-Analysis", *Journal of Medical Internet Research*,
    10.2196/93618, peer-reviewed. Twenty-one studies, 2,885 professionals. Ambient documentation lowers
    workload and burnout; "Diagnostic imaging AI and CDSS showed mixed or paradoxically increased
    workload" (abstract). Names "verification burden" (abstract).
11. Afshar, Ryan and 20 others 2025, "A Pragmatic Randomized Controlled Trial of Ambient Artificial
    Intelligence to Improve Health Practitioner Well-Being", *NEJM AI*, 10.1056/aioa2500945,
    peer-reviewed. Contrast for c1: a tool that removes work lowered exhaustion.
    *Strain record.* Design: 24-week stepped-wedge randomized trial. Strain measure: Stanford
    Professional Fulfillment Index, work exhaustion and interpersonal disengagement. Use volume: 38% of
    notes generated with the tool. Supervision or mode: not measured. Setting and sample: 66
    practitioners, ambulatory clinics, two United States states.
12. Jiang, Liu and Gu 2026, "Autonomous enhancement or emotional depletion? The dual-path mechanism of
    AI usage on employees' work behavior", *Frontiers in Public Health*, 10.3389/fpubh.2026.1695066,
    peer-reviewed.
    *Strain record.* Design: four-stage longitudinal survey. Strain measure: emotional exhaustion from
    AI technostressors. Use volume: AI usage is the predictor. Supervision or mode: not in abstract.
    Setting and sample: 285 finance professionals; country not in abstract.
13. Pham, Phan and 3 others 2026, "AI-enabled job demands and employee well-being: Emotional exhaustion
    and turnover across organizational contexts", *Acta Psychologica*, 10.1016/j.actpsy.2026.107428,
    peer-reviewed.
    *Strain record.* Design: time-lagged survey, PLS-SEM. Strain measure: emotional exhaustion. Use
    volume: not in abstract (all respondents use AI). Supervision or mode: not measured; the demands are
    AI job complexity and AI awareness. Setting and sample: 456 employees, public and private sectors.
14. Tang, Koopman and 6 others 2023, "No person is an island: Unpacking the work and after-work
    consequences of interacting with artificial intelligence", *Journal of Applied Psychology*,
    10.1037/apl0001103, peer-reviewed. A rival mechanism: frequent interaction with AI brings loneliness
    and after-work harm. The abstract as returned stops before the study designs.
15. Su, Beh and Lee 2026, "Efficiency or intensification? A systematic review of generative AI and
    academic workload in higher education", *Acta Psychologica*, 10.1016/j.actpsy.2026.107353,
    peer-reviewed. Thirty studies; GenAI brings "workload transformation" (abstract), with new duties
    that include "quality review of AI outputs" (abstract). Organizational conditions decide whether
    it becomes a burden. Best answer I found to question 3.

Also returned and worth a line: Narayanan, Sacramento and 4 others 2026 (10.1177/10596011261442927;
10-day diary, United States, N = 173; outcomes are job replacement anxiety and organizational cynicism,
not exhaustion); Bakker, Junker and 2 others 2026 (10.1016/j.techsoc.2026.103533; a demands-resources
review that separates "the type of AI use, namely automation versus augmentation" (abstract) from the
level of adoption); Spiliotopoulou, Kraft and 2 others 2026 (10.2139/ssrn.6197938; preprint; laboratory
experiment in which working with GenAI lowered well-being relative to working with a person).

## F3 Supervisory control in human factors

1. Warm, Parasuraman and Matthews 2008, "Vigilance Requires Hard Mental Work and Is Stressful", *Human
   Factors*, 10.1518/001872008x312152, peer-reviewed review. The anchor for c4: "the workload of
   vigilance is high" (abstract) and vigilance tasks "reduce task engagement and increase distress"
   (abstract).
2. Greenlee, DeLucia and Newton 2022, "Driver Vigilance Decrement is More Severe During Automated
   Driving than Manual Driving", *Human Factors*, 10.1177/00187208221103922, peer-reviewed. Returned
   first for question 1, and a contrast on strain: "Ratings of workload and task-induced stress were
   elevated similarly in both conditions" (abstract).
   *Strain record.* Design: between-groups simulator experiment, 40-minute drive. Strain measure:
   ratings of workload and task-induced stress. Use volume: fixed. Supervision or mode: automated
   (monitoring) against manual control. Setting and sample: driving simulator; sample size not in
   abstract.
3. Stapel, Mullakkal-Babu and Happee 2018, "Automated driving reduces perceived workload, but
   monitoring causes higher cognitive load than manual driving", *Transportation Research Part F*,
   10.1016/j.trf.2018.11.006, peer-reviewed. Supports c4 on an objective measure: "drivers
   under-estimate the actual task load of attentive monitoring" (abstract).
   *Strain record.* Design: on-road within-subject comparison. Strain measure: NASA R-TLX and an
   auditory detection-response task (cognitive load, not stress). Use volume: fixed route. Supervision
   or mode: supervised automated against manual driving. Setting and sample: N = 16, Dutch highways.
4. Harris, Hancock and 2 others 1995, "Performance, Workload, and Fatigue Changes Associated with
   Automation", *International Journal of Aviation Psychology*, 10.1207/s15327108ijap0502_3,
   peer-reviewed. Contrast: "fatigue increased equally during periods of manual and automatic tracking"
   (abstract). The findings "argue for the utility of discretionary control of automated systems"
   (abstract), an early remedy (F9).
   *Strain record.* Design: laboratory multitask experiments. Strain measure: reported workload and
   fatigue (instruments not in abstract). Use volume: fixed. Supervision or mode: automated against
   manual tracking, and operator-chosen switching. Setting and sample: not in abstract.
5. Thackray 1980, "Boredom and monotony as a consequence of automation: A consideration of the evidence
   relating boredom and monotony to stress", 10.1037/e518532009-001. A report (the venue string is
   "PsycEXTRA Dataset", so the script's peer-reviewed tier is wrong; treat as grey). Early statement of
   the condition c4 needs: boredom alone is not stress, but "monotony coupled with a need to maintain
   high levels of alertness" (abstract) could elicit considerable stress.
6. Cummings, Mastracchio and 2 others 2013, "Boredom and Distraction in Multiple Unmanned Vehicle
   Supervisory Control", *Interacting with Computers*, 10.1093/iwc/iws011, peer-reviewed. Returned
   first for question 3. A four-hour low-task-load study; "participants spent almost half of the time
   in a distracted state" (abstract). Performance and attention, not strain.
7. Matthews, Neubauer and 3 others 2018, "Dangerous intersections? A review of studies of fatigue and
   distraction in the automated vehicle", *Accident Analysis & Prevention*, 10.1016/j.aap.2018.04.004,
   peer-reviewed. Separates active fatigue (overload) from passive fatigue (underload and monotony);
   "automated driving reliably elicits subjective symptoms of passive fatigue" (abstract). The
   distinction matters for c4: supervising generative AI may be the active kind.
8. Cham, Andrei and 3 others 2021, "Investigating the joint effects of overload and underload on chronic
   fatigue and wellbeing", *Work & Stress*, 10.1080/02678373.2021.1888822, peer-reviewed. A field study
   in an occupational-health journal.
   *Strain record.* Design: cross-sectional survey, latent moderated structural equations. Strain
   measure: chronic fatigue and psychological wellbeing. Use volume: not applicable. Supervision or
   mode: underload and overload as job demands; supervision of automation not measured. Setting and
   sample: 943 seafarers.
9. Graf, Müller and 2 others 2025, "More or less? Effects of different levels of automation of a
   software agent on information overload, workload, and stress perceptions", *Computers in Human
   Behavior Reports*, 10.1016/j.chbr.2025.100727, peer-reviewed. Contrast for c4 in office work: stress
   and technostrain "decreased with higher automation of software agents" (abstract).
   *Strain record.* Design: pre-registered within-subject experiment, four automation levels. Strain
   measure: rated stress and technostrain. Use volume: fixed. Supervision or mode: automation level; the
   supervising burden at each level is not in abstract. Setting and sample: 108 participants.
10. Frazier, Pitts and McComb 2022, "Measuring cognitive workload in automated knowledge work
    environments: a systematic literature review", *Cognition, Technology & Work*,
    10.1007/s10111-022-00708-0, peer-reviewed. The only hit that carries workload measurement from
    automation to knowledge work. Useful for how to measure supervision load.
11. Hancock 2020, "Months of monotony – moments of mayhem: Planning for the human role in a
    transitioning world of work", *Theoretical Issues in Ergonomics Science*,
    10.1080/1463922x.2020.1753260, peer-reviewed. Calls supervisory work "a profoundly inhuman work
    profile" (abstract) and suggests "remediating strategies" (abstract). Bridges F3 and F9.
12. McKerral, Pammer and Gauld 2023, "Supervising the self-driving car: Situation awareness and fatigue
    during highly automated driving", *Accident Analysis & Prevention*, 10.1016/j.aap.2023.107068,
    peer-reviewed. Passive monitors lost more situation awareness than operators who did something
    else. Performance, not strain.
13. Figalová et al. 2023, "From Driver to Supervisor: Comparing Cognitive Load and EEG-Based Attentional
    Resource Allocation Across Automation Levels", *International Journal of Human-Computer Studies*,
    10.1016/j.ijhcs.2023.103169, peer-reviewed (citing list). Contrast: "no significant difference in
    subjective cognitive load between manual and Level 2 driving" (abstract); 30 participants on a test
    track.
14. Vasta et al. 2025, "Effect of Partially Automated Driving on Mental Workload, Visual Behavior and
    Engagement in Nondriving-Related Tasks: A Meta-Analysis", *Human Factors*,
    10.1177/00187208251323132, peer-reviewed. Title only (citing list). A meta-analysis on exactly
    question 1; S3 should read it before c4 is written.
15. Bainbridge 1983, `bainbridge1983ironies` (10.1016/0005-1098(83)90046-8). Not returned by the three
    questions; used as a seed. Coqueret 2026 and Tripp 2026 both appear in the list of works from 2023
    onward that cite it and Warm et al. 2008.

The F3 evidence does not all point one way. Four of the hits above find the automated condition no
worse than the manual one on self-reported workload, stress or fatigue (Greenlee, Harris, Figalová,
Graf). The support for c4 rests on the vigilance reviews (Warm, Matthews) and on objective load
(Stapel).

## F9 Human factors remedies and their transfer

1. Simkute, Tankelevitch and 4 others 2024, "Ironies of Generative AI", *International Journal of
   Human-Computer Interaction*, 10.1080/10447318.2024.2405782, peer-reviewed, `simkute2024ironies`
   (also `simkute2024`). Already held. Its citing list is the densest source of transfer papers.
2. Pak, Rovira and McLaughlin 2026, "GenAI as complete cognitive automation for untrained users at
   population scale: implications for human factors and ergonomics", *Ergonomics*,
   10.1080/00140139.2026.2686284, peer-reviewed commentary. Human factors authors say the transfer is
   untested: the classical effects "were established exclusively in trained operators working within
   bounded domains" (abstract). Supports Gap B being open, and warns c4 against assuming transfer.
3. Cabrall, Eriksson and 3 others 2019, "How to keep drivers engaged while supervising driving
   automation? A literature survey and categorisation of six solution areas", *Theoretical Issues in
   Ergonomics Science*, 10.1080/1463922x.2018.1528484, peer-reviewed. The cleanest catalogue of
   remedies. The first is to "avoid this supervisory role altogether" (abstract), which fewer than
   about 5% of the surveyed studies address. A direct source for c8.
4. Miller and Parasuraman 2007, "Designing for Flexible Interaction Between Humans and Automation:
   Delegation Interfaces for Supervisory Control", *Human Factors*, 10.1518/001872007779598037,
   peer-reviewed. Models supervisory control on "human-human task delegation" (abstract); the remedy
   keeps "user workload at a manageable level" (abstract).
5. Calhoun 2021, "Adaptable (Not Adaptive) Automation: Forefront of Human–Automation Teaming", *Human
   Factors*, 10.1177/00187208211037457, peer-reviewed mini-review. Operator-set automation brought
   "less perceived workload" (abstract) in the few direct comparisons.
6. Rieth, Onnasch and Hagemann 2024, "Adaptable automation for a more human-centered work design?
   Effects on human perception and behavior", *International Journal of Human-Computer Studies*,
   10.1016/j.ijhcs.2024.103246, peer-reviewed. Two experiments (93 novices, 126 air traffic
   controllers): adaptable automation raised perceived autonomy "without impairing performance or
   workload" (abstract). A remedy tested against a work-design outcome.
7. Parasuraman and Wickens 2008, "Humans: Still Vital After All These Years of Automation", *Human
   Factors*, 10.1518/001872008x312198, peer-reviewed review. Adaptive automation can help "in
   balancing workload" (abstract).
8. Sheridan, "Human centered automation: oxymoron or common sense?", IEEE International Conference on
   Systems, Man, and Cybernetics, 10.1109/icsmc.1995.537867, proceedings. The human "when put in the
   role of monitor, supervisor, and automation backup in case of failure, may not perform well"
   (abstract). The record dates it 2002-11-19 while the DOI carries 1995; S3 should settle the year.
9. Hancock 2020 (see F3, 11). Remedies for supervisory work, argued from human factors.
10. Tsamados, Floridi and Taddeo 2024 (gap-killer 13). Supervision against teaming as models of control.
11. Faas, Kerstan and 3 others 2026 (gap-killer 11). Work-design theory carried to AI oversight.
12. Sarkar, Xiaotong and 4 others 2024, "When Copilot Becomes Autopilot: Generative AI's Critical Risk to
    Knowledge Work and a Critical Solution", arXiv, 10.48550/arxiv.2412.15030, preprint. A transfer
    paper whose remedy is interface design for critical thinking, not organization. The author string
    is as returned and looks garbled.
13. Parsons 2026, "Myths and Ironies of AI-Assisted Design", Designing Interactive Systems Conference,
    10.1145/3800645.3813086, proceedings. Carries the ironies to design work and names "coordinative"
    work (abstract) that reasserts itself.
14. Sellen et al. 2024, "The Rise of the AI Co-Pilot: Lessons for Design from Aviation and Beyond",
    *Communications of the ACM*, 10.1145/3637865. Title only (citing list for Bainbridge and Warm). By
    its title, the aviation-to-AI transfer in a widely read venue.
15. Klein, Woods and 3 others 2004, "Ten Challenges for Making Automation a "Team Player" in Joint
    Human-Agent Activity", *IEEE Intelligent Systems*, 10.1109/mis.2004.74, `klein2004ten`. Seed. A
    title lookup also returned Johnson and Bradshaw 2026, "Twelve Challenges for Scaling Teamwork
    Processes", *AI Magazine*, 10.1002/aaai.70092, which argues that "increasing autonomy without
    increasing teamwork support decreases performance" (abstract).

What F9 shows for Gap B: the remedies in print act on the interface or the allocation of function
(adaptable automation, delegation interfaces, engagement aids). I saw none that acts on how an
organization arranges the work and reports strain.

## F12 Rival accounts of who is strained

1. Kim and Lee 2024 (F2, 6). "self-efficacy in AI learning was found to moderate the relationship
   between AI adoption and job stress" (abstract). Returned first for question 2. The main rival:
   strain follows from the person's resources.
2. Liu, Lei and Li 2026, "Does AI literacy enhance employee work engagement by boosting work
   self-efficacy or reducing job burnout? A one-year longitudinal study", *Humanities and Social
   Sciences Communications*, 10.1057/s41599-026-09184-7, peer-reviewed. Literacy predicts later
   engagement partly through lower burnout, "after controlling for gender, age, AI use intensity"
   (abstract).
   *Strain record.* Design: three waves over one year. Strain measure: job burnout at wave 2 (instrument
   not in abstract). Use volume: AI use intensity as a control. Supervision or mode: not measured.
   Setting and sample: 1,108 employees aged 21 to 60; country not in abstract.
3. Savolainen, Osma and 3 others 2026 (F2, 1). Rival dispositions: social comparison raises
   exhaustion, perceived AI readiness lowers it, and use volume does neither.
4. Liu, Ding and 9 others 2024 (F2, 2). The association of use with burnout was "more pronounced among
   radiologists with high workload and lower AI acceptance" (abstract). Workload and attitude as
   rivals.
5. Narayanan, Sacramento and 4 others 2026 (10.1177/10596011261442927). Appraisal as the rival: the
   same AI-supported work is appraised as challenge or hindrance.
6. Pham, Phan and 3 others 2026 (F2, 13). AI self-efficacy buffered only in the public sector.
7. Liu and Ye 2026, "The forgotten middle: How moderate self-efficacy amplifies the threat of AI through
   job insecurity", *Frontiers in Psychology*, 10.3389/fpsyg.2025.1734254, peer-reviewed. Self-efficacy
   moderates "in an inverted U-shaped manner" (abstract); 392 employee-supervisor pairs, China. Job
   insecurity as the rival mechanism.
8. Zhang, Zhang and Shan 2026, "Dual pathways of generative AI use: role ambiguity and self-efficacy in
   employee-AI collaboration", *Frontiers in Psychology*, 10.3389/fpsyg.2026.1793095, peer-reviewed.
   GenAI use raises role ambiguity, and AI literacy weakens that link; 541 employees, cross-sectional.
   Role ambiguity is a rival close to the paper's own account.
9. Yadav and Dhar 2026, "A boon or a bane? Demystifying employee AI awareness (AIA): A systematic review
   and future research agenda", *Acta Psychologica*, 10.1016/j.actpsy.2026.107841, peer-reviewed. A
   review of 147 studies on AI awareness, the largest rival literature (threat appraisal).
10. Bakker, Junker and 2 others 2026 (10.1016/j.techsoc.2026.103533). Proposes "AI readiness resources"
    (abstract), personal and job-level, as the conditions that decide strain.
11. Tankelevitch, Kewenig and 5 others 2024, "The Metacognitive Demands and Opportunities of Generative
    AI", CHI, 10.1145/3613904.3642902, proceedings. Locates the demand in "metacognitive monitoring and
    control" (abstract). A cognitive account that sits beside supervision and could absorb it.
12. Sun, Li and 3 others 2025, "How and for whom using generative AI affects creativity: A field
    experiment", *Journal of Applied Psychology*, 10.1037/apl0001296, peer-reviewed. Gains depend on
    metacognitive strategies; creativity, not strain.
13. Hermann, Puntoni and Morewedge 2025, "GenAI and the psychology of work", *Trends in Cognitive
    Sciences*, 10.1016/j.tics.2025.04.009, peer-reviewed. Threat to "competence, autonomy, and
    relatedness" (abstract) as the rival mechanism.
14. Zhou, Wang and 2 others 2026, "Good stress or bad stress? A dual-pathway model of how AI-induced
    technostress shapes employee resilience", *Service Industries Journal*,
    10.1080/02642069.2026.2681051, peer-reviewed. Technostress inhibitors, "organizational AI-related
    stress-relieving practices" (abstract), raise resilience. An organizational lever inside the
    technostress account; bears on Gap D.
15. Lau et al. 2026, "AI fatigue in human–AI interaction: Conceptual framework, scale development and
    validation, and associations with AI engagement", *Computers in Human Behavior Reports*,
    10.1016/j.chbr.2026.101186, peer-reviewed (citing list). A 15-item AI Fatigue Scale from four
    studies with 717 participants. A ready instrument, and a construct that does not separate
    supervision from use.

## F13 Professions that already moved from producing to checking

1. Koponen 2016, "Is machine translation post-editing worth the effort? A survey of research into
   post-editing and effort", *Journal of Specialised Translation*, 10.26034/cm.jostrans.2016.303,
   peer-reviewed review. "editing poor machine translations can be an unproductive task" (abstract).
   Effort, not strain.
2. Moorkens, Toral and 2 others 2018, "Translators' perceptions of literary post-editing using
   statistical and neural machine translation", *Translation Spaces*, 10.1075/ts.18014.moo,
   peer-reviewed. Six professionals; "all participants prefer to translate from scratch" (abstract).
3. Guerberof Arenas 2013, "What do professional translators think about post-editing?", *Journal of
   Specialised Translation*, 10.26034/cm.jostrans.2013.424, peer-reviewed. Twenty-four translators and
   three reviewers; "mixed experiences and feelings" (abstract); pay is the sore point.
4. Sakamoto 2019, "Why do many translators resist post-editing? A sociological analysis using
   Bourdieu's concepts", *Journal of Specialised Translation*, 10.26034/cm.jostrans.2019.183,
   peer-reviewed. Resistance explained by status and identity, a rival to strain.
5. Ragni and Vieira 2021, "What has changed with neural machine translation? A critical review of human
   factors", *Perspectives*, 10.1080/0907676x.2021.1889005, peer-reviewed. Finds "narrow
   conceptualisations of translation productivity" (abstract) in the research; the profession's
   literature measured time, not the translator.
6. Zhou and Lu 2026, "Exploring the effects of mental workload on professional well-being of
   AI-empowered translators and interpreters", *Translation, Cognition & Behavior*,
   10.1075/tcb.25006.zho, peer-reviewed. The one F13 hit with a well-being outcome. AI "increases
   cognitive demands during post-editing" (abstract) while lowering overall mental workload.
   *Strain record.* Design: cross-sectional survey with 12 interviews. Strain measure: mental workload,
   anxiety, professional well-being (instruments not in abstract). Use volume: not in abstract (AI
   adoption). Supervision or mode: post-editing distinguished from initial tasks in the findings.
   Setting and sample: 299 translators and interpreters, China.
7. Wang, Xie and Zhang 2026, "Association Between Machine Translation Post-Editing and Post-Editors'
   Cognition: A Three-Level Meta-Analysis Based on Eye-Tracking Evidence", *Behavioral Sciences*,
   10.3390/bs16030365, peer-reviewed. Nineteen studies, 492 participants; "a positive link between MTPE
   and the post-editor's cognition (r = 0.474)" (abstract). Cognitive effort of checking, pooled.
8. Yao et al. 2026, "Assistance or Distraction? A Cognitive Ergonomics Perspective on Cognitive Load
   During AI-Assisted Post-Editing", *International Journal of Human-Computer Interaction*,
   10.1080/10447318.2026.2628994, peer-reviewed (citing list). Post-editing with language-model
   suggestions "reduces overall cognitive load" (abstract) yet "increases localized cognitive
   engagement" (abstract). A contrast and a bridge to generative AI.
9. Brivá-Iglesias, O'Brien and Cowan 2023, "The impact of traditional and interactive post-editing on
   Machine Translation User Experience, quality, and productivity", *Translation, Cognition &
   Behavior*, 10.1075/tcb.00077.bri, peer-reviewed. Fifteen professionals preferred interactive
   post-editing "because they are in control of the interaction" (abstract). A mode contrast inside
   checking work: the nearest F13 analogue of supervision against coordinated work.
10. Ohde, Rost and Overgaard 2025 (gap-killer 14). The clinical statement of the reviewing burden.
11. Liu, Song and Terwiesch 2026 (gap-killer 9). Editing against writing, with physiological fatigue.
    *Strain record.* Design: two preregistered experiments. Strain measure: self-reported workload and
    physiological markers of fatigue. Use volume: fixed by task. Supervision or mode: editing a
    generated draft against writing from scratch. Setting and sample: 16 clinicians online (Study 1);
    100 university students in a laboratory (Study 2).
12. Tai-Seale, Baxter and 20 others 2024 (F1, 3). Reading time rose when drafts arrived.
13. Lyell and Coiera 2016, "Automation bias and verification complexity: a systematic review", *Journal
    of the American Medical Informatics Association*, 10.1093/jamia/ocw105, peer-reviewed. Forty
    studies; automation bias appears with "high verification complexity" (abstract). Why checking
    fails when it is hard, which is the other face of c3.
14. Herbert, do Carmo and 2 others 2023, "From responsibilities to responsibility: a study of the
    effects of translation workflow automation", *Journal of Specialised Translation*,
    10.26034/cm.jostrans.2023.523, peer-reviewed. Thirty-eight project managers and translators in one
    company; automation changed "individual perceptions of accountability and job satisfaction"
    (abstract). An organizational case, small.
15. Gonçalves, Fregnan and 3 others 2022, "Do explicit review strategies improve code review
    performance? Towards understanding the role of cognitive load", *Empirical Software Engineering*,
    10.1007/s10664-022-10123-8, peer-reviewed. An experiment on checklists for code review and
    cognitive load. Pre-generative-AI evidence on a lever for review work (Gap D); the abstract as
    returned stops before the load result.

`ancker2017effects` (10.1186/s12911-017-0430-8) was a seed, not a search hit. Its citing list returned
alert-fatigue reviews by title only: Ray 2026, "Alert fatigue measurement in clinical decision support:
a systematic review", *Journal of the American Medical Informatics Association*, 10.1093/jamia/ocag064;
Gani 2025, "Understanding "Alert Fatigue" in Primary Care", *Journal of Medical Internet Research*,
10.2196/62763.

## G Gap check

The possible gap-killers above are the G result. The remaining G hits that matter:

1. Lee 2026, "The Dual Face of Workplace AI: A Typology of Digital Work Configurations and Job Quality
   Implications in Europe", *New Technology, Work and Employment*, 10.1111/ntwe.70040, peer-reviewed.
   Holds use intensity apart from control across 50,462 workers in 27 EU countries and concludes that
   "organisational configurations of AI and algorithmic management, not technology adoption alone,
   determine job quality outcomes" (abstract). The form of the paper's argument with a different
   second variable: control of the worker, not supervision by the worker.
   *Strain record.* Design: cross-sectional survey typology (AIM-WORK). Strain measure: job quality
   (autonomy, work intensification, wages); no strain scale in abstract. Use volume: AI tool usage
   intensity, one axis of the typology. Supervision or mode: algorithmic control exposure. Setting and
   sample: 50,462 workers, 27 EU countries.
2. Guo, Li and Zhao 2026, "Human–Machine Collaboration Depth and Teacher Burnout: A Dual-Path Moderated
   Mediation Model of Empowerment and Depletion", *Behavioral Sciences*, 10.3390/bs16081324,
   peer-reviewed. Deeper collaboration goes with lower burnout; "perceived algorithmic control acted as
   a boundary condition" (abstract). Mode and strain measured together.
   *Strain record.* Design: cross-sectional survey, structural equation model. Strain measure: teacher
   burnout (instrument not in abstract). Use volume: not in abstract. Supervision or mode:
   collaboration depth and perceived algorithmic control. Setting and sample: 489 university teachers,
   China.
3. Gera 2026, "When AI value creation becomes value erosion: work reconfiguration and the risk of
   employee fatigue", *International Journal of Organizational Analysis*, 10.1108/ijoa-06-2026-7275,
   peer-reviewed (citing list). A conceptual synthesis of 30 studies in an organization journal:
   "Generative co-production may introduce verification and output-accountability demands" (abstract)
   and "human–AI interdependence can intensify coordination and role-boundary demands" (abstract). The
   second clause cuts against c5: it counts coordination as a demand.
4. Castiblanque and Pizzi 2024, "Relación entre determinados usos de la inteligencia artificial y los
   riesgos psicosociales en entornos laborales europeos", *Archivos de Prevención de Riesgos
   Laborales*, 10.12961/aprl.2024.27.03.02, peer-reviewed. Returned third for question 1. The uses
   studied are AI supervising the worker, the reverse direction; not a killer.
5. Li 2026, "The Emotional Work of Managing AI Agents: An Autoethnography of Calibrated Trust and
   Supervisory Labour", Zenodo, 10.5281/zenodo.20552474, preprint, no institution on the record. Coins
   "supervisory labour" (abstract) from one person's archive. A lead only.
6. Ciftci 2026, "Designing Synthetic Work Relationships: An Exploratory Study of Agentic AI Roles,
   Cognitive Load, and Psychological Need Satisfaction", *Frontiers in Artificial Intelligence and
   Applications*, 10.3233/faia260498. Compares AI roles; abstract not re-read for these notes, so
   title only.
7. Bouha et al. 2026, "From Promise to Pressure: An Employee-Focused, Context-Aware Framework of AI
   Adoption Balancing Performance and Cognitive Load", *Knowledge and Process Management*,
   10.1002/kpm.70063, peer-reviewed (citing list). Ten interviews in Moroccan firms; proposes "three
   best organizational practices" (abstract) against cognitive overload. Bears on Gap D.
8. Eight title-only leads from the extra keyword queries (facet `Gx`, Crossref records; no abstract
   seen, so each is a lead and nothing more):
   - Han 2027 (year as Crossref gives it), "Cognitive friction in AI use and emotional exhaustion: The
     mediating role of cognitive exploitation and the moderating role of fear of missing out",
     *Computers in Human Behavior*, 10.1016/j.chb.2026.109154. A strain study in a strong journal; S3
     should check whether "cognitive friction" is a supervision construct.
   - Zercher 2025, "How Can Teams Benefit From AI Team Members? Exploring the Effect of Generative AI on
     Decision-Making Processes and Decision Quality in Team–AI Collaboration", *Journal of
     Organizational Behavior*, 10.1002/job.2898. A team-level generative-AI study; bears on Gap E. By
     its title the outcomes are decision processes and quality, not strain.
   - Van den Bosch 2025, "Measuring meaningful human control in human–AI teaming: effects of team design
     in AI-assisted pandemic triage", *AI and Ethics*, 10.1007/s43681-024-00647-8. Team design as the
     lever; bears on Gaps B and E.
   - Westover 2026, "When AI Assistance Becomes Cognitive Overload: Understanding and Managing "Brain
     Fry" in the Modern Workplace", *Human Capital Leadership Review*, 10.70175/hclreview.2020.31.4.5.
     A second practitioner piece on managing this strain; bears on Gap D.
   - Morales 2026, "The Delegation Paradox: Cognitive Offloading, Oversight Capacity, and Human Agency
     in Agentic AI Systems", *AI Agents and Autonomous Systems*, 10.3390/aiagents1010001.
   - Cheung 2026, "AI Debt: Verification Burdens, Rework Externalities, and the Hidden Costs of
     Asymmetric Generative-AI Adoption", 10.33774/coe-2026-nw4pm, preprint.
   - Liu 2026, "Employee–AI Collaboration and Work Well-Being: The Roles of AI-Related Perceived
     Organizational Support, Workload, and Leader AI Symbolization", *Behavioral Sciences*,
     10.3390/bs16112081.
   - Xu 2026, "AI Verification Costs and the Delegation of Work", SSRN, 10.2139/ssrn.7610598, preprint.
     By its title an economics model; F11 material for part B.

9. Götmann 2026, "Thriving or Straining with AI: Motivational Pathways of Resources and Demands in
   AI-Augmented Work", Open Science Framework, 10.17605/osf.io/p47cy. Title only (OpenAlex lookup by
   DOI). OpenAlex types this record "study-registration". If that is right, the FACETS lead is a
   registered plan, not a paper with results, and cannot kill a gap yet. S3 should open it.
10. Dhiman 2026, "Verification Fatigue in Human-in-the-Loop Creative Review Pipelines Structured
    Checklists as a Countermeasure to Automation Bias in Brand-Asset Review", SSRN,
    10.2139/ssrn.7479579, preprint. Title only (OpenAlex lookup by DOI). By its title, a remedy for
    review work, aimed at automation bias; bears on Gap D.

**The two questions, answered from what I saw.** Is it supervision, not use volume, that exhausts
workers? Three preprints and conceptual papers say so (Tripp, Coqueret, Jovanovic); one peer-reviewed
survey measures a supervision construct against recovery (Zhang, Li and Chen); one laboratory study
isolates verification load (Fan and others). None measures supervision and use volume together in a
field sample and compares them. Has anyone shown that coordinating with AI strains less than
supervising it? Klonek and Parker come nearest, with team processes against AI control in tweets; Lee,
Yin and others contrast collaboration with passive use on outcomes other than strain. I found no
direct comparison. Both answers rest on Consensus (17 questions and nine citing lists), the reference
lists of 38 seeds in OpenAlex (three were empty) and eight keyword queries in Crossref and arXiv, all
run on 2026-12-18 and read at the level of the abstract or the title. Scholar Gateway, Semantic Scholar and OpenAlex keyword search
gave me nothing, so a second question search is still owed.

## From the reference lists (title only)

I screened the 2,035 distinct OpenAlex records in the seeds' reference lists by title, in two ways.
First, the works that three or more of my seeds cite: 46, of which 27 are not in the registry. Second,
the works from 2023 on whose title carries a supervision, team or strain word, which no search or citing
list of mine had returned and which the registry lacks: 92. I read those titles and no abstracts.
Eleven matter to the gap test. None is in the registry.

1. Endsley 2023, "Ironies of artificial intelligence", *Ergonomics*, 10.1080/00140139.2023.2243404.
   Three seeds cite it (Simkute, Tankelevitch and 4 others 2024; Pak, Rovira and McLaughlin 2026; Faas,
   Kerstan and 3 others 2026). By its title, a human factors author carries Bainbridge to AI; F9 and
   Gap B. S3 should read it with Simkute.
2. Parker 2020 (first author as OpenAlex gives it: Sharon Kaye Parker), "Automation, Algorithms, and
   Beyond: Why Work Design Matters More Than Ever in a Digital World", *Applied Psychology*,
   10.1111/apps.12241. Three seeds cite it (Klonek and Parker 2025; Zhang, Li and Chen 2026; Faas,
   Kerstan and 3 others 2026). Work design as the remedy; Gaps B and D.
3. Thorpe 2025, "Associations between generative artificial intelligence usage, Job Demands, Job Control
   and Burnout", *AI & Society*, 10.1007/s00146-025-02764-2. From the reference list of Fang, Han and
   Ma 2026. By its title a strain study that measures use; F2. S3 should fill its strain record.
4. Koch 2025, "Artificial Intelligence and Worker Stress: Evidence from Germany", *Digital Society*,
   10.1007/s44206-025-00160-3. Same reference list. F2.
5. Giuntella 2025, "Artificial intelligence and the wellbeing of workers", *Scientific Reports*,
   10.1038/s41598-025-98241-3. From the reference list of Savolainen, Osma and 3 others 2026. F2.
6. Valtonen 2025, "AI and employee wellbeing in the workplace: An empirical study", *Journal of Business
   Research*, 10.1016/j.jbusres.2025.115584. From the reference list of Zhang, Li and Chen 2026. F2, in
   a management journal.
7. Reinhard 2023, "Towards an Employee-Centered Design for Human-AI Collaboration: How Work Design
   Theory Informs the Design of AI Systems", SSRN, 10.2139/ssrn.4393839, preprint. Same reference list.
   Gaps B and D.
8. Lindgren 2023, "Ironies of Public Service Automation – Bainbridge Revisited", Annual International
   Conference on Digital Government Research, 10.1145/3598469.3598514, proceedings. From the reference
   list of Simkute, Tankelevitch and 4 others 2024. By its title, the ironies carried to office work
   before generative AI; F9.
9. Gómez 2025 (year as OpenAlex gives it), "Human-AI collaboration is not very collaborative yet: a
   taxonomy of interaction patterns in AI-assisted decision making from a systematic review",
   *Frontiers in Computer Science*, 10.3389/fcomp.2024.1521066. From the reference list of Faas, Kerstan
   and 3 others 2026. Bears on Gap E and on c5.
10. Adam 2024, "Navigating autonomy and control in human-AI delegation: User responses to technology-
    versus user-invoked task allocation", *Decision Support Systems*, 10.1016/j.dss.2024.114193. From
    the reference list of Tripp 2026. Who invokes the delegation, as a variable.
11. Gordon 2023, "Co-audit: tools to help humans double-check AI-generated content", arXiv; the record's
    DOI, 10.1184/r1/25587552, points to a repository copy. Four seeds cite it, and F1 question 1
    returned it; I did not re-read its abstract. By its title, tool support for checking: a design
    remedy, not an organizational one. F1 and c8.

A narrower screen asked for titles that pair a supervision word with a strain word. It matched 28
works. All but two date from 2018 or earlier and belong to the vigilance literature of F3; the two
later ones are a 2021 vigilance study and a 2025 study of supervisor incivility in nursing. So the
reference lists hold no work from 2023 on, missed by the searches, whose title pairs supervision of AI
with strain.

## Unverified leads

Each item here is UNVERIFIED: I could not retrieve a record for it today, or the record I retrieved is
incomplete.

- UNVERIFIED. The "published study (Lawal, Koppel, and Putans, 2026)" that the Lawal and Putans abstract
  cites as background. No record retrieved.
- UNVERIFIED. The "recent empirical work on AI brain fry" that Su and Tsai's abstract draws on without
  naming it. Whether it is `bedard2026` I cannot say; `bedard2026` has no DOI and none of my searches
  returned it.
- UNVERIFIED. The "longitudinal qualitative research from UC Berkeley" on workload creep that Westover's
  abstract cites without naming. A likely F8 item for part B.
- UNVERIFIED (incomplete record). F3 question 3, rank 69: a record headed NASA/TM-2001-211413 with the
  author Prinzel and no date, venue or DOI. Kept in `S2A.jsonl` with its Consensus link.

The three FACETS leads for G are no longer unverified. The searches returned only one of them
(10.2139/ssrn.7743840, gap-killer 2), so I looked the other two up in OpenAlex by DOI; see G, items 9
and 10. No abstract came with those two records.

## What these notes do not cover

- Scholar Gateway returned ACCESS_DENIED on three attempts, so every question ran through one source,
  Consensus. `S2A_LOG.md` gives the substitutes I used.
- OpenAlex citing lists exist for three F1 seeds only (Lee, Sarkar and 5 others 2025, filtered by
  keyword; Fan, Liu and 2 others 2026; Selwyn, Ljungqvist and Sonesson 2025). A fourth seed, Kelley,
  Feldmann and 3 others 2026, had no citing works. OpenAlex then refused list queries (HTTP 429). For
  the other seeds the citing works come from Consensus's citation graph, first 100 by its default
  order, which is not the full list.
- I read the title of every hit in the question searches, and the abstract of each hit named in these
  notes unless it is marked "title only". I read the citing lists by title. I read the reference lists
  only through the two title screens described under "From the reference lists". I read the hits of
  the extra keyword queries (facet `Gx`) by title; Crossref and arXiv returned no abstracts to me.
