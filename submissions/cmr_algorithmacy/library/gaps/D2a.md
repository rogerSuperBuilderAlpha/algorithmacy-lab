# Gap D, round 2a: kill report (D2a)

- Run: cmr-lib-2026-12. Date of all searches and reads: 2026-12-18.
- Role: independent gap-killer. I received the gap sentence, the list of fields to search and the
  tools to use.
- Independence note: in the library I read `GAP_LEDGER.md` in full, the first 80 lines of
  `README.md`, the first 80 lines of `tools/search.py`, and two parts of `gaps/D1.md`: lines 1 to 88
  (header, section 1 and the opening of section 2a) and lines 349 to 916 (sections 2b to 8 and the
  checks). I read D1 to learn the report format and what round 1 had found. D1 names nine works
  that also appear below: León; Dell'Acqua et al.; Farach et al.; Trimboli; Klonek and Parker;
  Afshar et al.; Lukac et al.; Chowdhury et al.; and Karunakaran et al., which I list only as an
  unverified lead. I retrieved each of the other eight again myself; where I rely on D1 for a
  detail I say so. I did not open `FACETS.md`, `SEARCH_LOG.md`, `CITED_WORKS.md`, `gaps/D2b.md`,
  any other report in `gaps/`, or anything in `cards/`, `search/` or `triage/`.
- Nothing here comes from model memory. Every title, author, date, DOI, number and quotation comes
  from a record or text retrieved this session. Section 6 holds what I could not retrieve or read;
  it does not count toward the verdict.
- This file is the only file I wrote under the repo. Nothing was committed or pushed.

**Gap sentence tested:** "No controlled intervention study (field experiment or quasi-experiment
with a comparison condition) assigns coordination mechanisms among people (who checks AI output,
handoff and sequencing routines, shared artifacts, plans, rules) in AI-assisted knowledge work and
measures a validated strain outcome (burnout, exhaustion, fatigue, technostress)."

**Fill criteria as I applied them.** A work fills the gap only if all four hold:

1. **Controlled:** a field experiment or quasi-experiment with a comparison condition.
2. **Coordination half:** a coordination mechanism among people is assigned (who checks AI output,
   handoff or sequencing routine, shared artifact, plan, rule). I record whether the mechanism is
   varied on its own or bundled with the AI tool.
3. **Setting:** AI-assisted knowledge work, including clinical documentation and messaging, which
   the brief names.
4. **Strain half:** a validated scale of burnout, exhaustion, fatigue or technostress is an outcome.
   I record workload indices (NASA-TLX) and satisfaction scales separately, because the sentence
   does not list them.

---

## 1. Verdict: OPEN

I found no work that assigns a coordination mechanism among people in AI-assisted knowledge work,
under a controlled design, and measures a validated strain outcome. Sources: Consensus (26 search
queries, 655 records returned), Europe PMC (8 topic queries, 2 registry-number lookups),
ClinicalTrials.gov (5 queries), the AEA RCT Registry (16 queries, 20 trial pages read), OSF
registrations through the SHARE index (6 queries), a Crossref scan of the 16 journals named in the
brief (from 2022-01-01), arXiv (16 queries) and web search (5 queries). All were run on 2026-12-18
and aimed at work published or registered from 2022 to 2026.

The two halves of the sentence exist apart. No study I found joins them.

- **Coordination half, no strain scale.** León (2026) assigns approval and escalation rules to 20
  teams in a stepped-wedge design and reports task time and satisfaction. Farach et al. (2026)
  randomize pairs to a joint-use protocol and report document quality and a task-experience scale.
  Dell'Acqua et al. (2026) randomize people to work alone or in pairs, with or without AI, and
  report emotions; I could not read how they measured them.
- **Strain half, tool as treatment.** Afshar et al. (2025), Lukac et al. (2025) and Chowdhury et
  al. (2026) are randomized trials of ambient AI scribes with validated exhaustion or burnout
  scales. Each varies the tool. None assigns who reviews, who hands off, or any rule among people.
- **Registries.** Trials registered but not yet reported repeat the same split (section 2c).

### Coverage by criterion

| Item | Controlled | Coordination among people assigned | AI-assisted knowledge work | Validated strain scale |
|---|---|---|---|---|
| N1 León 2026 | yes (stepped-wedge, 20 teams) | yes, bundled with technical filters | yes (consulting) | no (satisfaction, accountability, fairness scales) |
| N2 Farach et al. 2026 | yes (pair-randomized; arm tied to AM or PM session) | yes, AI tool held constant | yes (employees of a Fortune 500 retailer) | no (4-item experience scale) |
| N3 Dell'Acqua et al. 2026 | yes (randomized 2×2) | team versus solo; one member leads AI use | yes (product development) | not established (emotions; instrument not read) |
| N4 Krakowski et al. 2026 | yes (field experiment) | work procedures and decision authority, bundled with training and incentives | yes (sales experts) | no (sales performance) |
| N5 Kanzin et al. 2025 | yes as reported (16 hospitals, matched pairs) | no: AI tools plus nurse training; escalation rules adjusted during rollout | clinical ward work | NASA-TLX (workload) and a 0-10 scale |
| N6 Afshar 2025; Lukac 2025; Chowdhury 2026 | yes (randomized) | no (tool as treatment) | yes (clinical documentation) | yes (PFI work exhaustion; Copenhagen Burnout Index) |
| N7 registered, tool as treatment (NCT07251907; AEARCTR-0020220; AEARCTR-0018700) | yes (as registered) | no | yes | burnout or work exhaustion listed; no results posted |
| N7 registered, team structure or team routine (AEARCTR-0018958; NCT07804251) | yes (as registered) | yes | freelance project work; hospital sepsis response | none listed |
| N8 Capito et al. 2026 | no (innovation report) | yes (nurses review AI drafts first) | yes (patient messages) | none reported; study said to be ongoing |

### One item needs the lead's ruling

Kanzin et al. (2025; N5) reports a cluster randomized trial of AI sepsis alerts and calls NASA-TLX
"clinician strain". A hostile reader could cite it against the sentence. I judge that it does not
fill the gap, for three reasons: the trial compares AI tools plus training against standard decision
support, so no rule among people is the assigned factor; NASA-TLX measures workload, which the
sentence does not list; and the report's numbers do not agree with each other (N5 gives the
arithmetic). Section 3 offers wording that removes the exposure.

### Direction of the nearest evidence

Where studies did assign coordination rules, the rules cost something. León reports 12 percent more
task time and a first-month dip in satisfaction. Farach et al. report lower document quality and
many pairs that could not carry out the protocol. Neither study measured strain, so neither shows
that coordination rules raise or lower it.

---

## 2. Counter-evidence (nearest items; none fills the gap)

Quotations are verbatim. Curly quotation marks and apostrophes appear as straight ones. Each
quotation names the object read and a locator.

### 2a. Coordination among people is assigned; no validated strain scale

#### N1. León (2026): approval and escalation rules, stepped-wedge, 20 teams

- **Reference:** León, M. (2026-08-16). Governing generative AI in organizations: a design theory
  and quasi-experimental field study of sociotechnical guardrails. *The Journal of Supercomputing*,
  82(12). DOI 10.1007/s11227-026-08760-7. (Crossref spells the author "Leon, Maikel".)
- **Tier:** peer-reviewed journal in computing, not a management or occupational-health venue.
  Single author.
- **Read depth:** abstract (Crossref record) and ten passages from Consensus full text in passage
  mode (one query on outcome measures; 1,784 words). I did not read the whole paper. D1 (T1) quotes
  the passage that defines the approval gates (position 28); I did not retrieve that passage again.
- **Design:** stepped-wedge quasi-experiment. Teams were randomly assigned to a rollout wave, and
  all 20 teams were observed in every period. Four survey waves.
- **Coordination mechanism assigned:** guardrails "comprising policy, technical, and workflow
  components" (abstract, Crossref record). The workflow component is supervisor approval and
  escalation paths (D1, T1; my passages confirm logged supervisor approvals and time spent on
  approval workflows). The rules among people are bundled with output filters and are not varied on
  their own.
- **Strain measure:** none in the passages I retrieved. The survey scales are user satisfaction
  (five items), accountability understanding (three items) and perceived guardrail fairness.
- **Results:** task completion time rose from 30.0 to 33.6 minutes (12 percent; p < 0.05;
  d = 0.38). Satisfaction fell 0.2 points on a five-point scale in the first month (p < 0.10;
  d = 0.19) and then recovered. Audit-trail completeness rose from 53 to 96 percent. Workarounds
  appeared in 7 of 20 teams.
- **Quotations:**
  - Abstract (Crossref record): "We instantiate the theory in a three-layer artifact at a Fortune
    500 firm and evaluate it through a stepped-wedge quasi-experiment covering 20 teams, 28 weeks,
    and 10,200 interactions."
  - Consensus passage, position 35 (note to Fig. 2): "Teams were randomly assigned to the rollout
    wave prior to data collection using a computer-generated random sequence with no
    stratification."
  - Position 38 (Measures and construct operationalization): "Interaction logs captured every
    prompt, AI-generated response, consultant edit, supervisor approval or rejection decision, and
    timestamp." and "Survey data were collected at S1 through S4 using validated multi-item scales
    adapted from prior IS research."
  - Position 39: "User satisfaction was measured with a validated five-item scale (alpha = 0.88,
    AVE = 0.61, CR = 0.89)".
  - Position 48 (Trade-offs and adaptation dynamics): "Task completion time increased by 12 percent
    (from 30.0 to 33.6 min, p < 0.05, d = 0.38), a moderate effect driven primarily by the time
    spent reviewing flagged outputs and completing approval workflows."
  - Position 49: "Open-text survey responses identified three recurring themes: frustration when
    legitimate queries were blocked by the output filter; confusion about which escalation path
    applied in ambiguous cases; and a perception that the approval workflow was designed for
    compliance rather than productivity."
  - Position 51: "In 7 of 20 teams (35 percent), at least one consultant was observed".
