# Gap D: second stakes check (D_STAKES2): does the gap matter to managers, or only to the theory label?

Run `cmr-lib-2026-12`. Checked 2026-12-18 by an independent stakes checker (Claude). Research notes only;
no manuscript prose. I did not re-test novelty. I tested whether the gap of record changes what a manager
would do or expect, beyond renaming the levers and explanations already published.

**Gap of record** (GAP_LEDGER, final D6 entry; `gaps/D6.md` "Restated gap"; `gaps/D5.md` §1): no work found
that takes Okhuysen & Bechky's three integrating conditions (accountability, predictability, common
understanding) together as the source of a diagnosis of worker strain in AI-assisted knowledge work and
derives organizational levers condition by condition.

**Guards.** Nothing below comes from model memory. Every quotation is copied from a card in `cards/`, or
from a gap report, and carries the card's locator and read depth. Depth codes: **F** = full text read by
the card writer; **P** = partial text; **A** = abstract only; **M** = metadata or a model-mediated mirror,
unverified. Where a card quotes a source, the object is the card's `object_read`, not something I opened.
I opened no source PDF myself. My own derivations and readings are marked *(my reading)*.

**Conflict between instructions.** The repository `CLAUDE.md` (pyphi-experiments) says to branch, commit
and push before substantive work. The brief says do not commit or push. I followed the brief. This file is
the only file I created or changed.

---

## 1. Lever test

### 1.1 Levers the neighbours already give

| Neighbour (card, depth) | Levers, as the card records them |
|---|---|
| Gera 2026 (`gera2026when`, **A**) | "assess hidden work, align decision authority with accountability, give configuration-matched resources, and tell constructive challenge from harmful disengagement" (card paraphrase of abstract, Practical implications). Source theory: JD-R, technostress, work design. |
| Zhou & Liu 2026 (`zhou2026efficiency`, **A**) | "mechanism-aligned redesign levers"; "responsibility allocation, user control, system visibility, and work pacing" (OpenAlex abstract). Source: social acceleration plus JD-R. |
| Grote, Parker & Crowston 2026 (`grote2026taming`, **F**, accepted MS) | Allocate control and accountability by the AI's adaptivity (Table 1, MS p. 51; MS pp. 11–15); give users time to add their own judgment, do not sanction overriding, encourage calls for system adjustment (MS p. 12); senior management grants agency; performance management states the AI's purposes; monitoring and feedback, red teaming, sandboxes (MS pp. 12, 14, 16); stakeholder governance, integrative negotiation, information sharing (MS pp. 17–28); tight developer–user feedback loops that build "a shared understanding of the system's objectives and limitations" (MS p. 24). |
| Klonek & Parker 2026 (`klonek2026does`, **F**) | "organizations and regulators need to ensure that levels of AI control are moderate (or even low)" (p. 1433). Card: "there is no organizational or coordination lever among people". |
| Garousi 2026 (`garousi2026human`, **F**, preprint column) | Table 2, p. 6: scope-constrained prompting; explicit review budgeting; tagging AI-generated code; senior review for architecture- or security-critical code; capped prompt iterations; separating drafting from reviewing; controlling suggestion volume; rotating AI-intensive tasks. p. 7: retrospectives that discuss AI review effort; "Keep track of the time and energy spent reviewing and repairing AI outputs." |
| Kazienko et al. 2026 (`kazienko2026artificial`, **P**, Consensus text layer, section locators) | Bounded autonomy (permission scopes, rate limits, escalation rules); friction at consequential boundaries; attention budgeting (fewer alerts, batching); affect-aware pacing; logging and "clear assignment of responsibility"; selective non-adoption; provenance and watermarking (Design; Governance). |
| Choi, Kenin & Jamison 2026 (`choi2026burnout`, **M**: mirror copy, model-mediated, hand-read required) | **Unverified.** Workflow redesign in which "roles, responsibilities, and workload expectations are rebalanced"; an "AI Workload Impact Review"; psychological safety; AI literacy; burnout indicators in operational metrics. |
| Ranganathan & Ye 2026 (`ranganathan2026ai`, **F**, syndicated reprint, not hbr.org) | An "AI practice" of norms and routines: intentional pauses (a decision pause with one counterargument and a link to goals); sequencing (batching notifications, holding updates to breakpoints, focus windows); human grounding (check-ins, shared reflection, dialogue). "When coordination is paced in this way, workers experience less fragmentation" (subheading "What This Means for Organizations", Sequencing). |
| Grisold, Berente & Seidel 2025 (`grisold2025guardrails`, **F**) | DP1 shared-norm encoding; DP2 human intervention and outcome monitoring ("managers should closely monitor the emergence of surface norms", p. 1256); DP3 predictability through signals; DP4 predictability by enacting norms (defaulting, adjustment, generation, reinforcing) (Table 3 p. 1252; Table 4 pp. 1253–1254). Aimed at AI-agent design, for safety. |

