# cmr_algorithmacy facets

> **[Built by Claude (Fable subagent), 2026-12-18, stage S1 of run `cmr-lib-2026-12`. A working note for
> the lead and the authors; it is not manuscript prose.]** S2 searches from this file
> (`tools/search.py Fn --from FACETS.md` reads the backticked lines under each `**Queries:**`) and S3
> triages against it.
>
> Marks. **Anchors** name only works that `../SOURCE.md` or `CITED_WORKS.md` cites; where those files
> offer none, the line says "to be found". **Pointers** are cards another lab library already holds,
> found today by searching titles and first authors in `registry.tsv`; key, library and read depth are
> the registry's (for the `spaces` notes and `huang2026from`, where the registry gives no depth, the
> depth is the card's own statement), and "card read" marks the few I opened. I did not open the other
> cards, so what they contain is inferred from their titles. **Leads [OA]** are records OpenAlex returned
> today in a short probe (title, year, venue and DOI as returned; none read; a title ending "…" was cut
> at 120 characters by my printout). **[CR]** is a Crossref record fetched today. No title, author, year
> or DOI below comes from memory. The wording of the queries does come from my knowledge of the fields,
> as the brief allows: a query is a guess about where to look, not a claim that a work exists.
>
> **Questions** are plain-language variants for Consensus and Semantic Scholar. `tools/search.py` does
> not read them.

## What the library is for

The editor's reading (`../EDITOR_REPLY.md`, line 11): AI "exhausts them when they relate to it as a
subordinate machine that must be constantly supervised rather than as part of a coordinated
human–algorithmic work system." The editor then asks two things (line 13): (a) what the research
reveals about organizing human–AI work differently, and (b) what managers could do.

The library must find and prove a gap around that reading: an open problem that is serious, interesting
and not already answered, which the article can fill. The gap supplies the Complication and the Concern
of the Lange–Pfarrer 5Cs introduction (SOURCE outline §1). Later stages try to kill every candidate
gap, so each facet states what it must establish and what would count against the gap.

## Terms held fixed in this file

- **Supervision**: the worker stands outside the AI's work and checks, corrects and answers for its
  output. SOURCE calls this the "supervisory mode"; Bedard et al. (2026) call it "oversight" (card
  `bedard2026`).
- **Coordinated work**: the editor's "coordinated human–algorithmic work system"; SOURCE's
  "participatory mode". SOURCE describes it in one sentence (line 450) and names no measure. F4 and F6
  must find a definition a study could measure and a manager could apply, or show that none exists.
- **Strain**: burnout, exhaustion, mental fatigue, technostress or cognitive overload. Each card
  records which of these the study measured and how.
- **Use volume**: how much a worker uses AI (hours, share of tasks, number of tools).
- **The asymmetry**: comparable use volume, opposite strain.

## Claims the library serves (research notes, not prose for the paper)

- **c1 The asymmetry exists.** Among workers with comparable use volume, some report relief and some
  report strain. *Status:* SOURCE rests it on Bedard et al. (2026), a cross-sectional self-report
  survey in a practitioner magazine (`bedard2026`, lima, card read). It needs peer-reviewed or
  longitudinal support. F2, F12.
- **c2 Supervision, not use volume, drives the strain.** *Status:* the same single source. Its
  construct, "AI brain fry", is defined as fatigue from "excessive use or oversight", and it reports
  productivity falling beyond three tools (card), so use volume is in the source too. The claim needs
  studies that measure both and separate them. F1, F2, G.
- **c3 Checking AI output is labour**: a distinct share of AI-assisted work that falls on the
  individual worker. *Status:* Lee et al. (2025) support it qualitatively (`lee2025impact`, card read:
  a shift toward verification and "task stewardship"), though the same study has workers rating most
  activities less effortful with AI. F1, F11, F13.
- **c4 Human factors research already knew that supervising automation is costly, and part of that
  knowledge does not transfer.** This is the novelty threat stated as a claim. The library must show
  what was known (F3), which remedies were proposed (F9), where earlier professions met the same shift
  (F13), and what differs when the supervised output is the worker's own knowledge product.
  *Status:* the lab holds Bainbridge (1983) and a 2024 paper that maps her ironies onto generative AI
  (`simkute2024ironies`, card read), so the transfer is already in print for productivity loss.
  Possibly open: strain as the outcome, and remedies above the interface.
- **c5 The mode of collaboration is a variable**: it can be defined, measured and shown to moderate
  performance and strain. *Status:* SOURCE's evidence is Dell'Acqua et al. (2026), which the lab has
  read only as an abstract; the abstract reports a contrast between tasks, not between modes
  (`dellacqua2026`, card read). F4.
- **c6 Existing accounts each explain part of the asymmetry and none explains all of it**: workload
  and job demands–resources, technostress, supervisory control, and individual or task differences
  (self-efficacy, AI literacy, expertise, the task frontier). *Status:* SOURCE asserts it (line 439)
  against a workload account that "predicts uniformly", which is probably too weak a rival (W5). F2,
  F6, F12.
- **c7 Organizations install supervision.** Oversight rules, accountability for AI output and the
  "manager of agents" framing put the worker in the supervisor's seat. The posture is a design choice,
  so a manager can change it. *Status:* not in SOURCE. F10, F11.
