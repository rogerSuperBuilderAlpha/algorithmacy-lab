# Gap D, round 3a: kill report (D3a)

- Run: cmr-lib-2026-12. Date of all searches and reads: 2026-12-18.
- Role: independent gap-killer. I received the gap sentence, a list of framings, sectors, designs
  and languages the previous searcher had not used, and the tools to use.
- Independence note: in the library I read `README.md` and `GAP_LEDGER.md` in full (the ledger
  changed on disk after I read it; I did not read it again) and two parts of `gaps/D2a.md`: lines
  1 to 98 and lines 463 to 905. I read D2a to learn the report format and to avoid repeating its
  queries. At the end I listed D2a's headings and searched it for two names: it treats Farach et
  al. as its N2, read in full text, and it does not mention Pisano. I saw the file names in
  `gaps/`, including `D3b.md`, and opened none of the other reports. I did not open `FACETS.md`,
  `SEARCH_LOG.md`, `CITED_WORKS.md`, or anything in `cards/`, `search/` or `triage/`.
- The ledger named these works before I searched: León 2026; Farach et al. 2026; Dell'Acqua et al.
  2026; Marupudi et al. 2026; Meşe et al. 2026; Mukhopadhyay et al. 2026; Daryanto et al. 2026;
  Klonek and Parker 2025; Kanzin et al. 2025; three scribe trials; and, in its E2 log, Pisano,
  Caligaris et al. 2026 as "abstract only, venue unconfirmed". I retrieved again each one I rely
  on below.
- Nothing here comes from model memory. Every title, author, date, DOI, number and quotation comes
  from a record or text retrieved this session. Section 6 holds what I could not retrieve or read;
  it does not count toward the verdict. One slip to report: I typed two identifiers from memory
  as lookup keys for Dell'Acqua et al. The SSRN DOI I typed is not cited here; I cite the DOI the
  Consensus record prints. Crossref confirmed the other (10.3386/w33641) with a matching title.
- This file is the only file I wrote under the repo. Nothing was committed or pushed.

**Gap sentence tested:** "No controlled study varies a coordination mechanism among people (who
checks AI output, handoff and sequencing routines, shared artifacts, plans, rules) while holding
the AI tool constant in AI-assisted knowledge work and reports a validated burnout, exhaustion,
fatigue or technostress scale."

**Fill criteria as I applied them.** A work fills the gap only if all five hold:

1. **Controlled:** an experiment or quasi-experiment with a comparison condition.
2. **Coordination varied:** the factor that differs between conditions is a coordination mechanism
   among people (who checks AI output, a handoff or sequencing routine, a shared artifact, a plan,
   a rule). I record team size and team composition separately, because the sentence does not list
   them.
3. **AI held constant:** every compared condition uses the same AI tool, or at least has the same
   AI access.
4. **Setting:** AI-assisted knowledge work. I record students, control rooms and production lines
   separately.
5. **Strain scale:** a validated scale of burnout, exhaustion, fatigue or technostress is an
   outcome. I record workload indices (NASA-TLX), cognitive-load scales, anxiety scales and
   single emotion ratings separately, because the sentence does not list them.

---

## 1. Verdict: OPEN

I found no work that varies a coordination mechanism among people, holds the AI tool constant, is
set in AI-assisted knowledge work, uses a controlled design and reports a validated burnout,
exhaustion, fatigue or technostress scale. The sources, all searched on 2026-12-18, were Consensus
(27 queries, 915 records), PubMed, Europe PMC, CORE, Crossref (five German and Dutch journal scans,
HICSS, Academy of Management Proceedings), J-STAGE, ISRCTN, OSF preprints through SHARE, the AEA
RCT Registry, OpenAIRE, HAL and web search. Section 4 logs each query and section 7 lists what
this search could not reach.

Three findings change what the ledger can say, though none fills the gap.

- **Pisano et al. (2026) is now read in full, and it is the nearest study on the strain side.**
  The ledger held it as "abstract only, venue unconfirmed". It is a short paper in the proceedings
  of the Sinergie-SIMA 2026 Management Conference (N1 below). The authors randomly assigned 291
  Accenture consultants to work with generative AI alone, in a same-seniority pair or in a
  mixed-seniority pair. Pairs reported smaller rises in frustration and stress than people working
  alone. The study fails two criteria. It varies team size and composition, and the one
  coordination rule inside pairs is fixed. It reports ratings of anxiety, frustration and stress
  with no instrument, response format or reliability, so I cannot count a validated scale.
- **Farach et al. (2026) remains the nearest study on the coordination side.** It holds the AI
  tool constant and varies a protocol for joint AI use in pairs (N2). It reports no strain scale.
  D2a already holds it; I retrieved it again and reach the same reading.
- **Where a study holds the AI constant, varies a named role arrangement and reports a load
  measure, the participants are students or control-room operators and the measure is cognitive
  load or NASA-TLX** (N3 Yuan et al., N4 Zhu et al., N5 Meşe et al.).

### Coverage by criterion

| Item | Controlled | What varies among people | AI held constant | AI-assisted knowledge work | Strain measure |
|---|---|---|---|---|---|
| N1 Pisano et al. 2026 | yes (random assignment, three conditions, 291 respondents) | team size (alone or pair) and seniority mix; the screen-sharing rule in pairs is fixed | AI access yes; participants chose among several generative AI tools | yes (Accenture consultants, one-day use case) | ratings of anxiety, frustration and stress before and after; no instrument named |
| N2 Farach et al. 2026 | yes (pair-randomized; arm tied to morning or afternoon session) | a protocol requiring joint AI use in pairs, against unstructured use | yes ("the same AI tool") | yes (388 Gap Inc. employees) | none (productivity-and-flow, helpfulness and intent scales) |
| N3 Yuan et al. 2025 | yes (laboratory, repeated measures, 30 dyads) | four operator modes: individual, supervised, cooperative, divided-task | yes (same control-room interfaces) | no (simulated coal-mine control room) | weighted NASA-TLX |
| N4 Zhu et al. 2026 | partly (four intact classes, one per condition) | fixed against rotating pair-programming roles | yes within the two AI-supported classes | no (eighth-grade students) | cognitive load scale; programming anxiety scale |
| N5 Meşe et al. 2026 | yes (randomized trial) | individual against peer-supported ChatGPT use | yes across the two ChatGPT arms | no (nursing students) | Cognitive Load Measurement Scale |
| N6 Krzywdzinski et al. 2025 | yes (laboratory, random assignment to team type) | hierarchical against self-managed team | yes (same AI-based assistance system) | no (simulated production line) | none |
| N7 Dell'Acqua et al. 2026 | yes (randomized, 791 professionals) | individual against two-person team, crossed with AI against no AI | yes within the two with-AI arms | yes (Procter & Gamble product development) | self-reported emotional responses; instrument not read |

No row has "yes" in every column.

### One item needs the lead's ruling

The verdict is OPEN on the sentence as written. It would become NARROWED if the lead counts two
things that I did not count:

