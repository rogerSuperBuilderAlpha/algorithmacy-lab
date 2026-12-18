# GAP_LEDGER — every candidate gap and every attempt to kill it

> Kept by hand by the lead (Claude), run `cmr-lib-2026-12`, from 2026-12-18. One row per candidate, one
> sub-row per kill round. A gap-killer is a fresh agent that receives only the gap sentence and the facet
> list, never the reasoning behind the gap. Verdicts: **open** (no prior work found that fills it, with
> the search log to show where), **narrowed** (part is filled; the rest is restated as a new round),
> **closed** (prior work fills it). At most three rounds per gap; still narrowing after three =
> **unsettled**. Open gaps then get a stakes check (serious? interesting? CMR fit?). Reports are in
> `gaps/`. "Open" always means "found no work that does X in [sources, dates]", never "no one has".

## Round 1 candidates (from FACETS.md, S1, 2026-12-18; sent before S3 so triage can use the verdicts)

| id | gap sentence sent to the killer | origin | round | verdict | report |
|---|---|---|---|---|---|
| A | No peer-reviewed study measures both how much a knowledge worker uses generative AI and how much of that work is supervising or checking AI output, and attributes AI-related strain (burnout, fatigue, technostress) to the supervising rather than to the volume of use. | FACETS Gap A | 1 | **narrowed** | `gaps/A1.md` |
| A | Found no peer-reviewed field study that measures in the same employed knowledge workers both (a) the amount of generative-AI use and (b) the amount or share of work time spent checking or supervising its output (not felt vigilance about it, nor a lab behavioural proxy), enters both as competing predictors of a validated burnout, fatigue or technostress scale, and reports both effects. | A1 restatement | 2 | **narrowed** (slightly) | `gaps/A2.md` |
| A | Found no peer-reviewed field study that enters both (a) the amount of generative-AI use and (b) a measured amount of checking of its output (minutes, share of work time, or share of outputs checked) as predictors in one model of a validated multi-item burnout, fatigue or technostress scale in the same employed knowledge workers and reports both coefficients. | A2 restatement; round 3 aimed at non-clinical fields (A2 blind spot) | 3 | **open** | `gaps/A3.md` |
| B | No published work derives organizational remedies (above the level of the interface) for the strain of supervising generative AI in knowledge work from human-factors research on supervisory control of automation, while accounting for how the case differs: the supervised output is the worker's own work product, every output needs judging, and other people depend on it. | FACETS Gap B | 1 | **narrowed** | `gaps/B1.md` |
| B | No published work, at any tier, both (1) derives job-, team- or firm-level remedies for the strain of supervising generative AI in knowledge work from human-factors research on supervisory control, and (2) grounds those remedies in an explicit contrast with classical supervisory control on three points (the worker supervises their own accountable work product; every output must be judged, not only rare failures watched for; other people depend on the output); and no peer-reviewed journal article does (1) at all. | B1 restatement | 2 | **narrowed** | `gaps/B2.md` |
| B | No published work, at any tier, derives job-, team- or firm-level remedies for the strain of supervising generative AI in knowledge work from an explicit contrast with classical supervisory control on all three points (the worker supervises their own accountable work product; every output must be judged, not only rare failures watched for; other people depend on the output), as distinct from citing Bainbridge as background or building remedies on cognitive load, technostress or automation bias. | B2 restatement (shortened by lead) | 3 | **narrowed → unsettled** | `gaps/B3.md` |
| C | No published work sets mandates for human oversight of AI ("human in the loop") beside management advice that workers should manage AI agents, and shows that both put workers in a supervisory posture whose cost in worker strain goes uncounted. | FACETS Gap C | 1 | **narrowed** | `gaps/C1.md` |
| C | No published work names the productivity advice that every worker should manage AI agents ("agent boss", "principal worker", "everyone is a manager") and the legal human-oversight mandates (EU AI Act Articles 14 and 26 and kin) as two separately justified sources of one supervisory posture, and argues that neither the compliance ledger nor the productivity ledger counts the overseer's strain. | C1 restatement | 2 | **narrowed to tier only → retired** | `gaps/C2.md` |
| D | No intervention study or management-venue article tests or prescribes coordination-based work-design levers (roles, routines, shared artifacts, plans and rules) for reducing the strain of AI-assisted knowledge work. | FACETS Gap D | 1 | **narrowed** | `gaps/D1.md` |
| D2a | Found no controlled intervention study (field experiment or quasi-experiment with a comparison condition) that assigns coordination mechanisms among people (who checks AI output, handoff and sequencing routines, shared artifacts, plans, rules) in AI-assisted knowledge work and measures a validated strain outcome (burnout, exhaustion, fatigue, technostress). | D1 restatement (testing half) | 2 | **open** | `gaps/D2a.md` |
| D3a | No controlled study varies a coordination mechanism among people (who checks AI output, handoff and sequencing routines, shared artifacts, plans, rules) while holding the AI tool constant in AI-assisted knowledge work and reports a validated burnout, exhaustion, fatigue or technostress scale. | D2a stricter wording; confirmation round by a fresh killer | 3 | **open (confirmed)** | `gaps/D3a.md` |
| D2b | No published work derives levers for reducing the strain of AI-assisted knowledge work from organizational coordination theory, that is, from coordination mechanisms (plans and rules, objects and representations, roles, routines, proximity) and the integrating conditions they create (accountability, predictability, common understanding), treating the strain as a coordination failure rather than a workload or individual-skill problem. | D1 "weaker candidate" (lead's framing) | 2 | **narrowed** | `gaps/D2b.md` |
| D3b | No published work takes the organization-theory account of coordination (mechanisms that work by creating accountability, predictability and common understanding, per Okhuysen & Bechky 2009, or relational coordination theory) as its source, diagnoses the strain of AI-assisted knowledge work as a failure of those integrating conditions, and derives levers from that diagnosis. | D2b restatement | 3 | **open** | `gaps/D3b.md` |
| D4b | No published work takes Okhuysen and Bechky's account of coordination (mechanisms that work by creating accountability, predictability and common understanding) or relational coordination theory as its source, diagnoses worker strain (burnout, exhaustion, overload) in AI-assisted knowledge work as a failure of those conditions, and derives organizational levers from that diagnosis. | D3b explicit wording; confirmation round by a fresh killer | 4 (confirm) | **narrowed (O&B half intact)** | `gaps/D4b.md` |
| F | No published work explains AI-related worker strain as accountability for AI output assigned to a worker without the predictability and common understanding that coordination mechanisms normally supply, and derives organizational levers from that imbalance. | D_STAKES mapping (new candidate) | 1 | **narrowed → merged into D** | `gaps/F1.md` |
| E | No published work relates the contrast between supervising generative AI and coordinating through it to whether the AI is used by one worker alone or shared among several people who coordinate through it, with worker strain as an outcome. | FACETS Gap E | 1 | **narrowed** | `gaps/E1.md` |
| E | Found no work that compares, within one design or one stated theory, the strain of a worker who alone supervises generative-AI output with the strain of several people who share a generative AI and coordinate through it, with the supervise-versus-coordinate-through contrast (not team membership, AI autonomy or agent role alone) as the explanatory variable and strain measured in both arrangements. | E1 restatement | 2 | **narrowed** | `gaps/E2.md` |
| E | Found no work that tests or theorizes the worker's mode of relation to generative AI (supervising its output alone, against coordinating with others through a shared AI) as the cause of a difference in strain, separately from the presence of a teammate, from how far a team has integrated AI, and from whether the AI is shared or personal. | E2 restatement | 3 | **narrowed → unsettled** | `gaps/E3.md` |

## Stakes checks

| gap | verdict | report | one-line reason |
|---|---|---|---|
| D (theory, D3b) | **usable with conditions** | `gaps/D_STAKES.md` | Survives only as "strain rises when AI adds coordination work while the integrating conditions are missing"; answers the managers ask directly and the research ask only as theory-derived diagnosis; fits a Spotlight-type piece better than In-Depth; each lever must be derived from a condition to differ in kind from CMR Insights. |
| A | **usable with conditions** | `gaps/A_STAKES.md` | Honest as the Concern (dated "found no" + contrary evidence); weak as contribution: filling it answers neither editor ask, the practitioner version is public, and the claim needs a study the authors do not have. |

## Log

- 2026-12-18. Round 1 sent for A–E in parallel with S2 searching.
- 2026-12-18. **A1 narrowed.** The argument (strain from supervising, not from use) is already in print
  without field data, in Zhou & Liu 2026 (IJHCI) and Dwivedi et al. 2026 (JCIS), per A1. Partial fills:
  Zhang, Li & Chen 2026 (*Frontiers in Psychology*; two waves, n = 642; "AI process vigilance" with AI-use
  frequency as a control; A1 flags odd reporting for hand-check), Fan et al. 2026 (CHI; lab, n = 60;
  verification load partly mediates fatigue), Bedard et al. 2026 (HBR, grey; read only through news
  coverage), Glean Work AI Index 2026 (vendor). **Venue warning for F8:** CMR Insights already ran "The
  Burnout Tax on AI Productivity Gains" (Dec 2026) and "Blind Overseers: AI and the Erosion of Judgment"
  (Oct 2026); A1 read both only through a model-mediated fetch. A2 sent.
- A1 limits: Scholar Gateway access denied; Semantic Scholar rate-limited; OpenAlex daily budget ran out.
- 2026-12-18. **B1 narrowed.** Organizational remedies from human factors for AI-oversight burden are in
  print below journal tier: Mitchell, Ghosh & Passi 2026 (arXiv 2608.23642; full text; protocols such as
  breaks, rotation, role separation), Coqueret 2026 (SSRN 10.2139/ssrn.7743840, "From Burnout to Bot-out";
  abstract only; ironies + vigilance → six propositions and organizational interventions), Guo 2026
  (Zenodo; full text). **Venue:** Trattner, CMR Insights, 12 Nov 2026 (full page) runs Bainbridge → management
  remedies for GenAI knowledge work, outcome capability not strain. Tripp 2026 (SSRN; abstract)
  "accountability without authorship" vs classical ironies. Unread and able to close: Coqueret, Tripp,
  Hancock 2026 (*Ergonomics*), Shemtob et al. 2026 (*Occupational Medicine*). B2 sent.
- 2026-12-18. **C1 narrowed.** Both halves are in print. Mandate half: Oullier 2026, "The Agentic Oversight
  Tax" (NeurIPS 2026 position track; SSRN 10.2139/ssrn.7705539; abstract only): mandates "without measuring
  its cost". Pairing, partly: Mitchell, Ghosh & Passi 2026 (arXiv; EU AI Act beside consultancy and
  industry guidance; "oversight degrades the overseer", p. 1). Advice-and-strain half: Bedard et al. 2026
  (HBR; already cited by the authors). "Uncounted": Westover 2026 ("Botsitting", *Human Capital Leadership
  Review*), Blakely 2026 (Zenodo). Kazienko et al. 2026 (*IEEE Intelligent Systems*). Residue is only the
  explicit pairing; Oullier's full text could close it. C2 sent.