- **c8 Coordination and work-design theory supply levers** that no one has tested against AI-related
  strain: mechanisms (plans and rules, objects, roles, routines, proximity) and the conditions they
  create (accountability, predictability, common understanding), plus demands and resources.
  *Status:* Okhuysen and Bechky (2009) is in SOURCE and carded in full (`okhuysen2009`, research; the
  mechanisms and conditions above are that card's summary). Its application to human–AI work is to be
  found. F6, F9.
- **c9 Managers lack evidence-based design levers.** Tested interventions on AI-related strain are
  few, and practitioner advice runs ahead of the evidence. *Status:* SOURCE §7 proposes four moves and
  cites no intervention study. F7, F8.
- **c10 Coordinated work is triadic.** In coordinated work other people (teammates, clients,
  reviewers) work through the same AI; supervision is the dyadic reading of the same tool. This claim
  is the bridge from the editor's reading to algorithmacy. *Status:* SOURCE asserts it once (line 450)
  with no source. F4, F5.
- **c11 The target venues have not printed the argument.** *Status:* today's probe found a 2026 CMR
  article on workers orchestrating AI agents (F8 leads), unread. F8.
- **c12 The gap.** No prior work both (i) explains AI-related strain by supervision versus coordinated
  work, with use volume held apart, and (ii) derives organizational design levers from that
  explanation. *Status:* untested. The probe returned at least three titles that S3 must read before
  anyone writes the claim (G leads). G.

## Candidate gaps (hypotheses for the adversarial stage, each with its kill test)

- **Gap A, explanation.** Studies relate AI use to strain in both directions, and no account explains
  who is strained once use volume is held apart from supervision. *Killed by* a peer-reviewed study
  that measures oversight load and use volume together and already attributes the strain to oversight.
- **Gap B, transfer.** Human factors established the cost of supervising automation for operators of
  physical processes, and its remedies address one operator and one machine. I hypothesise three
  differences for knowledge workers supervising generative AI: the output is their own work product,
  every output needs judging (not a rare failure), and other people depend on it. No organizational
  remedy has been derived for that case. *Killed if* F9 or F13 shows organizational remedies with
  strain outcomes already in print.
- **Gap C, the prescription paradox.** Governance rules tell organizations to keep a human in the
  loop, and management advice tells workers to manage their agents. Both install supervision, which
  the strain evidence indicts, and no one has set the two side by side. *Killed if* the oversight
  literature already counts the overseer's strain as a cost and offers an alternative.
- **Gap D, levers.** Managers have advice and no tested levers; coordination theory names levers no
  one has tested against strain. *Killed by* intervention studies (F7), or by a management-venue
  article that already gives a coordination playbook aimed at strain. `zhengrichter2025` gives one
  aimed at performance (card read; the card is abstract only).
- **Gap E, the triad.** No one has tied the contrast between supervision and coordinated work to
  whether AI use is solitary or shared among people who coordinate through the tool. *Killed if*
  "teammate versus tool" already covers it, or if team-level studies of generative AI already report
  strain.

Gaps A to D stand without algorithmacy. Gap E is the one that needs it (Decision 8).

## Where the claims sit

| Facet | Claims | 5Cs slot it feeds | Ask | New | Upgrade |
|---|---|---|---|---|---|
| F1 Checking generative-AI output as labour | c2, c3 | Complication | (a) | 7 | 0 |
| F2 Strain under generative AI | c1, c2, c6 | Common ground, Concern | (a) | 10 | 0 |
| F3 Supervisory control in human factors: the cost of monitoring | c4 | Common ground; the novelty threat | (a) | 7 | 3 |
| F4 Modes of human–AI collaboration and their outcomes | c5, c10 | Complication, Course of action | (a) | 7 | 4 |
| F5 Algorithmic management, worker strain, triadic coordination | c6, c10 | Common ground | (a) | 4 | 2 |
| F6 Coordination and work-design theory for human–AI work | c6, c8 | Course of action | (a), (b) | 6 | 2 |
| F7 Managerial interventions with evidence | c9 | Concern, Contribution | (b) | 7 | 1 |
| F8 Venue scan: CMR, MIT SMR, HBR, 2023–2026 | c11 | Contribution | (b) | 8 | 0 |
| F9 Human factors remedies and their transfer to generative AI | c4, c8 | Complication | (a), (b) | 5 | 0 |
| F10 Mandated human oversight | c7 | Common ground, Complication | (b) | 4 | 0 |
| F11 The worker as manager of AI agents | c3, c7 | Concern | (b) | 5 | 2 |
| F12 Rival accounts of who is strained | c6 | Complication | (a) | 5 | 1 |
| F13 Professions that already moved from producing to checking | c3, c4 | Common ground | (a) | 5 | 1 |
| G Gap check | c12 | Complication, Contribution | | 4 | 0 |
| **Total** | | | | **84** | **16** |

F1–F8 and G keep the ids the lead gave. I added F9–F13: F9 and F13 split the novelty threat away from
F3, F10 and F11 carry c7, and F12 holds the rival accounts so that the adversarial stage finds them in
one place. If the ceiling must be lower, card the kill facets first: F3, F9, F13, F8 and G (29 new),
then F1 and F2 (17 new).

## F1 Checking generative-AI output as labour (c2, c3)

**Establish.** Whether reviewing, verifying and correcting AI output is documented as a distinct,
measurable share of AI-assisted work, who does it, and what it costs in time and effort. c3 needs it
to be labour and not a side remark; c2 needs studies that separate oversight load from use volume.
`simkute2024ironies` (card read) already names a "production-to-evaluation shift" and reports Copilot
users calling the work a "proofreading task".

**Against.** Evidence that checking is light, skipped or welcome. Lee et al. (2025) report workers
skipping checks on tasks they think simple and rating most activities less effortful (card read). If
checking is usually skipped, supervision cannot be what exhausts.

**Queries:**
- `generative AI output verification effort knowledge workers`
- `reviewing AI-generated content workload`
- `verification burden large language model output`
- `human in the loop review labor generative AI`
- `cost of checking AI output time savings offset`
- `AI-generated code review burden developers`
- `evaluating AI output cognitive effort production to evaluation`
- `oversight fatigue AI reviewer`
- `low-quality AI-generated work content coworkers workslop`

**Questions.**
- Does checking and correcting generative AI output take back the time the tool saves?
- How much of knowledge workers' AI-assisted work is verification, and is it tiring?
- Do workers skip verification of AI output when they are tired or overloaded?

**Anchors.**
- Lee et al. 2025, CHI — `lee2025impact` (dxdfound, full_text, card read). Verification and "task
  stewardship" (c3). SOURCE cites it for burnout, which it does not measure (W1).
- Bedard et al. 2026, HBR — `bedard2026` (lima, full_text, card read). "Oversight" intensity and
  fatigue; grey literature (c2).
- Cheng et al. 2026, *Science* [CR: 10.1126/science.aec8352] — `cheng2026sycophantic` (dxda,
  full_text; registered there under its arXiv DOI). SOURCE uses it for degraded judgment "in literate
  supervisory mode" (line 446); check that use against the card (W9).
- Everything else: to be found.

**Pointers.** `simkute2024ironies` (dxdfound, full_text, card read); `fok2024search`,
`si2024large`, `bucinca2021trust` (dxdfound, full_text); `kazemitabaar2024improving`,
`knor2026determinants`, `yazan2026decision`, `dissanayake2026looks` (dxda, full_text);
`grundemclaughlin2026overseeing` (dxdfound, full_text, card read: people miss agent errors when they
review a trace); `villavicencio2026`, `zhu2026`, `santos2026`, `alakmeh2026`, `chen2026chi` (spaces);
`fernandes2026ai` (eth1212v).

**Leads [OA].** "Living with Imperfect AI: User Adaptation, Trust Recalibration, and the Emerging
Burden of Verification in Response to G…" (DSAI conference, 2026, 10.1145/3833541.3833828);
"Verification Fatigue in Human-in-the-Loop Creative Review Pipelines Structured Checklists as a
Countermeasure to Automat…" (SSRN, 2026, 10.2139/ssrn.7479579).

**Target.** 7 new, of which at least two quantify verification time or effort and at least one shows
verification skipped or light.

## F2 Strain under generative AI: burnout, technostress, fatigue, intensification (c1, c2, c6)

**Establish.** The outcome side. What peer-reviewed studies since 2023 report on burnout, exhaustion,
mental fatigue, technostress and work intensification among generative-AI users: in which direction,
with which design, and with which moderators. The asymmetry (c1) now rests on one practitioner
survey, so the facet's first job is to find stronger support or record its absence.

**Against.** Dose. Every study in which more use goes with more strain cuts c2 and is carded as
`contrast`. So is every study in which strain is explained by job insecurity or workload with no role
for supervision.

**Queries:**
- `generative AI burnout employees`
- `generative AI emotional exhaustion knowledge workers`
- `technostress generative AI workplace`
- `AI use mental fatigue cognitive overload workers`
- `generative AI work intensification workload`
- `ChatGPT use job stress well-being longitudinal`
- `AI adoption employee well-being double-edged`
- `generative AI time savings workload paradox`
- `number of AI tools information overload employees`

**Questions.**
- Does using generative AI at work raise or lower burnout?
- Why do some employees find AI-assisted work exhausting while others find it a relief?
- Does generative AI intensify work rather than reduce it?

**Anchors.**
- Bedard et al. 2026, HBR — `bedard2026` (lima, full_text, card read). The only source for c1 and c2.
  The card records a cross-sectional self-report survey of 1,488 U.S. workers and warns against
  resting an empirical premise on it.
- Ranganathan & Ye 2026, HBR — no card. SOURCE describes an eight-month ethnography of work
  intensification (line 444): a use-volume account, which may cut c2.
- Högemann et al. 2025, *Frontiers in Artificial Intelligence* — no card. SOURCE's reference does not
  match Crossref (R1); card the Crossref record.
- Kim et al. 2024, *Humanities and Social Sciences Communications* — no card; SOURCE's DOI is wrong
  (R2). Self-efficacy as a moderator (also F12).
- Microsoft 2025a, 2025b — no cards. Vendor reports. The lab holds other Work Trend Index reports
  (`microsoft2025`, lima; `microsoft2026agents`, eth1212w) but not these two.
- Doherty 2026, Seeling Smith 2026, Willison 2026 — web replies to Ranganathan & Ye; no cards. Card
  them as existing-only if the draft keeps them.

**Pointers.** `moganadas2026wellbeing` (hospitality, full-text); `yuan2026augment` (hospitality,
abstract); `humlum2026`, `cui2026`, `peng2023` (lima, abstract_only). A title search of the registry
for burnout, technostress, exhaustion and job demands returned no other card, so the lab appears to
hold no strain literature for generative AI.

**Leads [OA].** "Insights from the Job Demands–Resources Model: AI's dual impact on employees' work
and life well-being" (*International Journal of Information Management*, 2025,
10.1016/j.ijinfomgt.2025.102887); "The dark side of employee-generative AI collaboration in the
workplace: An investigation on work alienation and employee…" (same journal, 2025,
10.1016/j.ijinfomgt.2025.102905); "AI and employee wellbeing in the workplace: An empirical study"
(*Journal of Business Research*, 2025, 10.1016/j.jbusres.2025.115584); "Efficiency or
intensification? A systematic review of generative AI and academic workload in higher education"
(*Acta Psychologica*, 2026, 10.1016/j.actpsy.2026.107353); "Leaning on Generative AI: A Phased
Longitudinal Study of Self Efficacy, Work Intensification, and Burnout Risk" (OSF, 2026,
10.17605/osf.io/xn2pf); "Where Does the AI Time Dividend Go? Generative AI, Work Intensification, and
Work-Life Balance" (2026, 10.68471/fbai.2026.010).