- working alone against working in a pair as "a coordination mechanism among people", and
- before-and-after ratings of stress and frustration as a strain outcome.

On that reading Pisano et al. (N1) sits inside the claim, and Dell'Acqua et al. (N7) may sit
there too: its abstract reports self-reported emotional responses in a design that crosses
individual and team work with AI, and I could not read its full text. Section 3 gives a sentence
that names both exclusions, so the claim does not depend on how a reader takes "coordination
mechanism" or "validated".

### Direction of the nearest evidence

- With AI access constant, pairs reported smaller rises in frustration and stress than people
  working alone (N1).
- With the tool constant, a joint-use protocol lowered document quality and output; the authors
  name "fatigue or frustration" from the protocol only as a possible cause of attrition (N2).
- With the interfaces constant, operators reported the lowest NASA-TLX workload when two operators
  divided the tasks, and lower workload in cooperative than in supervised or individual operation
  (N3).
- In the two AI-supported classes, fixed and rotating roles did not differ significantly in
  cognitive load or programming anxiety (N4). Peer-supported and individual ChatGPT use did not
  differ in cognitive load (N5).

---

## 2. Counter-evidence (nearest items; none fills the gap)

Tier labels: A = peer-reviewed journal article; B = peer-reviewed conference paper; C = preprint
or working paper. Quotations keep the source's spelling, including its errors.

### N1. Pisano et al. (2026): alone, same-seniority pair or mixed-seniority pair, all with generative AI

- **Reference as retrieved:** Pisano, P., Caligaris, M., Pescarollo, M., Rossi, M., & Aureli, A.
  (2026). A "dual-purpose" teammate: working with GenAI. In *Sinergie-SIMA Management Conference
  Proceedings: Transforming management in the era of post-globalization and agentic economy*, May
  28th and 29th, 2026, University of Pavia (Italy), short papers, starting on p. 659. ISBN
  979-12-243-4261-8. Handle 2318/2163053 (AperTO, Università di Torino). I found no DOI. The paper
  header and the table of contents give the author order above; the OpenAIRE record lists Rossi
  before Pescarollo. The header marks Aureli's affiliation as Accenture.
- **Tier:** B. The volume's preface says short papers had a double-blind review by one referee.
- **Read depth:** full text of the short paper, pp. 659 to 675, from the text layer of the
  proceedings PDF (sha256 in section 8). I did not read the reference list.
- **Design:** controlled. A field experiment at Accenture "between October and December 2025"
  (section 1, p. 660), run over one day by Microsoft Teams, with random assignment to three
  conditions. Table 1 (p. 666) gives 101 people working alone, 98 in same-seniority pairs and 92
  in mixed-seniority pairs, 291 in total. The paper calls the two kinds of pair homogeneous and
  heterogeneous teams. The pre-experiment survey had 330 participants and the
  post-experiment survey 291 (section 4, p. 668).
- **AI held constant:** AI access is constant across conditions. The tool is not fixed: Table 2
  (p. 667) lists six tool categories that participants chose among, led by Accenture Copilot 365
  (n = 226, 51.36%).
- **Mechanism varied:** team size and seniority composition. The one coordination rule inside
  pairs is the same for every pair, so the study does not vary it.
- **Strain scale:** none that I can call validated. The paper analyses three negative emotions
  (anxiety, frustration, stress) and a composite, measured before and after the task. It names no
  instrument and reports no response format or reliability for them. I searched the paper's text
  for "-point", "Likert", "validated", "adapted from", "Cronbach" and "alpha"; the only hit is the
  10-point rating that expert evaluators gave the deliverables.
- **Results (regression coefficients for the team condition against working alone; the paper
  marks p < 0.05 with two asterisks and p < 0.10 with one):**

  | Outcome | Team against alone (Table 6, p. 672) | Same-seniority pair (Table 8, p. 673) | Mixed-seniority pair (Table 8, p. 673) |
  |---|---|---|---|
  | Anxiety | −0.303 (SE 0.191), not marked | −0.436 (SE 0.215), p < 0.05 | −0.163 (SE 0.222), not marked |
  | Frustration | −0.591 (SE 0.225), p < 0.05 | −0.580 (SE 0.252), p < 0.05 | −0.602 (SE 0.262), p < 0.05 |
  | Stress | −0.463 (SE 0.198), p < 0.05 | −0.496 (SE 0.224), p < 0.05 | −0.428 (SE 0.227), p < 0.10 |
  | Negative emotions (composite) | −0.458 (SE 0.174), p < 0.05 | −0.515 (SE 0.194), p < 0.05 | −0.398 (SE 0.202), p < 0.05 |

  N is 289 or 290 in each model. The constants in Table 6, which stand for the change among people
  working alone, are 1.080 for frustration and 0.700 for stress, both marked p < 0.05. Positive
  emotions did not differ: enthusiasm β = 0.126 (SE 0.170), energy β = 0.179 (SE 0.181),
  excitement β = −0.050 (SE 0.190) (section 5.3, p. 671).
- **Quotations (object read: text layer of the proceedings PDF):**
  - "To address these questions we conducted an experiment within Accenture, where consultants were
    randomly assigned to teams consisted of either a single individual or two individuals working
    with AI, who could hold the same or different roles within the organization." (Abstract,
    Methodology, p. 659)
  - "Participants working in teams reported lower increases in frustration and stress compared to
    individuals, for whom both measures rose substantially." (Abstract, Results, p. 659)
  - "Organizations should treat team structure, not merely AI access, as a strategic lever for
    realizing AI's competitive value." (Abstract, Managerial implications, p. 659)
  - "First, our experiment relied on one-day virtual collaborations, which do not fully capture the
    day-to-day complexities of organizational. Second, we examined small, two-person teams
    specifically constructed for the experiment." (Abstract, Research limitations, p. 659)
  - "Participants were assigned to one of three work conditions (see Figure1): (1) working
    individually, (2) working in a homogeneous team, or (3) working in a heterogeneous team."
    (section 3.2, p. 667)
  - "All teams could use generative AI tools, including ChatGPT, Microsoft Copilot, and Amethyst
    Studio, an agent-based AI platform developed by Accenture." (section 3.2, p. 667)
  - "Within each team, one member was designated to share the screen, interact directly with the
    GenAI tools, and submit the final solution." (section 3.2, p. 668)
  - "In addition, the pre-survey includes measures of participants’ emotional states prior to the
    experiment (e.g., enthusiasm, anxiety, and stress), which serve as control variables to assess
    the emotional changes induced by the experimental task." (section 4, p. 668)
  - "For those working alone, frustration and stress increased significantly during the course of
    the experiment." (section 5.3, p. 671)
  - "both team structures significantly reduce negative emotional experiences relative to
    individual work." (section 5.4, p. 673)
- **Why it does not fill:** criterion 2 (team size and composition, with the coordination rule
  fixed) and criterion 5 (emotion ratings with no instrument reported).