- 2026-12-18. **E1 narrowed.** Each pair of parts is covered; no single design or theory does all three.
  Bedard et al. 2026 (HBR; body gated; via HRD Canada) say oversight is most taxing and that treating AI as
  "a collective capability" lowers burden (measured or recommended: unknown). Mukhopadhyay et al. 2026 (CHI;
  groups of four; NASA-TLX higher with a peer agent than a facilitator agent, attributed to monitoring;
  no solitary arm). Woolley 2025 (*J. Organization Design*): AI as individual production technology vs
  coordination technology, well-being named, not measured. Dell'Acqua et al. 2026 (*Org Sci*; solo vs
  paired, emotion not strain; abstract). Coqueret and Tripp (SSRN; lone-supervisor pole). E2 sent.
- 2026-12-18. **D1 narrowed; prescribing half closed.** Management venues already prescribe levers against
  AI strain: Ranganathan & Ye 2026 (HBR; "AI practice": norms, routines, pacing; ethnography), **Choi, Kenin &
  Jamison, 1 Dec 2026, "The Burnout Tax on AI Productivity Gains", CMR Insights** (roles and workload
  rebalanced; "AI Workload Impact Review"), Gruda & Aeon 2025 (CMR Insights; rotation, cutoffs). Nearest
  tests: León 2026 (*J. Supercomputing*; stepped-wedge, 20 teams, approval gates; no strain measure seen),
  Dell'Acqua et al. 2026 (*Org Sci*; solo vs pair; emotions), Trimboli 2025 (*J. Change Mgmt*; pre-post,
  n = 20, well-being flat). Tests point the wrong way. Two rounds sent: D2a (testing half) and D2b (levers
  derived from coordination theory, D1's untested "weaker candidate", framed by the lead from claim c8).
- 2026-12-18. **A2 narrowed slightly.** Two clinician field studies each fill one element: Sanmark et al.
  2026 (*JMIR Med Inform* e90052; logged AI-scribe editing time → one stress item, β = −0.003) and
  Stoiacovici et al. 2026 (*Healthcare* 14(21) 3660; use hours, % outputs verified, MBI-EE collected but not
  related). **Gong, Bang & Lee 2026 (*JMIR* e93618; systematic review, 21 studies) state the absence:**
  "none of the 21 studies directly measured ... the effort required to verify its output". No journal
  version of BCG or Glean. A2's full-text scan covered clinical papers only, so A3 (last round) targets
  management, IS, software engineering, translation, law, accounting, customer service.
- 2026-12-18. **E2 narrowed.** Solo-vs-shared strain comparisons are in print: Pisano, Caligaris et al. 2026
  (Accenture consultants randomized to GenAI alone or in pairs; teams reported smaller rises in stress;
  abstract only, venue unconfirmed), Bedard et al. 2026 (BCG survey via four secondary accounts: shared
  workflows less strain; oversight more fatigue; two predictors, not one contrast). **Direction warning:**
  Marupudi et al. 2026 (HFES; shared supervision by three operators raised effort; not GenAI), Meşe et al.
  2026 (RCT, individual vs peer ChatGPT, no load difference), Farach, Cambon et al. 2026 (arXiv; 388
  employees; joint use "imposed real coordination costs"; no strain). The thesis must not assume that
  coordinating lowers strain. Daryanto et al. 2026 (CHI): shared AI raised felt responsibility for checking.
  Dell'Acqua n = 791 (*Org Sci* abstract) vs 776 (WBS article) unresolved. E3 (last round) sent.
- 2026-12-18. **C2 narrowed to a tier qualifier; C retired by the lead (no round 3).** The pairing is in
  print in practitioner blogs: Chou, 17 Oct 2026 (mod. 26 Nov), "Human in the Loop Jobs" (agent-boss advice
  + EU AI Act Art. 14 as two routes to one role; overseers "measured on throughput"); Thomas, 26 Jul 2026,
  "The Balancing Item" (two-ledger argument; oversight "spent without being counted"); Silverman and Jahn
  (Substack). Scholarly near miss: Shemtob, Sarkar & Asanati 2026 (*Occupational Medicine* 76(2) 81–83;
  supervising AI must be "quantified, acknowledged and built into roles"). Microsoft WTI 2025 read at source:
  "Every employee becomes an agent boss", no law or strain. **Why retired:** what survives holds only if
  blogs are excluded; for a practitioner venue the argument is already made, so it cannot be the paper's gap.
  The material stays as Common Ground / Complication evidence. Unread and still risky: Oullier (full text),
  Ho & Yeung "Principal Workers" (CMR, CC BY, SAGE 403).
- 2026-12-18. **S2B venue verdict (F8):** no target venue has printed the whole argument; four parts are
  in print separately (HBR Bedard 2026 joins use and oversight; HBR Choudary Nov 2026 "Human-in-the-Loop
  Fallacy" and Business Horizons van Esch et al. Nov 2026 indict review roles for skill loss, not strain;
  CMR Insights "Burnout Tax" Dec 2026 and HBR Ranganathan & Ye give levers by another mechanism;
  Business Horizons Zheng et al. 2025 coordination playbook for performance). Opposite position in CMR:
  Ho & Yeung 2026 (10.1177/00081256261470827), orchestrating agents "produce more and earn more".
  New threats for the killers to meet independently: Li & Yan 2026 (*AMR*, coordination mechanism in
  human–AI collaboration; D2b), Reif & Cummings 2026 (*AMR*, solitary GenAI use thins team collaboration;
  E), Zhou & Liu 2026 (*IJHCI*, verification/sign-off strain as work-systems problem; A, B), Fang, Han & Ma
  2026 (*Frontiers*, review of 43 studies: assistive AI lower burnout, monitoring/control higher; A).
- 2026-12-18. **B2 narrowed; journal clause falls.** Ajitha et al. 11 Dec 2026 (*Frontiers in Human
  Dynamics* 10.3389/fhumd.2026.2056109; perspective; passages): verification is "a valid part of the work";
  managers include it in workload estimates and alternate review with other duties; Bainbridge cited as
  lineage, remedies built on cognitive load and technostress, no three-point contrast. Nielsen, 29 Sep 2026
  (UX Tigers; grey): rotation, breaks, 30-minute cap from Mackworth/Sheridan/Bainbridge. Shemtob et al. 2026
  (*Occ Med*; cites Bainbridge; "built into roles"). Business Horizons Nov 2026: van Esch, Cui & Nirjar
  (oversight audit) and Kooa, Koo & Chung (unread). Coqueret's French original (*Courrier Cadres*) names no
  HF source. Tripp listed as "revise and resubmit". B3 (last round) sent with the residue.
- 2026-12-18. **D2b narrowed; strict form survives.** Concessions: a neighbouring coordination-cost theory
  is used (Guo 2026, Zenodo vols 1–2, Coase/Williamson/Simon → role separation, handoffs, sign-off; no peer
  review); the coordination diagnosis exists without the theory (Kazienko et al. 2026, *IEEE Intelligent
  Systems* 41(3): "coordination burdens" among seven AI overload types; Sands/Atlassian 2026; Veldsman/AIHR
  2026); coordination theory already yields AI levers aimed at predictability, not strain (Grisold, Berente
  & Seidel 2025, *MISQ* 49(4); León 2026). Forward citations of Okhuysen & Bechky (1,347 via Consensus) none
  on target. Lu & Yan 2026 (*AMR*; S2B's "Li & Yan") met independently: coordination mechanism, no strain.
  Unread and close: Jackson, Cook & Roeser 2026 (*Annual Review of Sociology*, "The Division of Labor Under
  Strain"). D3b (last round) sent.
- 2026-12-18. **E3 narrowed; E unsettled after three rounds.** Residue: no work sets a lone supervisor of
  GenAI output against people coordinating through a shared GenAI and makes that contrast the cause of a
  strain difference, holding teammate presence, AI integration and shared-vs-personal AI apart. Each pole is
  covered: Coqueret 2026 and Tripp 2026 (SSRN; supervising pole as cause of exhaustion; delegation spectrum);
  Mukhopadhyay et al. 2026 (CHI; same groups, checked peer agent TLX 47.5 vs facilitator 30.4, d ≈ 0.8);
  Klonek & Parker 2025 (*JOB*; AI control β = 0.24 with stress, team processes β = −0.13/−0.16; stress rose
  where AI held control, **against the gap's premise**); Ciftci 2026 (FAIA; N = 15; AI as assistant /
  colleague / supervisor, TLX rising). Woolley 2025 and Anthony, Bechky & Fayard 2023 state the
  medium-vs-counterpart contrast without strain. "Mode" is a used word (Weng; Lee; Tripp): name both poles.
  Unread: Ulfert, Georganta & Grote 2026 (*JOB* 10.1002/job.70125). No further rounds.
- 2026-12-18. **B3 narrowed; B unsettled after three rounds.** The three points and team/firm remedies
  already appear together without the contrast: Jarrahi, 15 Nov 2026, "The Fatigue of Checking AI's Work"
  (Substack; full page; Bainbridge as history; remedies: make evaluation work explicit, count verification
  time, transparency norms). Contrast-then-remedies form exists on other points: Hallsworth, 17 Apr 2026
  ("Who wants to be the human in the loop?"; Sheridan & Verplank → job-level remedies). Tripp 2026 (SSRN,
  unread) contrasts on authorship. Also: Armstrong & Shah, MIT IPC report, Apr 2026; Baltes, Cheong & Treude
  2026 (*IEEE Software*). **Wording warning:** the "failures announce themselves" contrast is withdrawn as
  naive by Hallsworth; phrase point two as "judging the adequacy of every output with no stop signal".
  Coqueret's English SSRN text is, per its own Crossref note, a Claude Opus 5.5 rendering of his French
  original. No further rounds.
- 2026-12-18. **D2a open.** Consensus 26 queries (655 records), Europe PMC, ClinicalTrials.gov, AEA RCT
  Registry (20 trial pages read), OSF via SHARE, Crossref scan of 16 journals, arXiv 16, web 5; 2022–2026.
  Near misses: León 2026 (bundled rules; task time +12%; no strain scale in passages read), Farach et al.
  2026 (arXiv 2604.08678; 388 employees; mandated joint use vs unstructured, AI constant; no validated
  strain; quality lower), scribe RCTs with burnout scales but the tool as treatment (Afshar 2025, Lukac
  2025, *NEJM AI*; Chowdhury 2026, *JAMIA*). Kanzin et al. 2025 judged not filling (bundled; TLX; internal
  numbers inconsistent; review status unknown) — flagged for the authors. Dell'Acqua et al. emotion
  instrument unverified (hand-check). Klimaschewski et al. 2026 scoping review calls for controlled and
  team-based coordination studies. **Direction caveat:** assigned coordination rules showed costs. Because
  "open" is the claim most likely to be wrong, a fresh killer re-tests the stricter wording (D3a).
- 2026-12-18. **A3 open (third round; survives as worded).** Europe PMC sentence scan of 2,398 OA full
  texts, Consensus 19, Crossref 6 queries + 62 journals by ISSN, arXiv 3, CORE/web weak. Outside medicine no
  study measures a checking amount beside a strain scale at all. Near misses: Sakamoto, Van Laar, Moorkens &
  do Carmo 2025 (ITI translators' survey; grey; MTPE share vs work-life factors, no joint model); Feng, Afroz
  & Sarma 2026 (ICSE; 442 developers; AI-use frequency + adapted burnout; checking only interpreted);
  Wang & Li 2026 (*Behavioral Sciences* 16(9) 1587; AI usage T1 → MBI-GS T2, β = 0.110); Zeng & Kasim 2026
  (*Frontiers*; rechecking inside a technostress item). Unread, could close: Han (*CHB* 186, 109154) and
  Yang, Zeng, Xing & Hu (*IJIM* 87, 103010) — ScienceDirect 403 → BROWSER_LIST. "Peer-reviewed" and
  "generative" both carry weight. **A goes to the stakes check.**
- 2026-12-18. **D3b open.** Forward citations completed (Okhuysen & Bechky 2023 + D2b's 2024–27; twelve
  relational-coordination seeds 2023–26: no record joins AI work and strain); Crossref title scan of 30
  journals since 2023 (677 AI-titled items, none with coordination + strain words). Near misses: **Grote,
  Parker & Crowston 2026 (*AMR* 51(2) 278–299; control/accountability theory; names "stress and reduced
  well-being" under misaligned control; levers)**; Jackson, Cook & Roeser 2026 (*Ann Rev Soc*; strain on
  the division of labor; 173 refs, none O&B or RC; body unread); Baygi & Huysman 2025 (*Strategic
  Organization*; organizational "social fabric"). Holds only with O&B/RC named and worker strain meant.
  Unverified U2: a 2026 Relational Coordination Roundtable abstract (Brandeis, 403) reportedly proposes RC
  as moderator of AI's effect on worker well-being — hand-read before use. Confirmation killer (D4b) and
  stakes check sent.
- 2026-12-18. **A stakes: usable with conditions.** Key figures (as reported): Bick, Blandin & Deming 2026
  (*Mgmt Sci*; 27% used GenAI at work in prior week, 10% every workday); Gallup 16 Nov 2026 (n = 21,648;
  frequent users: 21% more time reviewing, 23% less; 65% no change in mental effort); Glean 2026 (vendor;
  "6.4 hours a week botsitting"; supervising outputs 1.1× exhaustion vs debugging 1.4×). **Against:** AI-scribe
  RCTs lower burnout though every note is checked (Afshar et al. 2025 *NEJM AI*, −0.44; Olson et al. 2025
  51.9% → 38.8%; Gong et al. 2026 OR 0.47, low certainty). **CMR guidelines:** In-Depth articles "retain a
  strong empirical basis", priority to "original research and analysis", AI submissions should "Lead with the
  managerial issue rather than the technology" — the manuscript type chosen in the inquiry matters (ask the
  authors). CMR Burnout Tax cites "McBride, 2024" with no matching reference. Closing study ≈ two-wave survey,
  350–800, 3–5 months (agent's estimate); likely to close before publication (Glean longitudinal; Fiala &
  Maier ICIS 2026; OSF three-wave registration).
- 2026-12-18. **D3a open; D2a confirmed by a second, independent killer.** Consensus 27 (915 records),
  PubMed, Europe PMC, CORE, Crossref (German and Dutch journals, HICSS, AOM Proceedings titles), J-STAGE,
  ISRCTN, OSF/SHARE, AEA, OpenAIRE, HAL, web. **Lead's ruling on the killer's question:** working alone vs
  in a pair is team size/composition, not a coordination mechanism in the gap's sense, so Pisano et al. does
  not fill it; the killer's stricter wording is adopted as the gap of record: "I found no controlled study
  that holds the AI tool constant, varies a specified coordination mechanism among people (who checks AI
  output, a handoff or sequencing routine, a shared artifact, a plan or a rule) rather than team size or
  composition, is set in AI-assisted knowledge work, and reports a validated burnout, exhaustion, fatigue or
  technostress scale." Pisano, Caligaris, Pescarollo, Rossi & Aureli 2026 now read in full: Sinergie-SIMA
  2026 proceedings p. 659 ff.; 291 Accenture consultants randomized alone / same-seniority pair / mixed
  pair; pairs smaller rises in frustration (β = −0.591) and stress (β = −0.463), p. 671–672; ratings
  unvalidated. Yuan et al. 2025 (*Applied Sciences*; dyads, four operator modes, divided-task lowest TLX;
  not GenAI). Dell'Acqua et al. emotion instrument still the lead most worth a hand-check.
- 2026-12-18. **D stakes: usable with conditions.** Figures (as reported; vendor unless noted): workslop
  40% received last month, ~2 hrs each, $186/employee/month (BetterUp/Stanford, n = 1,150; preprint Liebscher
  et al. 2026 n = 962, 38%); Workday "Nearly 40% of AI time savings are lost to rework" (n = 3,200); Song,
  Agarwal & Wen 2026 (*ISR*, peer-reviewed): Copilot +5.9% contributions, +8% coordination time for
  integration. **Against:** coordinating with others raises daily/weekly exhaustion (Adami et al. 2026,
  *JOOP*, not AI); accountability is itself a stressor (Hall et al. 2006; Li et al. 2022; Han et al. 2025,
  with role clarity and autonomy buffering); intensification without coordination failure (Ranganathan &
  Ye). Agent's mapping: the supervising worker has accountability but lacks predictability and common
  understanding → new candidate **F** sent. Outline sections 2, 3, 5 (~3,600 words) answer neither ask
  (authors' call). **Fact flag on SOURCE.md line 443:** "33% higher decision fatigue, 39% higher turnover
  intent" (Bedard et al.) vs Fortune's account: 12% greater mental fatigue, 19% greater information overload,
  34% vs 25% intent to leave; neither verified against the HBR body (BROWSER_LIST).
- 2026-12-18. **D4b narrowed; the Okhuysen & Bechky half is intact.** Consensus: 276 records citing O&B
  2009 from 2025 on; none joins a strain word and an AI word. Relational coordination half thinned: Firth,
  Triche & Tama-Sweet 2026 (*ISEDJ* 24(6); RC one of four frameworks for GenAI integration; "faculty
  resentment and anxiety"; "Prioritize Relational Coordination"); Li, Masood & Singer 2026 (*SSM Qual Res
  Health* 10, 100902; GenAI + clinician burnout; RC one of seven buffers; source is transactional stress
  theory; body unread); Dakin et al. 2025, 2026 (*BJGP*; RC + staff strain, remote work, not AI). **Gap of
  record (D):** no published work takes Okhuysen and Bechky's integrating conditions (accountability,
  predictability, common understanding) as its source for a diagnosis of burnout, exhaustion or overload in
  AI-assisted knowledge work and derives levers from it; RC uses exist only as one lens among several. No
  further rounds on D. **Compliance flag:** cmr.berkeley.edu robots.txt blocks named Anthropic crawlers;
  several agents read CMR Insights pages through the fetch tool. Every CMR Insights quotation goes to
  BROWSER_LIST for a hand-read before use.
- 2026-12-18. **F1 narrowed; F merges into D.** The general account is in print: Grote, Parker & Crowston
  2026 (*AMR*; accepted manuscript read in full, NSF repository; control = "influence, transparency, and
  predictability" p. 8; accountable with "no or little control" p. 10; "stress and reduced well-being" a named
  risk p. 6; six propositions + practices; "coordinat" on 2 of 53 pages, not in the argument); Klonek & Parker
  2025 (*JOB*; accountability → "powerlessness, uncertainty, and unpredictability"; keep AI control
  "moderate (or even low)"); Zhou & Liu 2026 (*IJHCI*; "liability-control mismatch" → anxiety; redesign
  levers; abstract). Residue = D's claim with its source theory unnamed, so F is merged into D. **What D must
  add over Grote et al.:** the missing predictability and common understanding traced to coordination
  mechanisms among people (not control over the AI system), with strain as the predicted outcome rather than
  a named risk. Robots slip recorded by the agent (one disallowed path on crowston.syr.edu; deleted unread).
- 2026-12-18. **Card W4 corrections to this ledger.** (1) Gong, Bang & Lee 2026: the quotation above
  ("none of the 21 studies directly measured … the effort required to verify its output") splices two
  sentences in Discussion › Limitations; quote both whole (card `gong2026cognitive`, full text via Europe PMC
  PMC13437520). Scope: clinical AI and validated instruments; verification burden was a planned secondary
  outcome dropped because no study measured it. (2) Fang, Han & Ma 2026: "monitoring/control" means AI
  monitoring workers (algorithmic management), **not** workers checking AI output; it does not bear on c2 or
  gap A in the sense used above (card `fang2026artificial`, full text). (3) Klimaschewski 2026 asks for
  "Team-based, observational, and qualitative studies" of coordination, not for controlled coordination-strain
  studies; it does not state D3a. Keys renamed to volume year (README rule 4): krzywdzinski2026how,
  trimboli2026structured.
- 2026-12-18. **Card W2 findings.** D3a: León 2026 (full text incl. instrument) has no strain scale (satisfaction,
  accountability understanding, fairness only); task time +12%, 7 of 20 teams worked around the rules —
  confirms D3a open and the "assigned rules cost" caveat. **D threat:** Grisold et al. 2025 (*MISQ* 49(4))
  reference list (Crossref) cites Okhuysen & Bechky 2009 and Gittell 2002; body unread (bot walls) — must be
  read before D is stated (browser). Jackson et al. 2026 reference list cites neither. A: Savolainen conflict
  resolved (no association with exhaustion; B = 0·05 is the exploratory subgroup); Coker uses "checking" for
  GenAI checking the worker's work, not the reverse (A2 correction); Sanmark outcome is one unvalidated item;
  Afshar RCT work exhaustion −0.44 (95% CI −0.62 to −0.25). Gap A stays open.
- 2026-12-18. **Card W5 findings.** No gap closed. D_STAKES correction: Song et al. "coordination time" is PR
  submission-to-merge elapsed time (preprint p. 18), not hours spent coordinating — do not use "+8%" as work
  time. Garousi 2026 (arXiv) prescribes team coordination patterns partly against mental strain, with no
  coordination theory and no integrating-conditions diagnosis: D's lever content is not new, its derivation
  is. Parker & Grote 2020/22 already carry ironies of automation to work-design remedies (general
  automation); B residue untouched. Coqueret's Crossref note says the English text is a "Claude Opus 5.5
  extrapolation" of a French original that cites no human-factors source. Sakamoto (MT post-editing): stress
  does not move with post-editing share — counts against a simple "checking → stress" claim (A). SOURCE.md
  errors confirmed: Kim & Lee 2024 (2 authors, art. 1561, 10.1057/s41599-024-04018-w); Högemann et al. 2025
  (art. 1728881, 10.3389/frai.2025.1728881).
- 2026-12-18. **Card W1 findings.** Pisano et al.: pairing is team composition, not a coordination mechanism
  (Table 2 counts 440 tool uses, not people) — D3a stays open. Farach: no strain scale; "real coordination
  costs" (p. 27). Stoiacovici (full text, PMC): use hours, verification share and exhaustion collected from the
  same clinicians and never related — supports A as worded. Firth (full text): relational coordination is one
  lens of four; burnout attributed to the automation–augmentation paradox — D holds. Zhou & Liu (abstract):
  sources are social acceleration and JD-R, not coordination theory; body unread (browser) and could narrow D.
  Kazienko (partial): "coordination" and "control/monitoring" overload with mitigations, no coordination theory,
  no among-people coordination, no tests — narrows D's novelty of lever content, not its derivation.
- 2026-12-18. **Card W3 findings.** Keys renamed (byline Lu & Yan; volume years): lu2026syncing,
  baygi2026generative, woolley2026generative, gittell2020impact (replaced in cards, DECISIONS, this ledger,
  BROWSER_LIST). **D threats:** Lu & Yan 2026 (*AMR*) is a coordination-mechanism theory of human–AI work
  that cites Okhuysen & Bechky (Crossref refs); abstract names no strain and concerns the person–AI pair, not
  coordination among people — body unread (browser), could narrow D. Gera 2026 (abstract) links verification,
  output-accountability and coordination demands to emotional exhaustion and recommends aligning decision
  authority with accountability, via JD-R — closest rival reading. Srivastava et al. 2025 derive
  anti-burnout levers from routines theory (EHR, not AI). Baygi & Huysman derive coordination-like GenAI levers
  without strain. **Direction warnings:** Adami (coordination demands → exhaustion), Hall 2006 (accountability
  a stressor buffered by autonomy, not predictability), Marupudi (shared supervision raised effort; confounded).
  D3a holds: Yuan 2025 varies human division of a task with no AI and a workload index; Mukhopadhyay varies the
  AI's role. A counter-evidence: Lukac RCT (work exhaustion DAX −0.32, 95% CI −0.55 to −0.08; secondary
  outcome); Gallup 65% of frequent users no change in mental effort.
- 2026-12-18. **Card W6 findings (upgrades).** Okhuysen & Bechky 2009 read in full (T&F PDF pp. 463–496):
  no stress, strain, workload, well-being, burnout, fatigue, exhaustion, anxiety or tension; "overload" only in
  a reference title; scope is coordination among people within one organization (pp. 464–465); technologies
  incl. "algorithms" appear only as representations (p. 474); outcome is coordinated performance; erosion
  section pp. 493–494. **D's theory half holds and strengthens**; the paper must claim three extensions as its
  own: AI as a party to coordination, strain as outcome, coordination across the human–AI–human triad. The
  relational-coordination half is weaker (Gittell's construct already has a worker-outcome slot).
  **Bedard et al. (HBR):** SOURCE's 33%/39% (brain-fry vs not) and Fortune's 14/12/19% (high vs low oversight)
  compare different groups; intent to leave is 34% vs 25% in Fortune and HRD Canada (a 36% relative rise,
  not 39%); none verified against the HBR body (browser, Tier 1). **c5:** Dell'Acqua et al. working paper uses
  centaur/cyborg as patterns among successful consultants on one task; journal abstract does not mention modes;
  SOURCE line 51 and §6.2 overstate it. Gap E's mode premise loses its only cited support.
- 2026-12-18. **Verifier V4** (batch 4): 6 verified, 9 corrected, 0 unverifiable; no verdict reversed. Meşe
  et al.: abstract tests skill only (p = .936), no between-group test of total load — E's direction warning is
  weaker than recorded. Gong scope: absence holds for clinical AI and direct measurement with validated tools.
- 2026-12-18. **D5 → open** (gaps/D5.md). Grisold, Berente & Seidel 2025 (*MISQ*, 10.25300/misq/2025/18058)
  read in full (KUPS CC BY copy; hand-checked, HAND_CHECK.md): cites Okhuysen & Bechky once for information
  acquisition; predictability from predictive processing; no strain construct; levers for warehouse-robot
  safety. Lu & Yan 2026 (*AMR*, 10.5465/amr.2024.0546; abstract + refs): coordination mechanism for the
  person–AI pair, no strain in abstract. Gera 2026 (*IJOA*, 10.1108/ijoa-06-2026-7275; abstract + refs):
  verification/output-accountability and coordination demands → emotional exhaustion, lever "align decision
  authority with accountability", via JD-R; no Okhuysen & Bechky in 40 refs. Zhou & Liu, Tripp, Kazienko: no
  Okhuysen & Bechky in their deposited references. Zheng, Richter & Hong 2025 (PACIS; abstract): continuous
  verification as "the coordinating mechanism", no strain. Coverage: 954 Semantic Scholar citing records of
  Okhuysen & Bechky filtered (521 without abstract); OpenAlex citing search failed (rate limit). **Safe
  wording** in D5 §1: the accountability→strain link and coordination-theory levers each exist from other
  theory; the open claim is the three integrating conditions together as the source of both diagnosis and
  levers. Confirmation killer D6 launched (fresh, gap sentence only).
- 2026-12-18. Grisold card upgraded to full text (verifier V7 pending). Correction to D5: one passing sentence
  (p. 1261, citing Blake 2023, Forbes) says warehouse robots put humans "under pressure to keep up with their
  work pace," with "potential physical and psychological harm"; not developed, measured or tied to
  coordination. D5's verdict stands. Design principles: Table 3 p. 1252, Table 4 pp. 1253–1254.
- 2026-12-18. **D6 (fresh confirmation killer, gap sentence only) → narrowed; residue = the D5 safe wording.**
  The killer found no work that takes the three conditions together as a coordination-based diagnosis of
  strain in AI-assisted knowledge work and derives levers condition by condition. Its narrowing adds
  neighbours, not a fill: Bienefeld, Keller & Grote 2025 (*JMIR*, 10.2196/50852; abstract): AI systems
  ensuring "transparency, predictability, and human control" support autonomy, "vital for stress reduction";
  predictability as an AI property, no Okhuysen & Bechky. Okhuysen & Bechky applied to AI teams with
  non-strain outcomes: Reif & Cummings 2026 (*AMR*; satisfaction, performance), Pompei et al. 2026 (*IJPM*;
  perceived coordination), Asgari et al. 2026 (SSRN; output −11% when a teammate adopts Copilot). Only use of
  all three conditions on workplace technology: Hansen & Kvalheim 2026 (Oslo master's thesis; hospital
  digital boards, not AI, no strain diagnosis). Coverage: ~451 Consensus citing records of Okhuysen &
  Bechky from 2023; 30-row log. **Gap of record (final):** D6's restatement, which matches D5 §1. Six rounds
  in all; no further round — D6's residue is the claim of record, so another round would test the same
  sentence. New neighbours are leads (not carded): Bienefeld 2025, Reif & Cummings 2026, Pompei 2026,
  Asgari 2026, Hansen & Kvalheim 2026.
- 2026-12-18. **D_STAKES2 (fresh skeptical stakes check on the final wording) → usable-with-conditions,
  narrower.** As "new levers" the gap is relabelling: 12 of 15 levers derived from Okhuysen & Bechky are
  already in neighbours' lists (Gera, Zhou & Liu, Grote et al., Garousi, Kazienko, Ranganathan & Ye). What
  survives: (1) a selection rule — diagnose which condition is missing at the hand-off before choosing a
  lever; never answer a predictability or understanding gap with another sign-off; (2) stable author–reviewer
  pairings (familiarity, pp. 480, 487, 493); (3) invest in shared context where AI output cannot be made
  predictable (substitution, p. 490). Separating prediction, untested by any card: with AI and review volume
  held constant, adding a reviewer raises strain when it adds accountability alone and lowers it when it
  brings predictability and common understanding; JD-R gives no sign flip. Counter-case: relational
  coordination already links coordination to burnout; each condition has a stress-theory twin (role
  clarity; control; shared knowledge); Hall finds autonomy buffers. Lead's hand-check corrected one point:
  Garousi rotates task type, not reviewers, so pairings do not contradict it.
- 2026-12-18. **Card W8 (D6 neighbours).** None fills D. bienefeld2025ai [FT]: no Okhuysen & Bechky in 90
  refs; predictability an AI property; no strain measured. hansen2026lettvektsteknologi [P; UiO master's
  thesis]: all three conditions together (p. 24; Table 6 p. 77) on ward boards, not AI; no strain construct
  (p. 98); boards add coordination work (§ 7.2.4). reif2026generative, pompei2026more (byline Pompei &
  Nonino, not "et al."): Okhuysen & Bechky confirmed in Crossref refs; non-strain outcomes. asgari2026when:
  output −3.6 merged PRs/month (~11%); O&B citation unconfirmed. kao2026attention: bears on B, not D.
  kelly2025supervisor: burnout in recipients of a supervisor's AI email; no bearing against A.