**Target.** 10 new: the five SOURCE works without cards (Ranganathan & Ye, Högemann, Kim, Microsoft
2025a and 2025b) and five from search, of which at least two are longitudinal or experimental and one
is a review or meta-analysis.

## F3 Supervisory control in human factors: the cost of monitoring automation (c4)

**Establish.** The main threat to novelty. If human factors research established decades ago that
watching an automated system is tiring, stressful and error-prone, then "supervising AI exhausts
workers" restates it, and the gap must sit in what does not transfer. The facet must find four
things: (1) the classic statements; (2) reviews and meta-analyses that say how settled they are;
(3) the outcome measured, which may be performance and safety and not operator strain; (4) the
settings (process control, flight decks, air traffic, driving), so that the distance to knowledge work
can be judged. No date floor. Search for the claim in its own vocabulary: vigilance, monitoring,
complacency, underload, out of the loop.

**Against.** A review that already concludes that supervising reliable automation raises workload,
stress or fatigue, in general terms. Then c4's first half is settled and the paper must cite it as
common ground, not offer it as a finding.

**Queries:**
- `ironies of automation`
- `vigilance sustained attention workload stress review`
- `monitoring automated systems operator workload fatigue`
- `supervisory control human operator mental workload`
- `out-of-the-loop performance problem automation`
- `automation complacency automation bias review`
- `passive monitoring fatigue automated driving`
- `mental underload boredom automation operators`
- `operator stress monitoring role highly automated systems`

**Questions.**
- Is monitoring an automated system more tiring or stressful than doing the task by hand?
- What does human factors research conclude about the workload of supervising automation?
- Does supervising reliable automation cause fatigue, boredom or stress in operators?

**Anchors.** To be found: SOURCE and CITED_WORKS cite no human factors work. The absence is itself a
finding for the lead, since a referee from that field would notice it.

**Pointers.** The lab holds the classics on automation, mostly for other arguments:
`bainbridge1983ironies` (dxdfound and monograph, full_text); `parasuraman2010complacency` (dxdfound,
monograph, dxda; full_text); `parasuraman2000types`, `onnasch2014human`, `lee2004trust`,
`metzger2001role`, `alonbarkat2023human` (dxdfound, full_text); `skitka1999`, `norman1990`
(designeth, full_text); `endsley2017from`, `mumaw2001analysis`, `bowden2021detecting` (dxda,
full_text); `goddard2012automation`, `berberian2012automation` (eth1212v); `sheridan1978human`,
`dismukes2010checklists` (dxdfound, partial); `sheridan2002humans` (dxda, metadata);
`parasuraman1997humans` (monograph, abstract); `sarterwoods1995` (designeth, abstract_only);
`lindgren2024` (spaces); `ancker2017effects` (dxdfound, full_text: alert fatigue). A title search for
"vigilan" returned no card. The cards above sit in libraries built for other arguments, and I did not
open them, so S5 re-reads the full-text ones for what they say about operator strain before it
fetches anything.

**Upgrades.** `endsleykiris1995` (designeth, abstract_only: the out-of-the-loop problem);
`strauch2018` (spaces, abstract only, card read: the ironies "still unresolved"); `mosier1998`
(designeth, abstract_only: automation bias).

**Target.** 7 new, 3 upgrades. The new cards: at least two on vigilance and its workload or stress,
one on underload or boredom, one review of supervisory-control workload, one on monitoring in
automated driving or air traffic, and two that S3 ranks highest.

## F4 Modes of human–AI collaboration and their outcomes (c5, c10)

**Establish.** Whether "mode" (supervise, delegate, use as a tool, work with as a teammate or partner)
is already a defined and measured variable; which outcomes it has been tied to; and whether
coordinated work has a definition a manager could act on. Also (c10) any study that compares solitary
AI use with shared or team use. The facet must settle what Dell'Acqua et al. (2026) say about
centaurs and cyborgs by a full read (W3).

**Against.** A typology with a validated measure and strain as an outcome. Or evidence that mode
follows from the task or the person, so that mode is a symptom and not a cause.

**Queries:**
- `centaur cyborg human-AI collaboration practices`
- `human-AI collaboration modes typology knowledge work`
- `AI as teammate versus tool employee outcomes`
- `human-AI teaming role of the human supervisor partner`
- `delegation to AI versus augmentation task allocation`
- `human-AI complementarity performance meta-analysis`
- `generative AI co-creation versus delegation interaction pattern`
- `human-AI collaboration scale measurement validation`
- `generative AI teamwork field experiment teammate`
- `AI assistant framed as subordinate or colleague`

**Questions.**
- Do people who treat AI as a collaborator fare better than people who treat it as a tool to check?
- Which ways of dividing work between a person and generative AI improve performance and wellbeing?

**Anchors.**
- Dell'Acqua et al. 2026, *Organization Science* 37(2), 403–423 [CR] — `dellacqua2026` (lima,
  abstract_only, card read). Upgrade to full text: SOURCE's partner-versus-supervisor contrast is not
  in the abstract.
- Brynjolfsson, Li & Raymond 2025 — `brynjolfsson2025` (lima, abstract_only);
  `brynjolfsson2025generative` (eth1212). Noy & Zhang 2023 — `noy2023` (lima, abstract_only).
- Hillebrand, Raisch & Schad 2025 — `hillebrand2025` (research, abstract_only). SOURCE says it
  integrates the human–AI collaboration and algorithmic management literatures (line 338).
- Hanelt et al. 2026, *MIS Quarterly* 50(1), 299–326 [CR] — no card. Trust in triadic relationships
  with AI-based counterparts (c10).
- Hancock, Naaman & Levy 2020; Guzman & Lewis 2020 — carded in several libraries. The dyadic
  constructs SOURCE argues against.

**Pointers.** `vaccaro2024when` (monograph, full_text: a meta-analysis of human–AI combinations);
`hemmer2025complementarity` (hospitality, abstract); `fugener2022cognitive`, `pinski2023ai`,
`spitzer2025human`, `baird2021next` (eth1212v); `raisch2021paradox` (hospitality, full-text);
`raischfomina2025`, `krakowski2025`, `murrayrhymersirmon2021` (research, abstract_only);
`seeber2020`, `hindsvonkrogh2024` (lima, full_text); `oneill2022human` (dxdfound, full_text);
`wan2026` (research, full_text); `mahy2026` (lima, abstract_only, card read: a "Human-AI
Collaboration Dynamics" scale); `tarafdar2023algorithms` (slacker, metadata-only: "Algorithms as
co-workers"); `anthony2023` (lima, abstract_only).

**Upgrades.** `dellacqua2026`, `hemmer2025complementarity`, `mahy2026`, `tarafdar2023algorithms`.

**Leads [OA].** "The Cybernetic Teammate: A Field Experiment on Generative AI Reshaping Teamwork and
Expertise" (NBER, 2025, 10.3386/w33641); "You, Me, and the AI: The Role of Third-Party Human
Teammates for Trust Formation Toward AI Teammates" (*Journal of Organizational Behavior*, 2025,
10.1002/job.2857; bears on c10); "Elaborating Team Roles for Artificial Intelligence-based Teammates
in Human-AI Collaboration" (*Group Decision and Negotiation*, 2022, 10.1007/s10726-022-09792-z);
"Faulty Tools or Disruptive Teammates? A New Theory of Human-AI Conflict and Compromise" (2026,
10.3390/tae2030014).