- **Companion record, abstract only:** Pisano, P., Caligaris, M., & Berlinguer, L. (2026).
  "Applying Clinical Trial Logic for AI: how Randomized Controlled Experiments build organizational
  knowledge." The Consensus record prints the venue as "Italian Global Community of Knowledge
  Management" (Consensus id w:251fd853-28e7-4d50-9b23-526ee67a4259). Its abstract describes "291
  Accenture Italy consultants, randomly assigned to work individually with generative AI, in
  seniority-homogeneous pairs with AI, or in seniority-heterogeneous pairs with AI" and reports
  performance outcomes only. Full text blocked in Consensus; no DOI in the record.

### N2. Farach et al. (2026): a joint-use protocol for pairs, AI tool held constant

- **Reference as retrieved:** Farach, A., Cambon, A., and 3 others (2026). Scaffolding Human-AI
  Collaboration: A Field Experiment on Behavioral Protocols and Cognitive Reframing. arXiv
  2604.08678, version 2 of 19 Apr 2026, DOI 10.48550/arxiv.2604.08678 (Consensus id
  w:ad0f6b0f-b9e2-4966-bd80-074f8e21480f). The Consensus record names two authors; D2a prints the
  full author list at its line 150.
- **Tier:** C.
- **Read depth:** abstract (Consensus record) and the arXiv HTML page, by keyword passages in the
  abstract and sections 1, 3.1, 3.2, 3.4, 4 and 5.5. I did not read it end to end.
- **Design:** controlled. 388 employees in 194 pairs, 97 per condition (section 3.1). Pairs were
  randomized within functional area, but the control condition ran in the morning session and the
  treatment in the afternoon (section 3.2), which the authors treat as a confound (section 5.5).
- **AI held constant:** yes.
- **Mechanism varied:** a rule for how a pair uses the tool: the "Create-Out-Loud" protocol
  requiring joint AI use, against pairs working however they chose. This is a coordination
  mechanism in the sentence's sense.
- **Strain scale:** none. The surveys measured perceived productivity and flow (4 items, α =
  0.84), Copilot helpfulness (6 items, α = 0.87), future AI intent (3 items, α = 0.79) and beliefs
  (section 3.4). In the page text "burnout", "exhaust", "technostress", "stress", "NASA" and
  "well-being" occur 0 times. "Fatigue" occurs 4 times, each time as a possible confound or cause
  of attrition and never as a measure.
- **Quotations (object read: arXiv HTML page, version 2):**
  - "All participants had access to the same AI tool; we varied only the structure surrounding its
    use." (Abstract)
  - "A behavioral scaffolding intervention (a structured protocol requiring joint AI use within
    pairs) was associated with lower document quality relative to unstructured use and
    substantially lower document production." (Abstract)
  - "The experiment used a pair-level randomized design." (section 3.2)
  - "Treatment participants had just completed the more demanding Task A protocol, and fatigue or
    frustration from that experience may have carried over." (section 4, before section 4.2)
- **Why it does not fill:** criterion 5.

### N3. Yuan et al. (2025): four two-operator modes, NASA-TLX

- **Reference as retrieved:** Yuan, X., Zhang, X., He, J., & Sun, L. (2025). Effects of
  Dual-Operator Modes on Team Situation Awareness: A Non-Dyadic HMI Perspective in Intelligent
  Coal Mines. *Applied Sciences*, 15(24), 13222. DOI 10.3390/app152413222.
- **Tier:** A.
- **Read depth:** abstract (Consensus record) and the article HTML page, by keyword passages in
  sections 3.2, 3.5 and 4. I did not read it end to end.
- **Design:** controlled laboratory experiment with repeated measures; 60 participants in 30
  dyads; four working modes (Individual, Supervised, Cooperative, Divided-task Operation) across
  levels of task difficulty.
- **AI held constant:** the control-room interfaces are the same in every mode. The passages I
  read describe monitoring interfaces of an intelligent mine; they do not describe an AI assistant.
- **Mechanism varied:** how two operators share the task, including one mode in which one operator
  supervises the other. This is close to "who checks".
- **Strain scale:** weighted NASA-TLX, a workload index. No burnout, exhaustion, fatigue or
  technostress scale.
- **Results:** for overall workload the article prints a main effect of collaboration mode,
  F(1,3) = 17.665, p < 0.01, η² = 0.314, and no significant interaction with task difficulty,
  p = 0.247 (section 4).
- **Quotations (object read: MDPI article HTML page):**
  - "A total of 60 participants were recruited and randomly assigned into 30 dyads, with each dyad
    comprising one primary operator (Participant A) and one secondary operator (Participant B)."
    (section 3.5)
  - "Divided-task Operation resulted in the lowest overall workload, while Cooperative Operation
    produced lower workload than Individual or Supervised Operation." (section 4)
  - "dyadic collaboration reduces cognitive workload, with the task-sharing mode showing the lowest
    cognitive and temporal demands." (Abstract)
- **Why it does not fill:** criteria 4 and 5.

### N4. Zhu et al. (2026): fixed against rotating pair-programming roles, with and without AI support

- **Reference as retrieved:** Zhu, Y., Wu, C., Zhao, S., & Shang, X. (2026). AI-Supported
  Programming Environments and Pair Programming Role Strategies in Secondary School: An
  Exploratory Study. *Education Sciences*, 16(11), 1866. DOI 10.3390/educsci16111866.
- **Tier:** A.
- **Read depth:** abstract (Crossref record) and the article HTML page, by keyword passages. I did
  not read it end to end.
- **Design:** four classroom conditions that cross AI support (with, without) and role strategy
  (fixed, rotating); 198 eighth-grade students; eight weeks. One intact class stands for each
  condition, so condition and class cannot be separated.
- **AI held constant:** within the two AI-supported classes, yes.
- **Mechanism varied:** role strategy in pair programming, a named coordination rule.
- **Strain scale:** a cognitive load scale adapted from Morrison et al. (2014), with Cronbach's α
  of 0.883 (section 2.3.4 by position), and a programming anxiety scale from Choo and Cheung
  (1991) (section 2.3.5). No burnout, exhaustion, fatigue or technostress scale: none of those
  words, nor "NASA", occurs in the page text.
- **Results:** the two AI-supported classes did not differ significantly from each other in
  cognitive load or programming anxiety; the differences involve the class without AI and with
  fixed roles.
- **Quotations (object read: MDPI article HTML page):**
  - "Given that each classroom condition was represented by only one intact class, the analyses
    were framed as an exploratory comparison of four classroom conditions." (section not located)
  - "The non-AI/fixed-role classroom reported higher cognitive load than the non-AI/rotating-role
    and AI-supported/rotating-role classrooms, whereas the remaining pairwise differences were not
    statistically significant." (section not located)
  - "Regarding programming anxiety, the non-AI/fixed-role classroom reported significantly higher
    levels than each of the other three classrooms, whereas no significant differences were found
    among the latter." (section not located)
- **Related record:** the Mendeley Data set "The Effects of AI-Supported Programming Environments
  and Pair Programming Role Strategy on Secondary School Students’ Learning Outcomes" (DOI
  10.17632/ygxpw7fchj; creator printed as "Team, Research"; 2026) describes the same design and
  the same 198 students. I take it to be this article's data; neither record says so.
