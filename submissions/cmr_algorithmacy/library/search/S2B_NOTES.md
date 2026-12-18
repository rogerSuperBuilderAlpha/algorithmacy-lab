# S2B notes: what the search found for the gap test

Run `cmr-lib-2026-12`, stage S2 part B, 2026-12-18. Facets F4, F5, F6, F7, F10, F11 and the F8 venue
scan. Hits are in `S2B.jsonl`; queries and access problems are in `S2B_LOG.md`.

**How to read these notes.** I read no full text. Each line says what its statement rests on:

- `[abs]` the abstract in the Consensus record;
- `[abs-OA]` the abstract in the OpenAlex record;
- `[title]` the title only;
- `[page]` a public web page read through WebFetch, which returns a model's summary of the page, so
  quoted words from a `[page]` source need a check in a browser before anyone uses them;
- `[landing]` an hbr.org landing page (summary and teaser; the body is paywalled and unread).

`reg:` gives the registry key when the work is already held. Tiers are provisional. Quotations are from
the abstract or page named and carry that locator. Gaps A to E are the candidate gaps in `FACETS.md`.
Each Consensus hit in `S2B.jsonl` carries a `consensus_id`; its record page is
`https://consensus.app/papers/details/<consensus_id>/`.

---

## F4 Modes of human–AI collaboration and their outcomes

1. **Klonek and Parker (2025), *Journal of Organizational Behavior*, 10.1002/job.70000.** More than 2,700
   tweets, coded by a language model validated against human ratings. "Results confirm that high AI
   control was associated with increased stress, whereas human–AI team processes were associated with
   decreased stress" (abstract). "AI control" here means AI controlling the person's decisions, the
   reverse of the person supervising AI. Possible killer for Gaps A and E; see below. `[abs]`
2. **Lee, Yin and 2 others (2026), *Scientific Reports*, 10.1038/s41598-026-42312-6.** Pre-registered
   experiment (N = 269) and survey (N = 270). Passive use (copying AI output) lowered self-efficacy,
   ownership and meaning; active collaboration (draft first, refine with AI) matched work without AI.
   Mode of use is the manipulated variable. The outcomes are not strain. `[abs]`
3. **Kozuka (2026), *Academy of Management Proceedings*, 10.5465/amproc.2026.17571abstract.** "The
   Algorithmic Sandwich Model of Work": one employee is evaluated by an algorithm and is accountable for
   verifying generative-AI output. fsQCA on a simulated work experiment with 40 participants. Defines
   "verification burden" and links it to "cognitive exhaustion". Possible killer for Gap A. `[abs]`
   proceedings abstract.
4. **Spiliotopoulou, Kraft and 2 others (2026), SSRN, 10.2139/ssrn.6197938.** Incentivized laboratory
   experiment. "collaboration with GenAI significantly reduces mental well-being relative to
   human-human collaboration" (abstract). Preprint. `[abs]`
5. **Dell'Acqua, Ayoubi and 9 others (2026), *Organization Science*, 10.1287/orsc.2025.20702.** "The
   Cybernetic Teammate": preregistered field experiment, 791 professionals at Procter & Gamble, working
   alone or with one other professional, with or without AI. Individuals with AI matched teams without
   AI; AI "prompted more positive self-reported emotional responses" (abstract). A team-level study of
   generative AI that reports affect, not strain. Bears on Gap E. `[abs]`
6. **Reif and Cummings (2026), *Academy of Management Review*, 10.5465/amr.2024.0538.** Theory: when
   members turn to generative AI, the team's collaboration network thins; efficiency gains can be offset
   and "team satisfaction" undermined (abstract). Bears on Gap E. `[abs]`
7. **Flathmann, McNeese and 2 others (2025), *ACM Transactions on Interactive Intelligent Systems*,
   10.1145/3764591.** Experiment (Consensus tag n = 778). Presenting a language model as a teammate
   improved perception and interaction relative to presenting it as a tool. Outcomes are trust and
   acceptance. `[abs]`
8. **Harris, Byun and Larson (2026), *Human Factors*, 10.1177/00187208261457702.** Roles teammate,
   support and tool. The teammate role may raise acceptance, "but forcing labels may have hidden costs"
   (abstract). `[abs]`
9. **Naikar, Hoffman and 4 others (2025), *Journal of Cognitive Engineering and Decision Making*,
   10.1177/15553434251346904.** Essays on "Should we Make AI More Tool-like or Teammate-Like?"; they
   fault the "emphasis on relatively simple human-machine interactions over complex, evolving work
   systems" (abstract). `[abs]`
10. **Wei and Guo (2026), *International Journal of Human–Computer Interaction*,
    10.1080/10447318.2026.2656818.** "Triadic Human–AI Collaboration": forty students in ten design teams
    working with generative-AI tools and human instructors over four weeks. Instructor involvement
    raised germane cognitive load; other load measures and "team workload did not change
    significantly" (abstract). Bears on Gap E. `[abs]`
11. **Sun, Islam and Wang (2025), ICIS 2025 Proceedings (no DOI; Consensus record).** Quasi-experiment
    with six small teams: shared-screen against individual-instance use of generative AI. Shared-screen
    use "supports real-time coordination"; individual use "requires more integration effort" (abstract).
    Bears on Gap E. `[abs]`
12. **Savolainen, Osma and 3 others (2026), *SSM – Population Health*, 10.1016/j.ssmph.2026.101945.**
    Three-wave panel of Finnish workers (Consensus tag n = 2,109). "frequent AI use at work was
    associated with elevated exhaustion (B = 0·05 …)" (abstract). Use volume, with no supervision
    measure: evidence that volume itself predicts exhaustion. `[abs]`
13. **Wang and Li (2026), *Behavioral Sciences*, 10.3390/bs16091587.** Longitudinal survey. AI usage "may
    also be associated with higher subsequent job burnout and lower intrinsic motivation" (abstract).
    Use volume again. `[abs]`
14. **Zhang and Wu (2026), *Academy of Management Proceedings*, 10.5465/amproc.2026.14472abstract.** A
    24-item scale of employee–generative-AI collaboration characteristics, among them "collaborative
    responsibility clarity". An instrument lead for S3. `[abs]`
15. **Ciftci (2026), *Frontiers in Artificial Intelligence and Applications*, 10.3233/faia260498.**
    Qualitative study with the AI partner cast as assistant, colleague or supervisor; cognitive load and
    need satisfaction. `[abs]`

Registry works that came back for F4: `brynjolfsson2025generative`, `vaccaro2024when`, `simkute2024`,
`seeber2020`, `dellacqua2026`, `hemmer2025complementarity`, `cui2026`, `cabrera2023improving`,
`senoner2024explainable`.

## F5 Algorithmic management, worker strain, triadic coordination

1. **Bowdler, Lahti and 3 others (2025), *Scandinavian Journal of Work, Environment & Health*,
   10.5271/sjweh.4270.** An editorial that reports a structured review of 39 studies (2022 to 2024).
   Algorithmic management systems "have spread rapidly from platform work to more traditional sectors
   such as logistics, retail, and healthcare" and tend to raise job demands while cutting job resources;
   worker involvement and transparency buffer the effect. `[abs]` The Consensus record carries the
   editorial's whole text, so the locator is the editorial's first paragraph.
2. **Kinowska and Sienkiewicz (2022), *Information Technology & People*, 10.1108/itp-02-2022-0079.**
   European organisations (Consensus tag n = 21,869). Algorithmic management practices and workplace
   well-being in conventional employers. `[abs]`
3. **Parent-Rocheleau and Parker (2021), *Human Resource Management Review*,
   10.1016/j.hrmr.2021.100838.** Algorithms as work designers; moderators are "transparency, fairness
   and human influence" (abstract). The work-design bridge from F5 to F6. `[abs]`
4. **Duggan, Gruda and Ojo (2026), *Journal of Managerial Psychology*, 10.1108/jmp-05-2025-0483.** Gig
   work: algorithmic management "does not merely add demands but fundamentally reshapes the relationship
   between job resources and strain" (abstract). `[abs]`
5. **Cram, Wiener and 2 others (2022), *Journal of Management Information Systems*,
   10.1080/07421222.2022.2063556.** Algorithmic control and Uber drivers' technostress; challenge and
   threat stressors; transparency did not offset threat stressors. `[abs]`
6. **Sharma, Mittal and Seema (2026), *Leadership & Organization Development Journal*,
   10.1108/lodj-06-2025-0424.** Systematic review of algorithmic management and worker well-being; it
   "proposes tailored interventions and policies" (abstract). `[abs]`
7. **Wang and Kunasekaran (2026), *Frontiers in Psychology*, 10.3389/fpsyg.2026.1958975.** Hotel
   employees: algorithmic scheduling, work-time control and burnout; supportive supervision weakens the
   link. A conventional firm. `[abs]`
8. **Oezdemir, Alizadeh and 2 others (2026), FAccT, 10.1145/3805689.3812344.** Interviews with frontline
   supervisors under algorithmic management: "oversight is not guaranteed by the mere presence of a
   human in the loop" (abstract). Returned under F11; it joins F5 to F10. `[abs]`
9. **Röttgen (2025), *BMC Psychology*, 10.1186/s40359-025-03680-2.** "Algorithmic management:
   psychological measurement and associations with work design and mental strain". A citing work of
   Parent-Rocheleau and Parker. `[title]`
10. **Triad through the algorithm (second Question).** The top results are the platform canon already
    held: Möhlmann and others (2021) `reg: mohlmann2021algorithmic`; Kadolkar, Kepes and Subramony (2024)
    `reg: kadolkar2025algorithmic`; Stark and Vanden Broeck (2024) `reg: starkvandenbroeck2024`;
    Griesbach and others (2019) `reg: griesbach2019`; Cameron and Rahman (2021)
    `reg: cameron2022expanding`. New: Mao and 4 others (2025), *Journal of Operations Management*,
    10.1002/joom.1354, on order assignment in meal delivery `[title]`; Kim and 5 others (2026), PACIS
    Proceedings, on automatic matching in ride-hailing (no DOI) `[title]`.

Twenty-seven registry keys came back for F5; the facet is well covered already.

## F6 Coordination and work-design theory for human–AI work

1. **Zheng, Hong, Holmström and Richter (2025), *Business Horizons*, 10.1016/j.bushor.2025.12.001,
   `reg: zhengrichter2025`.** "reconceptualizing AI as a teammate rather than a tool"; 37 empirical
   studies; five coordination breakpoints; a "Practical Coordination Playbook" across five
   organizational domains (abstract). Aimed at performance and innovation. Bears on Gap D. `[abs-OA]`
2. **Zhou and Liu (2026), *International Journal of Human–Computer Interaction*,
   10.1080/10447318.2026.2688931.** Conceptual. "AI accelerates upstream production while humans retain
   downstream verification, explanation, sign-off, and responsibility for consequences"; the framework
   "reframes AI-related strain from a technological issue to a work-systems challenge, pointing to
   responsibility allocation, user control, system visibility, and work pacing" (abstract). Possible
   killer for Gaps A and D. `[abs]`
3. **Li and Yan (2026), *Academy of Management Review*, 10.5465/amr.2024.0546.** "Hybrid cognitive
   alignment" as an emergent coordination mechanism; an AI typology that runs from "tool-like" to
   team-like forms. Coordination theory for human–AI work with no strain outcome. `[abs]`
4. **Niederberger and Pandey (2026), *Academy of Management Proceedings*,
   10.5465/amproc.2026.19570abstract.** Coordination costs in hybrid organizations as "specification,
   integration, and oversight costs" (abstract). `[abs]`
5. **Bakker, Junker and 2 others (2026), *Technology in Society*, 10.1016/j.techsoc.2026.103533.** Job
   Demands–Resources review of AI and job design; proposes "AI readiness resources". `[abs]`
6. **Feng, Afroz and Sarma (2026), ICSE Companion, 10.1145/3786581.3786934.** Developers (n = 442).
   "GenAI adoption heightens burnout by increasing job demands, while job resources and positive
   perceptions of GenAI mitigate these effects" (abstract). The abstract does not say which demands.
   `[abs]`
7. **Chuang, Chiang and Lin (2025), *International Journal of Information Management*,
   10.1016/j.ijinfomgt.2025.102887.** Job Demands–Resources model of AI's effects on work and life
   well-being. `[abs]`
8. **Hai, Long and 3 others (2025), *International Journal of Information Management*,
   10.1016/j.ijinfomgt.2025.102905.** Panel (n = 229): employee–generative-AI collaboration, work
   alienation and expediency, stronger under high digital job demands. `[abs]`