**Target.** 7 new (Hanelt and six from search, of which at least one measures mode and one reports a
wellbeing outcome), 4 upgrades.

## F5 Algorithmic management, worker strain and triadic coordination (c6, c10)

**Establish.** The lab holds this literature in depth, so the facet is mostly pointers. It needs new
cards for two things only. First, strain under algorithmic management, where the algorithm supervises
the worker: the reverse of the editor's case, and a test of whether strain follows the supervisory
relation whichever way it points. Second, studies of workers who coordinate with customers or peers
through the platform (c10), which is where SOURCE's triad comes from.

**Against.** Reviews showing that strain under algorithmic management is explained by lost autonomy
and added demands. Those are standard work-design variables and need no new construct (c6).

**Queries:**
- `algorithmic management worker well-being stress meta-analysis`
- `algorithmic control burnout emotional exhaustion platform workers`
- `algorithmic management job demands resources autonomy`
- `algorithmic management traditional organizations employee strain`
- `platform work triadic relationship worker customer platform`
- `human-algorithm role interactions coworker`
- `algorithmic monitoring surveillance employee stress`
- `workers coping strategies working with the algorithm`

**Questions.**
- Does algorithmic management increase worker stress and burnout, and what buffers it?
- How do platform workers coordinate with customers through an algorithm?

**Anchors.** All in SOURCE, nearly all carded: Kellogg, Valentine & Christin 2020; Cameron 2022, 2024;
Rahman 2021; Cameron & Rahman 2022; Rahman, Karunakaran & Cameron 2024; Möhlmann et al. 2021, 2023;
Curchod et al. 2020; Stark & Vanden Broeck 2024; Parent-Rocheleau et al. 2024; Zhou, Lei & Liu 2025;
Keegan & Meijerink 2025 (`keeganmeijerink2025`, research, abstract_only); Leavitt, Barnes & Shapiro
(`leavittbarnesshapiro2025`, research, abstract_only; R5); Jiang, Hu & Li 2025 (no card; R6);
Stelmaszak et al. 2025 (`stelmaszak2024`, research, abstract_only; R4); "Reuschke et al. 2026", which
is Lippert et al. 2026 (`lippert2026`, research, metadata_only; R3).

**Pointers.** On strain: `alacovska2025algorithmic` (coordsov, full); `jhaver2018algorithmic`,
`lee2018understanding`, `bucher2021pacifying`, `jarrahi2019algorithmic` (monograph, full_text);
`spektor2023designing`, `lin2026voice`, `duggan2026tensions`, `jianu2025` (hospitality, full-text);
`noponen2023`, `kadolkar2024` (research, full_text); `lizhaocaoyang2025`, `liangpenghonggu2023`
(research, abstract_only). On the triad: `healy2025triangular`, `lamers2024blinded` (coordsov, full);
`kalra2021` (research, full_text: coordination failures in service triads).

**Upgrades.** `lippert2026`, `stelmaszak2024`.

**Target.** 4 new (Jiang, and three from search: one meta-analysis or review of algorithmic management
and wellbeing, one study in a conventional firm, one on coordination through the platform), 2
upgrades.

## F6 Coordination and work-design theory applied to human–AI work (c6, c8)

**Establish.** The theories from which design levers could be derived, and whether anyone has applied
them to generative-AI work with strain as the outcome: coordination mechanisms and integrating
conditions, job demands–resources, job crafting, role theory, sociotechnical systems. The facet also
tests c6 from the theory side by recording what each account predicts about the asymmetry. An account
built on demands, resources and moderators does not predict uniform strain (W5).

**Against.** An existing application of coordination or work-design theory to human–AI work that
already yields levers for managers. `zhengrichter2025` (research, abstract_only, card read) is the
nearest the lab holds: a *Business Horizons* article on coordination breakdowns between people and AI,
which recasts AI as a teammate and offers a "Practical Coordination Playbook". From the abstract its
outcome is performance, not strain. It needs a full read.

**Queries:**
- `coordination mechanisms human-AI work organizational design`
- `human-AI coordination breakdowns organizations`
- `work design artificial intelligence job characteristics`
- `job demands-resources model artificial intelligence employees`
- `job crafting generative AI employees`
- `sociotechnical systems design artificial intelligence work`
- `role ambiguity accountability human-AI collaboration`
- `interdependence human-AI teams coordination theory`
- `AI as job resource or job demand`

**Questions.**
- How should work be designed when employees collaborate with generative AI?
- Which coordination mechanisms make human–AI work effective and less demanding?
- Is generative AI a job demand or a job resource?

**Anchors.**
- Okhuysen & Bechky 2009 — `okhuysen2009` (research, full_text, card read in part);
  `okhuysen2009coordination` (monograph, full_text). The card warns that the authors make no claim
  about forms of organization; the application is the paper's own.
- Powell 1990 — `powell1990` (research, full_text). Lave & Wenger 1991 — `lave1991situated`
  (monograph, abstract). Beane 2019 — `beane2019` (lima, abstract_only).
- Hillebrand, Raisch & Schad 2025 — `hillebrand2025` (research, abstract_only).
- Job demands–resources, job crafting, sociotechnical systems, work design: to be found. A registry
  title search returned no card for any of them.

**Pointers.** `bechky2006`, `faraj2006`, `malone1994`, `puranam2014` (research, full_text);
`puranam2018`, `humberdlatham2025` (research, extended_preview); `gittell_relational_coordination`
(lima); `galbraith1973`, `kellogg2006` (research, abstract_only); `thompson1967` (research);
`anthony2023` (lima, abstract_only: "Collaborating with AI: taking a system view"); `wan2026`
(research, full_text); `spreitzer1995psychological` (coordsov, abstract).

**Upgrades.** `zhengrichter2025`, `anthony2023`.

**Leads [OA].** "Generative AI as a conditional job resource under job demands in academic knowledge
work: directed content analysis usin…" (*Frontiers in Artificial Intelligence*, 2026,
10.3389/frai.2026.1774525); "Generative AI adoption and employee outcomes: a conservation of resources
perspective on job crafting, career commitment…" (*Humanities and Social Sciences Communications*,
2025, 10.1057/s41599-025-05656-4); "Thriving or Straining with AI: Motivational Pathways of Resources
and Demands in AI-Augmented Work" (OSF, 2026, 10.17605/osf.io/p47cy).

**Target.** 6 new (one statement each of job demands–resources and of work design applied to AI, one
on job crafting with AI, one on sociotechnical design and AI, two that apply coordination theory to
human–AI work), 2 upgrades.

## F7 Managerial interventions with evidence (c9)

**Establish.** The editor's second ask. What has been tested: training, work redesign, team
structures, role allocation between people and AI, usage norms, review protocols, limits on tools or
load. For each, the outcome (strain, performance, both), the design and its quality. c9 says the
evidence is thin, so the facet must try to prove c9 wrong. Card null and negative results.

**Against.** A set of field experiments or a review showing which practices reduce AI-related strain.
Then the article reports levers and cannot claim managers lack them.

**Queries:**
- `generative AI training intervention employees randomized`
- `AI work redesign field experiment employee well-being`
- `human-AI task allocation intervention workload`
- `AI implementation job redesign case study outcomes`
- `organizational support AI adoption employee strain`
- `team norms shared practices generative AI use`
- `AI literacy training effect on technostress`
- `checklist review protocol AI output verification intervention`
- `manager role generative AI adoption team performance`