Nearby, not in the brief's list but on cards: Leon 2026 (`leon2026governing`, **F**): approval gates
requiring supervisor review of high-risk outputs and escalation paths (p. 15). Firth et al. 2026
(`firth2026designing`, **F**): "Invest in human architecture before technical architecture. Use the seven
dimensions of RCT" (p. 85); department coordinators; human-in-the-loop for all processes. Ho & Yeung 2026
(`ho2026principal`, **F**, author MS): skills, pay by tasks orchestrated, Ranganathan and Ye's AI practice
(MS pp. 16–18). Gittell et al. 2020 (`gittell2020impact`, **A**): "interventions to strengthen relational
coordination" (Practice implications), unnamed.

### 1.2 Levers derived from the three conditions, using only `okhuysen2009` (F)

What each condition is, and what builds it (card loci; journal pages):

- **Accountability**: "who is responsible for specific elements of the task. By creating accountability,
  organization members make clear where the responsibilities of interdependent parties lie" (p. 483);
  created "through informal and emergent action as well as by formal means" (p. 483); rests on trust
  (p. 485); built by plans, rules and objects (scaffolding) and by roles, routines and visibility
  (monitoring, updating, hand-offs) (pp. 485–486); it lets "interdependent parties to ascertain the part
  that everyone plays in the final production of the work" (p. 486).
- **Predictability**: "enables interdependent parties to anticipate subsequent task related activity by
  knowing what the elements of the task are and when they happen" (p. 486); built by plans, objects,
  routines and familiarity (pp. 486–487).
- **Common understanding**: "a shared perspective on the whole task and how individuals' work fits within
  the whole" (p. 488); "high when participants ... share knowledge of the work that is to be done, how it
  is to take place, and the goals and objectives of the work" (p. 488); built for the whole task by plans,
  rules, routines and familiarity, and for fine-grained ways of working by objects and roles (p. 489).
- **Relations among the three**: separation "somewhat artificial" (p. 489); "common understandings can
  replace predictability and vice versa" (p. 490); accountability supports predictability (card, p. 489).
- **Erosion**: conditions "necessary, but ... not always sufficient" (p. 493); turnover lowers familiarity
  and so predictability and common understanding (p. 493); mistakes in execution lower trust,
  predictability and accountability (pp. 493–494); low-status members ask fewer questions (p. 494);
  conditions must be "constantly recreate[d]" (p. 494).