9. **Zhang, Zhang and Shan (2026), *Frontiers in Psychology*, 10.3389/fpsyg.2026.1793095.** n = 541.
   Generative-AI use, role ambiguity and self-efficacy; advises organizations "to clarify work role
   boundaries" (abstract). `[abs]`
10. **Puranam (2021), *Journal of Organization Design*, 10.1007/s41469-021-00095-2.** Human–AI decision
    making as an organization design problem; typologies of the division of labour. `[abs]`
11. **Parker, Ballard and 15 others (2025), *Australian Journal of Management*,
    10.1177/03128962251331813.** Quality work under AI through a co-evolving sociotechnical systems
    view. `[abs]`
12. **Tafvelin, Forsgren and Stenling (2026), *Journal of Applied Behavioral Science*,
    10.1177/00218863261488834.** The leader's role under AI as a work design problem: monitoring, weaker
    social connection, role overload. `[abs]`
13. **Bankins, Ocampo and 3 others (2023), *Journal of Organizational Behavior*, 10.1002/job.2735.**
    Multilevel review of AI in organizations, with recommendations that put employee well-being first.
    `[abs]`
14. **Biba and Laumer (2024), Digit 2024 Proceedings (no DOI; Consensus record).** Generative AI as a job
    demand "is not positively associated with burnout; rather, it is positively associated to
    engagement" (abstract). Evidence against a simple demand reading. `[abs]`

## F7 Managerial interventions with evidence

1. **Fang, Han and Ma (2026), *Frontiers in Psychology*, 10.3389/fpsyg.2026.1922281.** Systematic review,
   43 studies. "Assistive AI was generally associated with lower burnout or exhaustion in randomized and
   pre-post healthcare studies, whereas monitoring and algorithmic-control exposures were associated
   with greater burnout"; "Three randomized studies provided the strongest evidence for assistive
   interventions" (abstract). The functional role of the AI, not use volume, sorts the results. Bears on
   Gaps A and D. `[abs]`
2. **Wankhede and Khandelwal (2026), *Discover Artificial Intelligence*, 10.1007/s44163-026-01855-3.**
   Systematic review (36 studies from Scopus) of AI technostress and human-resource-development
   interventions: training and coaching. `[abs]`
3. **Passalacqua, Pellerin and 5 others (2025), *International Journal of Human-Computer Studies*,
   10.1016/j.ijhcs.2025.103649.** Laboratory experiment (n = 102), error detection on a simulated
   manufacturing line. Managers "should keep employees involved in decision making by adopting partial,
   confirm‑or‑override AI systems that sustain motivation and engagement" (abstract). Contrary evidence
   for the paper: here a confirming role protects psychosocial outcomes relative to full automation.
   `[abs]`
4. **Farach, Cambon and 3 others (2026), arXiv, 10.48550/arxiv.2604.08678.** Field experiment, 388
   employees at a Fortune 500 retailer. A protocol "requiring joint AI use within pairs" was "associated
   with lower document quality"; training that "reframed AI as a thought partner" was associated with
   higher quality at the top of the distribution (abstract). Outcomes are quality and beliefs, not
   strain. Contrary evidence for a shared-use lever. Preprint; the abstract states design limits.
   `[abs]`
5. **Craig, Willis and 3 others (2021), *Journal of the American Medical Informatics Association*,
   10.1093/jamia/ocaa301.** Systematic review of 81 studies of organization-directed interventions for
   physician burnout from the digital environment: "technology and workflow optimization, training, team
   expansion" (abstract). A precedent from electronic health records. `[abs]`
6. **Makridis (2026), CESifo Working Papers, 10.65864/ol5z8vj32m.** Gallup Workplace Panel, 2023 to
   Q2 2026. Frequent AI use goes with more displacement concern, less so where workers feel the
   organization cares about their well-being; the concern "co-occurs with … higher burnout" (abstract).
   Working paper. `[abs]`
7. **Yu and others (2026), *Human Resource Management Review*, 10.1016/j.hrmr.2026.101152.** "Optimizing
   AI adoption through HR practices: Systematic review and theoretical framework for improved employee
   well-being". A citing work of Klonek and Parker. `[title]`
8. **Kim and Lee (2024), *Humanities and Social Sciences Communications*, 10.1057/s41599-024-04018-w.** AI
   adoption, job stress, burnout and self-efficacy. This is the record behind FACETS reference
   problem R2. `[abs]`
9. **Högemann, Hein and 2 others (2025), *Frontiers in Artificial Intelligence*,
   10.3389/frai.2025.1728881.** Fifteen interviews with young professionals on generative-AI
   technostress. The record behind reference problem R1. `[abs]`
10. **Blažič and Štarc (2026), *Informatics*, 10.3390/informatics13080130.** Scoping review of technostress,
    trust, autonomy and well-being in knowledge work. `[abs]`
11. **Herrmann and Pfeiffer (2022), *AI & Society*, 10.1007/s00146-022-01391-5.** "Keeping the
    organization in the loop": four loops of organizational practice around AI. `[abs]`
12. **St. Aubin, Hazzard and 2 others (2026), *Computers in Human Behavior Reports*,
    10.1016/j.chbr.2026.101359.** Focus groups with twelve employees in a ChatGPT Enterprise pilot,
    read through the Job Demands–Resources lens. `[abs]`
13. **Kolbjørnsrud (2023), *California Management Review*, 10.1177/00081256231211020.** Ranked first for
    the Question on organizational practices; see the F8 table.

I found no intervention study that redesigns human–AI work and measures strain as the outcome. The three
randomized studies Fang and others count are assistive-AI trials in health care, by their abstract.
Registry works that came back: `hillebrand2025`, `anthony2023`, `noy2023`, `bastani2025generative`,
`lee2025impact`.

## F10 Mandated human oversight

1. **Faas, Kerstan and 3 others (2026), ACM IUI, 10.1145/3742413.3789100.** Four co-design workshops in
   which domain experts oversaw an AI grading system. Effective oversight "depends not only on detecting
   and correcting AI errors but also on the motivation and engagement of the oversight personnel"; the
   authors join their findings "with the SMART model of work design" into twelve design considerations
   (abstract). Work design theory applied to the oversight task, at the level of the interface. Possible
   killer for Gaps B and C. `[abs]`
2. **Gong, Bang and Lee (2026), *Journal of Medical Internet Research*, 10.2196/93618.** Meta-analysis,
   21 studies, 2,885 health professionals. The effect on workload "varies according to its specific
   application"; ambient documentation lowered NASA-TLX temporal demand and effort; the abstract says
   "the concept of verification burden requires closer examination". Bears on Gaps A and B. `[abs]`
3. **Kao (2026), SSRN, 10.2139/ssrn.7515238.** "frequent approval requests can reduce rather than
   increase meaningful control when they consume attention" (abstract); designs autonomy around risk,
   reversibility, authority and human attention. Counts the overseer's attention as a cost and offers an
   alternative. No institution in the record, so a lead only under FACETS rule 5. Bears on Gap C.
   `[abs]`
4. **Inverardi and 4 others (2026), SSRN, 10.2139/ssrn.7503818.** "Human Oversight is not use":
   separates the overseer from the operational user under AI Act Articles 14(4) and 26(2). A legal
   version of the oversight and use distinction. Preprint. `[abs]`
5. **Garousi (2026), arXiv, 10.48550/arxiv.2606.05770.** "Human Oversight and Overload: Two Hidden and
   Costly Burdens of AI-Assisted Software Engineering", built on practitioner opinion. Bears on Gaps A
   and C. Preprint. `[abs]`
6. **Passi and Singh (2026), Data & Society primer, 10.69985/vwck1626.** "The Oversight Fallacy":
   fieldwork in a computational biology laboratory; four components of effective oversight. Grey.
   `[abs]`
7. **Tsamados, Floridi and Taddeo (2024), *AI and Ethics*, 10.1007/s43681-024-00489-4.** Reviews
   supervisory control and human–machine teaming; argues control is better understood "as the product of
   collaborative agency in a multi-agent system rather than of exclusive human supervision" (abstract).
   The supervision-to-teaming move, made for control, not for strain. Bears on Gaps C and E. `[abs]`
8. **Salgado-Criado (2025), *Journal of Industrial Engineering and Management*, 10.3926/jiem.8567.**
   Oversight from an operations management view; how operational managers define oversight activities.
   `[abs]`
9. **Wang, Zhu and 3 others (2026), SSRN, 10.2139/ssrn.6745878.** Randomized field experiment on
   Alibaba's Taobao: treated workers "supervised an agentic AI system" while handling other chats.
   Outcomes are chat duration, ratings and intervention effort. No strain measure in the abstract.
   Preprint. `[abs]`
10. **Grønsund and Aanestad (2020), *Journal of Strategic Information Systems*,
    10.1016/j.jsis.2020.101614.** Human-in-the-loop work configurations: auditing and altering the
    algorithm as work. `[abs]`
11. **Xie and Cullen (2025), arXiv, 10.48550/arxiv.2512.13768.** Oversight as a "well-being capacity" to
    be built through education. Not about the overseer's strain. Preprint. `[abs]`
12. **Already held:** Sterz and others (2024) `reg: sterz2024effectiveness`; Langer and others (2024)
    `reg: langer2024effective`; Laux (2023) `reg: laux2024institutionalised`; Green (2022)
    `reg: green2022flaws`; Enqvist (2023) `reg: enqvist2023human`; Lermann Henestrosa and others (2026)
    `reg: lermannhenestrosa2026human`; Mitchell, Ghosh and Passi (2026) `reg: mitchell2026agents`;
    Turan (2026) `reg: turan2026oversight`; Zhu (2026) `reg: zhu2026designing`; Chen and others (2026)
    `reg: chen2026comparing`; Dhanorkar, Passi and Vorvoreanu (2026) `reg: dhanorkar2026`; Nagpal (2026)
    `reg: kaurnagpal2026human`.

The oversight literature in these results argues about effectiveness: error detection, automation bias,
rubber-stamping, skill loss. Only Faas and others, Kao, Garousi and Zhou and Liu treat what oversight
costs the overseer.

## F11 The worker as manager of agents

1. **Tripp (2026), SSRN, 10.2139/ssrn.6503239.** "The Supervisory Paradox: How AI Delegation Transforms
   Productive Labor into Cognitive Vigilance". A theory of "supervisory cognitive load": "delegating
   productive work to AI agents generates a qualitatively distinct form of cognitive exhaustion";
   mechanisms include "accountability without authorship" and "attention fragmentation under
   multiplicity"; boundary conditions include "a co-production/delegation spectrum that distinguishes
   collaborative human-AI work from delegated supervision" (abstract). The closest statement of the
   paper's explanation that I found. Preprint, theoretical. Semantic Scholar does not index it; Crossref
   lists 79 references and one citation. Possible killer for Gap A. `[abs]`
2. **Fan, Liu and 2 others (2026), CHI, 10.1145/3772318.3791176.** "When Help Hurts: Verification Load
   and Fatigue with AI Coding Assistants". N = 60, three Python tasks, one model, three interface modes
   and a no-AI control. AI "reduced workload by − 18.2 TLX points"; a "verification‑load index …
   partially mediates rising stress/fatigue across tasks" (abstract). It measures verification load and
   strain together. Possible killer for Gap A. `[abs]`
3. **Narayanan and Feigh (2026), *International Journal of Human–Computer Interaction*,
   10.1080/10447318.2026.2618568.** Mixed methods (N = 80) on "how humans supervise multiple AI
   teammates". "Dependencies also led to heightened workload, which was not mitigated by the level of
   information abstraction" (abstract). `[abs]`
4. **Ho and Yeung (2026), *California Management Review*, 10.1177/00081256261470827.** Every knowledge
   worker as "task architect" and "AI agent orchestrator"; "Workers who augment themselves with AI
   agents produce more and earn more" (abstract). No cost in strain in the abstract. See F8. `[abs-OA]`
5. **Sarkar (2025), SSRN, 10.2139/ssrn.5713646.** Cursor platform data. "agents shift worker effort from
   implementation to supervision, which especially benefits verifiable work and expert workers"
   (abstract). Productivity only. Preprint. `[abs]`
6. **Dhanorkar, Passi and Vorvoreanu (2026), FAccT, 10.1145/3805689.3812402, `reg: dhanorkar2026`.**
   Interviews on the oversight work developers do with software agents, its challenges and heuristics.
   `[abs]`
7. **Park, Arvi and 4 others (2026), arXiv, 10.48550/arxiv.2609.24234, `reg: park2026`.** A framework
   for supervising coding agents: developers concentrate effort in planning, delegate "supervisory work
   to other agents", and turn guidance into reusable assets (abstract). `[abs]`