**Questions.**
- What can managers do to reduce the strain of working with AI, and what is the evidence?
- Does training employees to use generative AI reduce stress or improve performance?
- Which organizational practices make human–AI collaboration sustainable?

**Anchors.**
- Beane 2019 — `beane2019` (lima, abstract_only). Lave & Wenger 1991 — `lave1991situated`. SOURCE §7
  uses them for learning by participation; neither is an intervention study on AI-related strain.
- SOURCE's four moves (lines 466–468) and the cohort form (line 472) cite no evaluation. Interventions
  with evidence: to be found.

**Pointers.** `huang2026from` (eth1212v, partial text: structured generative-AI training, "from
answer machine to collaborative partner", in STEM education); `brenoe2026using`, `dsit2026evaluation`,
`roodman2026reviewing` (eth1212r); `hashim2026use` (eth1212w); `bastani2025generative` (eth1212v);
`bo2025to` (dxda, full_text); `bucinca2021trust` (dxdfound, full_text); `santos2026` (spaces);
`spektor2023designing` (hospitality, full-text: worker ideas for adapting algorithmic management);
`beane2024` (lima, metadata_only).

**Upgrades.** `beane2019`.

**Target.** 7 new (at least three with a control or comparison group, one review of AI training or
upskilling evidence, one on team-level practices, one on role allocation, one null or negative
result), 1 upgrade.

## F8 Venue scan: CMR, MIT Sloan Management Review and HBR, 2023–2026 (c11)

**Establish.** Whether the argument, or its opposite, is already in print where the article is going:
AI and oversight or supervision, burnout, the design of human–AI work, managing AI agents. The scan
also yields the practitioner common ground (what managers are being told now) and CMR's own recent
positions, which the article must cite.

**Against.** A CMR, MIT SMR or HBR piece that already tells managers to move workers from supervising
AI to coordinated work in order to cut strain. Bedard et al. (2026) come close in HBR: the lima card
reads the article as saying that mode matters more than quantity.

**Method.** `tools/search.py` has no venue filter, so S2 runs this facet by source id in OpenAlex and
by site search, and logs both. Lookups today:

| Venue | OpenAlex source | ISSN-L | Works dated 2023-01-01 or later | With an AI word in the title |
|---|---|---|---|---|
| California Management Review | S172782825 | 0008-1256 | 118 | 18 |
| MIT Sloan Management Review | S196034224 | 1532-8937 | 103 | 23 |
| Harvard Business Review | S41416626 | 0017-8012 | 0 | 0 |
| Business Horizons | S113237667 | 0007-6813 | 333 | 53 |

The title filter was AI, artificial intelligence, generative, algorithm, algorithmic, automation or
agentic. It misses titles such as "burnout", "copilot", "agents" or "human in the loop", so S2 lists
all 118 CMR records and reads every title. OpenAlex returned no HBR work dated 2023 or later under
that source id, and it lists only 214 MIT SMR works for all years, so both need a site search on
hbr.org and sloanreview.mit.edu, by hand or in the browser. The one HBR article the lab holds has no
DOI (`bedard2026`). S2 also checks whether cmr.berkeley.edu
carries web-only pieces outside the journal's DOI records. I added *Business Horizons* as a fourth
venue because `zhengrichter2025` appeared there and SOURCE mentions the authors' own "BH draft" (line
246).

**Queries:**
- `human-AI collaboration`
- `generative AI employees burnout`
- `AI oversight human in the loop`
- `AI agents managing orchestrating`
- `AI work intensification`
- `AI teammate tool`
- `algorithmic management`
- `AI workforce job redesign`

**Anchors.**
- Bedard et al. 2026, HBR — `bedard2026` (lima, full_text). Ranganathan & Ye 2026, HBR — no card.
- Doherty 2026, Seeling Smith 2026, Willison 2026 — practitioner replies; SOURCE lists them as
  counter-arguments (line 448).
- CMR and MIT SMR articles: none in SOURCE. To be found; the leads below are the first.

**Leads [OA].** *California Management Review*:
- Ho & Yeung, "Principal Workers: Orchestrating AI Agents Improves Productivity" (2026-08-20,
  10.1177/00081256261470827). Read first: by its title it argues, in the target venue, that the
  orchestrating posture pays (also F11).
- Kolbjørnsrud, "Designing the Intelligent Organization: Six Principles for Human-AI Collaboration"
  (2023-11-30, 10.1177/00081256231211020). Read second: CMR's own design principles for (a) and (b).
- Reppel et al., "Realizing Agentic AI Value: A Systems Approach to Autonomy and Risk" (2026-09-18,
  10.1177/00081256261486300).
- Hopf et al., "Organizational Implementation of AI: Craft and Mechanical Work" (2023-09-19,
  10.1177/00081256231197445).
- Cedering Ångström et al., "Getting AI Implementation Right: Insights from a Global Survey"
  (2023-08-30, 10.1177/00081256231190430).
- Azabagic et al., "The Human Side of Generative Artificial Intelligence in Business Model
  Innovation" (2026-05-11, 10.1177/00081256261445458).

*MIT Sloan Management Review*:
- Sloan & Glaser, "Stop Prompting AI. Start Directing It" (2026-08-05, 10.63383/pvzt4379).
- Otis et al., "How AI Helps the Best and Hurts the Rest" (2026-04-20, 10.63383/uflh4491; also F12).
- Anderson et al., "The Hidden Costs of Coding With Generative AI" (2025-08-18, 10.63383/hadw7619).
- de Vaujany & Leclercq-Vandelannoitte, "Rethink Responsibility in the Age of AI" (2026-04-09,
  10.63383/aomf5898; also F10).
- Ransbotham et al., "The Emerging Agentic Enterprise: How Leaders Must Navigate a New Age of AI"
  (2025-11-18, 10.63383/jaxe2583; also F11).
- Boussioux et al., "The Hidden Cost of AI-Assisted Creativity" (2026-07-09, 10.63383/sxit9497).

**Target.** 8 new: Ho & Yeung, Kolbjørnsrud and one more from CMR; two or three from MIT SMR; two or
three from HBR besides the two SOURCE cites. A venue piece counts as grey literature unless it reports
a study, and the card says which.

## F9 Human factors remedies and their transfer to generative AI (c4, c8)

**Establish.** The second half of the novelty threat. First, whether human factors already
prescribed the editor's remedy: make the automation a team player and keep the person in the task,
through adaptive automation, function allocation, human-centred automation, joint cognitive systems or
human–autonomy teaming. Second, whether anyone has carried the supervisory-control findings over to
generative AI in knowledge work. The lab holds two such transfers. `simkute2024ironies` (card read)
maps Bainbridge onto generative AI: four challenges, five remedies (continuous feedback,
personalization, ecological interface design, task stabilization, clear task allocation), no new data,
productivity as the outcome. `park2026` (spaces, partial, card read) reworks Sheridan's stages of
supervisory control for coding agents.

**Against.** A transfer paper that takes strain as its outcome and gives remedies at the level of
roles, teams or organization. The two the lab holds stop at the interface and the single user, from
what their cards record.

**Queries:**
- `automation team player joint human-agent activity`
- `human-autonomy teaming review empirical`
- `adaptive automation operator workload`
- `function allocation humans machines`
- `human-centered automation design principles`
- `ironies of generative AI`
- `supervisory control generative AI agents framework`
- `human factors lessons automation applied to generative AI`
- `joint cognitive systems coactive design interdependence`

**Questions.**
- What remedies did human factors research propose for the burden of supervising automation?
- Do the lessons of automation research apply to knowledge workers using generative AI?

**Anchors.** To be found: none in SOURCE or CITED_WORKS.