- **Why it does not fill:** criteria 1 to 3 hold, with the mechanism bundled. Criterion 4 fails:
  satisfaction is not a strain scale. The open-text themes (frustration, confusion) are the closest
  the paper comes to strain in the passages I read, and they are not a scale.

#### N2. Farach et al. (2026): a joint-use protocol for pairs, AI tool held constant

- **Reference:** Farach, A., Cambon, A., Tankelevitch, L., Hsueh, C., & Janssen, R. (2026).
  Scaffolding Human–AI Collaboration: A Field Experiment on Behavioral Protocols and Cognitive
  Reframing. arXiv:2604.08678v2 [econ.GN], 19 Apr 2026. Authors' affiliation on the title page:
  Microsoft Corporation.
- **Tier:** preprint, not peer reviewed; corporate authors.
- **Read depth:** full text of the arXiv PDF (47 pages), converted with `pdftotext`. I read the
  abstract, sections 3 to 5 and the survey appendix (section 8) closely and the rest by search.
- **Design:** field experiment with 388 employees. Pairs were randomized, but the control arm ran
  in the morning session and the treatment arm in the afternoon session, which the authors name as
  a confound.
- **Coordination mechanism assigned:** for the pair task, treatment pairs had to follow a
  three-step "Create-Out-Loud" protocol: meet synchronously, discuss the plan aloud, then prompt
  the AI to draft from the transcript. Control pairs used the same AI tool as they liked. Of the
  items I found, this protocol comes closest to a routine among people varied with the AI tool held
  constant.
- **Strain measure:** none validated. Post-task scales cover task experience (four items),
  AI-tool helpfulness (six items) and intent to use AI (three items). The survey after the
  individual task has one item on whether "the workload was manageable".
- **Results:** no difference on the post-task scales (Table 9: experience 3.38 control versus 3.50
  treatment, d = 0.14, raw p = .505; helpfulness 3.84 versus 3.77, d = 0.08, p = .254; future use
  4.16 versus 4.02, d = 0.16, p = .797). Treatment pairs scored lower on document quality
  (b = −4.96, p < .001) and produced documents far less often (OR = 0.12). Of 62 treatment pairs
  with compliance data, 23 (37%) were classified as "Stranded", meaning they could not meet
  synchronously.
- **Quotations** (object: `pdftotext` output of the arXiv PDF; I rejoined words that the PDF
  hyphenates at line ends):
  - Abstract, p. 1: "All participants had access to the same AI tool; we varied only the structure
    surrounding its use. A behavioral scaffolding intervention (a structured protocol requiring
    joint AI use within pairs) was associated with lower document quality relative to unstructured
    use and substantially lower document production."
  - Section 3.2, p. 10: "The experiment used a pair-level randomized design." and "The AM session
    served as the Control condition and the PM session as the Treatment condition".
  - Section 3.4: "Post-Task A surveys assessed perceived productivity and flow (4 items:
    productive/efficient, smooth collaboration, confident in output quality, motivated to complete;
    Cronbach's α = 0.84, a measure of internal consistency reliability), perceived Copilot
    helpfulness (6 items; α = 0.87), and future AI intent (3 items; α = 0.79)."
  - Section 4.1: "For Task A, treatment pairs were over 8 times more likely to fail to produce a
    document, likely because the coordination requirements of the Create-Out-Loud protocol made it
    harder to complete work within the allotted time."
  - Section 4.4, p. 21: "No significant differences emerged between treatment and control on Task A
    post-task survey outcomes".
  - Section 5.2: "Second, the protocol imposed real coordination costs. It required synchronous
    meetings, verbal discussion, and sequential AI prompting, effort that control pairs could
    instead direct toward content."
- **Why it does not fill:** criteria 1 to 3 hold. Criterion 4 fails: no burnout, exhaustion,
  fatigue or technostress scale. The authors guess at fatigue once ("fatigue or frustration from
  that experience may have carried over", section 4.1) and do not measure it.

#### N3. Dell'Acqua et al. (2026): solo versus pair, with and without AI

- **Reference:** Dell'Acqua, F., Ayoubi, C., Lifshitz, H., Sadun, R., Mollick, E., Mollick, L.,
  Han, Y., Goldman, J., Nair, H., Taub, S., & Lakhani, K. R. (2026). The Cybernetic Teammate: A
  Field Experiment on Generative AI and Teamwork. *Organization Science*, 37(4), 1217-1242. DOI
  10.1287/orsc.2025.20702. The abstract calls the experiment preregistered. AEA RCT Registry entry
  AEARCTR-0013603 ("Generative AI & TeamWork: An experimental approach.") has the same principal
  investigator and a matching design; I matched the two myself and did not see the article cite
  the number.
- **Tier:** peer-reviewed management journal.
- **Read depth:** abstract (Crossref record) and the registry entry (saved page). I could not read
  the article: Consensus full text was blocked, and the NBER working-paper PDF and the HBS faculty
  page both returned 403.
- **Design:** preregistered randomized field experiment, 791 professionals (journal abstract; the
  SSRN version, DOI 10.2139/ssrn.5207588, says 776).
- **Coordination mechanism assigned:** working alone or with one other professional, crossed with
  AI access. The registry adds a role rule inside teams.
- **Strain measure:** not established. The abstract reports "self-reported emotional responses".
  The registry says only that survey responses are collected.
- **Quotations:**
  - Abstract (Crossref record): "professionals were randomly assigned to work either with or
    without AI, and either individually or with another professional in new product development
    teams."
  - Abstract: "(3) AI's language-based interface prompted more positive self-reported emotional
    responses among participants".
  - Registry entry AEARCTR-0013603, Intervention(s): "One team member will be designated as the
    leader, responsible for submitting the solution and leading the usage of AI by sharing their
    screen. The other team member will follow and contribute to the task."
  - Registry entry, Secondary Outcomes: "We are collecting survey question responses (see the
    Qualtrics flow)."
- **Why it does not fill:** team versus solo is a staffing contrast, closer to a coordination
  mechanism than any tool trial, and the abstract reports emotions. I cannot show that the
  emotion measure is a validated strain scale, and the abstract frames the result as an effect of
  AI, not of the pairing. This is the item whose full text is most worth a hand-check (section 6).

#### N4. Krakowski et al. (2026): work procedures and decision authority tailored to the person

- **Reference:** Krakowski, S., Haftor, D., Luger, J., Pashkevich, N., & Raisch, S. (2026).
  Human-Centered Artificial Intelligence: A Field Experiment. *Management Science*, 72(1), 57-72.
  DOI 10.1287/mnsc.2022.03849.
- **Tier:** peer-reviewed management journal. **Read depth:** abstract (Crossref record).
- **Design and mechanism:** field experiment in a pharmaceutical firm. The treatment changes four
  parameters at once, two of them organizational (work procedures, decision-making authority).
- **Strain measure:** none; the outcome is sales performance.
- **Quotations** (abstract, Crossref record): "we manipulated four contextual parameters of human-AI
  interaction—work procedures, decision-making authority, training, and incentives—to align with
  sales experts' cognitive styles" and "Qualitative evidence suggests that this negative outcome
  arises from role conflicts and ambiguities in untailored interaction."
- **Why it does not fill:** criterion 4 fails. On criterion 2, the abstract calls the four
  parameters "contextual parameters of human-AI interaction", so the work procedures may concern
  one person's work with the AI and not work among people.

### 2b. A workload or strain measure under a controlled design; the tool is the treatment

#### N5. Kanzin et al. (2025): AI sepsis alerts, NASA-TLX among nurses (contested item)

- **Reference:** Kanzin, D., Dzreke, E., Dzreke, C., Asamoah, R. A., & Amoah, G. Y. (2025-12-15).
  Artificial intelligence in sepsis management: Balancing survival gain and nurse workload.
  *Advanced Research Journal*, 13(1), 57-76. DOI 10.71350/30621925105.
- **Tier:** journal article; publisher Opsis Publishing (Crossref). The journal is outside the
  venues named in the brief, and I did not establish its indexing or review process.
- **Read depth:** abstract (Crossref record) and 15 distinct passages from Consensus full text in
  passage mode (two queries). I did not read the whole paper.
- **Design as reported:** parallel-group cluster randomized trial; 16 US hospitals in eight matched
  pairs; control hospitals keep standard decision support.
- **Coordination mechanism assigned:** none on its own. The Methods passage describes two AI tools
  (a sepsis risk score and a deterioration index with a "quiet mode") and a training program for
  nurses. The abstract describes tiered alert intensity (silent monitoring, pager, Code Blue).
  Escalation protocols were "clarified" during rollout at intervention sites; that change was not
  randomized.
- **Strain measure:** NASA-TLX, a validated workload index, and a 0-10 visual analog scale that the
  authors call alert fatigue. No burnout or exhaustion scale in the passages I read.
- **Results as reported:** a 14% rise in NASA-TLX mental demand among intervention-group nurses at
  the 12-month mark (p = 0.02); fatigue scores peaked in month 3 and neared baseline by month 9.
- **Quotations** (object: Consensus full-text passages unless marked):
  - Abstract (Crossref record): "Key outcomes included resource stewardship (avoidable ICU transfers
    and vasopressor days), clinician strain (NASA-TLX cognitive load), and 30-day sepsis
    mortality."
  - Position 9: "In each matched pair, one hospital was randomly assigned to the intervention group
    through a computer-generated sequence, while the corresponding hospital acted as a control,
    utilizing only standard clinical decision support tools without the incorporation of advanced
    predictive analytics."
  - Position 10: "The intervention constituted a complex integration of two complementary AI-driven
    tools within the clinician's electronic health record (EHR) workflow."
  - Position 17: "The NASA-Task Load Index (TLX) scores indicated a 14% rise in mental demand among
    nurses in the intervention group at the 12-month mark (p = 0.02)."
  - Position 19: "Alert fatigue, measured using NASA-TLX and a 0-10 Visual Analog Scale (VAS),
    reached its highest level in Month 3 following implementation."
  - Position 19: "By Month 9, fatigue scores approached baseline levels, while reductions in
    mortality and transfers reached their peak."