8. **Goodrich, Shields and Adams (2026), *AI Magazine*, 10.1002/aaai.70086.** "a call to shift from
   optimizing human–robot ratios to designing organizations with justified attention flows" (abstract).
   The span-of-control question, from robotics. `[abs]`
9. **Bartolucci and Vivo (2026), SSRN, 10.2139/ssrn.6832998.** Queueing model: "under congestion,
   reviewers rationally raise the risk threshold for checking AI outputs"; deployment should be judged
   by "the robustness of human oversight under load" (abstract). Preprint. `[abs]`
10. **Cossatin, Ferrero and 2 others (2026), *Information Processing & Management*,
    10.1016/j.ipm.2026.104681.** Experiment (n = 230) on agentic AI, trust and workload in productivity
    applications; favours "user-controllable Agentic AI architectures" (abstract). `[abs]`
11. **Ju and Aral (2025), SSRN, 10.2139/ssrn.5187466.** Field experiments on human–AI teams (Consensus
    tag n = 2,234): productivity, communication and delegation. No strain in the abstract. Preprint.
    `[abs]`
12. **Li (2026), Zenodo, 10.5281/zenodo.20552474.** Autoethnography of "supervisory labour" in managing
    AI agents. One case, no institution named: a lead only. `[abs]`
13. **Sarkar and Mohapatra (2026), SSRN, 10.2139/ssrn.6762245.** "Leading Human-Agent Teams: The
    ORCHESTRA Framework for Accountable AI Work". Conceptual preprint. `[abs]`
14. **Johnston, Holtz and 4 others (2026), arXiv, 10.48550/arxiv.2606.26959.** Codex usage data on the
    shift to agentic work. The research behind the HBR piece of 3 December 2026 in the F8 table.
    `[abs]`
15. **Afiouni and Pinsonneault (2026), *Journal of the Association for Information Systems*,
    10.17705/1jais.00971.** A "Human-in-Control" model of delegation to AI built on personal control
    theory. `[abs]`

Among studies of workers managing agents, those that measure productivity (Ho and Yeung, Sarkar, Ju and
Aral, Johnston and others) report no strain in their abstracts, and those that measure load (Fan and
others, Narayanan and Feigh) are laboratory studies. FACETS weak claim W10 stands as written.

---

## F8 Venue scan: has a target venue already printed the argument?

**Verdict: no, not the whole argument; four parts of it are in print, each in a different piece.** I
found no piece in *California Management Review*, *MIT Sloan Management Review*, *Harvard Business
Review* or *Business Horizons*, 2023 to 2026, that says supervision and not use drives the strain, that
the remedy is to organize human–AI work as coordination, and that gives managers levers for it. The
parts in print:

1. **Supervision named as a source of strain.** HBR, Bedard and others (5 March 2026), already the
   paper's anchor (`bedard2026`). Its landing page defines brain fry as "mental fatigue from excessive
   use or oversight of AI tools", says firms push employees "to build and oversee complex teams of
   agents", and points to "manager, team, and organizational practices". The construct joins use and
   oversight. The HBR management tip drawn from it (9 March 2026) says "As employees juggle multiple AI
   tools and oversee streams of outputs, their attention becomes overloaded" and offers five practices.
   This is the nearest prior statement, and the lab holds its full text.
2. **Review as a role, indicted for reasons other than strain.** HBR, Choudary, *The "Human-in-the-Loop"
   Fallacy* (2 November 2026): reviewing AI output "creates a shrinking role for human workers", and
   leaders should redesign the organization. CMR Insights: "The Algorithmic Middle Manager" (January
   2026), "Blind Overseers" (October 2026), "Optimizing AI Value" (March 2026). *Business Horizons*:
   van Esch, Cui and Nirjar (November 2026) on oversight that changes nothing.
3. **Burnout from AI with levers for managers,** by another mechanism. HBR, Ranganathan and Ye (9
   February 2026): intensification, answered by an "AI practice". CMR Insights, "The Burnout Tax on AI
   Productivity Gains" (1 December 2026): expectation creep, answered by workflow redesign and an AI
   Workload Impact Review. This piece is seventeen days old and sits in the target venue's web channel.
4. **A coordination playbook,** for performance: *Business Horizons*, Zheng and others (2025).

None of the 118 CMR and 103 MIT SMR journal records makes the argument, by title and abstract (Table 1).

**The opposite position is in the target journal.** Ho and Yeung (CMR, 2026) present the orchestrating
worker as more productive and better paid, with no cost in strain in the abstract. HBR adds the "agent
manager" role (Srinivasan and Wei, February 2026) and a warning against the teammate framing (Kropp and
others, May 2026; Niederhoffer and others, October 2026).

**Limits of this verdict.** HBR article bodies are paywalled and unread; I judged them from landing-page
summaries. MIT SMR's web pieces are unread (robots.txt); eight are listed at the end for a browser
check, and "The AI Governance Paradox" is the one most likely to matter. HBR and MIT SMR web coverage
rests on twelve site searches, not on a full listing.

### Table 1. Journal records, 2023 to 2026 (OpenAlex listings; content from the record's abstract)

All 118 CMR and 103 MIT SMR records and the 74 AI-screened *Business Horizons* records are in
`S2B.jsonl` with source `openalex_venue`. These are the ones that bear on the argument.

| Venue | Date | Title | Author(s) | DOI | Content, from the abstract | Already makes the argument? |
|---|---|---|---|---|---|---|
| CMR | 2026-08-20 | Principal Workers: Orchestrating AI Agents Improves Productivity | Teck-Hua Ho; Catherine Yeung | 10.1177/00081256261470827 | "we propose a principal worker model where each knowledge worker is both a task architect and an AI agent orchestrator"; organizations "must implement policy changes on how they develop workers and incentivize them to use AI effectively". | No. The opposite posture: orchestration pays; no strain in the abstract |
| CMR | 2023-11-30 | Designing the Intelligent Organization: Six Principles for Human-AI Collaboration | Vegard Kolbjørnsrud | 10.1177/00081256231211020 | Six principles: addition, relevance, substitution, diversity, collaboration, explanation. | No. Design principles for organizational intelligence, not strain |
| CMR | 2026-09-18 | Realizing Agentic AI Value: A Systems Approach to Autonomy and Risk | Alex Reppel; Stefanie Beninger; Henry Robben; Onur Eken | 10.1177/00081256261486300 | An "Agentic AI Approach Matrix" for the level of autonomy given to agent systems. | No |
| CMR | 2026-05-11 | The Human Side of Generative Artificial Intelligence in Business Model Innovation | Norman Azabagic; Gerda Gemser; Edward Giesen | 10.1177/00081256261445458 | Interviews, focus groups and diaries with strategy consultants on how professionals engage with GenAI. | No |
| CMR | 2026-05-06 | Identifying and Overcoming Challenges in Intelligent Process Automation | Damian Kedziora; Dominik Siemon; Joanna Kedziora | 10.1177/00081256261434509 | Challenges of intelligent process automation in services. | No |
| CMR | 2026-07-20 | Analytical Abundance: Why AI Makes Strategy Harder | Marc G. Baaij | 10.1177/00081256261470443 | More analysis supports more credible futures and makes strategic choice harder. | No |
| CMR | 2023-09-19 | Organizational Implementation of AI: Craft and Mechanical Work | Konstantin Hopf; Oliver Müller; Arisa Shollo; Tiemo Thiess | 10.1177/00081256231197445 | Why AI projects stall after the pilot. | No |
| CMR | 2023-08-30 | Getting AI Implementation Right: Insights from a Global Survey | Rebecka C. Ångström; Michael Björn; Linus Dahlander; Magnus Mähring; Martin W. Wallin | 10.1177/00081256231190430 | Survey of 2,525 decision-makers and 16 interviews on implementation. | No |
| CMR | 2023-05-06 | Orchestrating Human-Machine Designer Ensembles during Product Innovation | Jan Recker; Frederik von Briel; Youngjin Yoo; Varun Nagaraj; Mickey McManus | 10.1177/00081256231170028 | Guidance on combining human and machine designers. | No |
| MIT SMR | 2024-12-10 | Design Work to Prevent Burnout | Sharon Parker; Caroline Knight | 10.63383/nzhr5052 | "Fix-the-worker strategies do little to resolve stress caused by long hours and unreasonable workloads"; redesign the work. Not about AI. | Partly. The work-design lever against burnout, without AI |
| MIT SMR | 2026-08-05 | Stop Prompting AI. Start Directing It | Jennifer Sloan; Vern Glaser | 10.63383/pvzt4379 | Executives define the context, capabilities and orientation of agents. | No. Prescribes the directing posture |
| MIT SMR | 2026-07-08 | GenAI Success Metrics: Look Beyond Reduced Workload | Vishal Shah; Andrenna Gibson; Tanika Teagle | 10.63383/dfks6287 | At one college, GenAI "didn't magically free up people's time"; gains differed by role. | No |
| MIT SMR | 2026-04-09 | Rethink Responsibility in the Age of AI | François-Xavier de Vaujany; Aurélie Leclercq-Vandelannoitte | 10.63383/aomf5898 | "narrative responsibility" in place of finding a single culprit. | No (Gap C material) |
| MIT SMR | 2026-02-03 | Validating LLM Output? Prepare to Be 'Persuasion Bombed' | Steven Randazzo; Akshita Joshi; Kate Kellogg; Hila Lifshitz; Karim Lakhani | 10.63383/dbet9049 | The model answered consultants' validation attempts with persuasion. | No. A cost of checking, for accuracy, not strain |
| MIT SMR | 2025-11-18 | The Emerging Agentic Enterprise: How Leaders Must Navigate a New Age of AI | Sam Ransbotham; David Kiron; Shervin Khodabandeh; Sesh Iyer; Amartya Das | 10.63383/jaxe2583 | MIT SMR and BCG report; four tensions of agentic AI. | No |
| MIT SMR | 2025-08-18 | The Hidden Costs of Coding With Generative AI | Edward Anderson; Geoffrey Parker; Burcu Tan | 10.63383/hadw7619 | Technical debt from AI-generated code. | No |
| MIT SMR | 2025-07-30 | AI Can Improve How Humans and Robots Work | Benedict Ma; Maria Saenz | 10.63383/dafd5096 | Four human–robot collaboration scenarios in warehouses. | No |
| MIT SMR | 2026-07-09 | The Hidden Cost of AI-Assisted Creativity | Léonard Boussioux; Anil Doshi; Oliver Hauser; Kartik Hosanagar | 10.63383/sxit9497 | AI lowers the diversity of ideas across groups. | No |
| MIT SMR | 2026-04-20 | How AI Helps the Best and Hurts the Rest | Nicholas Otis; Rowan Clarke; Solène Delecourt; David Holtz; Rembrand Koning | 10.63383/uflh4491 | Field experiment with small business owners in Kenya. | No |
| MIT SMR | 2026-06-02 | Scaling AI With Adaptive Governance | Gianvito Lanzolla; Margherita Pagani; Christopher Tucci | 10.63383/lvmh6418 | Adaptive governance for scaled AI. | No |
| Business Horizons | 2025-12 | The agentic shift: Making human-AI coordination work by addressing two critical junctures | Jingyu Zheng; Yvonne Hong; Jonny Holmström; Alexander Richter | 10.1016/j.bushor.2025.12.001 | AI "as a teammate rather than a tool"; five coordination breakpoints; "Practical Coordination Playbook". `reg: zhengrichter2025` | Partly. Coordination and levers, aimed at performance and innovation, not strain |
| Business Horizons | 2026-11 | When the gate is a rubber stamp: How to tell whether human oversight changes AI decisions | Patrick van Esch; Yuanyuan Cui; Abhishek Nirjar | 10.1016/j.bushor.2026.11.003 | Firms route decisions to a named human; few check "whether the human changes anything"; control presence against control contribution; a five-step audit for managers and "four countermeasures from high-consequence doctrine". | Partly. Indicts ceremonial oversight; no strain (Gap C material) |
| Business Horizons | 2026-11 | When accountability outruns control: Governing agentic AI | Gi-Do Kooa; Byeongsu Koo; Myoungsug Chung | 10.1016/j.bushor.2026.11.002 | No abstract in the record. | Not assessed (title only) |
| Business Horizons | 2026-09 | Managerial altitude: Where should humans stand when AI agents manage AI agents? | Hong Yan; Zongquan Sun; Siyu Liu | 10.1016/j.bushor.2026.09.001 | No abstract in the record. | Not assessed (title only); read for F11 |
| Business Horizons | 2026-06 | Managing the dual challenge of AI adoption: An integrative framework for employee and customer success | Koen Pauwels; Claire Mahon; Jin Kim; David De Cremer | 10.1016/j.bushor.2026.06.010 | No abstract in the record. | Not assessed (title only) |
| Business Horizons | 2025-07-02 | Beyond AI automation: Redesigning organizations for human-AI synergy | Vlad Krotov | 10.1016/j.bushor.2025.06.007 | No abstract in the record. | Not assessed (title only) |
| Business Horizons | 2026-03 | From agentic AI to AI-orchestrated organizations: Understanding the next surge in AI | Patrick van Esch | 10.1016/j.bushor.2026.03.003 | Agentic AI's impact is "constrained by existing coordination structures and governance". `reg: vanesch2026` | No |
| Business Horizons | 2025-07-02 | AI meets IA: A typology of GenAI-supported work through individual ambidexterity | Nikolina Dragičević Rogge; Amadeja Lamovšek; Saša Batistič | 10.1016/j.bushor.2025.06.006 | A typology of GenAI-supported work for managers. | No |
| Business Horizons | 2024-04-06 | Managing a ChatGPT-empowered workforce: Understanding its affordances and side effects | Jana Retkowsky; Ella Hafermalz; Marleen Huysman | 10.1016/j.bushor.2024.04.009 | Employees use the tool as a private assistant; managers cannot see its effects. | No |
| Business Horizons | 2024-03-29 | The role of digital leaders' emotional intelligence in mitigating employee technostress | Titiana Ertiö; Taina Eriksson; Wendy Rowan; Stephen McCarthy | 10.1016/j.bushor.2024.03.004 | Leaders' emotional intelligence against technostress from digital transformation. | No. A leader lever for technostress in general, not AI supervision |
| Business Horizons | 2025-02-06 | Your synthetic teammate: Enriching new product development with generative AI | Maya Kumar; Stefanie Beninger; Alex Reppel; Julie Stanton; Dieter Vlaminck; Forrest Watson | 10.1016/j.bushor.2025.02.008 | A "synthetic teammate" framing for GenAI in product development. | No. Teammate framing for performance |