- **Why it does not fill:** criteria 1 (in part), 4 and 5.

### N5. Meşe et al. (2026): individual against peer-supported ChatGPT use

- **Reference as retrieved:** Meşe, S., Pan, Y., Meşe, C., & Sirganci, G. (2026). Comparing
  individual and peer-supported ChatGPT use in nursing case analysis: Effects on nursing
  diagnostic skills and cognitive load in a randomized controlled trial. *Nurse Education in
  Practice*, 96, 104949. DOI 10.1016/j.nepr.2026.104949.
- **Tier:** A. **Read depth:** abstract only (Consensus record).
- **Design:** randomized trial with three arms (individual; individual with ChatGPT; peer with
  ChatGPT); 108 nursing students randomized, 91 analysed; three weeks.
- **AI held constant:** across the two ChatGPT arms, yes. **Mechanism varied:** working alone
  against working with a peer.
- **Strain scale:** Cognitive Load Measurement Scale. The abstract reports no significant
  difference in cognitive load and an interaction with p = .936.
- **Why it does not fill:** criteria 2, 4 and 5.

### N6. Krzywdzinski et al. (2025): hierarchical against self-managed teams with AI assistance

- **Reference as retrieved:** Krzywdzinski, M., Wotschack, P., Gonnermann-Müller, J., & Gronau, N.
  (2025). How team organization influences the ability to solve automation failures: an
  experimental study on human–AI decision-making in teams. *AI & Society*, 41(4), 3605–3620. DOI
  10.1007/s00146-025-02761-5.
- **Tier:** A.
- **Read depth:** abstract (Consensus record) and the article HTML page, by keyword scan and
  passages in section 3. I did not read it end to end and did not find the sample size.
- **Design:** controlled laboratory experiment on a simulated production line.
- **AI held constant:** yes. **Mechanism varied:** team organization (hierarchical or
  self-managed), a rule for who decides.
- **Strain scale:** none. In the page text "NASA", "exhaust", "fatigue", "burnout" and
  "well-being" occur 0 times; "workload", "stress" and "strain" occur once each, none as a
  measure. Outcomes are productivity, product quality and communication.
- **Quotations (object read: Springer article HTML page):**
  - "The subjects were recruited individually and randomly assigned to a hierarchical or a
    self-managed team, in order to exclude that familiarity between team members influences the
    outcomes." (section 3)
  - "The work on the automated line was supported by an AI-based assistance system." (section 3)
- **Why it does not fill:** criteria 4 and 5.

### N7. Dell'Acqua et al. (2026): individual or two-person team, with or without AI

- **Reference as retrieved:** Dell’Acqua, F., Ayoubi, C., and 9 others (2026). The Cybernetic
  Teammate: A Field Experiment on Generative AI and Teamwork. *Organization Science*. DOI
  10.1287/orsc.2025.20702 (Consensus id w:04e38cd2-0306-4aba-a294-3d82453e82d0). Earlier versions:
  SSRN, DOI 10.2139/ssrn.5207588 as the Consensus record prints it; NBER, DOI 10.3386/w33641
  (Crossref record, April 2025).
- **Tier:** A. **Read depth:** abstract only (Consensus record). Consensus blocked the full text
  of both versions and the NBER PDF returned HTTP 403.
- **Design:** controlled. "a preregistered field experiment with 791 professionals at Procter &
  Gamble"; "professionals were randomly assigned to work either with or without AI, and either
  individually or with another professional in new product development teams" (Abstract).
- **AI held constant:** within the two with-AI arms. **Mechanism varied:** team size, as in N1.
- **Strain scale:** not established. "AI’s language-based interface prompted more positive
  self-reported emotional responses among participants" (Abstract). The abstract does not name the
  instrument and does not report the contrast between individuals with AI and teams with AI.
- **Why it does not fill, on what I read:** criterion 2, and criterion 5 as far as the abstract
  shows. The instrument and the with-AI contrast are in section 6 as an unverified lead.

### Corroboration from a review (weak)

de Melo, M. C., Da Rocha, M. A., and 2 others (2026). Field evidence comparing human-only,
human-human, and human-human-AI team configurations in organizational settings: a systematic
gap-mapping review. *Revista de Geopolítica*. DOI 10.56238/revgeov17n5-157 (Consensus id
w:1c95285c-36e9-4211-8d78-3aa0767fdf2f). Abstract only. It searched Scopus alone, screened 5,412
records and retrieved one full text. "The number of fully eligible studies meeting all
pre-specified criteria is zero." (Abstract). It did not find N1, N2 or N7, so I give it little
weight.

---

## 3. Restatement

The verdict is OPEN, so the sentence can stand. If the lead wants a sentence that names what the
nearest studies do, this one is true of everything in section 2:

> I found no controlled study that holds the AI tool constant, varies a specified coordination
> mechanism among people (who checks AI output, a handoff or sequencing routine, a shared artifact,
> a plan or a rule) rather than team size or composition, is set in AI-assisted knowledge work,
> and reports a validated burnout, exhaustion, fatigue or technostress scale; the nearest studies
> vary a joint-use protocol without measuring strain (Farach et al. 2026) or compare working alone
> with working in pairs and report unvalidated ratings of stress and frustration (Pisano et al.
> 2026), in the sources listed in section 4, searched on 2026-12-18.

---

## 4. Search log (all 2026-12-18)

### 4.1 Consensus `search` (27 queries, no filters; 915 records returned)

n is the number of records returned. I listed the title of every returned record and opened the
abstracts of those named. Ids are DOIs unless marked.