- **Cautions on the source.** The abstract says "18-month" trial; the limitations passage (position
  26) says "The 12-month observation period". The abstract and position 17 give NNT = 9; position
  17 also gives an absolute risk reduction of 2.1% and "22 lives saved among the 1,053 sepsis
  cases". An absolute reduction of 2.1% implies an NNT of about 48 (1/0.021 = 47.6), not 9;
  2.1% of 1,053 is 22.1, which matches the 22 lives. The passages I retrieved give no trial
  registration number, and a ClinicalTrials.gov query (c05) found no matching record.
- **Why it does not fill:** criterion 2 fails (tools and training are the treatment) and criterion
  4 fails on the sentence's own list (workload, not burnout, exhaustion, fatigue scale or
  technostress). The within-arm report that clarified escalation rules eased "decision paralysis"
  is uncontrolled.

#### N6. Randomized trials of ambient AI scribes with validated exhaustion or burnout scales

- **Afshar, M., Ryan Baumann, M., Resnik, F., Hintzke, J., Gravel Sullivan, A., Wills, G., and 16
  others (2025-11-26).** A Pragmatic Randomized Controlled Trial of Ambient Artificial Intelligence
  to Improve Health Practitioner Well-Being. *NEJM AI*, 2(12). DOI 10.1056/aioa2500945.
  ClinicalTrials.gov NCT06517082. Read: abstract (Consensus record). Stepped-wedge, individually
  randomized, 66 practitioners, 24 weeks. Quotation (abstract): "Ambient AI use had a significant
  reduction in work exhaustion/interpersonal disengagement (-0.44 points; 95% confidence interval
  [CI], -0.62 to -0.25; P<0.001)". Scale: Stanford Professional Fulfillment Index.
- **Lukac, P. J., Turner, W., Vangala, S., Chin, A. T., Khalili, J., Shih, Y.-C. T., Sarkisian, C.,
  Cheng, E. M., & Mafi, J. N. (2025-11-26).** Ambient AI Scribes in Clinical Practice: A Randomized
  Trial. *NEJM AI*, 2(12). DOI 10.1056/aioa2501000. ClinicalTrials.gov NCT06792890. Read: abstract
  (Consensus record). Three parallel groups, 238 physicians: two scribe products and usual care.
  Quotation (abstract): "Secondary end points measured by surveys included the Mini-Z 2.0, a
  four-item physician task load (PTL), and Professional Fulfillment Index - Work Exhaustion (PFI-WE)
  scores to evaluate aspects of burnout".
- **Chowdhury, A., Casey, M., Wilson, J., Pollak, K. I., Goldstein, B. A., Bedoya, A., & Poon, E.
  G. (2026-02-23).** Comparing ambient scribes: a randomized crossover clinical trial addressing
  ambient scribe technologies' impact on physician burnout. *JAMIA*, 33(5), 990-999. DOI
  10.1093/jamia/ocag018. Read: abstract (Consensus record). Quotation (abstract): "An open-label
  randomized crossover trial involving 160 outpatient clinicians was conducted at a tertiary
  academic medical center." Burnout scale: Copenhagen Burnout Index; 136 respondents analyzed.
- **Tier:** peer-reviewed medical and informatics journals.
- **Why they do not fill:** criteria 1, 3 and 4 hold. Criterion 2 fails: each arm differs in the
  tool, and nothing among people is assigned. They show that the strain half is measurable in
  trials of AI-assisted work, which makes the missing combination a design choice, not a
  measurement problem.

### 2c. N7. Registered trials (no results posted)

- **NCT07251907, SHIFT** (ClinicalTrials.gov record, API v2). "Structured Handoff Using Intelligent
  Framework for Transitions (SHIFT) Trial: A Randomized Controlled Trial of AI-Assisted
  End-of-Rotation Handoff Between Hospitalists". University of Pennsylvania. Randomized, parallel,
  85 enrolled, completed (primary completion 2026-04-26; study completion 2026-05-11), no results
  posted. The arms differ in access to an LLM draft of the handoff. Secondary outcomes:
  "Documentation burden", described as "Measured via the modified NASA-Task Load Index", and "Work
  exhaustion", described as "Measured via the Stanford professional fulfillment index". The handoff
  routine is the setting, and the AI draft is the treatment. Europe PMC returned no record citing
  the registration number.
- **AEARCTR-0020220** (AEA registry page). "Technology Change, Motivation, and Meaning at Work:
  Experimental Evidence from GenAI-Powered Loan Origination". Principal investigator Silvia Castro
  (Ludwig-Maximilians-Universität München). In development. Branch-level randomization at a bank in
  Uganda, 56 branches in 28 pairs. Secondary outcomes: "Burnout, turnover intention, work-life
  balance, perceived skill use and skill erosion." The treatment is a new loan origination system
  with generative AI tools; supervisors also receive a dashboard
  ("Supervisors and branch managers in treatment branches receive a branch-level dashboard showing
  decision metrics across officers"). The companion entry **AEARCTR-0019853** (principal
  investigator Maren Mickeler, ESSEC Business School) treats the division of labour between
  officers and managers as an outcome, not as a treatment.
- **AEARCTR-0018700.** "AI Documentation in Human Services: A Randomized Field Experiment".
  Principal investigator Katherine Rittenhouse (University of Texas at Austin). In development.
  Caseworkers randomized to an ambient documentation tool; the abstract lists "worker wellbeing
  (including burnout and job satisfaction)". Tool as treatment.
- **NCT06978790, GAINS.** "Generative Artificial Intelligence Nurse Staffing (GAINS) Study".
  University of Hawaii. Non-randomized, sequential, not yet recruiting. Primary outcome "Maslach's
  Burnout Inventory". A generative AI model sets float-pool staffing. The AI allocates staff; the
  nurses' own work is not AI-assisted knowledge work. The three registered arms are sequential
  phases (standard staffing, then two intervention phases), with burnout measured at baseline and
  12 months after each intervention phase.
- **AEARCTR-0018958.** "Generative AI and the Restructuring of Workplace Collaboration". Principal
  investigator Mariana Oseguera (Georgetown University). In development. A 2×2 of team structure
  (individual or team) and AI access among workers hired through Upwork; outcomes are how workers
  collaborate and the quality of their output. Coordination half without strain half.
- **NCT07804251.** "Hospital-Onset Sepsis Systematic Detection and Structured Interventions". Not
  yet recruiting; randomized, parallel. A sepsis algorithm alerts the bedside nurse; if the nurse
  does not respond in time, a critical care team is paged, and the primary team keeps authority
  over the team's orders. The record assigns a routine among people around an algorithm. Its
  outcomes are patient status and process times; none concerns clinician strain.

### 2d. The mechanism in use, without a controlled evaluation

#### N8. Capito et al. (2026): nurses review AI-drafted patient replies first

- **Reference:** Capito, J. E., Paden, N., Gribble, M., & Pilkerton, C. S. (2026). Lessons Learned
  From the Front Line of AI-Augmented Patient Messaging. *The Annals of Family Medicine*, 24(1), 78.
  DOI 10.1370/afm.250432. PMCID PMC12834594.
- **Tier:** one-page innovation report in a peer-reviewed journal. **Read depth:** full text (PMC
  page saved with curl; the journal's own site returned 403).
- **Quotations** (object: saved PMC page):
  - Section "THE INNOVATION": "Nurses review both the message and draft, then decide whether to
    send, edit, or forward to a physician."
  - Section "LEARNING": "An ongoing study in our department is examining workflow dynamics of ART to
    determine whether reviewing drafts meaningfully saves time and/or if it has an effect on
    physician burnout."
- **Why it does not fill:** criteria 2 and 3 hold; criteria 1 and 4 fail. The "who checks AI
  output" rule exists in practice at one site, and the authors say an evaluation that includes
  burnout is under way. I found no report of it (section 6).

### 2e. Reviews that state what is missing (support for the open verdict, not counter-evidence)

- **Gong, E. J., Bang, C. S., & Lee, J. J. (2026-08-04).** Cognitive Workload and Mental Burden in
  Health Care Professionals Interacting With AI: Systematic Review and Meta-Analysis. *Journal of
  Medical Internet Research*, 28, e93618. DOI 10.2196/93618. PMCID PMC13437520. Read: full text
  (Europe PMC XML). 21 studies. "Regarding study design, 3 studies were RCTs [7,8,51]" (Results,
  Study Characteristics). Abstract, Results: "PFI work exhaustion (MD −0.35, 95% CI −0.58 to −0.12;
  k=3; I2=0%; 95% PI −1.03 to 0.33), and burnout prevalence (OR 0.47, 95% CI 0.25-0.86; k=3;
  I2=0%; 95% PI 0.06-3.82)". Introduction: "Integrating AI into clinical workflows modifies the
  clinician's role from an active creator of clinical content to a supervisor of AI-generated
  outputs." The section "Future Research Directions" lists six priorities; none concerns who on
  the team reviews AI output or how review is divided. The review groups its studies by tool type
  (ambient documentation, diagnostic imaging AI, clinical decision support, LLM-based tools, one
  AI-delivered burnout intervention). I searched its text for "team-based", "delegat", "workflow
  redesign", "role redesign" and "nurse-first". The only hit is the authors' note on their own use
  of generative AI.
- **Xiao, N., He, L., Chen, L., Liu, S., Xiang, Q., & Wang, P. (2026-06-24).** Evidence on
  artificial intelligence-assisted clinical documentation and healthcare workers' emotional
  wellbeing at work: a scoping review. *Frontiers in Psychology*, 17. DOI
  10.3389/fpsyg.2026.1840884. PMCID PMC13341515. Read: full text (Europe PMC XML). 35 studies, five
  of them randomized controlled trials. Abstract: "31 of the 35 studies were conducted in the United
  States, and 30 evaluated ambient artificial intelligence scribe tools". Section "Redistribution of
  documentation work": "AI-assisted documentation may reduce the burden of producing notes, but some
  of this burden may shift to supervisory, verification, and workflow-management work." The review
  names the shifted burden. I searched its text for "team-based", "delegat", "care team", "medical
  assistant", "task shifting", "role redesign" and "workflow redesign" and found none.