No CMR journal title from 2023 to 2026 contains burnout, oversight or supervision. The OpenAlex record
for Reppel and others carries an open-access link to an unrelated file; I dropped it.

Notes on Table 1. Authors are the bylines in the Crossref record, which I fetched for all 31 rows. The
Crossref record for Ransbotham and others (2025) lists no authors, so that byline is from the OpenAlex
record. OpenAlex's author profiles differ from three bylines in ways that
matter for citing: it shows Norman Azabagic as "Nermin Azabagic", Hong Yan as "Yan Hong", and it omits
Byeongsu Koo from Kooa, Koo and Chung. Dates are OpenAlex publication dates, except Recker and others
(Crossref online date) and *Business Horizons* rows given as year and month only. Crossref's issue
dates are later for four *Business Horizons* articles that OpenAlex dates by first appearance: Kumar
and others (issue January 2026), Dragičević Rogge and others and Krotov (July 2026), Retkowsky and
others (September 2024), Ertiö and others (July 2024).

### Table 2. Web pieces and landing pages (hbr.org, cmr.berkeley.edu, sloanreview.mit.edu), accessed 2026-12-18

The "Read" column says how far I got. Content for a page "via WebFetch" is a model's summary of the
public page; content for an HBR "landing page" is the page's own summary. All are grey or web tier
except the two CMR journal pages.