| # | Query | n | Items examined |
|---|---|---|---|
| 1 | work redesign intervention for employees using generative AI: role clarity, task division, review responsibilities; emotional exhaustion outcome with control group | 40 | Deng et al. 2025, 10.3389/fpubh.2025.1649342; Ebert, Bipp et al. 2025, 10.5465/amproc.2025.10292symposium; Zahs & Schmodde 2026, 10.1007/s11846-026-01004-1 |
| 2 | two humans sharing one AI assistant versus individuals each with AI assistant experiment workload fatigue dyad collaboration | 40 | Daryanto et al. 2026; Yousefi et al. 2025; Brady, Madathil & McNeese 2026; Riedl et al. 2026, 10.1145/3805039; Yao 2026 (thesis record) |
| 3 | four-eyes principle second human reviewer of algorithmic recommendations experiment professionals mental fatigue strain | 40 | none on target |
| 4 | human-human-AI triad versus human-AI dyad experiment pair programming with AI assistant held constant cognitive load fatigue | 50 | Daryanto et al. 2026, 10.1145/3772318.3791773; Mendeley Data 10.17632/ygxpw7fchj; Gardella et al. 2026; Brady et al. 2026, 10.1177/10711813261485919 |
| 5 | team-based reading workflow radiologists with AI: double reading, arbitration, consensus versus single reader with AI; radiologist fatigue or burnout measured | 50 | Brancato et al. 2025, 10.1016/j.ejrad.2025.112101; Wenderott et al. 2023; Liu et al. 2024, 10.1001/jamanetworkopen.2024.48714 (titles only) |
| 6 | technostress inhibitors intervention study artificial intelligence workplace quasi-experimental involvement facilitation team support | 50 | Pambudi et al. 2026, 10.15294/rji.v4i2.64092; Jeyam et al. 2026, 10.1145/3786583.3786899 |
| 7 | collaboration script or assigned roles for groups using ChatGPT (prompter, verifier, reviewer) randomized experiment mental fatigue cognitive load stress | 50 | Meşe et al. 2026; Cao et al. 2024, 10.1109/cste62025.2024.00036; Zhao et al. 2025, 10.1145/3766557.3766632; Zhang, Wang & Chen 2026, 10.1080/10494820.2026.2664840; Cajas Bravo et al. 2025, 10.3390/educsci15091223 |
| 8 | team structure and role allocation among multiple human operators supervising the same automation or AI agents experiment fatigue workload shared versus divided responsibility | 50 | Krzywdzinski et al. 2025; Yuan et al. 2025; More et al. 2026, 10.1177/10711813261485932; Marupudi et al. 2026, 10.1177/10711813261475191; Donat-Bouillud & Amokrane 2026, 10.3390/electronics15112452; Yousefi et al. 2025, 10.1145/3716553.3750776 |
| 9 | difference-in-differences teams that adopted review rota or designated AI output checker versus teams without, employee exhaustion burnout survey generative AI rollout | 50 | none new (scribe trials, surveys) |
| 10 | AI champion or superuser peer support role during AI tool implementation compared with sites without; staff burnout or technostress measured | 40 | Brunner et al. 2026, 10.1093/jamia/ocag071 (not AI) |
| 11 | auditors or accountants experiment review process of AI-generated evidence preparer reviewer team stress fatigue workload | 40 | Li 2025 (AMCIS); Choi et al. 2026, 10.1111/1475-679x.70052 |
| 12 | mob programming or team code review rules with LLM coding assistant controlled experiment developer exhaustion wellbeing scale | 40 | Alami et al. 2026, 10.1145/3830405; 10.1109/esem64174.2025.00013 |
| 13 | nonequivalent control group quasi-experimental study nurses AI-based nursing record system with team nursing or handover protocol burnout fatigue | 0 | "No results found" |
| 14 | teachers collaborative lesson planning with generative AI versus individual use quasi-experiment teacher technostress burnout emotional exhaustion | 30 | none controlled on target |
| 15 | 人机协作 团队 分工 审核 生成式人工智能 情绪耗竭 工作倦怠 实验 干预 | 30 | Spiliotopoulou et al. 2026, 10.2139/ssrn.6197938; Han et al. 2024, 10.1145/3613904.3642133; Guffler et al. 2024, 10.5465/amproc.2024.13230abstract |
| 16 | customer service agents AI assist with supervisor escalation or team review rules job redesign field experiment emotional exhaustion strain | 25 | none on target; Wang et al. 2026, 10.2139/ssrn.6745878 (in D2a) |
| 17 | group versus individual human oversight of AI decisions experiment two reviewers shared responsibility effort fatigue stress measured | 25 | Chiang et al. 2023, 10.1145/3544548.3581015 |
| 18 | team training or structured briefing routine for teams working with AI decision support randomized experiment perceived stress workload exhaustion professionals | 25 | none on target |
| 19 | translators post-editing machine translation with separate reviser versus self-revision workflow comparison stress fatigue scale professional translators | 20 | Girletti 2024, 10.13097/archive-ouverte/unige:175505 |
| 20 | radiology department workflow redesign with AI triage: case assignment, subspecialty rotation, peer consultation; radiologist burnout Maslach before and after with comparison group | 20 | Law et al. 2024, 10.1007/s10278-023-00917-7 (automatic assignment, no strain measure); rest reviews and surveys |
| 21 | lawyers or legal professionals generative AI randomized experiment supervision review by senior colleague workflow stress exhaustion | 20 | Taş, Memmert & Bittner 2026, 10.1007/s12525-026-00915-x; Autor et al. 2026 (NBER w35720 per the record) |
| 22 | consultants randomized to use generative AI individually or in pairs field experiment stress team collaboration Accenture | 30 | Pisano et al. 2026 (two records, Consensus ids w:ce0aa70b-28c4-4e67-a6eb-c156ca15a8bd and w:251fd853-28e7-4d50-9b23-526ee67a4259); Farach et al. 2026; de Melo et al. 2026; Bekker 2026 (title only) |
| 23 | community of practice or peer support group for employees using generative AI at work intervention controlled evaluation technostress exhaustion | 30 | Pambudi et al. 2026; Cajas Bravo et al. 2025; none on target |
| 24 | shared versus individual accountability for checking AI output in teams experiment emotional exhaustion ego depletion fatigue scale | 30 | Kozuka 2026; Zhang 2026; Nyilasy 2026 (titles only); none on target |
| 25 | 간호사 인공지능 업무 팀 소진 피로 비동등성 대조군 유사실험 | 30 | Kim, Cha & Baek 2026, 10.2196/85986 (AI-selected CBT app for nurse burnout; the AI is the treatment); none on target |
| 26 | Mensch-KI-Teaming Arbeitsteilung Rollenverteilung Team Beanspruchung Erschöpfung Experiment Wissensarbeit | 30 | Ju & Aral 2025, 10.2139/ssrn.5187466; Dell'Acqua et al. 2026; Hedley et al. 2024, 10.31234/osf.io/s32yc_v1; none on target |
| 27 | security operations or intelligence analysts teams with AI triage tool: tiered versus flat team structure, shift handover protocol experiment analyst burnout fatigue | 30 | 10.2139/ssrn.7512166 (AI against no AI, NASA-TLX); Tariq et al. 2025, 10.1145/3723158 (review); none on target |

Queries 1 to 3 ran with full-text excerpts on; the rest ran with them off.

### 4.2 Consensus `get_full_text` (3 calls, 7 records)

| Record | Result |
|---|---|
| Daryanto et al. 2026 (w:48d79415-ac47-4595-bc04-a85cb9e28342) | 6 passages, 1,083 words; measures are the Collaborative Learning Scale and the Social Presence Questionnaire |
| Krzywdzinski et al. 2025 (w:cef66c68-10ff-41f6-b3c6-58b8e7f1713f) | no matching passages; I read the Springer page instead |
| Yuan et al. 2025 (w:0cb3d674-c070-402c-8b90-11bc02f401be) | no matching passages; I read the MDPI page instead |
| Pisano et al. 2026, both records | blocked: not open access; I found the proceedings PDF through OpenAIRE instead |
| Dell'Acqua et al., *Organization Science* and SSRN records | blocked: not open access |

### 4.3 PubMed E-utilities (2 queries)