- **Fang, Z., Han, L., & Ma, T. (2026-10-02).** Artificial intelligence-driven work systems and
  employee burnout: a systematic review of mechanisms, moderators, and a dynamic meta-system
  framework. *Frontiers in Psychology*, 17. DOI 10.3389/fpsyg.2026.1922281. PMCID PMC13672190.
  Read: full text (Europe PMC XML). 43 studies. Section "Limitations and future research": "Three
  randomized studies were identified, but they were all conducted in healthcare and primarily
  examined assistive AI systems." and "Finally, experimental evidence concerning transparency,
  recourse, organizational support, resilience, and human-versus-algorithmic supervision remains
  limited." The three are Afshar et al. (2025), Baek and Cha (2025) and Chowdhury et al. (2026)
  (section "Risk of bias and methodological quality").
- **Klimaschewski, L. K., Harth, V., Klußmann, A., & Mache, S. (2026-11-25).** Artificial
  intelligence and the changing work of healthcare professionals: a scoping review of work- and
  health-related outcomes. *Frontiers in Artificial Intelligence*, 9. DOI 10.3389/frai.2026.1998157.
  PMCID PMC13849051. Read: full text (NCBI efetch XML). 27 reports; "22 reports used quantitative
  approaches (81.5%), while five used mixed-methods approaches (18.5%)" (Results, Study designs and
  populations). Discussion, Interdisciplinary collaboration: "AI implementation may also change the
  distribution of tasks and responsibilities between professional groups." and "Future research
  should examine changes in communication, coordination, decision-making, and role clarity using
  clearly defined outcomes and designs that account for the interdependence of healthcare team
  members." Implications for future research: "Team-based, observational, and qualitative studies
  could help establish how AI affects information exchange, trust, role clarity, coordination, and
  professional interaction." The same section opens: "Future studies should use longitudinal and
  controlled designs where feasible to examine changes in healthcare professionals' outcomes
  following AI implementation." Three of the 27 reports examine interdisciplinary collaboration
  ("interdisciplinary collaboration in three (11.1%)", Results, Outcome domains). The review
  appeared three weeks before this search and asks, in separate paragraphs, for controlled designs
  and for team-based studies of coordination.

---

## 3. Restatement

Not narrowed: no work I found closes any part of the sentence. The sentence can stand as worded.

Two classes of near miss could be cited against it by a reader who stretches its terms: bundled
interventions (N1, N5) and workload or satisfaction scales (N1, N2, N5). If the lead wants wording
that leaves no room for that, one sentence does it:

> Found no controlled study that varies a coordination mechanism among people (who checks AI
> output, handoff and sequencing routines, shared artifacts, plans, rules) while holding the AI
> tool constant in AI-assisted knowledge work and reports a validated burnout, exhaustion, fatigue
> or technostress scale: the controlled studies that vary such mechanisms report task time,
> quality or satisfaction (León 2026; Farach et al. 2026), and the randomized trials that report
> validated exhaustion or burnout scales vary the AI tool (Afshar et al. 2025; Lukac et al. 2025;
> Chowdhury et al. 2026).

Any use of either sentence should name the sources and the search date from section 1 and carry
the direction caveat from the same section.

---

## 4. Search log (all 2026-12-18)

### 4.1 Consensus `search` (26 queries, no filters; 655 records returned)

I read the title, venue, year and design tag of every returned record. "Examined" lists records I
read at abstract level or deeper and cite in this report. No result carried a sign-up or upgrade
message. I ran k25 and k26 without full-text excerpts; the other 24 returned excerpts.

| # | Query | n | Examined |
|---|---|---|---|
| k01 | randomized trial team-based workflow for AI-drafted patient portal message replies nurse versus physician review clinician burnout | 40 | 10.1001/jamanetworkopen.2024.3201; 10.1001/jamanetworkopen.2024.6565; 10.1038/s44401-025-00032-5; 10.1093/jamia/ocag018; 10.1055/a-2576-0579; 10.1007/s11606-025-09478-7; 10.1056/aioa2501000; 10.1001/jamanetworkopen.2025.34976; 10.1055/a-2852-9026; 10.1001/jamanetworkopen.2025.53174; 10.1056/aioa2500945 |
| k02 | cluster randomized or stepped-wedge trial ambient AI scribe implementation with team documentation workflow roles burnout exhaustion | 40 | none new |
| k03 | field experiment assigning who reviews AI-generated output in teams reviewer role fatigue exhaustion knowledge workers | 40 | 10.2139/ssrn.6325399; 10.1145/3736405; 10.2139/ssrn.5207588 |
| k04 | nurse-first or care-team routing of generative AI draft replies to patient messages compared with physician-only workflow, clinician burnout or work exhaustion outcome | 30 | none new |
| k05 | quasi-experimental study team workflow redesign alongside AI implementation division of verification responsibility emotional exhaustion comparison group | 30 | 10.1016/j.ijnurstu.2026.105630; 10.1038/s41746-026-02545-1; 10.1002/job.70000 |
| k06 | code review policy for AI-generated code controlled experiment teams reviewer fatigue burnout developers | 30 | 10.48550/arxiv.2606.22721; 10.48550/arxiv.2610.11179 |
| k07 | field experiment customer service agents generative AI assistance with team escalation or supervisor review routines emotional exhaustion burnout | 30 | 10.2139/ssrn.6745878 |
| k08 | machine translation post-editing workflow translator reviser division of labor experiment fatigue cognitive effort comparison | 30 | none (all individual-effort studies) |
| k09 | organizational-level intervention controlled trial technostress digital work team agreements rules participatory work redesign artificial intelligence introduction | 30 | 10.3390/informatics13080130; 10.1093/joccuh/uiag024; 10.1080/14697017.2025.2603191 |
| k10 | AI-assisted reading replaces double reading radiologists workflow trial radiologist fatigue burnout workload perception | 25 | 10.1016/s1470-2045(23)00298-x |
| k11 | experiment human teams using generative AI with assigned verifier role or rotation of AI oversight duties, mental fatigue or workload measured | 25 | 10.2139/ssrn.7260822; 10.1007/s43681-024-00647-8; 10.1145/3772318.3791592; 10.1080/10447318.2026.2618568; 10.21872/annual2025_5692 |
| k12 | randomized controlled trial pair programming with AI assistant versus solo developers team process cognitive load exhaustion well-being | 25 | 10.1186/s40594-025-00537-3 |
| k13 | nursing AI documentation virtual nursing team care model redesign quasi-experimental nurse burnout comparison units | 25 | 10.1097/naq.0000000000000674; 10.2196/81604 |
| k14 | security operations center analysts AI copilot tiered triage team workflow experiment alert fatigue burnout | 25 | 10.2139/ssrn.7512166 |
| k15 | teachers generative AI collaborative planning professional learning community randomized trial teacher burnout workload | 25 | none |
| k16 | shared-screen versus individual generative AI use in teams quasi-experiment engagement communication | 15 | ICIS 2025 record w:0bb24e01-caa0-432a-afdc-952fc991031e (no DOI) |
| k17 | intervention to reduce AI-related work intensification team norms pacing rules controlled evaluation employee exhaustion | 25 | 10.1111/1748-8583.70012 |
| k18 | human-AI teaming experiment two-person verification or distributed oversight versus single supervisor of AI workload fatigue intelligence analysis decision support | 25 | 10.48550/arxiv.2604.04918 |
| k19 | participatory implementation versus top-down rollout of AI system cluster randomized employees technostress strain outcome | 20 | 10.1080/0144929x.2026.2614041 |
| k20 | student or professional teams team charter working agreement for generative AI use randomized experiment stress workload team coordination | 20 | 10.1287/orsc.2025.20702; 10.24251/hicss.2026.051; 10.2139/ssrn.4844976; 10.1108/md-12-2025-3780 |
| k21 | lawyers or auditors AI-generated work second reviewer protocol experiment review workload fatigue accountability | 20 | none |
| k22 | ambient documentation with human quality reviewer in the loop versus fully automated AI scribe comparison clinician burnout editing burden | 20 | none new |
| k23 | pathologists or pharmacists AI-assisted verification workflow second check by colleague trial fatigue workload burnout | 20 | none new |
| k24 | newsroom journalists or editors generative AI workflow verification roles experiment or intervention stress workload | 20 | 10.1145/3772318.3790984 |
| k25 | content moderators or data annotators AI-assisted review workflow rotation or team queue assignment intervention burnout wellbeing experiment | 10 | 10.1145/3757609; 10.48550/arxiv.2511.09813 |
| k26 | AI early warning alerts routed to dedicated monitoring nurse versus directly to bedside clinicians trial alert fatigue workload burnout | 10 | 10.71350/30621925105 |

### 4.2 Consensus `get_full_text`