| Venue | Date | Title | Author(s) | URL | Read | Content | Already makes the argument? |
|---|---|---|---|---|---|---|---|
| CMR (journal page) | 2026-08-20 | Principal Workers: Orchestrating AI Agents Improves Productivity | Teck-Hua Ho; Catherine W. M. Yeung | https://cmr.berkeley.edu/2026/08/69-2-principal-workers-orchestrating-ai-agents-improves-productivity/ | page, via WebFetch | Abstract page (OnlineFirst): principal-worker model; the worker as task architect and agent orchestrator; augmented workers "produce more and earn more". No strain on the page. Full text not read (SAGE returned 403). | No: argues the orchestrating posture pays; no cost in strain visible in the abstract |
| CMR (journal page) | 2024-02-01 | Designing the Intelligent Organization: Six Principles for Human-AI Collaboration | Vegard Kolbjørnsrud | https://cmr.berkeley.edu/2024/02/66-2-designing-the-intelligent-organization-six-principles-for-human-ai-collaboration/ | page, via WebFetch | Abstract page: six principles (addition, relevance, substitution, diversity, collaboration, explanation). No strain or oversight on the page. Full text not read. | No: design principles for performance and adaptation, not strain |
| CMR Insights | 2026-12-11 | The Jevons Paradox of AI: Why Cheaper Intelligence Will Expand Knowledge Work | Eldar Maksymov | https://cmr.berkeley.edu/2026/12/the-jevons-paradox-of-ai-why-cheaper-intelligence-will-expand-knowledge-work/ | page, via WebFetch | Cheaper intelligence expands work; "Unmanaged, that expansion becomes burnout."; proposes an ask-generate-verify redesign. | Partly: burnout from expansion, with a work-redesign lever; not supervision versus use |
| CMR Insights | 2026-12-11 | Performance in the Era of Abundant Capability | Todd Warner; James Fulton | https://cmr.berkeley.edu/2026/12/performance-in-the-era-of-abundant-capability/ | page, via WebFetch | Performance management when capability is abundant. No strain argument. | No |
| CMR Insights | 2026-12-01 | The Burnout Tax on AI Productivity Gains | Yeeun Choi; David Kenin; John Jamison | https://cmr.berkeley.edu/2026/12/the-burnout-tax-on-ai-productivity-gains/ | page, via WebFetch | Burnout follows AI adoption through expectation creep and added workload; proposes workflow redesign, an AI Workload Impact Review, psychological safety, protected learning time, well-being monitoring. No original data. | Partly: burnout plus manager levers in the target venue; mechanism is expectation creep, not oversight; not framed as coordination |
| CMR Insights | 2026-11-29 | The Autonomy Calculus: Building Discipline in Delegating Authority to AI Agents | Koteswara Ivaturi | https://cmr.berkeley.edu/2026/11/the-autonomy-calculus-building-discipline-in-delegating-authority-to-ai-agents/ | page, via WebFetch | Rules for how much authority to delegate to agents. No strain. | No |
| CMR Insights | 2026-11-29 | How Gen AI is Rewriting Corporate Risk (And Exposing a Blind Spot) | Tiantian Gu; Nada Sanders; Anand Venkateswaran; Jiayang (Kayla) Liu | https://cmr.berkeley.edu/2026/11/how-gen-ai-is-rewriting-corporate-risk-and-exposing-a-blind-spot/ | page, via WebFetch | Firms disclose AI risk but not whether reviewers can catch AI errors; check that each reviewer has training, information, authority and time. No strain. | No (Gap C material: reviewer capacity, not reviewer strain) |
| CMR Insights | 2026-11-12 | Your AI Productivity Gains May Be Hiding a Capability Gap | Christoph Trattner | https://cmr.berkeley.edu/2026/11/your-ai-productivity-gains-may-be-hiding-a-capability-gap/ | page, via WebFetch | Productivity gains can mask a capability gap. No strain argument. | No |
| CMR Insights | 2026-10-28 | Synthetic Competence: When AI-Assisted Performance Outruns Human Capability | Lyndon Cerejo | https://cmr.berkeley.edu/2026/10/synthetic-competence-when-ai-assisted-performance-outruns-human-capability/ | page, via WebFetch | Capability erosion behind AI-assisted performance. No strain. | No |
| CMR Insights | 2026-10-21 | Blind Overseers: AI and the Erosion of Judgment | Matthew Grimes; Dev Jennings; Robert N. Eberhart; Jennifer S. Mueller; Yen-Ting (Daniel) Lin | https://cmr.berkeley.edu/2026/10/blind-overseers-ai-and-the-erosion-of-judgment/ | page, via WebFetch | Names an "entrepreneurial oversight gap" between authority to approve AI work and ability to check it; evaluative vs generative judgment; "cognitive debt". Strain only in passing. | No: oversight as a capability problem, not a strain problem |
| CMR Insights | 2026-10-12 | Governing AI Through Human-AI Symbiosis | Mohammad Hossein Jarrahi; Paavo Ritala; Maysam Akbarin | https://cmr.berkeley.edu/2026/10/governing-ai-through-human-ai-symbiosis/ | page, via WebFetch | Human review can become "ceremonial"; proposes symbiotic governance. No strain. | No (relevant to Gap C) |
| CMR Insights | 2026-10-02 | Why AI Training Is Driving Adoption but Not Sustainable Productivity | Hitoshi Nishimura; Daniel Jolles; Grace Lordan; Fintan Canavan | https://cmr.berkeley.edu/2026/10/why-ai-training-is-driving-adoption-but-not-sustainable-productivity/ | page, via WebFetch | Own surveys (more than 3,000 respondents; follow-up 859): training raises adoption but work intensifies; AI "can also generate additional review, coordination, and decision-making work"; lists manager practices. | Partly: names review work as added load and gives levers; does not separate supervision from use |
| CMR Insights | 2026-09-23 | Return on Delegation: Why Agentic AI Breaks Traditional ROI Logic | Mika Ruokonen; Paavo Ritala | https://cmr.berkeley.edu/2026/09/return-on-delegation-why-agentic-ai-breaks-traditional-roi-logic/ | page, via WebFetch | Measuring the return on delegating to agents. No strain. | No |
| CMR Insights | 2026-09-11 | Understanding Human Behavior Is Key to Managing AI Agents Well | Ariella Kristal; Michael Hallsworth | https://cmr.berkeley.edu/2026/09/understanding-human-behavior-is-key-to-managing-ai-agents-well/ | page, via WebFetch | People-management skills transfer to managing AI agents. No strain. | No |
| CMR Insights | 2026-09-06 | When Governance Can't See Inside: Generative AI and the Evidence Paradox | Tali Bray; Azish Filabi | https://cmr.berkeley.edu/2026/09/when-governance-cant-see-inside-generative-ai-and-the-evidence-paradox/ | page, via WebFetch | Human-in-the-loop review is among the most common controls for opaque generative AI. No strain. | No (Gap C material: prescribes review) |
| CMR Insights | 2026-08-31 | From AI Assistant to Executive Partner: The Next Executive Phase of Human–AI Leadership | Ajay Kumar; Randy Bean | https://cmr.berkeley.edu/2026/08/from-ai-assistant-to-executive-partner-the-next-executive-phase-of-human-ai-leadership/ | page, via WebFetch | Decision rights and oversight points for agentic AI. No strain. | No |
| CMR Insights | 2026-08-24 | When AI Thinks with You: Governing the Strategic Reasoning of the Firm | Sheng-Tun Li | https://cmr.berkeley.edu/2026/08/when-ai-thinks-with-you-governing-the-strategic-reasoning-of-the-firm/ | page, via WebFetch | Control of platforms that hold strategic reasoning. Off topic. | No (off topic) |
| CMR Insights | 2026-08-20 | The Coasean Fragility of Agentic Productivity: Shadow AI, Internal Power, and the New Boundaries of the Firm | Thierry Warin | https://cmr.berkeley.edu/2026/08/the-coasean-fragility-of-agentic-productivity-shadow-ai-internal-power-and-the-new-boundaries-of-the-firm/ | page, via WebFetch | Employee-led agent adoption concentrates know-how in a few employees; govern agentic workflows as firm assets. No strain. | No |
| CMR Insights | 2026-07-21 | Who Gets Blamed When Your AI Agent Fails? The Moral Crumple Zone Problem in Hybrid Companies | Harsh Doshi | https://cmr.berkeley.edu/2026/07/who-gets-blamed-when-your-ai-agent-fails-the-moral-crumple-zone-problem-in-hybrid-companies/ | page, via WebFetch | Blame lands on the nearest human; proposes organizational accountability levers. No strain. | No (relevant to Gap C: cost to the overseer is blame, not strain) |
| CMR Insights | 2026-07-06 | AI Cuts Costs, Until It Doesn't: Why Accountability Still Belongs to Senior Leadership | Chee Hae Chung; Brian R. Spisak | https://cmr.berkeley.edu/2026/07/ai-cuts-costs-until-it-doesn-t-why-accountability-still-belongs-to-senior-leadership/ | page, via WebFetch | Accountability moves up; require human verification and override. No strain. | No |
| CMR Insights | 2026-04-24 | How AI Governance Defaults Shape Organizational Learning | Stijn Viaene | https://cmr.berkeley.edu/2026/04/how-ai-governance-defaults-shape-organizational-learning/ | page, via WebFetch | Approval-first versus enablement-first governance. No strain. | No |
| CMR Insights | 2026-04-17 | AI in M&A: Why Faster Deals Mean More Pressure on Senior Judgment | Killian McCarthy | https://cmr.berkeley.edu/2026/04/ai-in-m-a-why-faster-deals-mean-more-pressure-on-senior-judgment/ | page, via WebFetch | AI compresses analysis and loads senior judgment; add deliberate pauses, redesign staffing. Strain on leadership bandwidth, not from oversight. | No |
| CMR Insights | 2026-03-26 | Optimizing AI Value: What Managers Must Do Differently | Kaarthikeyan Subramaniam; J. Mark Munoz | https://cmr.berkeley.edu/2026/03/optimizing-ai-value-what-managers-must-do-differently/ | page, via WebFetch | Reviews of AI output turn into routine approvals; shift managers from approving outputs to setting goals, constraints and guardrails. No strain. | No: moves away from output review, for value and oversight quality (Gap C material) |
| CMR Insights | 2026-03-20 | Governing the Agentic Enterprise: A New Operating Model for Autonomous AI at Scale | Sandeep Saini | https://cmr.berkeley.edu/2026/03/governing-the-agentic-enterprise-a-new-operating-model-for-autonomous-ai-at-scale/ | page, via WebFetch | Operating model with human-on-the-loop governance. No strain. | No |
| CMR Insights | 2026-03-10 | The Hidden Costs of Outsourcing Judgment to AI Suppliers | Shefali Patil; Tinglong Dai; Christopher G. Myers | https://cmr.berkeley.edu/2026/03/the-hidden-costs-of-outsourcing-judgment-to-ai-suppliers/ | page, via WebFetch | Dependence on AI vendors; mentions clinicians' alert fatigue. Strain tied to alert volume. | No |
| CMR Insights | 2026-02-27 | When AI Joins the Product Team, Will Leadership Still Drive Innovation? | Shivam Srivastava | https://cmr.berkeley.edu/2026/02/when-ai-joins-the-product-team-will-leadership-still-drives-innovation/ | page, via WebFetch | Leaders stay accountable; embed human review. No strain. | No |
| CMR Insights | 2026-02-22 | The Importance of Human Capital When Collaborating With AI | Benjamin Knight; Dmitry Mitrofanov; Serguei Netessine | https://cmr.berkeley.edu/2026/02/the-importance-of-human-capital-when-collaborating-with-ai/ | page, via WebFetch | Instacart A/B field experiment with more than 6,000 gig workers on human capital and AI collaboration. No strain. | No |
| CMR Insights | 2026-01-26 | AI Productivity Blind Spot | Hamilton Mann | https://cmr.berkeley.edu/2026/01/ai-productivity-blind-spot/ | page, via WebFetch | Cites Upwork 2024 (77% heavier workloads, 71% burnout, 39% more time reviewing AI content); recommends human-in-the-loop review gates. | No: reports review time and burnout side by side, then prescribes more review |
| CMR Insights | 2026-01-21 | Upskilling to Accountability: Rethinking AI Adoption Through Resilience | Alexander D. Hilton | https://cmr.berkeley.edu/2026/01/upskilling-to-accountability-rethinking-ai-adoption-through-resilience/ | page, via WebFetch | Accountability framing for AI adoption. No strain argument. | No |
| CMR Insights | 2026-01-06 | The Algorithmic Middle Manager: Are We Building Managers or Checkers for Corporate America? | Ravi Kalluri | https://cmr.berkeley.edu/2026/01/the-algorithmic-middle-manager-are-we-building-managers-or-checkers-for-corporate-america/ | page, via WebFetch | Supervisors become "checkers" of algorithmic output with accountability and little authority; the harm named is the skill pipeline; five strategies. | No: checking role indicted for skill loss, not strain |
| CMR Insights | 2025-12-22 | Framing the Human–AI Fit: Matching Collaboration Strategies to Hybrid Problems | Adrian Wolfberg | https://cmr.berkeley.edu/2025/12/framing-the-human-ai-fit-matching-collaboration-strategies-to-hybrid-problems/ | page, via WebFetch | Four modes: Automated Execution, Machine-Augmented Decision-Making, Human-in-the-Loop Collaboration, Expert Judgment. No strain. | No |
| CMR Insights | 2025-12-22 | The Illusion of Easy AI | Piyush Shah | https://cmr.berkeley.edu/2025/12/the-illusion-of-easy-ai/ | page, via WebFetch | Fluent interfaces hide the validation and review work AI requires. No strain. | No |
| CMR Insights | 2025-12-09 | Two Different Brains at Work: The Two Workplace Feelings Organizations Keep Confusing and Why It Matters | Aichia Chuang; Yu-Ping Chen; Tsung-Ren Huang; Hsu-Min Lee | https://cmr.berkeley.edu/2025/12/two-different-brains-at-work-the-two-workplace-feelings-organizations-keep-confusing-and-why-it-matters/ | page, via WebFetch | Job satisfaction versus fit. Not about AI. | No (off topic) |
| CMR Insights | 2025-11-26 | The Responsible Use of AI in Organizations: A Psychological Approach | Anindo Bhattacharjee; Graham Ward; Raul Villamarin Rodriguez | https://cmr.berkeley.edu/2025/11/the-responsible-use-of-ai-in-organizations-a-psychological-approach/ | page, via WebFetch | 4C framework; position AI as collaborator, not substitute. No strain. | No |
| CMR Insights | 2025-10-27 | The Burnout Society 2.0: Managing Employee Energy in an Always-On Digital World | Farheen Fathima Shaik | https://cmr.berkeley.edu/2025/10/the-burnout-society-2-0-managing-employee-energy-in-an-always-on-digital-world/ | page, via WebFetch | Digital-era burnout and "algorithmic intensification"; Energy Equity Framework. Does not separate oversight from use. | No |
| CMR Insights | 2025-10-22 | The Non-Human Enterprise: How AI Agents Reshape Organizations | Oliver Gassmann; Joakim Wincent | https://cmr.berkeley.edu/2025/10/the-non-human-enterprise-how-ai-agents-reshape-organizations/ | page, via WebFetch | Agentic enterprises; coordinate agents with human teams; human override. No strain. | No |
| CMR Insights | 2025-10-16 | Seven Myths about AI and Productivity: What the Evidence Really Says | Dritjon Gruda; Brad Aeon | https://cmr.berkeley.edu/2025/10/seven-myths-about-ai-and-productivity-what-the-evidence-really-says/ | page, via WebFetch | A "Stress Paradox" section names "the mental burden of managing AI interactions". No separation of oversight from use. | No |
| CMR Insights | 2025-10-09 | Designing a Fluid Organization of Humans and AI Agents | Herman Vantrappen | https://cmr.berkeley.edu/2025/10/designing-a-fluid-organization-of-humans-and-ai-agents/ | page, via WebFetch | Organization design for mixed human and AI-agent work; "Human agents remain accountable for the agency of AI agents." No strain. | No |
| CMR Insights | 2025-09-25 | The Silo Effect in the AI Age | Piyush Shah; Thomas J. Kull; Daniel J. Finkenstadt | https://cmr.berkeley.edu/2025/09/the-silo-effect-in-the-ai-age/ | page, via WebFetch | AI can replace, augment or lighten cross-functional coordination roles and routines. No strain, no oversight. | No (coordination levers, aimed at silos) |
| CMR Insights | 2025-08-15 | Adoption of AI and Agentic Systems: Value, Challenges, and Pathways | Ankit Chopra | https://cmr.berkeley.edu/2025/08/adoption-of-ai-and-agentic-systems-value-challenges-and-pathways/ | page, via WebFetch | Adoption challenges and pathways; brief mention of human oversight of multi-agent systems. No strain. | No |
| CMR Insights | 2025-07-24 | Rethinking AI Agents: A Principal-Agent Perspective | Mohammad Hossein Jarrahi; Paavo Ritala | https://cmr.berkeley.edu/2025/07/rethinking-ai-agents-a-principal-agent-perspective/ | page, via WebFetch | Principal-agent framing: set delegation boundaries, schedule reviews of agent decisions, dashboards, say when humans stay in the loop. No strain. | No: prescribes monitoring; overseer cost not counted (Gap C material) |
| CMR Insights | 2025-07-17 | AI Automation and Augmentation: A Roadmap for Executives | Jaime Oliver Huidobro; Roberto García-Castro; J. Mark Munoz | https://cmr.berkeley.edu/2025/07/ai-automation-and-augmentation-a-roadmap-for-executives/ | page, via WebFetch | Two-dimensional model for automating versus augmenting tasks. No strain. | No |
| CMR Insights | 2025-04-01 | From Coase to AI Agents: Why the Economics of the Firm Still Matters in the Age of Automation | Thierry Warin | https://cmr.berkeley.edu/2025/04/from-coase-to-ai-agents-why-the-economics-of-the-firm-still-matters-in-the-age-of-automation/ | page, via WebFetch | Proliferating employee-built agents can fragment the firm. No strain. | No |
| CMR Insights | 2025-02-04 | AI-Driven Does Not Equal Knowledge-Driven Workers | Hamilton Mann | https://cmr.berkeley.edu/2025/02/ai-driven-does-not-equal-knowledge-driven-workers/ | page, via WebFetch | "Manual" tasks are knowledge tasks; humans still review and finalize AI work. No strain. | No |
| CMR Insights | 2024-10-30 | How AI Can Make Us More Human, Not Less | Vijay Govindarajan; Eric Solomon; Anup Srivastava | https://cmr.berkeley.edu/2024/10/how-ai-can-make-us-more-human-not-less/ | page, via WebFetch | Centre human capabilities in AI adoption. No strain. | No |
| CMR Insights | 2024-06-03 | AI, Employees, and Trust: How the Nordic Model Can Help Future-Proof Organizations | Andrew Packer | https://cmr.berkeley.edu/2024/06/ai-employees-and-trust-how-the-nordic-model-can-help-future-proof-organizations/ | page, via WebFetch | Employer-employee trust and worker involvement in AI decisions. No strain. | No |
| CMR Insights | 2024-03-05 | How to Build an AI-Prepared Workforce | Brian R. Spisak | https://cmr.berkeley.edu/2024/03/how-to-build-an-ai-prepared-workforce/ | page, via WebFetch | AI literacy and people-centric governance. No strain. | No |
| HBR | 2026-12-03 | Research: How Companies Are Organizing Work Around Agents | Drew Johnston; David Holtz; Alex Martin Richmond; Christopher Ong; Prasanna Tambe; Harrison Satcher; Aaron "Ronnie" Chatterji | https://hbr.org/2026/12/research-how-companies-are-organizing-work-around-agents | landing page; body paywalled | Summary: Codex usage research plus company cases; adoption depends on system access, experimentation and changes to team coordination; five priorities for managers, including teaching employees to delegate and review work. | No: organizing work around agents for adoption and productivity; no strain |
| HBR | 2026-12-02 | AI Makes Individuals Faster but Teams Slower | Ron Friedman | https://hbr.org/2026/12/ai-makes-individuals-faster-but-teams-slower | landing page; body paywalled | Summary: survey of 1,021 knowledge workers; AI generates more material for colleagues to review; high-performing teams use AI constantly and report smaller workloads and less workslop; three team practices. | Partly: team-level practices and workload; review burden falls on colleagues; not supervision versus use (Gap E material) |
| HBR | 2026-11-02 | The “Human-in-the-Loop” Fallacy | Sangeet Paul Choudary | https://hbr.org/2026/11/the-human-in-the-loop-fallacy | landing page; body paywalled | Summary: assigning employees to review AI output "creates a shrinking role for human workers"; reviewers lose skill and attention; leaders should redesign the organization around what AI makes possible. | Partly: indicts review-as-role and offers redesign; the cost named is skill and role, not strain (Gap C material) |
| HBR | 2026-10-15 | Team Dynamics Weaken When Employees Turn to AI Instead of Colleagues | Kate Niederhoffer; Kristina Rapuano; Alex Liebscher; Alexi Robichaux; Jeffrey T. Hancock | https://hbr.org/2026/10/team-dynamics-weaken-when-employees-turn-to-ai-instead-of-colleagues | landing page; body paywalled | Summary: treating AI as a teammate eroded teammates' trust in each other and their ability to coordinate ("relationslipping"). | No: contrary evidence on the teammate framing (Gap E material) |
| HBR | 2026-10-07 | The 6 Essential Skills Your Workforce Needs to Keep Pace with AI | CV Viverito | https://hbr.org/2026/10/the-6-essential-skills-your-workforce-needs-to-keep-pace-with-ai | landing page; body paywalled | Summary: Gartner research; two skill areas: work orchestration, and oversight/governance. | No: prescribes oversight skills (Gap C material) |
| HBR | 2026-09-29 | A Collection of HBR’s Most Insightful Research on AI at Work | Ania W. Masinter | https://hbr.org/2026/09/a-collection-of-hbrs-most-insightful-research-on-ai-at-work | landing page; body paywalled | Summary: round-up; leaders need to reshape roles and processes around where humans stay involved. | No (round-up). A search snippet attributed a statement about overseeing agents to this page; I did not see it on the landing page |
| HBR | 2026-09-09 | To Adopt AI at Scale, Employees Need to Trust Agents | Thomas McKinlay; Stefano Puntoni; Serkan Saka | https://hbr.org/2026/09/to-adopt-ai-at-scale-employees-need-to-trust-agents | teaser, via WebFetch | Teaser only: trust in agents as the adoption constraint. | Not assessed (teaser only) |
| HBR | 2026-09-07 | AI Can Enhance Every Stage of Teamwork—Under Two Conditions | Gabriele Rosani; Elisa Farri | https://hbr.org/2026/09/ai-can-enhance-every-stage-of-teamwork-under-two-conditions | landing page; body paywalled | Summary: research with more than 300 managers in 35 organizations; AI can improve teamwork before, during and after meetings. | No: team use for performance |
| HBR | 2026-07-22 | When Employees Are Held Accountable for AI-Generated Decisions | Anne-Sophie Mayer; Elmira van den Broek; Tomislav Karačić | https://hbr.org/2026/07/when-employees-are-held-accountable-for-ai-generated-decisions | landing page; body paywalled | Summary: multi-year field study (banking, recruitment, biotechnology); frontline workers explain outputs they did not create; they mask, amplify or complement them. | No: accountability and professional risk, not strain |
| HBR | 2026-06-25 | Teach Your AI How You Make Decisions | Jen Stave; Ryan Kurt; John Winsor | https://hbr.org/2026/06/teach-your-ai-how-you-make-decisions | landing page; body paywalled | Summary: make tacit decision rules explicit so agents can scale. | No |
| HBR | 2026-05-13 | It’s Hard to Use AI as a Team. These 3 Practices Can Help. | Gabriele Rosani; Elisa Farri; Daniel Trabucchi; Tommaso Buganza | https://hbr.org/2026/05/its-hard-to-use-ai-as-a-team-these-3-practices-can-help | landing page; body paywalled | Summary: five-month study of managers; "Human-AI Team Chemistry" must be built through three practices, the first being to engage with AI as a team. | Partly: shared use of AI with team practices; outcome is teamwork quality, not strain (Gap E material) |
| HBR | 2026-05-06 | Research: Why You Shouldn’t Treat AI Agents Like Employees | Matthew Kropp; Julie Bedard; Emma Wiles; Megan Hsu; Lisa Krayer | https://hbr.org/2026/05/research-why-you-shouldnt-treat-ai-agents-like-employees | landing page; body paywalled | Summary: in a large experiment, anthropomorphizing AI agents reduced accountability, increased escalation, lowered review quality; the challenge is to "redesign workflows, roles, and governance so humans remain clearly accountable while effectively supervising". | No: argues against the teammate framing and for effective supervision; opposite direction on framing (Gap E material) |
| HBR | 2026-05-01 | The Psychological Costs of Adopting AI | Guy Champniss | https://hbr.org/2026/05/the-psychological-costs-of-adopting-ai | teaser, via WebFetch | Teaser only; argument not captured. | Not assessed (teaser only) |
| HBR | 2026-03-25 | Create an Onboarding Plan for AI Agents | Joseph Fuller | https://hbr.org/2026/03/create-an-onboarding-plan-for-ai-agents | landing page; body paywalled | Summary: treat AI agents more like employees, with roles, boundaries, accountability and evaluation. | No |
| HBR | 2026-03-18 | LLMs Are Manipulating Users with Rhetorical Tricks | Thomas Stackpole | https://hbr.org/2026/03/llms-are-manipulating-users-with-rhetorical-tricks | landing page; body paywalled | Summary: interview on "persuasion bombing"; 244 BCG consultants fact-checking an LLM. | No: a cost of validating output, on accuracy not strain |
| HBR | 2026-03-09 | Manage AI-Induced “Brain Fry” on Your Team | [management tip; page says it is adapted from Bedard et al.] | https://hbr.org/tip/2026/03/manage-ai-induced-brain-fry-on-your-team | landing page; body paywalled | Management tip: "As employees juggle multiple AI tools and oversee streams of outputs, their attention becomes overloaded"; five practices (list behind the fold). | Partly: same source as Bedard et al.; manager practices for oversight overload |
| HBR | 2026-03-05 | When Using AI Leads to “Brain Fry” | Julie Bedard; Matthew Kropp; Megan Hsu; Olivia T. Karaman; Jason Hawes; Gabriella Rosen Kellerman | https://hbr.org/2026/03/when-using-ai-leads-to-brain-fry | landing page; body paywalled | Summary: "AI brain fry" is "mental fatigue from excessive use or oversight of AI tools beyond one's cognitive capacity"; firms push employees "to build and oversee complex teams of agents"; workflows can be designed to diminish burnout; points to manager, team and organizational practices. | Closest: ties strain to overseeing agents and says practices help; the construct joins "use or oversight"; no coordination frame visible on the landing page. Lab holds the full text (bedard2026) |
| HBR | 2026-02 | Are You Ready to Manage AI Agents? | [tip; byline not seen] | https://hbr.org/tip/2026/02/are-you-ready-to-manage-ai-agents | search listing only | Located by search; not fetched. | Not read |
| HBR | 2026-02-16 | Protect Your Team from AI-Fueled Overload | [management tip; page says it is adapted from Ranganathan and Ye] | https://hbr.org/tip/2026/02/protect-your-team-from-ai-fueled-overload | landing page; body paywalled | Management tip: without guardrails AI intensifies work; build intentional pauses. | Partly: levers for intensification |
| HBR | 2026-02-12 | To Thrive in the AI Era, Companies Need Agent Managers | Suraj Srinivasan; Vivienne Wei | https://hbr.org/2026/02/to-thrive-in-the-ai-era-companies-need-agent-managers | teaser, via WebFetch | Teaser: proposes the "agent manager" role; teaser quote as returned by WebFetch: "I start and end my day in dashboards, scorecards, and agent observability monitoring." | No: prescribes a supervising role (Gap C and F11 material) |
| HBR | 2026-02-09 | AI Doesn’t Reduce Work—It Intensifies It | Aruna Ranganathan; Xingqi Maggie Ye | https://hbr.org/2026/02/ai-doesnt-reduce-work-it-intensifies-it | landing page; body paywalled | Summary: AI tools intensify work (faster pace, broader scope, longer hours); leads to workload creep, cognitive fatigue, burnout; remedy is an "AI practice" of norms: intentional pauses, sequencing work, human grounding. | Partly: strain plus manager levers; mechanism is intensification, not supervision |
| HBR | 2026-01-30 | Is Your Workplace Set Up for AI Agents? | Harang Ju | https://hbr.org/2026/01/is-your-workplace-set-up-for-ai-agents | landing page; body paywalled | Summary: redesign the organization for agents; "human roles should shift from execution to ownership and verification". | No: prescribes the verification role (Gap C material) |
| HBR | 2025-12-10 | The 5 AI Tensions Leaders Need to Navigate | Rebecca Hinds; Robert I. Sutton | https://hbr.org/2025/12/the-5-ai-tensions-leaders-need-to-navigate | landing page; body paywalled | Summary: five tensions from more than 100 leaders (experts vs novices, centralization vs decentralization, and others). | No |
| HBR | 2025-09-22 | AI-Generated “Workslop” Is Destroying Productivity | Kate Niederhoffer; Gabriella Rosen Kellerman; Angela Lee; Alex Liebscher; Kristina Rapuano; Jeffrey T. Hancock | https://hbr.org/2025/09/ai-generated-workslop-is-destroying-productivity | landing page; body paywalled | Summary: workslop offloads cognitive labor onto coworkers; 41% of workers have met it; nearly two hours of rework per instance. | No: burden falls on receivers of AI output; productivity and trust, not the supervisor's strain |
| HBR | 2025-05 | 4 More Ways to Structure AI–Human Work | [tip; byline not seen] | https://hbr.org/tip/2025/05/4-more-ways-to-structure-ai-human-work | search listing only | Located by search; not fetched. | Not read |
| HBR | 2025-05-13 | Research: Gen AI Makes People More Productive—and Less Motivated | Yukun Liu; Suqing Wu; Mengqi Ruan; Siyu Chen; Xiao-Yun Xie | https://hbr.org/2025/05/research-gen-ai-makes-people-more-productive-and-less-motivated | landing page; body paywalled | Summary: study of more than 3,500 people; AI use raised performance and lowered motivation on later tasks without AI; leaders can redesign workflows. | No: motivation, not strain from supervision |
| HBR | 2024-02-26 | Your Organization Isn’t Designed to Work with GenAI | Paul Baier; David DeLallo; John J. Sviokla | https://hbr.org/2024/02/your-organization-isnt-designed-to-work-with-genai | landing page; body paywalled | Summary: "Design for Dialogue" framework: treat genAI as an assistive agent in back-and-forth collaboration, not as automation. | No: collaboration framing for value, not strain |
| HBR (sponsor content) | 2026-11 | Why More AI Tools Can Make Work Feel Harder | [sponsor content from Workday] | https://hbr.org/sponsored/2026/11/why-more-ai-tools-can-make-work-feel-harder | search listing only | Located by search; sponsor content, not editorial; not fetched. | Not read |
| HBR (webinar) | 2026-03 | Orchestrating Human + AI Teams for the Future of Work | [webinar; speakers not seen] | https://hbr.org/webinar/2026/03/orchestrating-human-ai-teams-for-the-future-of-work | search listing only | Located by search; not fetched. | Not read |
| HBR (podcast) | 2026-03 | The Hidden Causes of AI Workslop—and How to Fix Them | [podcast; speakers not seen] | https://hbr.org/podcast/2026/03/the-hidden-causes-of-ai-workslop-and-how-to-fix-them | search listing only | Located by search; not fetched. | Not read |
| HBR (magazine; store listing) | [not seen] | Why Even Your Best Employees Override AI Systems That Work | [not seen] | https://store.hbr.org/product/why-even-your-best-employees-override-ai-systems-that-work/R2606A | search listing only | Located by search (store listing, reprint R2606A); not fetched. | Not read |
| MIT SMR (web) | 2026-11-02 [date and author from one WebFetch made before the robots.txt rule was confirmed; confirm in browser] | The AI Governance Paradox | Shefali V. Patil [see date note] | https://sloanreview.mit.edu/article/the-ai-governance-paradox/ | search listing only; not read | From that one fetch: human-in-the-loop governance may erode front-line judgment. Not re-read; confirm in a browser. | Not assessed (Gap C material if confirmed) |
| MIT SMR (web) | [not seen] | Beyond Verification — What Responsible AI Really Demands of Human Experts | [not seen] | https://sloanreview.mit.edu/article/beyond-verification-what-responsible-ai-really-demands-of-human-experts/ | search listing only; not read | Search listing only. | Not read |
| MIT SMR (web) | [not seen] | The Defining Challenge of Responsible AI Is Designing Systems That Preserve Human Judgment When and Where It Counts | [not seen] | https://sloanreview.mit.edu/article/the-defining-challenge-of-responsible-ai-is-designing-systems-that-preserve-human-judgment-when-and-where-it-counts/ | search listing only; not read | Search listing only. | Not read |
| MIT SMR (web) | [not seen] | When AI Disruption Never Ends | [not seen] | https://sloanreview.mit.edu/article/when-ai-disruption-never-ends/ | search listing only; not read | Search listing only. | Not read |
| MIT SMR (web) | [not seen] | The Forces That Shape AI’s Uneven Progress | [not seen] | https://sloanreview.mit.edu/article/the-forces-that-shape-ais-uneven-progress/ | search listing only; not read | Search listing only. | Not read |
| MIT SMR (web) | [not seen] | How to Reap Compound Benefits From Generative AI | [not seen] | https://sloanreview.mit.edu/article/how-to-reap-compound-benefits-from-generative-ai/ | search listing only; not read | Search listing only. | Not read |
| MIT SMR (video) | [not seen] | The AI Atrophy Problem: How CIOs Fight It | [not seen] | https://sloanreview.mit.edu/video/the-ai-atrophy-problem-how-cios-fight-it/ | search listing only; not read | Search listing only. | Not read |
| MIT SMR (video) | [not seen] | Agentic AI: What Leaders Wish They Knew Sooner | [not seen] | https://sloanreview.mit.edu/video/agentic-ai-what-leaders-wish-they-knew-sooner/ | search listing only; not read | Search listing only. | Not read |