Derived levers *(my reading; Okhuysen & Bechky name no strain and no AI party, so every lever below is an
extension and the strain bridge is the authors' own; `okhuysen2009` Caution)*. Classification: (a) already
in a neighbour's list; (b) a neighbour's lever, different rationale; (c) in no neighbour's list.

| # | Condition and mechanism (O&B locus) | Derived lever | Class | Nearest neighbour lever |
|---|---|---|---|---|
| A1 | Accountability; objects as scaffolding (pp. 485–486) | Mark, on the deliverable, which elements were AI-generated and who vouched for each | (a)/(b) | Garousi "tagging AI-generated code"; Kazienko provenance and watermarking. Rationale differs: theirs is review triage and governance; O&B's is letting the downstream party "ascertain the part that everyone plays" (p. 486) |
| A2 | Accountability; plans and rules define responsibility for tasks (pp. 473–474, 483) | Assign responsibility per element of the deliverable, visible to everyone downstream, not to "the user" as a whole | (b) | Gera "align decision authority with accountability"; Zhou & Liu "responsibility allocation"; Kazienko "clear assignment of responsibility"; Grote allocation by adaptivity. Grote's accountability is Bovens's actor–forum answerability (`grote2026taming` MS pp. 8–9); O&B's is responsibility made visible among parties (`okhuysen2009` Caution). Same lever, different meaning |
| A3 | Accountability; routines for hand-off, "the ability to determine when one group has completed its work and another takes over" (p. 478) | A hand-off routine at which the sender states what was checked before passing AI-assisted work on | (b), edge of (c) | Leon approval gates (p. 15) are a hand-off point but run sender → supervisor for risk control; Garousi separates drafting from reviewing. A sender-side statement of what was checked is in no list, but it is a small variant of tagging plus review |
| A4 | Accountability; informal and emergent means, lateral status reports (p. 483) | Short lateral check-ins on AI-assisted work in progress | (a) | Ranganathan & Ye "human grounding" (check-ins); Garousi retrospectives |
| P1 | Predictability; plans and schedules (pp. 473, 486–487) | Schedule when AI-assisted output arrives for review and when review happens | (a) | Garousi "explicit review budgeting"; Ranganathan & Ye sequencing, "holding updates to breakpoints"; Zhou & Liu "work pacing"; Kazienko batching |
| P2 | Predictability; routines as templates (p. 477) | Team conventions for what goes to the AI and the form in which its output is passed on | (b) | Garousi "scope-constrained prompting"; Kazienko bounded autonomy; Grisold DP4 norms. Theirs constrain the tool or the user; O&B's aim at what the next person can anticipate |
| P3 | Predictability eroded by mistakes in execution (pp. 493–494) | Notify downstream colleagues when the tool, the model or one's way of using it changes | (b) | Grote developer–user feedback loops (MS p. 24); Grisold DP3 signals. Theirs run developer → user, or agent → agent; O&B's runs colleague → colleague |
| P4 | Predictability and common understanding through familiarity; turnover erodes both (pp. 480, 493) | Keep author–reviewer pairings stable, so reviewers learn a colleague's AI habits | **(c)** | No neighbour. It runs **against** Garousi's "rotating AI-intensive tasks" (Table 2, p. 6), which O&B's erosion account predicts would lower familiarity |
| C1 | Common understanding; objects create a common perspective (pp. 474–475, 489) | A team-held record of where the tool fails on this team's work (failure patterns, worked examples) shared by senders and receivers | (b) | Grote "shared understanding of the system's objectives and limitations" (MS p. 24), but between developers and users; Garousi retrospectives. The authors' outline already lists such objects (`gaps/D_STAKES.md` §4c) |
| C2 | Common understanding of "how it is to take place, and the goals" (p. 488) | Sender and receiver agree what "finished" means for an AI-assisted deliverable before it is passed on | (b), edge of (c) | Gera "assess hidden work"; Choi rebalanced responsibilities (**unverified**); Garousi senior-review thresholds. No list names a sender–receiver agreement, but this is close to A3 |
| C3 | Common understanding; roles as boundary spanners and brokers (pp. 476–477) | A role that knows both the tool and the downstream task | (b) | Firth department coordinators; Garousi senior review |
| C4 | Common understanding eroded by status: low-status members ask fewer questions (p. 494) | Make it legitimate for a junior receiver to send AI-assisted work back to a senior sender | (b) | Choi psychological safety (**unverified**); Grote "not sanctioned when overriding" the AI (MS p. 12), which concerns the AI, not a colleague |
| S1 | Substitution: "common understandings can replace predictability and vice versa" (p. 490) | Rule for choosing among levers: where AI output cannot be made predictable, invest in common understanding of the whole task instead of more checking or more constraint on the tool | **(c)** | Every neighbour that names predictability locates it in the AI system and tries to raise it: Grote (control as "influence, transparency, and predictability", MS p. 8), Grisold (DP3–DP4), Klonek (limit AI control), Kazienko (bounded autonomy). None states a substitution rule |
| S2 | The three conditions as a joint set; accountability supports predictability (p. 489); "necessary, but are not always sufficient" (p. 493) | Diagnose which condition is missing at each hand-off before choosing a lever; do not answer a predictability or understanding gap with more accountability (a sign-off or another reviewer) | **(c)** as a rule; its parts are (a) | Neighbours give lists. Gera's "configuration-matched resources" is the nearest: a matching rule, but by AI configuration, not by missing condition |
| E1 | Erosion; conditions "constantly recreate[d]" (p. 494) | Rebuild the conditions after tool updates and staff turnover, on a cadence | (b) | Grote monitoring and sandboxes; Choi periodic "AI Workload Impact Review" (**unverified**) |

### 1.3 Result of the lever test

- Of 15 derived items, the **lever content** is (a) or (b) in 12. The three conditions mostly re-explain
  levers already published by Gera, Zhou & Liu, Grote et al., Garousi, Kazienko and Ranganathan & Ye.
- **(c) list:**
  1. **P4, stable author–reviewer pairings.** A concrete lever in no neighbour's list, and one that
     contradicts a published lever (Garousi's rotation). Small, but it gives the article a testable
     disagreement with a neighbour.
  2. **S1, the substitution rule.** Where the AI's output cannot be made predictable, build common
     understanding instead. This is the only item that changes what a manager would do, as opposed to why.
     It follows directly from O&B p. 490 and opposes the neighbours' common move of making the tool
     more predictable or more constrained.
  3. **S2, condition-matched selection.** Diagnose the missing condition, then pick the lever; never answer
     a predictability or understanding gap with more accountability. A selection rule, not a new lever; its
     components are all (a).
  - Edge cases, not counted: A3 (sender states what was checked) and C2 (agreed "finished" standard). Each is
    a small variant of tagging plus review thresholds.
- **Plainly:** (c) is not empty, but it is thin. It holds one new lever (P4) and two allocation rules (S1,
  S2). An article that presents "levers derived from the three conditions" as its contribution would be
  relabelling the neighbours' lists. What is new is the **logic for choosing among levers**, plus the move
  of the levers' target from the AI user to the colleagues who receive the output. That move itself is
  shared in part with Ranganathan & Ye, whose engineers absorb colleagues' AI-assisted work (Task
  expansion subheading).

---

## 2. Prediction test

### 2.1 What the rival accounts predict, from the cards

- **JD-R / demands (Gera, A; Zhou & Liu, A; Kazienko, P).** Strain follows the demands (verification,
  accountability, coordination) net of resources. The Gera card's reading: "on Gera's account, more
  coordination is more load, not relief". Kazienko: "As the AI agency increases, supervisory and coordination
  burdens grow" (Agency and Control).
- **Control–accountability (Grote, F; Klonek & Parker, F; Hall, A).** Strain follows accountability without
  control or autonomy. Hall: "autonomy neutralized the dysfunctional effects of accountability" (card, PubMed
  abstract). Grote cites the same buffering (MS p. 10). Klonek & Parker: AI control β = 0.24 with stress
  (p. 1430). Predictability belongs to the worker's control over the AI (Grote MS p. 8).

### 2.2 Predictions the three-condition diagnosis makes that these do not *(my derivation)*

JD-R can absorb predictability or common understanding after the fact as "resources". So a prediction
separates the accounts only if it fixes **where** the resource sits, **which** resources trade off, or
**what fails** when a resource is added.

1. **Accountability without the other two, with autonomy held constant (against the control account).**
   The diagnosis predicts that a worker who is clearly accountable and in control of the AI still shows
   more strain when the people around the output lack predictability or common understanding. The control
   account predicts no added strain once control and accountability are aligned (Grote P1, MS p. 11; Hall's
   autonomy buffer). **Observable:** in a Hall-type moderation design, predictability and common
   understanding at the hand-off interact with felt accountability to predict exhaustion **net of
   autonomy × accountability**. If autonomy is the only buffer, the control account holds and the diagnosis
   adds nothing.
2. **Adding a reviewer raises strain when it adds accountability alone (against JD-R's sign).** The diagnosis
   predicts that a sign-off or extra reviewer raises strain for both sender and reviewer when it brings no
   predictability (the reviewer cannot anticipate when or what arrives) and no common understanding (the
   reviewer lacks the task's context). With schedules and shared context, the same reviewer lowers strain.
   JD-R treats a reviewer as a resource for the sender and a demand for the reviewer, with no reason for the
   sign to flip with predictability and understanding. **Observable:** the effect of adding a review step on
   exhaustion, split by whether the step came with a schedule and a shared record (the condition is
   manipulated, the review step held constant).
3. **Substitution (S1).** Predictability and common understanding substitute (O&B p. 490). The diagnosis
   predicts a sub-additive (negative) interaction: a team high on either is about as well off as a team high
   on both, and only teams low on both show the strain rise. JD-R as recorded on the cards gives no reason to
   expect that specific pattern. **Observable:** a predictability × common-understanding interaction on a
   strain scale, with the AI tool held constant.
4. **Familiarity (P4).** The diagnosis predicts that rotating AI-intensive tasks raises reviewers' strain by
   eroding familiarity. Garousi's heuristic implies the opposite. **Observable:** strain of reviewers under
   stable versus rotating pairings, at equal review volume.

### 2.3 Does any card already report the separating observable?

No card reports any of the four with a strain scale and the conditions measured. What comes closest:

- **Leon 2026 (F).** Approval gates and escalation paths raised "clear accountability" from 34% to 79% and
  lowered interaction entropy from 1.20 to 0.78 (Table 9, p. 26). Task time rose 12%, "driven primarily by
  the time spent reviewing flagged outputs and completing approval workflows" (p. 27). Satisfaction fell
  0.2 points in month one (p < 0.10) and then recovered (p. 27), and 7 of 20 teams worked around the system
  (p. 28). **No strain scale** (Appendix B, p. 37). This is the case of adding review with accountability
  and some predictability built. The cost was time and friction, and the card cannot say whether strain rose.
  It cuts against prediction 2 being cheap to win: building the conditions has a cost of its own.
- **Marupudi et al. 2026 (A).** "Multi-operator supervision did not degrade normalized accuracy, but
  operators reported lower perceived performance and greater effort" (abstract). Adding co-supervisors
  raised NASA-TLX effort. Confounded: the multi-operator arm also had six agents for three operators
  (card, c10). Not generative AI. Prediction 2 is consistent with it but not tested by it: predictability
  and understanding were not varied.
- **Pisano et al. 2026 (F).** Pairs reported smaller rises in frustration (β = −0.591) and stress
  (β = −0.463) than individuals (Tables 5–6, pp. 671–672). "Same-seniority pairs showed lower negative
  emotions on all four measures; mixed pairs on frustration and the composite, stress only at p < 0.10"
  (Table 8, p. 673; card paraphrase). O&B's status erosion (p. 494) would predict the weaker buffer in mixed
  pairs. *(My reading.)* But single-item ratings, one day, and the authors explain it as integration cost,
  not as conditions. Consistent, not separating.
- **Adami et al. 2026 (A).** "Weekly role ambiguity amplified the positive associations of DCWOs with both
  exhaustion and cognitive flexibility" (card, abstract). This is the nearest published shape for
  prediction 1, with role ambiguity standing in for weak accountability. It is not AI and has no
  predictability or understanding measure. Role-stress theory already explains it (see §3).
- **Liebscher et al. 2026 (F, preprint).** Receivers of workslop reported 3.3 hours a month (p. 13) and
  annoyance. "sending workslop redistributes this work to coworkers who must then interpret, correct, or redo
  poor-quality work" (p. 16). This supports the locus: costs land on the receiver. But JD-R predicts the same
  thing (extra demand on the receiver), and the study measures no condition. Not separating.
- **Farach et al. 2026 (F, preprint, vendor authors).** A routine that forced joint AI use (a common-
  understanding builder, by O&B's mechanism list) lowered quality (|d| = 0.81) and "imposed real coordination
  costs" (p. 27). It reports no strain scale. Against any version of the diagnosis that reads as "add routines".

**Separating observable, stated once:** with the AI tool and the review volume held constant, a validated
strain scale for **senders and receivers** that responds to predictability and common understanding at the
hand-off, **net of autonomy and felt accountability**. The sharpest single test is prediction 2: adding the
same review step with and without a schedule and a shared record. No card reports it. Leon's design (stepped
wedge, approval gates, 20 teams) is the closest existing frame; adding a strain scale to that design would
give the test.

---

## 3. Counter-case: the strongest argument that the gap is a relabelling

1. **Coordination-quality → burnout already has a theory, with a worker-outcome slot.** Relational
   coordination "among all workgroups was significantly associated with staff job satisfaction, work
   engagement and burnout" (`gittell2020impact`, **A**, Results). Its evidence base lists "shared
   accountability and rewards" among predictors and a category of "worker outcomes" (Gittell & Ali 2021,
   via `gittell_relational_coordination`, **A**). Its dimensions overlap the triad: "shared knowledge"
   (≈ common understanding); "frequent, timely, accurate, problem-solving communication" (≈ predictability
   of others' contributions); shared accountability as a predictor (≈ accountability) *(overlap is my
   reading)*. Firth et al. already apply relational coordination to AI integration and list "Prevents the
   buildup of faculty resentment and anxiety" as an outcome (p. 79, **F**; table pairing unchecked). On this
   view, swapping Gittell for Okhuysen & Bechky changes the citation, not the mechanism. The card itself says
   the O&B half survived **because** O&B lack a strain slot (`gittell_relational_coordination`, c8). That is
   a fact about the literature, not a reason managers would act differently.
2. **Each condition already has a stress-theory twin.**
   - Accountability, in O&B's sense (who does what, made visible), is role clarity. Adami: coordination
     demands become exhausting under role ambiguity (**A**). Han et al. 2025 found that "role clarity and job
     autonomy buffer" accountability stress (`gaps/D_STAKES.md` §3.2, Consensus record; no card).
   - Predictability is already inside control: Grote define control as "influence, transparency, and
     predictability" (MS p. 8, **F**). Klonek & Parker cite accountability without control as creating
     "a sense of powerlessness, uncertainty, and unpredictability" (p. 1426, **F**).
   - Common understanding is relational coordination's "shared knowledge", and Grote's developer–user "shared
     understanding" (MS p. 24).
3. **Accountability is a stressor, and autonomy, not predictability, is its documented buffer.** Hall et al.:
   felt accountability is "a workplace stressor"; autonomy "neutralized" its effects (**A**). An O&B frame that
   treats accountability as a condition to build pushes the wrong way unless autonomy is added. That is the
   control account's lever.
4. **Building the conditions is itself a demand, as JD-R predicts.** Adami: coordination demands → higher
   exhaustion (**A**). Leon: conditions built (accountability 34% → 79%), at "a 12% task-time cost" and
   with workarounds in 35% of teams (pp. 27–28, **F**). Farach: a joint routine cost quality and output
   (pp. 16–17, 27, **F**). JD-R already says resources cost demands to build. O&B's "constantly recreate"
   (p. 494) names the cost but does not weigh it.
5. **The lever test (§1.3) finds 12 of 15 derived levers already published.**

**Where the counter-case stops** *(my reading)*. (i) The relational coordination evidence on the cards is
clinical, cross-sectional and pre-AI (gittell2020impact Caution). It does not say what to do when one
party's contribution is machine-generated and nondeterministic. (ii) No twin theory gives the substitution
rule (S1) or predicts that a review step changes sign depending on predictability and understanding
(prediction 2). (iii) O&B's mechanism-to-condition map (Table 10.2, p. 484, read from body text, table
image not inspected) is a diagnostic aid that relational coordination's seven dimensions do not offer in
the same form: it says which kind of arrangement (plan, object, role, routine, proximity) builds which
condition. That is an advantage in usability, not a new finding.

---

## 4. Verdict: usable-with-conditions, narrower than D_STAKES

Taken as "new levers", the gap is **relabelling-only**. Taken as "a diagnostic that tells a manager which
existing lever fits which failure, with two propositions the rival accounts do not make", it is **usable**.
It is not **strong**: no card reports the separating observable, the strongest supporting cases are
consistent rather than discriminating (Pisano, Marupudi, Adami), and the one field test of condition-building
levers (Leon) shows costs and has no strain scale.

**Conditions under which the article earns the claim.**

1. **Claim the allocation logic, not the levers.** Credit the levers to their sources (Gera; Zhou & Liu; Grote
   et al.; Garousi; Kazienko; Ranganathan & Ye; Choi et al. once hand-read). State the contribution as
   condition-matched selection (S2) and the substitution rule (S1).
2. **State the propositions that separate the accounts**, each with its test: (a) accountability without
   predictability or common understanding raises strain net of autonomy; (b) adding a review step raises
   strain unless it comes with a schedule and shared context; (c) predictability and common understanding
   substitute; (d) stable pairings beat rotation for reviewers. Say plainly that no study yet tests them.
3. **Meet the twins head-on.** Say what the triad adds to relational coordination (an AI party; the
   substitution rule; the mechanism map) and to control theory (predictability among colleagues, not
   only over the tool). Absent that, a referee who knows Gittell or Grote will call it a relabelling, and on
   the cards they would be right.
4. **Separate O&B's accountability (visible responsibility) from felt answerability**, and add autonomy
   to the accountability levers (Hall; Grote MS p. 10).
5. **Count the cost of building conditions** (Leon; Farach; Adami). The diagnosis must say when building a
   condition costs more strain than its absence. O&B give no answer, so that is the authors' to supply or
   to leave as a named limit.
6. **Read before relying:** Gera and Zhou & Liu bodies (their levers may already be condition-like, `gaps/D6.md`
   Limits); Choi et al. on the CMR page; Hall et al. full text. Each could move items from (c) to (a).

**Framing for CMR's managers** (research note, not prose). The editor asks "what your research reveals about
organizing human–AI work differently, and what managers could do as a consequence" (`EDITOR_REPLY.md`). The
answer the gap supports:
- **Organize the hand-off, not the user.** The unit is the passage of AI-assisted work from the person who
  generated it to the people who must use or check it. The editor's "subordinate machine that must be
  constantly supervised" maps to one condition (accountability) held without the other two (`gaps/D_STAKES.md`
  §4c reached the same mapping).
- **What managers do differently:** diagnose which condition is missing at a hand-off, then choose the lever;
  do not answer a predictability or understanding gap with another sign-off; where the AI cannot be made
  predictable, invest in shared context; keep reviewer pairings stable. The last three are the only
  recommendations a CMR reader would not already find in Gera, Garousi, Ranganathan & Ye or CMR Insights.
- **What the research does not yet reveal:** the article has no data. Write each of the four as a
  proposition with the observable in §2.3. Offer Leon's stepped-wedge design with a strain scale added as the
  study a firm could run.

---

## 5. Limits of this check

- Everything rests on cards and gap reports. I opened no source. Six neighbours on which the lever test rests
  are abstract-only (Gera, Zhou & Liu, Hall, Adami, Marupudi, Gittell 2020) or unverified (Choi et al.).
  Their bodies may hold levers that would shrink the (c) list.
- Derived levers and predictions are my readings of `okhuysen2009`; another reader could derive more, or
  class A3 and C2 as (c).
- Han et al. 2025 and Mihalca et al. 2021 appear only through `gaps/D_STAKES.md` (Consensus records), not on
  cards.
- The Table 10.2 mapping is taken from the card's reading of the body text; the table image was not
  inspected (`okhuysen2009` Caution).