| Paper | Mode | Result |
|---|---|---|
| 10.1007/s11227-026-08760-7 (León) | passages, one query on outcome measures | 10 passages, 1,784 words |
| 10.71350/30621925105 (Kanzin et al.) | passages, two queries (design and NASA-TLX; registration and protocol) | 12 and 6 passages; 15 distinct |
| 10.1287/orsc.2025.20702 (Dell'Acqua et al.) | passages, one query on the emotion measure | blocked: no open-access copy |

### 4.3 Europe PMC REST API

| # | Query | Hits | Read |
|---|---|---|---|
| e01 | ("generative AI" OR "large language model" OR "artificial intelligence") AND ("inbox" OR "patient messages" OR "portal messages") AND (burnout OR exhaustion) AND ("team-based" OR nurse OR "care team" OR workflow) AND PUB_YEAR:[2022 TO 2026] | 253 | top 40, titles |
| e02 | ("ambient" OR "AI scribe") AND burnout AND (randomized OR "stepped-wedge" OR "cluster") AND PUB_YEAR:[2023 TO 2026] | 394 | top 40, titles; 10.1055/a-2657-8087 |
| e03 | "Augmented Response Technology" OR ("In Basket" AND nurses AND ("generative" OR "large language model") AND PUB_YEAR:[2023 TO 2026]) | 109 | top 30, titles; abstracts of 10.2196/94568 and 10.1001/jamanetworkopen.2026.41364; title of 10.1136/bmjopen-2026-119071 |
| e04 | (TITLE_ABS:"generative AI" OR TITLE_ABS:"large language model" OR TITLE_ABS:"artificial intelligence") AND (TITLE_ABS:"team-based" OR TITLE_ABS:"workflow redesign" OR TITLE_ABS:"care team redesign" OR TITLE_ABS:"role redesign") AND (TITLE_ABS:burnout OR TITLE_ABS:exhaustion) AND (TITLE_ABS:randomized OR TITLE_ABS:"stepped-wedge" OR TITLE_ABS:"quasi-experimental" OR TITLE_ABS:"controlled" OR TITLE_ABS:"difference-in-differences") AND PUB_YEAR:[2022 TO 2026] | 0 | - |
| e05 | (TITLE_ABS:"artificial intelligence" OR TITLE_ABS:"generative AI" OR TITLE_ABS:"AI-assisted" OR TITLE_ABS:"large language model") AND (TITLE_ABS:handoff OR TITLE_ABS:handover OR TITLE_ABS:"double check" OR TITLE_ABS:"second reader" OR TITLE_ABS:"peer review" OR TITLE_ABS:"co-sign") AND (TITLE_ABS:burnout OR TITLE_ABS:fatigue OR TITLE_ABS:exhaustion) AND (TITLE_ABS:randomized OR TITLE_ABS:trial OR TITLE_ABS:"quasi-experimental" OR TITLE_ABS:"pre-post" OR TITLE_ABS:controlled) AND PUB_YEAR:[2022 TO 2026] | 2 | both, titles; neither relevant |
| e06 | (TITLE_ABS:"generative AI" OR TITLE_ABS:"large language model" OR TITLE_ABS:"artificial intelligence" OR TITLE_ABS:"AI scribe" OR TITLE_ABS:"ambient AI") AND (TITLE_ABS:"team-based" OR TITLE_ABS:"workflow redesign" OR TITLE_ABS:"care team redesign" OR TITLE_ABS:"role redesign" OR TITLE_ABS:"task shifting" OR TITLE_ABS:"task delegation" OR TITLE_ABS:"delegation to") AND (TITLE_ABS:burnout OR TITLE_ABS:exhaustion OR TITLE_ABS:fatigue OR TITLE_ABS:technostress) AND PUB_YEAR:[2022 TO 2026] | 13 | all, titles; none controlled |
| e07 | (TITLE_ABS:"artificial intelligence" OR TITLE_ABS:"generative AI" OR TITLE_ABS:"algorithm") AND (TITLE_ABS:"organizational intervention" OR TITLE_ABS:"organisational intervention" OR TITLE_ABS:"work redesign" OR TITLE_ABS:"job redesign" OR TITLE_ABS:"participatory intervention") AND (TITLE_ABS:burnout OR TITLE_ABS:exhaustion OR TITLE_ABS:strain OR TITLE_ABS:technostress OR TITLE_ABS:stress) AND PUB_YEAR:[2022 TO 2026] | 1 | 1 (survey preprint) |
| e08 | ("handoff" OR "handover" OR "sign-out") AND ("large language model" OR "LLM" OR "generative AI") AND (randomized OR randomised) AND ("work exhaustion" OR "NASA" OR "task load" OR burnout) AND PUB_YEAR:[2025 TO 2026] | 56 | top 25, titles; no SHIFT report |
| e09 | "NCT07251907" | 0 | - |
| e10 | "NCT06978790" | 0 | - |

The query strings are the ones Europe PMC echoed back in each saved response. I also looked up
three single records by PubMed id (42961417, 43170784, 42963099). Full text retrieved as XML:
PMC13437520, PMC13341515, PMC13672190 (Europe PMC); PMC13849051 (NCBI efetch, after Europe PMC
returned an error page).

### 4.4 ClinicalTrials.gov API v2

| # | Query | Total | Read |
|---|---|---|---|
| c01 | generative AI AND (inbox OR "patient messages" OR "portal messages") AND burnout | 0 | - |
| c02 | (ambient OR scribe) AND artificial intelligence AND burnout AND (team OR nurse OR "medical assistant" OR workflow) | 7 | all |
| c03 | ("large language model" OR "generative AI" OR "generative artificial intelligence" OR ChatGPT) AND (burnout OR exhaustion OR fatigue OR "well-being") AND (clinician OR physician OR nurse OR staff OR employee) | 135 | first 60 |
| c04 | burnout AND ("artificial intelligence" OR "AI" OR "large language model" OR "machine learning") AND (workflow OR team OR documentation OR inbox OR scribe OR clinician OR workforce) | 33 | all |
| c05 | sepsis AND (artificial intelligence OR machine learning OR "deterioration index") AND (NASA-TLX OR "task load" OR "alert fatigue" OR "nurse workload") | 2 | both |

Full records read: NCT07251907, NCT06978790, NCT07804251. Tool-as-treatment trials in the result
sets, read at the level of title, allocation, intervention and outcome names: NCT06517082,
NCT06792890, NCT06812234, NCT07598721, NCT06778148, NCT07113938, NCT07742761, NCT07302906,
NCT07498582, NCT07438743, NCT06605976, NCT07456241, NCT07157943. All thirteen list the AI tool as
the intervention.

### 4.5 AEA RCT Registry (HTML search, `query=` parameter)

Queries and number of trials found: "generative AI burnout" 1; "generative AI well-being" 24; "AI
fatigue" 6; "large language model stress" 7; "generative AI team" 44 (first three pages, 30 listed);
"AI human oversight workers" 2; "generative AI job satisfaction stress" 2; "AI burnout" 4; "AI
exhaustion" 1; "technostress" 0; "AI workload employees" 1; "human-in-the-loop" 12; "AI verification
review" 12; "AI coordination teams" 4; "AI division of labor team roles" 2; "copilot employees" 4.
The saved result pages hold 93 distinct trial ids. For "human-in-the-loop" and "AI verification
review" I saw the first page only (10 of 12 each). Four earlier attempts used a wrong parameter
name, returned no results and are not counted.

Trial pages read (20): AEARCTR-0013603, 0014140, 0014729, 0014952, 0015560, 0016059, 0016681,
0016911, 0017768, 0017902, 0018641, 0018700, 0018931, 0018958, 0019333, 0019853, 0019968, 0020016,
0020220, 0020255. None both assigns a coordination mechanism among people and lists a strain
outcome.

### 4.6 OSF registrations

`api.osf.io/v2/search/registrations/` returned 404 for all four queries. I then used the SHARE
index (`share.osf.io/trove/index-card-search`, registrations): "generative AI burnout team" 0;
"generative AI burnout" 13; "generative AI technostress" 12; "AI fatigue teams experiment" 0; "AI
oversight workload" 9; "human-AI collaboration exhaustion intervention" 1. I read the 35 titles
and no registration text. No title names a coordination mechanism among people. The two closest
titles: "Leaning on Generative AI: A Phased Longitudinal Study of Self Efficacy, Work
Intensification, and Burnout Risk" (osf.io/xn2pf) and "Sustaining Human Vigilance in AI-Enabled
Decision Systems through Controlled Error Injection" (osf.io/mq7cv).

### 4.7 Crossref API

Journal scan: three bibliographic queries per journal ("artificial intelligence generative AI
algorithm"; "AI human collaboration automation machine learning"; "technology stress burnout
intervention"), from 2022-01-01, up to 200 rows each. I filtered titles and abstracts for AI terms,
then for strain or design terms, and read every title that passed both filters. Five journals hit
HTTP 429 on the first run; I reran all five with delays, and every query then returned 200. The
table gives the complete run for each journal. The first run matched strain terms as substrings (so
"constrained" counted) and included "health"; the rerun matched whole words and dropped "health".
The last column therefore runs higher for the eleven journals not rerun.

| Journal (ISSN) | Unique records | AI-matching | AI and (strain or design) |
|---|---|---|---|
| J Occupational Health Psychology (1076-8998) | 35 | 0 | 0 |
| Work & Stress (0267-8373) | 112 | 0 | 0 |
| Scand J Work Environ Health (0355-3140) | 34 | 3 | 2 |
| J Organizational Behavior (0894-3796) | 28 | 16 | 3 |
| J Applied Psychology (0021-9010) | 53 | 15 | 2 |
| Human Relations (0018-7267), rerun | 205 | 16 | 2 |
| Personnel Psychology (0031-5826), rerun | 28 | 14 | 2 |
| MIS Quarterly (0276-7783) | 69 | 33 | 12 |
| Information Systems Research (1047-7047) | 130 | 74 | 21 |
| J Management Information Systems (0742-1222) | 68 | 33 | 3 |
| J Association for Information Systems (1536-9323) | 53 | 21 | 3 |
| European J Information Systems (0960-085X) | 46 | 22 | 0 |
| Academy of Management Journal (0001-4273), rerun | 29 | 9 | 0 |
| Organization Science (1047-7039) | 72 | 22 | 6 |
| Management Science (0025-1909), rerun | 252 | 150 | 41 |
| Strategic Management Journal (0143-2095), rerun | 52 | 18 | 2 |

Abstracts read from the scan: 10.1287/mnsc.2022.03849; 10.1287/mnsc.2022.01454;
10.1287/mnsc.2022.03844; 10.1287/mnsc.2022.03918; 10.1287/mnsc.2025.01859; 10.1287/mnsc.2023.4760;
10.1287/isre.2024.1664; 10.1002/job.70070; 10.1177/00187267261482002. None fills.

Single-work lookups by DOI (20) supplied the author lists, volumes and pages used in sections 2
and 5.

### 4.8 arXiv API (16 queries; totals in brackets)

- a1 `abs:"field experiment" AND (abs:"generative AI" OR abs:LLM OR abs:"AI agents") AND
  (abs:burnout OR abs:exhaustion OR abs:fatigue OR abs:technostress OR abs:"well-being" OR
  abs:stress)` [2]
- a2 `abs:"human review" AND abs:"AI-generated" AND (abs:fatigue OR abs:burnout OR abs:workload)
  AND (abs:team OR abs:organization) AND (abs:experiment OR abs:randomized)` [0]
- a3 `abs:"generative AI" AND abs:teams AND (abs:randomized OR abs:"quasi-experiment" OR
  abs:"stepped-wedge") AND (abs:workload OR abs:burnout OR abs:stress OR abs:fatigue)` [0]
- a4 `abs:"code review" AND (abs:"AI-generated" OR abs:"AI-assisted") AND (abs:fatigue OR
  abs:burnout OR abs:"cognitive load") AND (abs:experiment OR abs:intervention OR abs:policy)` [0]
- a5 `abs:"AI" AND abs:"oversight" AND abs:"rotation" AND (abs:fatigue OR abs:vigilance)` [0]
- a6 `abs:"AI" AND (abs:"handoff" OR abs:"hand-off") AND abs:clinicians AND (abs:burnout OR
  abs:workload) AND abs:randomized` [0]
- b1 `all:"generative AI" AND all:burnout AND all:team AND all:experiment` [0]
- b2 `all:"AI-generated" AND all:"review burden" AND all:team` [1]
- b3 `all:"human-AI" AND all:"team" AND all:"role" AND all:"fatigue" AND all:"experiment"` [0]
- b4 `all:"LLM" AND all:"knowledge workers" AND all:"intervention" AND (all:"cognitive load" OR
  all:fatigue OR all:burnout)` [0]
- b5 `all:"AI" AND all:"workflow" AND all:"randomized" AND all:"burnout"` [0]
- b6 `all:"verification" AND all:"AI" AND all:"teams" AND all:"field experiment"` [0]
- c1 `all:"generative AI" AND all:burnout` [6]
- c2 `all:AI AND all:"review fatigue"` [3]
- c3 `all:"AI" AND all:technostress` [6]
- c4 `abs:"AI" AND abs:"teams" AND abs:"cognitive load" AND abs:"field"` [1]

All 19 returned entries read at title level; none fills. Farach et al. (arXiv:2604.08678) was
fetched directly by id.

### 4.9 Web search (5 queries)

1. `trial "AI-drafted" OR "AI-generated draft" patient messages nurses "team-based" inbox workflow
   physician burnout randomized OR "stepped-wedge" OR "quasi-experimental" 2025 2026`. Led to
   Capito et al. (N8) and to two leads in section 6.
2. `ambient AI scribe "medical assistant" OR "nurse" reviews OR edits AI-generated note before
   physician "team-based documentation" burnout comparison study 2026`. Nothing relevant.
3. `field experiment generative AI teams randomized "review" OR "verification" OR "handoff"
   protocol assigned employees "burnout" OR "exhaustion" OR "fatigue" OR "technostress" outcome
   2026 working paper`. Led to an INSEAD working paper (section 6).
4. `"Cybernetic Teammate" Dell'Acqua working paper pdf hbs.edu "positive emotions" "negative
   emotions" survey items anxiety frustrated team individual AI`. No item text found.
5. `"Cybernetic Teammate" "Field Experiment on Generative AI Reshaping Teamwork and Expertise"
   working paper 25-043 pdf`. Located the HBS faculty page; no PDF retrieved.

### 4.10 Sources that failed

- Scholar Gateway `semanticSearch`: one query ("Is there a field experiment or quasi-experiment
  that assigned team coordination mechanisms, such as who reviews AI-generated output, handoff
  routines, or team rules, in AI-assisted knowledge work and measured burnout, exhaustion, fatigue,
  or technostress as an outcome?", from 2022) returned `ACCESS_DENIED`.
- OpenAlex API: one search returned HTTP 429 (the response said the keyless budget was used up).
  I did not register a key.
- Semantic Scholar API: one search returned HTTP 429.
- OSF v2 registration search: 404 (see 4.6).

### 4.11 Pages fetched

- curl, saved: PMC page for PMC12834594 (200); AEA registry trial pages (20) and result pages;
  ClinicalTrials.gov JSON; arXiv PDF 2604.08678; Europe PMC and NCBI XML (4.3); Crossref JSON.
- Refused, not bypassed: annfammed.org article page (403); NBER working paper 33641 PDF (403);
  HBS faculty page `item.aspx?num=67197` (403).
- WebFetch (a model-mediated summary) on pmc.ncbi.nlm.nih.gov/articles/PMC13849051/. I took no
  quotation from it; every Klimaschewski et al. quotation was matched against the saved XML text.

---

## 5. Near misses (one line each on why not)

Assign something among people in AI-assisted work; no validated strain outcome:
- Zhou, P., & Zhao, Y. (2026), SSRN, DOI 10.2139/ssrn.6325399: seven experiments (N = 2,895);
  expecting review by a peer or supervisor made people modify AI output less; outcome is behaviour.
- Barrick, J., Summers, S. L., & Wood, D. A. (2026), SSRN, DOI 10.2139/ssrn.7260822: randomized
  experiment on tax research memoranda written by humans, humans with AI, and AI alone; item-by-item
  human verification "consumes up to two-thirds of the hours the technology saves" (abstract); no
  strain outcome.
- Wang, Y., Zhu, C., Feng, T., Lu, L. X., & Jia, B. (2026), SSRN, DOI 10.2139/ssrn.6745878:
  randomized field experiment at Alibaba; workers supervise an agentic AI; outcomes are chat
  duration and customer ratings.
- Han, J., & Ren, R. (2026), HICSS, DOI 10.24251/hicss.2026.051: laboratory experiment, 60
  two-person teams, unequal versus full AI access; outcome is communication effectiveness.
- Li, N., Zhou, H., & Mikel-Hong, K. (2024), SSRN, DOI 10.2139/ssrn.4844976: randomized experiment,
  435 participants in 122 teams, with and without AI; the abstract reports that AI use centralized
  in a few members works better than distributed use; performance only.
- Sun, J., Islam, M. R., & Wang, Y. (2025), ICIS 2025 Proceedings (Consensus id
  w:0bb24e01-caa0-432a-afdc-952fc991031e): six small teams, shared-screen versus individual AI use;
  outcomes are engagement and communication.
- Trimboli, H. (2025), *Journal of Change Management*, DOI 10.1080/14697017.2025.2603191:
  structured team dialogue about AI, 20 employees in three teams, before-and-after with no
  comparison group; "employee well-being scores remained stable" (abstract).
- Belcredi, P., & Stingl de Vasconcelos Guedes, T. (2026), *Management Decision*, DOI
  10.1108/md-12-2025-3780: conceptual paper informed by student workshops; no strain outcome.
- Hammes, M., Thiemann, D., and 2 others (2026), *Behaviour and Information Technology*, DOI
  10.1080/0144929x.2026.2614041: two vignette experiments; Study 1 (N = 196) varies rollout
  strategy (top-down, incremental, participatory); outcomes are trust and acceptance; no real work.
- Registry entries AEARCTR-0018958 and NCT07804251 (section 2c); AEARCTR-0020255 (laboratory
  experiment on team formation with and without AI; no strain outcome); AEARCTR-0018641 (AI and team
  cooperation; outcomes are cooperation, trust and game results).

Coordination mechanism with a comparison condition, but the work is not AI-assisted:
- Hadeed, N., Ameling, J., Henderson, J., Bucala, M., Salamey, Y., & Meddings, J. (2025), *Journal
  of General Internal Medicine*, 40(16), 4022-4029, DOI 10.1007/s11606-025-09478-7: routing guide,
  message standards and staffing change for patient-portal messages, "pre- and post-intervention
  with concurrent control design" (abstract); no AI; outcome is message volume.
- Chong, J. X. Y., Andrei, D. M., and 4 others (2025), *Human Resource Management Journal*, DOI
  10.1111/1748-8583.70012: quasi-experimental participatory work redesign in aged care; no AI.
- Sakuraya, A., Iida, M., and 19 others (2026), *Journal of Occupational Health*, DOI
  10.1093/joccuh/uiag024: meta-analysis of eight cluster trials of participatory organizational
  interventions; no AI.
- Calabro, E. E., Pop, R., and 7 others (2025), *Nursing Administration Quarterly*, DOI
  10.1097/naq.0000000000000674: care model with virtual nurses, LPNs and delivery robots; six-month
  pilot on one surgical-orthopedic unit with a time-series design; workload perception, no strain
  scale; not AI-drafting work.
- Rigby, P. C., Rogers, S., and 7 others (2025), *ACM Transactions on Software Engineering and
  Methodology*, DOI 10.1145/3736405: three A/B tests of code-reviewer recommendation at Meta; the
  title lists accuracy, latency, workload and bystanders; no strain scale in the abstract.

AI tool as treatment (strain, workload or time as outcome):
- Olson, K. D., Meeker, D., and 9 others (2025), *JAMA Network Open*, DOI
  10.1001/jamanetworkopen.2025.34976: ambient scribe, before-and-after surveys, 451 enrolled; no
  comparison group.
- Shin, H. S., Williams, H., Braykov, N., Jahan, A., Meller, J., & Orenstein, E. W. (2025), *Applied
  Clinical Informatics*, DOI 10.1055/a-2657-8087: randomized quality-improvement trial of AI
  scribes; title-level read.
- Wendt, S. J., Dinh, C. T., and 4 others (2025), *Future Healthcare Journal*, DOI
  10.1016/j.fhj.2025.100450: randomized step-wedge study of an ambient documentation tool
  (providers start early or late); documentation burden and burnout measured monthly; the abstract
  names no burnout scale.
- Tai-Seale, M., Baxter, S. L., and 20 others (2024), *JAMA Network Open*, 7(4), e246565, DOI
  10.1001/jamanetworkopen.2024.6565: randomized waiting-list quality-improvement study of
  AI-drafted replies, 52 physicians; outcomes are time and reply length.
- García, P., Ma, S. P., and 14 others (2024), *JAMA Network Open*, DOI
  10.1001/jamanetworkopen.2024.3201: single-group study of AI-drafted replies; "work exhaustion
  scores (mean [SD], 1.95 [0.79] presurvey vs 1.62 [0.68] postsurvey; paired difference, -0.33; 95%
  CI, -0.50 to -0.17; P < .001)" (abstract); no comparison group.
- Proctor, S. N., Lawton, G., & Sinha, S. (2025), *Applied Clinical Informatics*, DOI
  10.1055/a-2576-0579: AI-drafted replies for 323 clinicians and support staff; outcomes are
  utilization and response time.
- Bladder, K. J. M., Verburg, A. C., Arts-Tenhagen, M., and 9 others (2026), *JMIR AI*, DOI
  10.2196/94568: AI-drafted replies in a Dutch hospital, surveys at three time points, no
  comparison group; "well-being remained unchanged" (abstract).
- Jeanselme, V., Austin, C., Han, J., Lewis, R. A., Hruby, G. W., Natarajan, K., & Joshi, S. (2026),
  *JAMA Network Open*, 9(10), e2641364, DOI 10.1001/jamanetworkopen.2026.41364: retrospective
  cohort, 1,542 clinicians; turnaround time and after-hours replies.
- Hoekman, A. H., and 6 others (2026), *BMJ Open*, DOI 10.1136/bmjopen-2026-119071: one-year
  observational study of LLM-drafted replies; title-level read.
- Nguyen, D., Lee, S., and 11 others (2026), *JAMA Network Open*, DOI
  10.1001/jamanetworkopen.2025.53174: message-labelling tool compared with the system it replaced;
  time to first read.
- Chen, R.-J., Wu, M.-S., and 4 others (2026), *Journal of Medical Internet Research*, DOI
  10.2196/81604: LLM-written nursing handover documentation; implementation study.
- Park, S., Kim, J., and 4 others (2025), *Proceedings of the ACM on Human-Computer Interaction*,
  DOI 10.1145/3757609: a tool that modifies hate-speech content shown to moderators; simulated
  task, 80 participants; no improvement in emotion or fatigue against the control group.
- "Elvis R. B, Osaremwinda Omorogiuwa, and 2 others" (names as the Consensus record prints them)
  (2026), SSRN, DOI 10.2139/ssrn.7512166: within-subjects simulation of security-operations triage,
  AI-assisted versus unassisted; mental workload.
- Baek and Cha (2025): named as a randomized study in Fang et al. (2026) and described in Gong et
  al. (2026) as a three-group trial among 120 nurses of an AI-tailored burnout app; the AI delivers
  the stress intervention. I did not retrieve the article.
- Registry entries NCT06978790 and AEARCTR-0018700 (section 2c); AEARCTR-0020016 (AI scheduling
  assistant; decision rights held constant; motivation outcomes); AEARCTR-0014729 (drafting order
  between one worker and an AI; lists "work stress"; individual level).

Sequence or roles between one person and the AI, not among people:
- Everett, S., Bunning, B., and 15 others (2026), *npj Digital Medicine*, DOI
  10.1038/s41746-026-02545-1: randomized trial (n = 70 clinicians) of a system for collaborative
  diagnostic reasoning; no strain outcome in the abstract.
- Yin and others (2025), *Management Science*, DOI 10.1287/mnsc.2022.01454: timing of AI advice in
  diagnosis.
- Wang and others (2026), *Management Science*, DOI 10.1287/mnsc.2022.03844: human–algorithm
  disagreement in loan evaluation; decision quality.
- Yang and others (2026), *Management Science*, DOI 10.1287/mnsc.2022.03918: a banker with the final
  say over AI advice; customers' advice taking.
- Van den Bosch, K., van Diggelen, J., and 3 others (2025), *AI and Ethics*, DOI
  10.1007/s43681-024-00647-8: effects of human–AI team design in AI-assisted pandemic triage;
  outcomes are measures of meaningful human control.
- Mukhopadhyay, A., Salubre, K., and 3 others (2026), CHI, DOI 10.1145/3772318.3791592: AI agent as
  facilitator or peer in group problem solving; within-subjects, 24 participants.
- Narayanan, R., & Feigh, K. M. (2026), *International Journal of Human-Computer Interaction*, DOI
  10.1080/10447318.2026.2618568: human supervision of AI agents in decision-making teams (N = 80);
  varies agent dependency and information abstraction.
- Son, C., Parker, K., and 2 others (2026), IISE Annual Conference, DOI 10.21872/annual2025_5692:
  human–human versus human–AI teaming, between-subject, 57 participants, NASA-TLX, two simulated
  medical emergencies.
- Fan, G., Liu, D., and 2 others (2025), *International Journal of STEM Education*, DOI
  10.1186/s40594-025-00537-3: AI pair, human pair or solo programming among 234 students;
  programming anxiety.
- Allen, M. R., Tiyyala, V. M., and 5 others (2026), *Applied Clinical Informatics*, DOI
  10.1055/a-2852-9026: a clinician-first workflow in which AI enhances the clinician's draft;
  compares physician-only, AI-only and AI-enhanced responses to 268 public patient questions; no
  clinician outcome.
- Chen, C., Zhang, Z., and 10 others (2026), arXiv, DOI 10.48550/arxiv.2604.04918: four oversight
  strategies for computer-use agents, 48 participants.
- Lång, K., Josefsson, V., and 7 others (2023), *The Lancet Oncology*, DOI
  10.1016/s1470-2045(23)00298-x: AI-supported screen reading versus double reading; the abstract
  speaks of screen-reading workload, not reader strain.

Descriptive or correlational work on review burden and coordination:
- Yu, H., Liu, L., and 5 others (2026), arXiv, DOI 10.48550/arxiv.2606.22721: reviewers approve AI
  agent code more over time; observational.
- Rahman, M. S., Alam, K., and 2 others (2026), arXiv, DOI 10.48550/arxiv.2610.11179: survey of 239
  practitioners on who pays the cost of reviewing AI-authored pull requests.
- Xiao, Q., Hu, Q., and 3 others (2026), CHI, DOI 10.1145/3772318.3790984: 27 newsroom interviews;
  AI use stays individual and outside team workflows.
- Liu and others (2026), *Journal of Organizational Behavior*, DOI 10.1002/job.70070: leaders'
  collaboration with AI and team outcomes; surveys.
- Klonek, F. E., & Parker, S. K. (2025), *Journal of Organizational Behavior*, DOI
  10.1002/job.70000: text mining of social media on human–AI team processes and stress.
- Gauthier, G. M., Ali, E., and 3 others (2025), arXiv, DOI 10.48550/arxiv.2511.09813: content
  moderators' mental health; cohort study (n = 211 in the Consensus record); recommends exposure
  limits and a supportive team culture; tests no intervention.
- Knight, B., Mitrofanov, D., & Netessine, S. (2026), *Information Systems Research*, DOI
  10.1287/isre.2024.1664: algorithmic support for gig shoppers picking items; not knowledge work
  and not coordination among people.
- Gong, J., & Png, I. P. L. (2024), *Management Science*, DOI 10.1287/mnsc.2023.4760: field
  experiment on automation and specialization among supermarket cashiers; not knowledge work.
- Devigili, M., and 3 others (2026), *Management Science*, DOI 10.1287/mnsc.2025.01859: firms'
  demand for organizing skills as generative AI spreads; firm-level, no worker outcome.
- Adisa, T. A., and 4 others (2026), *Human Relations*, DOI 10.1177/00187267261482002: qualitative
  study of 42 UK professionals on technostress and the work-life interface; no intervention.

Reviews read at abstract level only:
- Hu, D., Guo, Y., Zhou, Y., Flores, L., & Zheng, K. (2025), *npj Health Systems*, DOI
  10.1038/s44401-025-00032-5: 23 studies of AI-drafted patient replies.
- Sarıköse, S., Şengül, T., and 2 others (2026), *International Journal of Nursing Studies*, DOI
  10.1016/j.ijnurstu.2026.105630: 20 studies on AI-enabled nursing workflows.
- Blažič, B., & Štarc, J. (2026), *Informatics*, DOI 10.3390/informatics13080130: 26 sources on
  AI adoption and technostress in knowledge work.

---

## 6. Unverified leads (do not count toward the verdict)

- UNVERIFIED. Dell'Acqua et al. (2026), full text: how the emotions were measured and whether any
  item set is a validated strain scale. The article, the NBER PDF and the HBS page were all out of
  reach. This is the lead most worth a hand-check, because the study has the team-versus-solo
  contrast.
- UNVERIFIED. The study that Capito et al. (2026) call "ongoing" at West Virginia University, on
  nurse-first review of AI drafts and physician burnout. I found no registration or report.
- UNVERIFIED. SHIFT trial (NCT07251907): completed in May 2026 with no results posted and no
  publication found. If published, it would report work exhaustion under an AI-drafted handoff, with
  the tool as treatment.
- UNVERIFIED. A grand-rounds talk listed at rethinkingclinicaltrials.org for 13 November 2026,
  "Physician Edits to AI-Drafted Patient Messages and Their Impact on Clinical Workload" (Karandeep
  Singh). Seen in web-search results only; page not read.
- UNVERIFIED. INSEAD Working Paper 2026/01/STR (revised as 2026/22/STR), "The Impact of Generative
  AI Adoption on Organizational Networks: Evidence From A Field Experiment". Seen in web-search
  results only; the outcome appears to be network structure.
- UNVERIFIED. A TechTarget news item titled "AI-drafted patient portal messages do little for
  provider burnout". Seen by title only; the study behind it is not identified here.
- UNVERIFIED. Ruffo, P., Daems, J., & Macken, L. (2024), "Measured and perceived effort: assessing
  three literary translation workflows", DOI 10.5565/rev/tradumatica.378. Seen in the k08 result
  list; I read the title only.
- UNVERIFIED. Webb, J., Chu, L., Turer, R. W., Chen, C., Rousseau, J. F., Salter, A., et al. (2026),
  "Crossover evaluation of two ambient AI scribe tools in the emergency department", *Applied
  Clinical Informatics*, 17, 118-126, DOI 10.1055/a-2818-1706. One of the five randomized trials
  that Xiao et al. (2026) list; I know it only from their reference list. The title compares two
  tools.
- UNVERIFIED. Baek and Cha (2025), the trial of an AI-tailored burnout app that Fang et al. (2026)
  and Gong et al. (2026) cite. I did not retrieve the article.
- UNVERIFIED. Hoekman et al. (2026), DOI 10.1136/bmjopen-2026-119071. The Europe PMC record holds
  no abstract; I read the title only.
- UNVERIFIED. Karunakaran, Kellogg & Wiesenfeld (2026), SSRN, listed in D1 (T7) as a qualitative
  comparison of two organizations. I did not retrieve it.
- UNVERIFIED. The full texts of León (2026) and Kanzin et al. (2025) beyond the passages read. A
  strain scale reported outside those passages would change the tables in section 1.

---

## 7. Limits of this search

- Scholar Gateway, OpenAlex and Semantic Scholar all failed (4.10). Coverage of the management and
  psychology journals rests on Consensus ranking and on the Crossref scan.
- The Crossref scan reads titles and deposited abstracts. An article whose title and abstract omit
  AI terms, or whose publisher deposits no abstract, would be missed.
- Read depth is uneven. Full text: Farach et al., Capito et al., Gong et al., Xiao et al., Fang et
  al., Klimaschewski et al. Passages: León, Kanzin et al. Abstract or registry record only:
  Dell'Acqua et al., Krakowski et al., N6, section 2c and almost all of section 5.
- Long result lists were read at title level beyond the records cited: Europe PMC e01 and e02 (top
  40 of 253 and 394), ClinicalTrials.gov c03 (60 of 135), and the AEA "generative AI team" list (30
  of 44).
- Registries show intent, not results. A trial that added a team-workflow arm or a strain outcome
  after registration would not show here.
- I did not search conference abstracts (AMIA, Academy of Management), dissertations, vendor or
  health-system white papers, or non-English sources.
- Software engineering, translation, customer service, education, security operations, law and
  audit, journalism and content moderation each got one or two Consensus queries. A study in those
  fields indexed under unusual terms could be missed.
- "AI-assisted knowledge work" was read broadly enough to include clinical documentation and
  messaging. Ward nursing under AI alerts (N5) sits at the edge of that reading.
- Tier labels follow the venue named in each record. I did not check any journal's review policy
  or indexing.
- One-line descriptions in section 5 rest on abstracts and registry fields. A strain scale that a
  paper reports only in its body would not show in them.

---

## 8. Objects read (sha256 of the saved file)

Saved outside the repo, under the session scratchpad
(`/private/tmp/claude-501/s/109015803550/scratchpad/d2a/`).

| Object | sha256 |
|---|---|
| Farach et al., arXiv PDF 2604.08678v2 | 6caa83c874b308ff3b7b8338470a75f3251ad28ebb9022329e96bf4814cf8359 |
| Gong et al., Europe PMC XML (PMC13437520) | 2e390e4a088668a5c6f31fd0fa303669d91c1b58df562796cd6ccb315dd0d704 |
| Xiao et al., Europe PMC XML (PMC13341515) | f16ed546cda4597151224fc9eb54fbaf0c503aed55a03daadafcca8efdae48c8 |
| Fang et al., Europe PMC XML (PMC13672190) | 9cde201a714dae13bc0ef623d94e83b37d5c6ae7b54c0f2cd263179a1b4a0282 |
| Klimaschewski et al., NCBI efetch XML (PMC13849051) | 3ae6630c9bac1c79db57bf4f843e110dde466f05d9e6245ce60ea50391a6fd1e |
| Capito et al., PMC page (PMC12834594) | 3b38b84df716b3df51d87c46b5fbd48f0d5901eebbb68aa2c60312d1cecb4e76 |
| AEA registry page AEARCTR-0013603 | fd91f381341ebca9d7349e775c46c050f7b48be99a42131d4b2eebc7b2c02d81 |
| AEA registry page AEARCTR-0020220 | 5ccf57b03ed596c0b99e9633c8174b6046f83528e6f579a427a76e82e6317232 |
| AEA registry page AEARCTR-0019853 | 671fe6b47acac97c760ae33021c7b3947ce246ced3b9f4813061f67b07026e90 |
| AEA registry page AEARCTR-0018958 | 2cbeb81f2cff7a42150d95477a24c0f45ba33d097414bff8d8d597cfd3c359a7 |
| ClinicalTrials.gov JSON, NCT07251907 | 5014395d376f579439f8a0bdee289c325f6ce13b8a0655114b1bc94eb11de692 |
| ClinicalTrials.gov JSON, NCT06978790 | 8449470ea9d6b7835520cb4a9271707ca297f666a8f0cb6216e5e56465d35ee7 |
| Crossref record, León (10.1007/s11227-026-08760-7) | e9e78cc901a3ab2b7022fb79ff31cd004600b572da689268520067d749a140f0 |
| Crossref record, Kanzin et al. (10.71350/30621925105) | e88f35516c9a14467b8cd51c59415ee38f191be590f272779e28f25ca32fc933 |
| Crossref record, Dell'Acqua et al. (10.1287/orsc.2025.20702) | 6ae5b6d59a7deecc821bcfb4e09b13f66d49dd189efdf0cfc6bccb0ee5bcf628 |
| Crossref record, Krakowski et al. (10.1287/mnsc.2022.03849) | 56b6b7cd4b376de1cf9692e7e828f1e2f0da0da673d5c4e717270cec9058c7c0 |
| ClinicalTrials.gov JSON, NCT07804251 | 97d97128a2e5a4e69d84620e00c2fad1d2264e15800174ae1421fe6fe69d2fbe |
| AEA registry page AEARCTR-0018700 | 28bec782055a75ce48701818cb246e693a709341998c3aa059d374a687640abc |

Consensus records were read in tool output saved as 22 result files in the scratchpad; queries k16,
k24, k25 and k26 and all full-text passages (León, Kanzin et al.) came back inline and survive only
in the session transcript. They have no stable file hash to cite.

---

## Checks run

All checks ran on 2026-12-18 after the last edit to sections 1 to 8. The check scripts sit in the
scratchpad (`d2a/bin/`); they read this file and the saved objects and write nothing here.

1. **Quotations.** I listed by hand every quoted string that this report attributes to a source
   (87 strings, including the quoted titles of works and registry entries). A script looked for
   each string in this report and in the saved objects or the tool output recorded in the session
   transcript, after normalizing quotation marks, dashes and white space and rejoining words
   hyphenated at PDF line ends. Output: `quotations listed: 87 | failing either test: 0`. The list
   was built by reading, so a quotation I failed to list would escape this check.
2. **Identifiers.** A script collected every DOI, NCT number, PMCID and AEARCTR number in this
   report and looked for each in the saved objects or the recorded tool output. Output:
   `DOIs checked: 66 | other ids checked: 41 | unmatched: 0`.
3. **Authors, dates, venues.** For each DOI I printed the author list, date, venue, volume and
   pages from the Consensus, Crossref or Europe PMC record and compared them by eye with the entry
   here. Corrections made: Gong and Png (2024) has two authors; Bladder et al. has twelve; the
   Consensus record for DOI 10.2139/ssrn.7512166 prints the first author as "Elvis R. B", which I
   now reproduce as printed; Ruffo (2024) has three authors. One DOI has no such record in my
   files: Webb et al., which rests on the reference list of Xiao et al.
4. **Numbers and descriptions in sections 2 and 5.** A script checked 146 strings (sample sizes,
   design words, outcome names) against the record of the work they describe; 139 matched as typed.
   Of the seven misses, four were spelling or format variants ("eight" for "8", "three" for "3",
   "1,542" for "1542", "Twenty" for "20"), and three showed wording of mine that the record did not
   support (Allen et al., twice; Calabro et al.). I then read the abstract sentences behind the
   one-line descriptions and reworded those two entries and others where my wording went beyond the
   record (among them Van den Bosch et al., Narayanan and Feigh, Barrick et al., Li et al., Everett
   et al. and Knight et al.).
5. **A claim I got wrong and fixed.** A draft of the Klimaschewski et al. entry said the review
   does not ask for controlled designs. The text says "Future studies should use longitudinal and
   controlled designs where feasible". The entry now quotes that sentence.
6. **Counts.** Consensus: the transcript holds 26 distinct `search` calls whose page sizes sum to
   655; the 22 saved result files each open with "Found N papers, showing top N"; the table in 4.1
   has 26 rows summing to 655. Kanzin et al. passages: positions 17, 9, 19, 34, 13, 11, 12, 16, 18,
   29, 26, 14 and 8, 14, 34, 10, 26, 15, which is 15 distinct. arXiv: the 16 saved responses hold 19
   entries. AEA: the saved result pages give the counts in 4.5 and 93 distinct trial ids; 20 trial
   pages are saved. OSF: the six SHARE responses give totals 0, 13, 12, 0, 9, 1. ClinicalTrials.gov:
   totals 0, 7, 135, 33, 2, with 60 of the 135 returned. Europe PMC: hit counts as in 4.3.
7. **Arithmetic for N5.** 1 / 0.021 = 47.6; 0.021 × 1,053 = 22.1.
8. **Publication search for the two registered trials with strain outcomes.** Europe PMC queries
   for "NCT07251907" and "NCT06978790" each returned 0 hits.
9. **Object hashes.** I recomputed sha256 for the 18 files in section 8; all match the table.
10. **Scope of my writes.** The transcript shows one file written or edited under the repo by me,
    this one. The library folder is untracked in git, so `git status` cannot confirm that
    independently. I committed and pushed nothing.

Not checked: the full texts of León (2026), Kanzin et al. (2025), Dell'Acqua et al. (2026) and
Krakowski et al. (2026); the bodies of the works in section 5; any registry entry's later
amendments.