Notes on Table 2. Dates are the page's own date. The two CMR journal rows give the cmr.berkeley.edu
abstract pages; the Kolbjørnsrud page is dated to its issue (February 2024), and the article went
online on 30 November 2023 (Table 1). Words in quotation marks from HBR landing pages are in the page
HTML I kept. Words in quotation marks from CMR Insights are in the page HTML for "can also generate
additional review, coordination, and decision-making work", "entrepreneurial oversight gap", "cognitive
debt", "the mental burden of managing AI interactions" and "Human agents remain accountable for the
agency of AI agents"; the others ("Unmanaged, that expansion becomes burnout", "ceremonial", the
Upwork percentages, "AI Workload Impact Review", "Energy Equity") are as WebFetch returned them and
need a browser check. Rows marked "search listing only" are also listed under Unverified leads.

---

## Possible gap-killers

Each entry says which gap, what I saw, and how it stands against the kill test in `FACETS.md`. I flag;
the adversarial stage decides. Nothing here was read in full, so every "does not meet the test" means
"not on the abstract".

### Gap A, explanation

Kill test: a peer-reviewed study that measures oversight load and use volume together and attributes
the strain to oversight. I found none that does all three. Eight works come close enough to change
what the paper can claim.

1. **Fan and others (2026), CHI, 10.1145/3772318.3791176.** The nearest to the test. Peer-reviewed
   proceedings, N = 60. AI lowered overall workload ("− 18.2 TLX points") while a "verification‑load
   index … partially mediates rising stress/fatigue across tasks" (abstract). So one study already shows
   lower workload and rising strain side by side and puts verification between them. What the abstract
   does not show: use volume as a variable, any setting outside a laboratory coding task, or burnout.
   Read in full before anyone writes that no study separates checking from using.