| Tag | Query (shortened) | n | Result |
|---|---|---|---|
| p01 | MeSH: burnout, occupational stress, fatigue or mental fatigue AND artificial intelligence or generative AI terms AND patient care team, workflow or professional role AND controlled designs, 2022 to 2026 | 1 | Glaros et al. 2023 (telerobotic mission); not relevant |
| p02 | title and abstract: AI terms AND team-based, role clarity, task shifting, pre-review, second reader, huddle or rotation AND burnout scale terms | 9 | none on target; nearest Tafvelin et al. 2026, 10.1177/10519815261488811 (survey) |

### 4.4 Europe PMC REST API (1 query)

Full-text query combining generative AI or human-AI terms, role and team-structure terms (role
assignment, role rotation, team structure, division of labour, second reviewer), named burnout,
technostress and fatigue instruments, and design terms, 2023 to 2026: 12 hits. Seven are
conference abstract books; none of the other five is on target (for example 10.2196/86091, a
framework for evaluating AI clinical documentation).

### 4.5 CORE API v3 (10 topic queries, 2 lookups)

CORE searched metadata only, so long AND-queries returned nothing.

| Tag | Query (shortened) | n | Result |
|---|---|---|---|
| c01 | generative AI terms AND burnout terms AND team or reviewer terms AND design terms | 0 | |
| c02 | human-AI terms AND role, handoff or verification terms AND strain terms AND design terms | 0 | |
| c03 | "generative AI" AND burnout, from 2023 | 142 | check that the source works |
| c04 | "generative AI" AND burnout AND team AND experiment, from 2023 | 0 | |
| c05 | "generative AI" AND burnout AND team | 5 | 3 listed; none on target |
| c06 | "generative AI" AND burnout AND experiment | 3 | none on target |
| c07 | "generative AI" burnout team experiment (no operators) | 4,388,703 | too broad; not read |
| c08 | generative AI terms AND (burnout OR exhaustion OR technostress) | 413 | 3 listed; I narrowed the query (c09, c10) and did not page through |
| c09 | AI terms AND strain terms AND team or work-design terms AND design terms, theses only | 16 | none relevant |
| c10 | same without the thesis filter | 22 | none on target (Chin et al. 2026 trial protocol; Pambudi et al.; Deng et al.) |
| pis3, pis4 | "dual-purpose" AND teammate AND GenAI; Pisano AND Caligaris AND Accenture | 0, 0 | |

### 4.6 Crossref API