**Pointers.** `klein2004ten` (dxdfound, full_text: "Ten challenges for making automation a team
player in joint human-agent activity"); `oneill2022human`, `dewinter2014fitts`,
`shneiderman2020human` (dxdfound, full_text); `seeber2020` (lima, full_text); `endsley2017from`
(dxda, full_text); `chiou2023trusting` (dxda, abstract); `horvitz1999principles` (dxdanimator,
partial); `amershi2019guidelines` (monograph, full_text); `raisch2021paradox` (hospitality,
full-text); `simkute2024ironies`; `park2026`.

**Target.** 5 new: one each on adaptive automation and operator workload, on function allocation, and
on joint cognitive systems or coactive design, and two transfers of automation research to generative
AI besides the two the lab holds.

## F10 Mandated human oversight: the governance default and who bears it (c7)

**Establish.** That supervision is installed by rule. Law, corporate policy and professional
liability require a person to review AI output and answer for it. The lab already holds the legal and
critical literature (below). By their titles the critiques concern whether oversight works and where
blame lands; S5 confirms that from the cards. The facet must find whether anyone counts the
overseer's strain as a cost of the rule,
and whether any policy offers something other than individual review.

**Against.** An oversight paper that already makes the strain argument and proposes a system-level
alternative. First candidates among lab cards, to re-read for this question:
`lermannhenestrosa2026human` ("The human oversight fallacy and what we can do about it") and
`turan2026oversight` (card read: a single-author preprint that models a "fatiguing" reviewer; a
simulation with no human participants).

**Queries:**
- `human oversight artificial intelligence requirement effectiveness`
- `human in the loop policy critique accountability`
- `meaningful human oversight AI burden on workers`
- `moral crumple zone responsibility human operator`
- `human oversight AI Act Article 14 implementation`
- `rubber stamping automated decisions human reviewer`
- `accountability for AI output employee responsibility liability`
- `responsible AI governance human review workforce implications`

**Questions.**
- Who bears the cost of human-in-the-loop requirements for AI?
- Is human oversight of AI effective, and what does it demand of the overseer?

**Anchors.** To be found: none in SOURCE or CITED_WORKS.

**Pointers.** `green2022flaws`, `crootof2023humans`, `enqvist2023human`, `eu2024regulation`,
`sterz2024quest`, `langer2024effective`, `laux2024institutionalised`, `koulu2020proceduralizing`,
`enarsson2022approaching`, `lermannhenestrosa2026human`, `turan2026oversight` (dxdfound, full_text);
`elish2019moral`, `green2019principles` (monograph, full_text); `fink2025oversight`,
`baum2026anticipatory`, `kong2026delegation` (hospitality, full-text); `kaurnagpal2026human` (dxda,
full_text).

**Leads [OA].** "Designing meaningful human oversight in AI" (*AI and Ethics*, 2026,
10.1007/s43681-026-01147-7); "Overseer-State-Aware Human Oversight: Treating the Human-in-the-Loop as
an Attack Surface in Agentic AI" (Zenodo, 2026, 10.5281/zenodo.24649411).

**Target.** 4 new: one on corporate human-in-the-loop policy in practice, one on the overseer's
workload or wellbeing, one on employee accountability for AI output, one that S3 ranks highest. The
legal and critical ground is covered by pointers.

## F11 The worker as manager of AI agents (c3, c7)

**Establish.** The 2025–2026 frontier, where supervision load grows with the number of agents. Three
things: what studies of people overseeing agents report about the work and its cost; how the
practitioner press frames the worker ("manager", "orchestrator", "principal"); and whether
orchestration is reported to raise productivity while it raises strain. By its title, one CMR article
already takes the frame (Ho & Yeung, F8 leads), so the article must reconcile its argument with it.

**Against.** Evidence that orchestrating agents raises productivity with no strain cost, or that
workers prefer it. Then supervision as such is not the problem, and the claim must narrow to a kind
of supervision.

**Queries:**
- `supervising AI agents developers oversight work`
- `agentic AI human oversight workload`
- `orchestrating AI agents productivity workers`
- `managing multiple AI agents cognitive load`
- `span of control AI agents human supervisor`
- `AI coding agents developer experience fatigue`
- `human-agent teams delegation monitoring intervention`
- `agentic AI organization design roles`

**Questions.**
- What does supervising several AI agents demand of a worker?
- Does orchestrating AI agents raise productivity at a cost in fatigue?

**Anchors.** To be found. SOURCE's nearest is Stelmaszak et al. 2025, on algorithms that delegate to
people (the reverse direction; `stelmaszak2024`).

**Pointers.** `park2026` (spaces, partial, card read: seven stages of supervising coding agents,
including "Wait"); `dhanorkar2026` (spaces, abstract and opening, card read: four forms of "oversight
work" from 17 developer interviews); `dissanayake2026looks` (dxda, full_text);
`chen2026comparing`, `grundemclaughlin2026overseeing`, `mitchell2026agents`, `turan2026oversight`
(dxdfound, full_text); `he2025plan`, `liu2026adalens` (spaces); `wheeler2026what` (dxda, full_text);
`microsoft2026agents` (eth1212w); `humberdlatham2025` (research, extended_preview).

**Upgrades.** `park2026`, `dhanorkar2026`.

**Target.** 5 new: Ho & Yeung if F8 does not card it, one field or survey study of agent oversight
outside software, one on cognitive load when a person manages several agents, one on organization
design for agentic AI, one practitioner statement of the manager-of-agents frame. 2 upgrades.

## F12 Rival accounts of who is strained (c6)

**Establish.** The best statement of each rival explanation of the asymmetry, so that c6 is tested
against strong rivals: individual differences (self-efficacy, AI literacy, expertise); the task (the
jagged frontier); whether use is mandated or chosen; job insecurity and AI anxiety; metacognitive
demand and cognitive offloading; trust calibration; plain dose. If one rival explains the asymmetry
alone, Gap A narrows or closes.

**Against.** The facet is the "against" for c2 and c6. A rival counts as sufficient when a study
shows the asymmetry disappears once that variable is controlled.

**Queries:**
- `AI self-efficacy moderates technostress`
- `AI literacy buffer strain employees generative AI`
- `metacognitive demands generative AI`
- `AI anxiety job insecurity burnout employees`
- `mandated versus voluntary AI use employee autonomy`
- `expertise heterogeneity generative AI productivity novices experts`
- `cognitive offloading generative AI mental fatigue`
- `trust calibration overreliance generative AI workload`
- `individual differences human-AI collaboration outcomes`

**Questions.**
- What explains why generative AI helps some workers and harms others?
- Do self-efficacy and AI literacy protect employees from AI-related stress?

**Anchors.**
- Kim et al. 2024 — no card (R2). Self-efficacy.
- Brynjolfsson, Li & Raymond 2025; Noy & Zhang 2023 — experience and skill. Dell'Acqua et al. 2026 —
  the task: the lima card says the unit of heterogeneity in the abstract is the task, not the worker.
- Lee et al. 2025 — confidence in oneself against confidence in the AI (`lee2025impact`).
- Gerlich 2025, *Societies* 15(1), 6 [CR] — no card. Cognitive offloading.
- Long & Magerko 2020; Lintner 2024; Zhou, Lei & Liu 2025 — AI literacy and algorithmic competency,
  carded.

**Pointers.** `otis2025uneven` (eth1212); `yuan2026augment` (hospitality, abstract);
`fernandes2026ai`, `budzyn2025endoscopist`, `pinski2023ai` (eth1212v); `risko2016cognitive`,
`grinschgl2021consequences` (dxdfound, full_text); `carolus2023mails`, `lintner2024systematic`,
`zhou2025algorithmic`, `jarrahi2019algorithmic` (monograph, full_text); `qazi2026a`, `rheucho2025`
(spaces); `cui2026`, `humlum2026` (lima, abstract_only).

**Upgrades.** `brynjolfsson2025` (lima, abstract_only), unless `brynjolfsson2025generative` (eth1212)
already rests on the full text.

**Target.** 5 new (Kim, Gerlich, and one each on metacognitive demand, on mandated versus voluntary
use, and on AI anxiety or job insecurity), 1 upgrade.

## F13 Professions that already moved from producing to checking machine output (c3, c4)

**Establish.** Precedents in knowledge work that predate large language models: translators
post-editing machine translation, clinicians handling alerts and computer-aided reads, developers
reviewing code, lawyers reviewing machine-ranked documents, moderators and inspectors. If those
literatures report strain from checking, and remedies in how the work is organized, the article has
precedents it must cite. They are also the best evidence for or against c4's "does not transfer".

**Against.** A precedent in which the shift to checking was studied for its effect on strain and
resolved by reorganizing work. That is the article's argument made earlier in one profession.

**Queries:**
- `post-editing machine translation cognitive effort translators job satisfaction`
- `machine translation post-editing fatigue professional identity`
- `alert fatigue clinical decision support clinicians burnout`
- `computer-aided detection radiologists workload reading time`
- `code review cognitive load developers fatigue`
- `quality inspection vigilance fatigue inspectors`
- `technology-assisted review lawyers document review`
- `content moderation human review automated flagging workload`

**Questions.**
- How did translators experience the move from translating to post-editing machine translation?
- Does reviewing machine-generated output tire professionals more than producing it themselves?

**Anchors.**
- Lebovitz, Lifshitz-Assaf & Levina 2022 — `lebovitz2022` (lima, abstract_only). Professionals and
  opaque AI in medical diagnosis.
- Beane 2019 — `beane2019` (lima, abstract_only). Robotic surgery.
- Everything else: to be found.

**Pointers.** `ancker2017effects` (dxdfound, full_text: workload and alert fatigue);
`budzyn2025endoscopist` (eth1212v); `qazi2026a` (spaces); `power1997` (research: "rituals of
verification"); `gorwabinnskatzenbach2020` (research, full_text).

**Upgrades.** `lebovitz2022`.

**Target.** 5 new: two on post-editing, one on clinical alerts or computer-aided reads and clinician
strain, one on code review, one on inspection or document review. 1 upgrade.

## G Gap check: prior work that already makes the argument (c12)

**Establish.** Whether someone has already argued, with or without data, that supervising AI exhausts
workers where coordinated work does not, and drawn consequences for how work is organized. Each query
is the gap phrased as a claim. A hit is carded at abstract depth at least, as `contrast` or
`support`, and entered in `GAP_LEDGER.md` (README, S7) with what it leaves open. A clean negative
result is logged there with the queries, sources and date.

**Nearest priors the lab already holds** (all to re-read for this question): `bedard2026` (grey: a
survey in which, on the card's reading, oversight intensity is the strongest predictor of cognitive
cost); `simkute2024ironies` (the automation ironies carried to generative AI, for productivity);
`zhengrichter2025` (coordination breakdowns and a teammate framing, for performance, in a management
venue); `grundemclaughlin2026overseeing` (its title is the editor's point seen from interface
design); `turan2026oversight` (a reviewer who tires, simulated).

**Queries:**
- `supervising AI causes burnout`
- `AI oversight workload burnout employees`
- `AI supervision exhaustion managers`
- `human-AI coordination reduces strain`
- `verification fatigue human in the loop`
- `oversight burden generative AI well-being`
- `AI as subordinate versus partner employee exhaustion`
- `mode of AI use not amount predicts burnout`
- `coordinated human-algorithmic work system design`
- `organizing human-AI work to reduce cognitive strain`

**Questions.**
- Is it the supervision of AI, rather than the amount of AI use, that exhausts workers?
- Has anyone shown that coordinating with AI is less straining than supervising it?

**Anchors.** Bedard et al. 2026 — `bedard2026`. Otherwise to be found.

**Leads [OA].** Read these three before anyone writes c12:
- "From Burnout to Bot-out: AI Supervision and Isolation in Managerial Exhaustion" (SSRN, 2026,
  10.2139/ssrn.7743840). By its title, the argument itself.
- "Verification Fatigue in Human-in-the-Loop Creative Review Pipelines Structured Checklists as a
  Countermeasure to Automat…" (SSRN, 2026, 10.2139/ssrn.7479579). The burden and a managerial remedy.
- "Thriving or Straining with AI: Motivational Pathways of Resources and Demands in AI-Augmented
  Work" (OSF, 2026, 10.17605/osf.io/p47cy). The asymmetry on a demands–resources account.

Also returned: "''AI is a friend, a teammate, not a supervisor'': Understanding Human Perceptions of
AI teammates' Monitoring in Human-A…" (*Proceedings of the ACM on Human-Computer Interaction*, 2026,
10.1145/3799437; by its title the AI monitors the person, the reverse direction). The SSRN, OSF and
Zenodo records are preprints of unknown standing: S3 confirms authors, affiliation and a readable full
text before any is carded.

**Target.** 4 new, plus the gap-check entries in `GAP_LEDGER.md`.

## Totals

Core: 84 new cards and 16 upgrades. The kill facets alone (F3, F9, F13, F8, G) are 29 new; with F1 and
F2, 46. I checked every key above against `registry.tsv` today: 161 distinct keys, all present, and
185 statements of the form "key in library at depth" agree with the registry, apart from the depths
taken from the cards themselves (see Marks). `tools/search.py` parses 8 to 10 keyword queries for
each of the 14 facets.

## Holes in the lab's libraries (registry title search, 2026-12-18)

- Strain under generative AI: no card on burnout, technostress, exhaustion or work intensification
  other than `bedard2026`.
- Vigilance, and the workload or stress of monitoring: no card. The automation classics are held, in
  libraries built for other arguments.
- Job demands–resources, job crafting, sociotechnical systems, work design: no card.
- Post-editing of machine translation, code review, inspection: no card.
- CMR and MIT SMR articles on AI: no card.

## Reference problems found while building this file

These concern SOURCE and CITED_WORKS, which I did not edit. Each needs the author's eye or the
citation audit.

- **R1 Högemann et al. 2025.** SOURCE gives "Technostress in the era of generative AI: A qualitative
  study of young professionals' experiences with AI-augmented work", by Högemann, Schmid, Schäper,
  Reuschke & Wiesche, article 1547283, DOI 10.3389/frai.2025.1547283. Crossref has no record for that
  DOI. It has "Technostress and generative AI in the workplace: a qualitative analysis of young
  professionals", by Högemann, Hein, Britsche & Thomas, *Frontiers in Artificial Intelligence* 8,
  article 1728881, 10.3389/frai.2025.1728881, 12 Dec 2025 [CR]. Title, coauthors, article number and
  DOI all differ.
- **R2 Kim, Park & Lee 2024.** SOURCE's DOI 10.1057/s41599-024-03372-z resolves to an unrelated
  article (Khurshid, on American media and Pakistan; same journal, 11, article 883) [CR]. A Crossref
  title search finds the cited title at 10.1057/s41599-024-04018-w, volume 11, article 1561, 17 Nov
  2024, with authors Kim, Byung-Jik and Lee, Julak as returned. SOURCE has three authors and article
  1058. Check the byline in the article.
- **R3 "Reuschke et al. 2026".** The DOI resolves to Lippert, Alizadeh, Tarafdar, Möhlmann, Benlian,
  Parent-Rocheleau & Stein, "One Decade of Algorithmic Management Research", *Business & Information
  Systems Engineering* 68(4), 959–969 [CR]. SOURCE's author list is wrong; the lab card `lippert2026`
  has the right first author. SOURCE gives the wrong authors in its reference list (line 216) and
  cites the work as Reuschke et al. in the outline (lines 254 and 338). The card
  is metadata only, so the outline's use of it for "triadic and networked relationships as the
  field's emerging frontier" is unverified.
- **R4 Stelmaszak et al. 2025.** SOURCE's DOI 10.25300/MISQ/2024/17769 has no Crossref record. The lab
  card `stelmaszak2024` gives 10.25300/misq/2024/17911 and pages 305–334, against SOURCE's 305–330. I
  did not resolve it.
- **R5 Two records have moved from advance online to print.** Leavitt, Barnes & Shapiro: *Academy of
  Management Review* 50(4), 745–767, 2025 [CR]; SOURCE has 2024. Dell'Acqua et al.: *Organization
  Science* 37(2), 403–423 [CR].
- **R6 Jiang, Hu & Li 2025.** The title is "Control or Empowerment: Toward a Research Agenda on the
  Duality of Algorithmic Management" [CR], yet the outline cites it for "The Perceived Algorithmic
  Management Questionnaire" (line 334). Check which work carries the scale.
- **R7 CITED_WORKS rows.** Cheng et al. 2026 is marked **new**, but `cheng2026sycophantic` (dxda,
  dxdamain; full_text) holds the work under its arXiv DOI. Stelmaszak et al. is marked **new**, but
  `stelmaszak2024` (research) holds it. Kim, Park & Lee is matched to `kim2024` and `kim2024not`,
  whose registry title is "i m not sure but": a different work, so Kim is in fact new. Lee et al.
  2025's second match, `lee2025robot`, is also a different work.
- **R8 A date.** SOURCE dates Reich (1964) "fifty years ago" (lines 41 and 100). From 2026 it is 62
  years.

## Weak or contested claims in SOURCE (for the adversarial stage)

- **W1 "AI supervision increases burnout; participatory use reduces it (Bedard et al., 2026; Lee et
  al., 2025)"** (lines 53, 98, 450). Bedard et al. is one cross-sectional self-report survey in a
  practitioner magazine; the lima card says every association is correlational and open to reverse
  causation, so "increases" and "reduces" overstate. The protective finding the card quotes is for
  using AI to cut routine tasks (burnout "15% lower"), which is delegating toil; "participatory" is
  SOURCE's word. Lee et al. measure self-reported critical thinking and effort, not burnout
  (`lee2025impact`). F2, G.
- **W2 Use volume.** The editor wrote that AI does not exhaust workers "simply because they use it too
  much". SOURCE goes further: "identical generative AI tools at identical intensity produce opposite
  ... outcomes" (line 260). No source in SOURCE holds use volume constant, and Bedard et al. define
  their construct by "excessive use or oversight" and report a productivity dip beyond three tools
  (card). F2, F12.
- **W3 Dell'Acqua et al.** "Consultants using AI as partner outperform; those supervising AI
  underperform" (line 51; line 98 says the same in other words). The abstract reports gains inside the
  frontier and a loss on one task
  outside it; the lima card says the unit of heterogeneity is the task and that the centaur–cyborg
  typology comes from the 2023 working paper, with a framing that "shifted on the way to print".
  SOURCE also maps the two types onto its modes in two ways: Part A sets "partner" against
  "supervising", while the outline makes the centaur the competent allocator and the cyborg the
  constant supervisor (line 433) and uses the pair as a diagnostic (line 468). No use is verified
  until someone reads the article. F4.
- **W4 Brynjolfsson et al.** Part A asks why experienced workers "sometimes underperform novices"
  (line 18), but its own table says they "see little change" (line 49), which is a smaller gain. Part
  A explains the pattern by prior mental models (line 50); the outline explains it by experienced
  workers already holding the practices the AI transmits (line 433), which is the authors' own
  best-practice reading as line 428 reports it. On SOURCE's own account an existing explanation covers
  this case. F12.
- **W5 The workload rival.** "The workload account predicts uniformly across workers at equal
  exposure" (line 439). The same section cites a study of self-efficacy as a moderator (line 447), and
  the probe returned demands–resources studies of AI with "dual impact" and "conditional job
  resource" in their titles (F2 and F6 leads). The rival SOURCE defeats is probably weaker than the
  one referees will hold. F6, F12.
- **W6 The triad and the editor's case.** Algorithmacy is defined for two human parties who coordinate
  through the algorithm (line 352). A worker checking a chatbot's draft has no second human party in
  SOURCE's account, and line 450 asserts without a source that participatory-mode workers "coordinate
  through the AI's terms with their counterparts". The editor's reading leaves the triad out. Without
  c10, the burnout case does not illustrate the construct. F4, F5.
- **W7 "A space current research has not addressed"** (line 34) and "None accounts for its role as an
  active third party" (line 60). The outline itself says "the triadic geometry has reached top
  journals" (lines 336–338) and retreats to the "communication-competency framing". The lab also
  holds `zhengrichter2025`, a management-venue article on human–AI coordination with a playbook, for
  performance. F4, F6, G.
- **W8 The managerial section** (lines 466–472). The four moves cite no intervention evidence, and the
  cohort form is offered as "proof-at-scale" with no data and an author on its design team. The
  editor asks what "your research reveals"; SOURCE reports no data of the authors' own. F7.
- **W9 The other sources of §6.3.** Ranganathan & Ye (2026) is described as an ethnography of
  intensification (line 444), which is the use-volume account. Microsoft 2025a and 2025b are vendor
  reports. Cheng et al.'s title concerns prosocial intentions and dependence [CR], and the outline
  uses it for judgment "in literate supervisory mode" (line 446). F1, F2.
- **W10 The target venue.** CMR published "Principal Workers: Orchestrating AI Agents Improves
  Productivity" in August 2026 (F8 lead, unread). If it shows that the orchestrating posture pays,
  the article answers a position its own venue has just printed. F8, F11.

## Rules for S2 and S3

1. Search each facet in at least two sources and log every query in `SEARCH_LOG.md`. Keyword queries
   go through `tools/search.py`; the Questions go to Consensus and Semantic Scholar and are logged the
   same way. F8 follows its own Method.
2. Every hit carries an OpenAlex id, DOI or arXiv id, or, for a venue piece without a DOI, its URL
   and access date. Otherwise it is dropped.
3. Hits already in `registry.tsv` are tagged `in_registry`. They become pointers, or upgrades when the
   only card is below full text and the claim it serves is load-bearing.
4. For every strain study S3 records five things: the design (cross-sectional, longitudinal,
   experiment); the strain measure; whether use volume was measured or controlled; whether supervision
   or mode was measured; the setting and sample. The gap test is run on that table.
5. Every hit gets a source tier: peer-reviewed article, proceedings, preprint (arXiv, SSRN, OSF,
   Zenodo), grey (HBR, MIT SMR, vendor or consultancy report), web. A preprint with no named
   institution or no readable full text stays a lead.
6. Date windows: F1, F2, F11 and G run 2023–2026; F8 is strict to those years; F3, F9 and F13 have no
   floor; the rest favour 2018 and later but keep the classics.
7. Evidence against a claim is carded with role `contrast`, never dropped. The **Against** line of
   each facet says what to look for.
8. Keys follow `firstauthorsurnameYEARfirsttitleword`.
9. Nothing from memory: each title, author, year, DOI or quotation needs a registry record or read
   text. The leads above are records to find again, not verified works.

## Decisions for the lead

1. **The facet list.** F1–F8 and G as given, plus F9–F13, which I added. F3, F9 and F13 share the
   novelty threat; F10 and F11 share c7. Merge them back if thirteen facets are too many to run.
2. **The ceiling.** 84 new and 16 upgrades as written, or the kill facets first (29 new), then F1 and
   F2 (17 new).
3. **Pointers and leads.** The brief asked for anchors from SOURCE and CITED_WORKS only. I kept that
   rule for the Anchors lines and added Pointers (registry lookups) and Leads (an OpenAlex probe of
   eight gap queries and two venue filters). Strip them if S2 should start blind.
4. **`tools/build_index.py`.** Its `FACETS` and `CLAIMS` dictionaries still hold the dxd run's ids. S5
   cannot validate a card until they hold F1–F13, G and c1–c12. I did not edit the file.
5. **CITED_WORKS.** Rows for Cheng, Stelmaszak, Kim and Lee need the corrections in R7.
6. **HBR.** OpenAlex has no HBR record after 2022, so F8 needs a site search by hand or in the
   browser.
7. **Grey literature.** c1 and c2 rest on one HBR article. Decide whether the Complication may cite it
   as the phenomenon while peer-reviewed work carries the argument, or whether F2 must find a
   peer-reviewed source for the asymmetry before the gap is written.
8. **Which gap leads.** Gaps A to D answer the editor without algorithmacy; Gap E needs c10, which has
   no source yet. The adversarial stage should attack c10 first.