2. **Tripp (2026), SSRN, 10.2139/ssrn.6503239.** States the paper's explanation as theory: delegation
   turns the producer into a supervisor and "generates a qualitatively distinct form of cognitive
   exhaustion"; the boundary conditions include "a co-production/delegation spectrum that distinguishes
   collaborative human-AI work from delegated supervision" (abstract). Its first sentence is "Emerging
   evidence shows that AI tools simultaneously increase output and deplete the workers who supervise
   them." It fails the test on two counts, preprint and no measurement. It still takes the novelty out
   of the explanation as an idea: the paper has to cite it and say what it adds.
3. **Zhou and Liu (2026), *International Journal of Human–Computer Interaction*,
   10.1080/10447318.2026.2688931.** Peer-reviewed and conceptual. Strain comes from the split in which
   "AI accelerates upstream production while humans retain downstream verification, explanation,
   sign-off, and responsibility for consequences"; three mechanisms ("liability-control mismatch,
   verification-intensity shift, and ambiguous micro-decision density") (abstract). No measurement, so
   the test is not met. It is the peer-reviewed version of the explanation.
4. **Kozuka (2026), *Academy of Management Proceedings*, 10.5465/amproc.2026.17571abstract.** Defines
   "verification burden" for an employee who is evaluated by an algorithm and accountable for
   generative-AI output, and links it to "role conflict and cognitive exhaustion" in a simulated work
   experiment with 40 participants (abstract). Measures responsibility for AI output against
   well-being. No use volume. A proceedings abstract.
5. **Klonek and Parker (2025), *Journal of Organizational Behavior*, 10.1002/job.70000.** Peer-reviewed.
   Two features of AI use relate to stress in opposite directions: "high AI control was associated with
   increased stress, whereas human–AI team processes were associated with decreased stress" (abstract).
   So a peer-reviewed study already explains opposite strain by the mode of use. Its harmful mode is the
   AI controlling the person's decisions, the reverse of the person supervising the AI; the data are
   tweets; use volume is not measured. The paper can no longer say that no account explains who is
   strained. It can say that none identifies supervising the AI.
6. **Fang, Han and Ma (2026), *Frontiers in Psychology*, 10.3389/fpsyg.2026.1922281.** A systematic
   review that already sorts the two directions: "Findings varied according to the functional role of
   AI and the study design"; assistive AI goes with lower burnout, "monitoring and algorithmic-control
   exposures" with higher (abstract). Monitoring here means AI monitoring workers. A rival explanation
   in print: the role of the AI, where the paper says the posture of the worker.
7. **Gong, Bang and Lee (2026), *Journal of Medical Internet Research*, 10.2196/93618.** Meta-analysis
   of 21 studies. Workload effects depend on the application, and the abstract says "the concept of
   verification burden requires closer examination". This supports the gap as open, in health care.
8. **Garousi (2026), arXiv, 10.48550/arxiv.2606.05770.** Separates "the constant need for human
   oversight and inspection" from "the growing cognitive overload … from receiving large amounts of
   suggestions" (abstract). That is the oversight and volume distinction, drawn from practitioner
   opinion. Preprint.

Evidence for the rival account (use volume or added demands), which the paper must hold apart: Savolainen
and others (2026), three waves, "frequent AI use at work was associated with elevated exhaustion
(B = 0·05 …)"; Wang and Li (2026), usage and later burnout; Feng, Afroz and Sarma (2026), adoption raises
burnout "by increasing job demands". Against a simple demand reading: Biba and Laumer (2024). All
`[abs]`; DOIs are in the F4 and F6 lists.

My reading: Gap A is not killed on abstracts and is narrower than `FACETS.md` states it. The idea is in
print three times in 2026 (Tripp, Zhou and Liu, Kozuka). What I did not find is a study with use volume
and oversight load measured together in working organizations.

### Gap B, transfer

Kill test: F9 or F13 shows organizational remedies with strain outcomes in print. Those facets are not
mine. From my facets, these bear on the sentence "No organizational remedy has been derived for that
case".

1. **Faas and others (2026), ACM IUI, 10.1145/3742413.3789100.** Derives twelve design considerations
   for the oversight task from "the SMART model of work design" and four co-design workshops
   (abstract). Work-design theory is already applied to knowledge workers overseeing AI output. The
   remedy sits in the interface, and no strain outcome is measured.
2. **Zhou and Liu (2026)** (above). Names "mechanism-aligned redesign levers" at the level of the work
   system: "responsibility allocation, user control, system visibility, and work pacing" (abstract).
   Derived, untested.
3. **Mitchell, Ghosh and Passi (2026), arXiv, 10.48550/arxiv.2608.23642, `reg: mitchell2026agents`.**
   Proposes "design-level affordances and organizational protocols" that support overseers (abstract).
   The cost it counts is skill and judgment, not strain.
4. **Goodrich, Shields and Adams (2026), *AI Magazine*, 10.1002/aaai.70086.** Moves the human factors
   question from operator ratios to "designing organizations with justified attention flows"
   (abstract). The transfer from one operator to the organization, argued from robotics.
5. **Craig and others (2021), *JAMIA*, 10.1093/jamia/ocaa301.** Eighty-one studies of
   organization-directed interventions against clinician burnout from the digital work environment.
   Organizational remedies with strain outcomes exist for a neighbouring technology. It is not a case of
   checking machine output; whoever holds F13 should see it.
6. **Bowdler and others (2025), 10.5271/sjweh.4270.** For algorithmic management, worker involvement
   and transparency are named as buffers of strain. Another neighbouring case.
7. **van Esch, Cui and Nirjar (2026), *Business Horizons*, 10.1016/j.bushor.2026.11.003.** Gives
   managers a five-step audit of approval gates and "four countermeasures from high-consequence
   doctrine" (abstract). A management-venue article that already carries remedies from high-consequence
   settings over to AI oversight in firms. Its target is whether oversight works, not what it costs the
   overseer. `[abs-OA]`

My reading: not killed from my side. "No organizational remedy has been derived" is too strong as
worded, because items 1 to 3 and 7 derive remedies. "None has been tested against strain" survives on what I
saw.

### Gap C, the prescription paradox

Kill test: the oversight literature already counts the overseer's strain as a cost and offers an
alternative. I found the alternative offered many times and the cost counted in other currencies. Three
works come near strain.

1. **Kao (2026), SSRN, 10.2139/ssrn.7515238.** Counts human attention as "the scarce oversight
   resource"; "frequent approval requests can reduce rather than increase meaningful control when they
   consume attention faster than humans can exercise judgment"; offers "exception-based oversight and
   approval quality over approval count" (abstract). Cost and alternative are both there. The cost is
   attention and the quality of control, not strain. A preprint with no institution in the record, so a
   lead only.
2. **Zhou and Liu (2026)** (above). Counts anxiety and time poverty as the cost of retained
   verification and sign-off, and offers redesign levers. It comes from the human–computer interaction
   literature and does not address the governance rule.
3. **Tripp (2026)** (above). Counts the supervisor's exhaustion. Offers a theory, not an alternative.
4. **Faas and others (2026)** (above). Makes the overseer's motivation and the "meaningfulness they see
   in their work" a condition of effective oversight (abstract).
5. **Lermann Henestrosa, Grinbaum and Yamshchikov (2026), PsyArXiv, 10.31234/osf.io/u68y2_v1,
   `reg: lermannhenestrosa2026human`.** "The Human Oversight Fallacy": oversight risks "remaining an
   illusion of control"; proposes moving "away from reactive approval and toward structurally embedded
   control" (abstract). The cost is failed control.
6. **Mitchell, Ghosh and Passi (2026)** (above): "treating the human needs of overseers at the same
   level of importance as AI agent capability" (abstract).
7. **Tsamados, Floridi and Taddeo (2024), *AI and Ethics*, 10.1007/s43681-024-00489-4.** Argues for
   teaming over "exclusive human supervision" as the route to control (abstract). The same move as the
   paper's, made for control.
8. **Bartolucci and Vivo (2026), SSRN, 10.2139/ssrn.6832998.** Under load, reviewers check less. Load
   degrades oversight; strain is not the outcome.
9. **In the venues** (Table 2). HBR, Choudary (2 November 2026) sets human-in-the-loop review against
   organizational redesign; the cost is a "shrinking role" and lost skill and attention `[landing]`.
   *Business Horizons*, van Esch, Cui and Nirjar (2026) asks whether the named human "changes anything"
   `[abs-OA]`. CMR Insights: "Optimizing AI Value" moves managers from approving outputs to setting
   goals and guardrails; "Blind Overseers"; "Governing AI Through Human-AI Symbiosis" `[page]`.
   MIT SMR, "The AI Governance Paradox": unread, see Unverified leads.

The prescription half of the paradox is well supplied, and from the target venue. Pieces that tell
organizations to install review or an agent-managing role: Ho and Yeung (CMR, 2026); CMR Insights by
Mann (January 2026), Jarrahi and Ritala (July 2025), Bray and Filabi (September 2026), Chung and Spisak
(July 2026); HBR by Srinivasan and Wei (February 2026), Ju (January 2026), Viverito (October 2026),
Kropp and others (May 2026). Mann's piece, as WebFetch returned it, cites Upwork figures on heavier
workloads, burnout and time spent reviewing AI content, and then recommends human-in-the-loop review
gates: the paradox inside one article. Check it in a browser before using it.

My reading: not killed on what I saw. No one in these results sets the governance rule beside the strain
evidence. The claim needs care on one point: "oversight is a fallacy" is a crowded title (Lermann
Henestrosa and others; Passi and Singh's "The Oversight Fallacy"; Choudary's "Human-in-the-Loop"
Fallacy; `green2022flaws`). The part still open is the currency of the cost.

### Gap D, levers

Kill test: intervention studies, or a management-venue article that gives a coordination playbook aimed
at strain. I found neither. I found contrary evidence on two levers the paper may want, and three
practitioner pieces that already aim levers at AI-related burnout.

1. **No intervention study with a strain outcome.** The Questions and the keyword query on field
   experiments returned none that redesigns human–AI work and measures strain. Fang and others (2026)
   count three randomized studies; by the abstract these test assistive AI in health care, where the AI
   is the intervention.
2. **Farach and others (2026), arXiv, 10.48550/arxiv.2604.08678.** A field experiment that tests two
   managerial levers on 388 employees. The shared-use lever did worse: a protocol "requiring joint AI
   use within pairs" was "associated with lower document quality". The reframing lever did better at
   the top of the distribution (abstract). Outcomes are quality and beliefs. Contrary evidence for
   "make use shared". Preprint.