| Scan | Records | Result |
|---|---|---|
| Zeitschrift für Arbeitswissenschaft (ISSN 0340-2444), records matching AI and strain terms | 23 | Bentler, Aksu & Maier 2026, 10.1007/s41449-026-00526-4 (the AI's design varies) |
| Zeitschrift für Arbeits- und Organisationspsychologie (0932-4089) | 3 | Schrade, Walczok & Bipp 2026, 10.1026/0932-4089/a000456 (appraisal manipulated) |
| Gruppe. Interaktion. Organisation. (2366-6145) | 17 | Watermann, Kubowitsch & Lermer 2025, 10.1007/s11612-025-00806-3 (conceptual); 10.1007/s11612-026-00886-9 |
| Gedrag & Organisatie (0921-5077) | 0 | |
| Zentralblatt für Arbeitsmedizin (0944-2502) | 1 | not relevant |
| HICSS proceedings (DOI prefix 10.24251), 300 of 659 fetched | 300 | Min, Kim, Lee & Kang 2026, 10.24251/hicss.2026.082 (the AI varies) |
| Academy of Management Proceedings: "generative AI team burnout exhaustion experiment" (150 of 1,856); "artificial intelligence human-AI collaboration team coordination well-being strain field experiment" (150 of 806); "generative AI artificial intelligence human-AI" from 2024 (1,000 of 1,843) | 1,300 | titles only, because the records carry no abstracts; no title names a controlled coordination study with a strain outcome. Nearest titles: 10.5465/amproc.2026.11911abstract, 10.5465/amproc.2026.19570abstract, 10.5465/amproc.2026.16718abstract, 10.5465/amproc.2026.17571abstract, 10.5465/amproc.2024.306bp |
| Free-text German query (15 rows) | 15 | book chapters; not relevant |
| Title lookups for Pisano et al. (2 queries) | 12 | no matching record |
| Title lookup for the article behind the Mendeley data set | 8 | found Zhu et al. 2026, 10.3390/educsci16111866 |
| DOI lookups to confirm references in sections 2 and 5 | 19 | 18 confirmed; 10.13097/archive-ouverte/unige:175505 is not a Crossref DOI |

### 4.7 J-STAGE search API (5 queries, from 2022)

| Query | n | Result |
|---|---|---|
| 生成AI バーンアウト | 39 | none on target |
| 生成AI 疲労 チーム | 121 | first 40 read; none on target |
| 人工知能 テクノストレス 介入 | 2 | none on target |
| AI 業務 役割分担 疲労 対照群 | 72 | first 40 read; none on target |
| 生成AI 確認作業 負担 ストレス | 16 | none on target |

Most hits are conference abstract books matched on full text.

### 4.8 ISRCTN registry API (4 queries)

| Query | n | Result |
|---|---|---|
| artificial intelligence burnout team | 1 | ISRCTN11098754 (AI care-call service); not on target |
| generative AI burnout | 1 | ISRCTN60113237 (ambient AI scribe, patient experience); not on target |
| AI workflow staff burnout | 0 | |
| large language model clinician exhaustion | 0 | |

### 4.9 OSF preprints through SHARE (9 queries)

Five multi-word queries returned 0 (for example "generative AI team experiment burnout" and
"human-AI team verification role fatigue"). "generative AI burnout" returned 3 and "AI
technostress" returned 3, including osf.io/kp7zs (a scale-development preprint on AI fatigue);
none on target. "generative AI exhaustion team" and "AI fatigue team" returned 0.

### 4.10 AEA RCT Registry (HTML search, 3 queries)

| Query | n | Result |
|---|---|---|
| Accenture generative AI | 1 | trial 14530 (software developers); not this design |
| generative AI pairs individuals consultants | 0 | |
| generative AI team size seniority | 2 | trials 12495, 20199; unrelated |

I found no registration for the Pisano et al. experiment.

### 4.11 OpenAIRE, HAL and DataCite

| Source | Query | n | Result |
|---|---|---|---|
| OpenAIRE | generative AI team experiment burnout exhaustion, from 2023 | 0 | |
| OpenAIRE | generative AI burnout | 200 | first 12 read; none on target |
| OpenAIRE | AI teamwork stress experiment | 4 | found Pisano et al. 2026 with a link to the proceedings PDF |
| OpenAIRE | human-AI team workload roles | 12 | none on target |
| OpenAIRE | title lookup: dual-purpose teammate working with GenAI | 1 | Pisano et al. 2026, handle 2318/2163053 |
| HAL | three French and English multi-word queries | 0 each | |
| HAL | IA générative épuisement professionnel | 1 | hal-05614110; not on target |
| HAL | generative AI burnout | 4 | none on target |
| HAL | intelligence artificielle technostress | 0 | |
| DataCite | DOI 10.17632/ygxpw7fchj | 1 | data set description (see N4) |

### 4.12 Web search (5 queries)

| Query | Result |
|---|---|
| dissertation OR thesis "generative AI" teams experiment "reviewer" OR "verification role" OR "role rotation" "emotional exhaustion" OR "burnout" OR "technostress" manipulated team condition AI held constant | no filling study |
| EAWOP 2025 OR SIOP 2026 abstract field experiment team "work design" intervention "generative AI" OR "Copilot" "emotional exhaustion" control group teams norms roles | no filling study |
| "Künstliche Intelligenz" Arbeitsgestaltung Team Rollen "Erschöpfung" OR "Beanspruchung" Experiment OR Interventionsstudie Kontrollgruppe KI-Assistenz Sachbearbeitung 2025 2026 | framework documents from Fraunhofer IAO and VBG, seen in search summaries only |
| "A dual-purpose teammate: working with GenAI" Pisano Caligaris Accenture consultants frustration stress | paper not found |
| Pisano Caligaris Accenture Italy 291 consultants generative AI individually or in pairs randomized experiment seniority homogeneous heterogeneous stress frustration working paper | paper not found |

### 4.13 Sources that failed

| Source | What happened |
|---|---|
| OpenAlex | HTTP 429 (budget exhausted) |
| Semantic Scholar | HTTP 429 |
| DBLP API | returned a bot-check page; not bypassed |
| Scholar Gateway | not tried; the brief says it denies access |
| Thesis portals | DART-Europe and OATD returned HTTP 403 bot-check pages; PQDT Open returned HTTP 521; DiVA returned a bot-check page; the NDLTD search address returned HTTP 404. I searched none of them. I did not search EThOS. |
| NBER | the working-paper PDF for Dell'Acqua et al. returned HTTP 403; not bypassed |
| arXiv API | two lookups (a title search and an id lookup) returned no entries I could read |
| Consensus | query 13 returned "No results found"; full text blocked for the records in 4.2 |

### 4.14 Pages and files fetched

Each site's robots.txt allowed the path under the plain user agent.

| Object | Address |
|---|---|
| Proceedings PDF holding Pisano et al. | https://www.sijmsima.it/wp-content/uploads/2026/07/SinergieSIMA-Conference-Proceedings-2026-2.pdf |
| Farach et al., HTML, version 2 | https://arxiv.org/html/2604.08678 |
| Yuan et al., article page | https://www.mdpi.com/2076-3417/15/24/13222/htm |
| Zhu et al., article page | https://www.mdpi.com/2227-7102/16/11/1866/htm |
| Krzywdzinski et al., article page | https://link.springer.com/article/10.1007/s00146-025-02761-5 |

---

## 5. Near misses (one line each on why not)

Abstract only unless marked. Consensus record is the object read unless marked.

- **Daryanto et al. (2026)**, CHI, 10.1145/3772318.3791773 (passages read). Within-subjects, 20
  participants, one human with AI against two humans with a shared or a personal AI agent.
  Outcomes are the Collaborative Learning Scale (F(2,37) = 7.31, p < .01) and social presence. No
  strain scale; programming learners.
- **Marupudi et al. (2026)**, HFES Proceedings 70(1), 1866–1871, 10.1177/10711813261475191. One
  operator with one agent against three operators with six agents and a shared queue. NASA-TLX
  only; team size and agent count change together; not knowledge work.
- **More, Lau, Foti & Williams (2026)**, HFES Proceedings 70(1), 366–370,
  10.1177/10711813261485932. Shared against centralized leadership over task allocation in
  multiagent systems, 46 participants. Performance outcomes; no strain scale.
- **Yousefi et al. (2025)**, ICMI, 395–404, 10.1145/3716553.3750776. 54 participants in four team
  configurations (human only, two humans, human with agent, two humans with agent). Confidence,
  satisfaction and accountability; no strain scale.
- **Chiang, Lu, Li & Yin (2023)**, CHI, 10.1145/3544548.3581015. Groups against individuals with
  the same AI in recidivism risk assessment. Accuracy, reliance and accountability; no strain
  scale; crowd workers.
- **Zhang, Wang & Chen (2026)**, *Interactive Learning Environments* 34(8), 6346–6377,
  10.1080/10494820.2026.2664840. In-service teachers; a role-based strategy for collaborative
  learning with generative AI; quasi-experimental. Outcome is academic performance; the abstract
  does not say whether the comparison group used generative AI.
- **Cao, Liang, Wang & Luo (2024)**, CSTE, 155–160, 10.1109/cste62025.2024.00036. Role strategy in
  ChatGPT-assisted online discussions. "role assignment did not have a significant effect on
  students' learning experience" (Abstract). Students; no strain scale.
- **Zhao et al. (2025)**, 10.1145/3766557.3766632. Randomized role rotation, 128 students. Not
  AI-assisted work.
- **Spiliotopoulou, Kraft, Mankad & Zheng (2026)**, SSRN, 10.2139/ssrn.6197938. Laboratory
  experiment; working with a generative AI assistant against working with a human collaborator;
  "validated psychological scales"; "collaboration with GenAI significantly reduces mental
  well-being relative to human-human collaboration" (Abstract). The AI is the factor, so it is not
  held constant.
- **Cajas Bravo et al. (2025)**, *Education Sciences* 15(9), 1223, 10.3390/educsci15091223. Eight
  lecturers, reversal design; a ChatGPT summarizing workflow lowers digital fatigue on the FDU-24
  (Tau-U = −0.79). The AI workflow is the treatment.
- **Pambudi et al. (2026)**, *Recursive Journal of Informatics* 4(2), 149–155,
  10.15294/rji.v4i2.64092. Peer facilitators and technostress, 33 students, before and after
  (Z = −2.151, p = .032). No control group.
- **Brady, Madathil & McNeese (2026)**, HFES, 10.1177/10711813261485919. Fatigue is manipulated,
  not measured as an outcome of a coordination factor.
- **Bentler, Aksu & Maier (2026)**, *Zeitschrift für Arbeitswissenschaft* 80(2), 221–235,
  10.1007/s41449-026-00526-4. Vignette experiment, N = 231, high against low human-centred design
  of an AI for personnel scheduling. The AI's design varies.
- **Min, Kim, Lee & Kang (2026)**, HICSS, 10.24251/hicss.2026.082. Experiment on AI assistant
  intelligence, AI literacy and technostress. The AI varies.
- **Deng et al. (2025)**, 10.3389/fpubh.2025.1649342. Ways an AI delivers information and
  emotional exhaustion. The AI varies.
- **Girletti (2024)**, thesis, 10.13097/archive-ouverte/unige:175505 as the record prints it.
  Post-editing against revision in translation; satisfaction; no strain scale and no controlled
  variation of who revises.
- **Taş, Memmert & Bittner (2026)**, *Electronic Markets* 36(1), article 58,
  10.1007/s12525-026-00915-x. A nine-step oversight protocol built from 15 interviews. Not a
  controlled evaluation.
- **Law et al. (2024)**, 10.1007/s10278-023-00917-7. Automatic assignment of CT examinations to
  radiologists against a historical control. A sequencing rule, but no strain measure and no AI
  reading tool.
- **Jeyam et al. (2026)**, 10.1145/3786583.3786899. 26 interviews. Not controlled.
- **Hedley, Eidels et al. (2024)**, PsyArXiv, 10.31234/osf.io/s32yc_v1. Division of labour in
  human-human against human-machine teams in a paddle game. The teammate varies; no strain scale.
- **10.2139/ssrn.7512166 (2026)**. Tier-1 security triage with and without AI assistance,
  NASA-TLX. The AI is the factor.
- **Kim, Cha & Baek (2026)**, *JMIR mHealth and uHealth*, 10.2196/85986. Randomized trial of an
  AI-selected CBT app for nurse burnout, n = 125. The AI is the treatment, not a work tool held
  constant.

---

## 6. Unverified leads (do not count toward the verdict)

- **UNVERIFIED. Dell'Acqua et al. (2026), emotion instrument and the with-AI contrast.** I read
  only the abstract. I do not know which instrument measured emotional responses or whether the
  paper reports individuals with AI against teams with AI on negative emotions. This is the lead
  most worth a hand-check, because the design has the same contrast as N1 in a larger sample. A
  web-search summary quoted effect sizes for this paper; I did not see them in a source and do not
  repeat them.
- **UNVERIFIED. Pisano et al. (2026), survey wording.** The paper does not print the emotion
  items, their response format or whether the regressions account for two people sharing a pair.
  Only the authors can supply these.
- **UNVERIFIED. Bekker (2026).** A Consensus record for a randomized study in consulting; I saw
  the title only.
- **UNVERIFIED. "CEUR-WS Vol-4268, HYBRID2-paper3".** A web-search summary described pairs working
  with a speech-based generative AI agent and a technostress measure. I did not open the paper.
- **UNVERIFIED. Yuan et al., Zhu et al., Farach et al., Krzywdzinski et al., end-to-end reads.** I
  read these by keyword passages. A measure named with words I did not search for would have
  escaped me.
- **UNVERIFIED. Meşe et al. (2026) full text.** Abstract only; the numbers in N5 are the
  abstract's.
- **UNVERIFIED. Academy of Management Proceedings abstracts.** Crossref holds titles only. The
  five nearest titles in section 4.6 could describe a filling study; I could not read them.

---

## 7. Limits of this search

- **Read depth is uneven.** Full text: Pisano et al. Keyword passages from the full text: Farach
  et al., Yuan et al., Zhu et al., Krzywdzinski et al., Daryanto et al. Abstract only: everything
  else, including Dell'Acqua et al. and Meşe et al.
- **Most Consensus records were read at title level.** I opened an abstract only when the title
  suggested a controlled design with people arranged in more than one way.
- **Theses are thinly covered.** Five thesis portals refused automated access. CORE's thesis
  filter returned 16 records, and I noted two thesis records among the Consensus results.
- **Conference programs are thinly covered.** I did not search the EAWOP, SIOP, ICIS, ECIS or CSCW
  programs directly. HICSS and the Academy of Management Proceedings were scanned through
  Crossref, the latter by title only; DBLP was unavailable.
- **Non-English coverage is thin.** One Chinese, one Korean and one German query in Consensus,
  five Japanese queries in J-STAGE, five German and Dutch journal scans and six HAL queries. I did
  not reach CNKI, RISS, KCI or CiNii. J-STAGE matched mostly abstract books on full text.
- **Registries.** ISRCTN and the AEA registry only; D2a covered ClinicalTrials.gov and OSF
  registrations.
- **OpenAlex and Semantic Scholar were unavailable**, so I ran no citation chase from Farach et
  al., Dell'Acqua et al. or Pisano et al.
- **The word "validated" carries weight.** N1 reports stress and frustration ratings. If the
  authors used a published instrument and did not say so, N1 would move closer to the claim,
  though it would still vary team size and not a coordination mechanism.

---

## 8. Objects read (sha256 of the saved file)

Saved in the session scratchpad, outside the repo.

| Object | sha256 |
|---|---|
| Sinergie-SIMA 2026 proceedings PDF (88,431,072 bytes; 2,066 pages), holding Pisano et al. on pp. 659–675 | 25e7b5321f510653007f6e01c789f1e57565690ac8e43addd857560e84ef5481 |
| Farach et al., arXiv HTML page, version 2 (300,909 bytes) | 80e4aa199435148d70114c85e076374b063bd55044a952c6e0a76b4951824d69 |
| Yuan et al., MDPI article page (696,536 bytes) | eabb02674c017f6dbc6deecb60c28e35ec434c345a24169df4a6e4d5a1bebc4e |
| Zhu et al., MDPI article page (615,264 bytes) | 5f346b2a31a94d8154baebab803cbb8a690deb2d84acf297f35c773d37bc35d4 |
| Krzywdzinski et al., Springer article page (510,414 bytes) | 32f97b4249317966c4a438f7d8029f005e97ca228848dc51cd1952225ea9149b |

Consensus records read as abstracts are identified by DOI or Consensus id in sections 2, 4 and 5.

---

## Checks run

I ran these read-only checks on this file after writing it. "Retrieved material" means the tool
results in the session transcript, the Consensus results saved by the session, and the text layers
of the five objects in section 8.

| Check | Result |
|---|---|
| Quotations | Above this section the file holds 206 double quotation marks, an even number. Of the 103 quoted segments, 37 are 40 characters or longer; all 37 occur verbatim in retrieved material after I normalised white space, dashes and curly quotes. I did not compare the shorter segments (search terms and labels). |
| DOIs | 57 distinct DOIs; each occurs in retrieved material. |
| Other identifiers | 8 Consensus ids, 2 ISRCTN numbers, 3 AEA trial numbers, the HAL id, the handle, the ISBN and the OSF id each occur in retrieved material. |
| Numbers in sections 2 and 5 | 15 numbers from abstracts (sample sizes and test statistics) each occur in the record that carries the DOI they are cited with. 49 numbers taken from the full texts of N1 to N4 (coefficients, standard errors, sample sizes, test statistics and reliabilities) occur in the saved text layers of those four objects. The statistic for Daryanto et al. occurs with spaced mathematics ("7 . 31"); I read the passage (their section 5.1) to confirm F(2, 37) = 7.31, p < .01. |
| Arithmetic | The cells of Table 1 in N1 sum to 101, 98 and 92, and to 291 in total. The n column of section 4.1 sums to 915. |
| Structure | Sections 1 to 8 and this section are present; the file contains no emoji. |

What I did not check:

- The page numbers for N1 come from the position of page footers in the text layer of the PDF. I
  did not view the PDF pages.
- Three quotations in N4 have no section locator.
- Git cannot show that this is the only file I changed, because the whole library directory is
  untracked in the outer repo. I wrote this file and nothing else under the repo.