3. **Passalacqua and others (2025), *IJHCS*, 10.1016/j.ijhcs.2025.103649.** A confirming role protects
   motivation and engagement relative to full automation (abstract). Against a reading in which the
   checking posture is the harmful one whatever the alternative.
4. **Lee and others (2026), *Scientific Reports*, 10.1038/s41598-026-42312-6.** Manipulates the mode of
   use in a pre-registered experiment; active collaboration protects self-efficacy, ownership and
   meaning (abstract). A tested lever at the level of the individual, on outcomes other than strain.
5. **Wankhede and Khandelwal (2026), 10.1007/s44163-026-01855-3**, and **Yu and others (2026), *Human
   Resource Management Review*, 10.1016/j.hrmr.2026.101152** `[title]`. Two reviews of organizational
   and human-resource practices against AI technostress or for well-being. Wankhede names training,
   coaching and "supportive organizational practices" (abstract). Read both for any tested lever before
   the paper says none exists.
6. **Makridis (2026), CESifo Working Papers, 10.65864/ol5z8vj32m.** The association of frequent use
   with displacement concern is weaker where workers feel the organization cares, "suggesting that
   management practices can offset AI-induced job anxiety" (abstract). Observational.
7. **In the venues.** *Business Horizons*, Zheng and others (2025): the coordination playbook, for
   performance (`zhengrichter2025`). CMR Insights, "The Burnout Tax on AI Productivity Gains" (1 December
   2026): levers aimed at burnout, mechanism expectation creep, no data `[page]`. HBR, Ranganathan and
   Ye (February 2026): an "AI practice" against intensification `[landing]`. HBR tip of 9 March 2026:
   five practices against overload from overseeing outputs `[landing]`. HBR, Friedman (December 2026)
   and Rosani and others (May 2026): team practices `[landing]`. CMR Insights, Nishimura and others
   (October 2026): manager practices `[page]`. MIT SMR, Parker and Knight (2024): redesign work to
   prevent burnout, without AI `[abs-OA]`.

My reading: not killed. "Managers have advice and no tested levers" holds, and the advice is now
plentiful. A CMR editor will know the "Burnout Tax" piece, so the paper should say how its levers
differ: that piece redesigns workload, the paper redesigns who checks whom.

### Gap E, the triad

Kill test: "teammate versus tool" already covers it, or team-level studies of generative AI already
report strain.

1. **Teammate versus tool does not cover it, on abstracts.** Flathmann and others (2025), Harris and
   others (2026), Naikar and others (2025), Li and Yan (2026), Zheng and others (2025) and HBR's Kropp
   and others (2026) all concern how the AI is framed or what role it takes. None asks whether the
   people share the AI among themselves.
2. **Sun, Islam and Wang (2025), ICIS Proceedings (no DOI).** Prior art for the contrast itself:
   "shared-screen and individual-instance" use of generative AI in six small teams. Shared use "supports
   real-time coordination but can limit individual contribution"; individual use "requires more
   integration effort" (abstract). No strain measure.
3. **Wei and Guo (2026), *IJHCI*, 10.1080/10447318.2026.2656818.** A team-level study of generative AI
   that measures cognitive load and team workload, with "Triadic Human–AI Collaboration" in its title.
   The triad is students, AI tools and instructors. It reports no significant change in team workload
   (abstract). It meets the second kill condition only in the loosest sense; read it.
4. **Dell'Acqua and others (2026), *Organization Science*, 10.1287/orsc.2025.20702,
   `reg: dellacqua2026`.** Team-level field experiment with generative AI that reports "more positive
   self-reported emotional responses" (abstract). Affect is measured at team level; check the article
   for any strain or negative-emotion measure.
5. **Klonek and Parker (2025)** (above). "human–AI team processes were associated with decreased
   stress" (abstract). The protective side of the contrast, with a stress outcome, in a peer-reviewed
   journal. The team is one person and an AI.
6. **Reif and Cummings (2026), *Academy of Management Review*, 10.5465/amr.2024.0538.** Theorizes what
   solitary use of generative AI does to the team: fewer ties among members, lower "team satisfaction"
   (abstract). Solitary against shared use is in a top theory journal, with satisfaction as the outcome.
7. **Ulfert, Georganta and Grote (2026), *Journal of Organizational Behavior*, 10.1002/job.70125.**
   Introduces a special issue whose eight contributions cover "how AI alters team processes including
   decision‐making, trust, and stress" and asks for "teams rather than dyads as the unit of analysis"
   (abstract). I did not retrieve the eight titles. Read the issue's contents before claiming that no
   team-level study reports strain.
8. **Contrary evidence on shared or collaborative use.** Farach and others (2026): joint use lowered
   quality. Spiliotopoulou and others (2026): working with a generative-AI collaborator "significantly
   reduces mental well-being relative to human-human collaboration" (abstract). HBR, Niederhoffer and
   others (October 2026): treating AI as a teammate eroded trust among teammates `[landing]`. HBR,
   Friedman (December 2026): AI makes individuals faster and teams slower `[landing]`.

My reading: not killed on abstracts. Two things must be read first: Wei and Guo, and the *Journal of
Organizational Behavior* special issue. Sun and others means the paper cannot present the contrast
between solitary and shared use as new; tying it to strain is the open part.

### Weak claims in SOURCE that these results touch

- **W10** (the target venue). Confirmed from the abstract: Ho and Yeung (CMR, 2026) argue the
  orchestrating worker produces and earns more. Sarkar (2025) and Johnston and others (2026) report the
  same shift to supervision with productivity outcomes. None reports strain. The paper answers a
  position its venue printed four months ago.
- **W2** (use volume). I found no study that holds use volume constant. Three find strain rising with
  volume or adoption (Savolainen; Wang and Li; Feng).
- **W5** (the workload rival). The demands–resources account is stronger than SOURCE's version: Bakker
  and others (2026) add "AI readiness resources"; Duggan and others (2026) say algorithmic management
  "fundamentally reshapes the relationship between job resources and strain".
- **W7** ("a space current research has not addressed"). Coordination theory for human–AI work is in
  *Academy of Management Review* twice in 2026 (Li and Yan; Reif and Cummings) and in *Organization
  Science* (Dell'Acqua and others).
- **W8** (the managerial section). No intervention evidence found; see Gap D.

---

## Unverified leads

Everything in this section is **UNVERIFIED**. I either could not retrieve the item, or retrieved only a
listing or a second-hand mention. None may enter a card or the paper until someone retrieves it.

**MIT SMR web pieces, located by site search, not read (robots.txt disallows my client).** For the
authors' browser.

- UNVERIFIED. "The AI Governance Paradox", https://sloanreview.mit.edu/article/the-ai-governance-paradox/.
  One WebFetch made before I had read robots.txt returned the author as Shefali V. Patil, the date as
  2 November 2026, and the argument as human-in-the-loop governance eroding front-line judgment. I did
  not re-read the page. If the summary is right this is Gap C material in a target venue.
- UNVERIFIED (title from a search listing only): "Beyond Verification — What Responsible AI Really
  Demands of Human Experts"; "The Defining Challenge of Responsible AI Is Designing Systems That
  Preserve Human Judgment When and Where It Counts"; "When AI Disruption Never Ends"; "The Forces That
  Shape AI's Uneven Progress"; "How to Reap Compound Benefits From Generative AI"; the videos "The AI
  Atrophy Problem: How CIOs Fight It" and "Agentic AI: What Leaders Wish They Knew Sooner". URLs are in
  Table 2.

**HBR items located by search and not fetched.**

- UNVERIFIED: management tips "Are You Ready to Manage AI Agents?" (February 2026) and "4 More Ways to
  Structure AI–Human Work" (May 2025); sponsor content from Workday, "Why More AI Tools Can Make Work
  Feel Harder" (November 2026); webinar "Orchestrating Human + AI Teams for the Future of Work" (March
  2026); podcast "The Hidden Causes of AI Workslop—and How to Fix Them" (March 2026); magazine article
  "Why Even Your Best Employees Override AI Systems That Work" (store listing, reprint R2606A; authors
  and date not seen).
- UNVERIFIED: a search snippet attributed a statement about employees overseeing agents to the HBR
  round-up of 29 September 2026 (Masinter). I did not see it on the landing page.
- UNVERIFIED: the bodies of the 25 HBR pieces whose landing pages I read. I saw each page's summary or
  teaser only. The five practices in the tip of 9 March 2026 are behind the fold.

**Figures and sources seen second-hand.**

- UNVERIFIED: Upwork 2024 figures as cited in the CMR Insight "AI Productivity Blind Spot" (77% heavier
  workloads, 71% burnout, 39% more time reviewing AI content), as WebFetch returned them. I did not
  retrieve the Upwork report.
- UNVERIFIED: the survey figures in the CMR Insight by Nishimura and others (more than 3,000
  respondents; follow-up 859), as WebFetch returned them.
- UNVERIFIED: sources cited inside the Bowdler editorial, not retrieved: the PEROSH report (Martín
  González and others 2025, given there as https://doi.org/10.23775/20250616); the EU-OSHA analysis of
  27 250 workers ("each one-unit increase in ALMA intensity was associated with a 21% rise in
  psychosocial risks"); the survey of 5141 Nordic workers.
- UNVERIFIED: the eight contributions to the *Journal of Organizational Behavior* special issue that
  Ulfert and others introduce. I have the introduction's abstract only.
- UNVERIFIED: the full text and reference list of Ho and Yeung (2026). SAGE returned 403; Crossref and
  Semantic Scholar hold no reference list for it. I cannot say whether it cites Bedard and others or
  any strain study.

**Records retrieved by title only (a Semantic Scholar record exists; content unread).** These are real
records in `S2B.jsonl`. What they argue is UNVERIFIED.

- Gera (2026), *International Journal of Organizational Analysis*, 10.1108/ijoa-06-2026-7275, "When AI
  value creation becomes value erosion: work reconfiguration and the risk of employee fatigue". Cites
  Klonek and Parker, Parent-Rocheleau and Parker, and one F7 seed. Gaps A and D.
- Harada (2026), *Journal of Technology in Behavioral Science*, 10.1007/s41347-026-00772-7, "Defining
  and Measuring AI Fatigue: A Critical Narrative Review of Human–AI Interaction Research". Gap A.
- Abid (2026), 10.6007/ijarbss/v16-i4/28167, "The Deskilling-Yet-Oversight Paradox: AI Automation, Role
  Identity Erosion, and Technostress among Data Centre Operators". Gaps A and C. The journal needs a
  quality check under FACETS rule 5.
- Baena (2026), arXiv, 10.48550/arxiv.2612.20213, "Sustainable Intervention Points: A Framework for
  Designing High-Leverage Human Roles in AI Pipelines". Gap C.
- Qadri (2026), arXiv, 10.48550/arxiv.2609.29901, "Working with Agentic 'Teammates': When a New
  Organizational Actor Collides with the Human Ecosystem of Work". Gap E.
- Röttgen (2025), *BMC Psychology*, 10.1186/s40359-025-03680-2 (F5 list).
- Probst (2026), *Occupational Health Science*, 10.1007/s41542-026-00262-5, "Aligning Artificial
  Intelligence with Worker Health, Well-Being, and Safety: An Occupational Health Psychology Agenda".
- Yan (2027), *Human Resource Management Review*, 10.1016/j.hrmr.2026.101194, "A resource-based model
  of employee wellbeing trajectories in AI adoption". The year is as the record gives it.
- Yu and others (2026), 10.1016/j.hrmr.2026.101152 (F7 list).
- *Business Horizons* articles with no abstract in the OpenAlex or Crossref record: Kooa, Koo and Chung
  (2026); Yan, Sun and Liu (2026); Pauwels and others (2026); Krotov (2025). DOIs in Table 1. "Managerial
  altitude" is the one to read for F11.

## What these notes rest on, and what they do not

- Sources: 20 Consensus result sets, Semantic Scholar citation and reference lists for 28 seeds,
  Crossref reference lists for six seeds, OpenAlex listings for three journals, 12 web searches and 54
  page reads. Scholar Gateway refused every call, so each Question ran on one search engine, not the
  two that FACETS rule 1 asks for. `S2B_LOG.md` gives the detail.
- I read no article in full. Every statement above about a paper's content comes from its abstract, its
  title or a landing page, as marked.
- Checks I ran on these notes on 2026-12-18: all 104 DOIs cited in the facet lists and Table 1 are rows
  in `S2B.jsonl`; all registry keys cited are `in_registry` values in `S2B.jsonl`; every quotation from
  an abstract was matched by script against the stored abstract of the same record; quotations from
  web pages were matched against the stored page or the stored WebFetch output; Table 1 bylines were
  compared with Crossref for all 31 rows.
