# Reviewer 4: HCI, human–LLM interaction, agents and explainable AI

Reviewer 4 is an HCI researcher who works on human–LLM interaction, agents and explainable AI. Main task: the prior-art trap. Written by Claude (Opus 5.5), 4 December 2026, under `BRIEF.md`.

**Labels used throughout.**
- *verified (card)*: a hand-checked card in `library/cards`, read this session.
- *verified (record, abstract)*: a database record (Consensus, Crossref) retrieved this session. I read only the abstract or record, never the paper.
- *verified (record only)*: a Crossref record exists, but I read no content. Anything I say about such a work's findings is marked *unverified — check*.
- *verified (web page)*: a page fetched and read this session.
- *(my reading)*: my own inference.

Every search I ran is listed in the appendix.

---

## 1. Verdict

**Major revisions, both versions.**

The single most important fix is to reposition the contribution against agent-interface practice. Strip the animation names from the three design moves and three established patterns remain:
- **Source and sponsorship labels.** The perception move.
- **Plan preview with commit, carrying a signed statement of intent to the merchant.** The action move.
- **Change notification, which human factors calls mode annunciation.** The cognition move.

Each has its own literature, some of it already carded in this paper's library and none of it cited. Some of that work tests what the propositions call "untested," and the results mostly go against them.

The novelty sentence survives as worded. I found no falsifier. It survives because it joins the paper's own constructs, so it protects little. What the paper can defend is narrower and still worth having:
- a rule for *where* these patterns go (on the decision, not on manner; between decisions, not inside one);
- an account of *why*, from the competencies;
- the triadic predictions (P3b, P6) and the regeneration-stability measure (P2b), which no one has tested on people.

The paper should claim those, name the patterns, and give each proposition its true support.

---

## 2. Step 0: register and bar

**Register.**
- COURSE_v2 is an APA 7 conceptual-synthesis / dissertation-framework paper in the six required sections. The author's acts are in first person.
- PAPER_v2 is a TIES theoretical article with a relevance statement and twelve propositions with fail conditions.
- Both are claim-first and plain. The animation vocabulary is deliberate, not ornament.

**Bar.**
- I hold the argument to what a TIES referee and an HCI/XAI referee would check: does each novelty and "untested" claim survive a search of the agent-interface, disclosure, XAI and automation literatures?
- I criticise prose only where it hides a reasoning problem, and only in `[DRAFTED]` text. Roger's unmarked sentences are off-limits for wording; where they are wrong I give the correct value and its source.
- A rewrite of mine that came out more nominalised or more agentless than the original would be worse, and I have tried not to write one.

---

## 3. Part 1: theoretical rigour and argument structure, section by section

### 3.1 Introduction (PAPER §1; COURSE Introduction)

The raincoat case and the three baseline conditions are Roger's own. I leave their wording alone.

**The agent-shopping paragraph.** This drafted paragraph has the agent search, rank by rules that weigh what retailers pay, and place the order. That is not a hypothetical. It describes a live research field (agentic commerce) and a live industry protocol. Three works show the field is active:
- Wadi and Ma (2026, *Whom do AI agents serve?*). Verified (card). The card's locus 2: the dual role "places the AI agent between two different principals whose interests diverge (Hagiu and Jullien, 2011; Inderst and Ottaviani, 2012; Abdollahpouri et al., 2020)" (Introduction, p. 1).
- Allouah et al. (2025, *What is your AI agent buying?*, arXiv 2508.02630). Verified (record, abstract). Agents "consistently penalize sponsored tags while rewarding platform endorsements," and "model updates can drastically reshuffle market shares."
- Salvi, Cuevas and Horta Ribeiro (2026, *Commercial persuasion in AI-mediated conversations*, arXiv 2604.04263). Verified (record, abstract). Two preregistered experiments, N = 2,012. LLM agents "nearly triple" choice of sponsored products against search (61.2% vs 22.4%). "Explicit 'Sponsored' labels do not significantly reduce persuasion."

The introduction cites none of the three, so a reader cannot tell that the scenario has been studied. Salvi et al. is the single most damaging omission for the perception move (Part 2, §4.2).

**PAPER only: Farmer and Harding (2026).** This is the paper's one commerce study. It is a persuasion result about a visible profit motive, which fits. But it makes the gap visible: the paper knows the profit-motive literature yet does not use the sponsorship-disclosure literature that tests exactly the label the perception move proposes.

**COURSE.** The thesis paragraph is `[NEEDS]` (known item). The roadmap paragraph promises "what perception, cognition and human factors research say about each" reading. The human factors foundations section then covers automation bias (Parasuraman & Manzey) and nothing on mode awareness. Mode awareness is the human factors construct closest to the paper's cognition row (§3.3 below), so the course paper's human factors integration (30% of the grade) is thinner than it needs to be.

### 3.2 The environment and the person (PAPER §2; COURSE Foundations "Algorithmacy")

**The triad claim.** PAPER §2, drafted, reads:

> "The triads in the literature I reviewed are user, assistant and developer (Manzini et al., 2024) or customer, proxy and seller; none binds a counterpart together with the person, and the triad here is this paper's construction."

- *"customer, proxy and seller"* has no citation. The card that carries it is `pattabhiramaiah2026agentic`, which defines business-to-agent-to-customer marketing as "a triadic exchange structure" (locus 1, Abstract, p. 1). Cite it.
- *"the triad here is this paper's construction"* **dies**. An intermediary with interests of its own, standing between a buyer and the sellers it ranks and diverting the buyer's search for its own revenue, is the object of:
  - Hagiu and Jullien (2011, *Why do intermediaries divert search?*, *RAND Journal of Economics*, 10.1111/j.1756-2171.2011.00136.x). Verified (record only); its argument is *unverified — check*.
  - Multistakeholder recommender research: `abdollahpouri2020multistakeholder`, verified (card). Its hand-check says: "the multi-party setting is established in recommender research; cite as the triad's anchor outside HF."
  - Wadi and Ma (2026). Verified (card): "two different principals whose interests diverge."
- *"none binds a counterpart together with the person"* **narrows but survives** in the human-subjects literature I searched. In industry it is false. Google's Agent Payments Protocol (AP2) gives the agent a signed "Cart Mandate" that creates "a secure, unchangeable record of the exact items and price." Its stated aim is "Enabling a merchant to be sure that an agent's request accurately reflects the user's true intent." That is Google Cloud blog, 16 September 2025, verified (web page). The protocol binds both sides of the transaction under a record that a third party's system defines (my reading).

What the paper can claim: a *human-factors account of the person's decision* inside an intermediary triad that economics, recommender research and payments engineering already describe. It cannot claim the triad itself.

**Intuitive governance tracking.** PAPER §2 says "DeVito (2021) comes closest among prior accounts." This is not the closest. Two prior constructs name this competency's setting more exactly:

1. **Mode awareness** (Sarter & Woods, 1995, *Human Factors*, 10.1518/001872095779049516). Verified (record, abstract). The supervisor must "track which mode the automation is in and what it is doing." The A-320 papers define it as knowledge of "the current and future status and behavior of the automation" (Sarter & Woods, 1997, 10.1518/001872097778667997; verified, record, abstract). A rule that changes for reasons of its own, sensed from results instead of announcements, is an "automation surprise" in this literature. A TIES referee will expect this line.
   - Two cards for it are already in this paper's library, both uncited:
     - `bjorklund2006mode`, verified (card). Eye tracking of two-pilot crews: "40 % of mode changes were never visually verified" (hand-check).
     - `mumaw2001analysis`, verified (card). Same theme.
2. **Update opacity** (Hatherley, 2025, *Ethics and Information Technology*, 10.1007/s10676-025-09829-2). Verified (record, abstract). It "occurs when users cannot understand how or why an update has changed the reasoning or behaviour of an ML system."

Both make the claim narrower and more precise (my reading). Intuitive governance tracking becomes mode awareness / update awareness for a rule changed by an *interested* operator and borne by *two* bound parties. The two added terms (interested operator, two bound parties) are what is new. Say so.

**Intent specification.** PAPER separates the term from Leveson (2000) and Vaithilingam et al. (2025). Three nearer neighbours are missing:
- Terry et al. (2023, *Interactive AI alignment: Specification, process, and evaluation alignment*, arXiv 2311.00710). Verified (record, abstract). It defines "specification alignment (aligning on what to do), process alignment (aligning on how to do it), and evaluation alignment (assisting users in verifying and understanding what was produced)."
- Petridis et al. (2026, *Compass vs railway tracks*, DIS '26, 10.1145/3800645.3812956). Verified (record, abstract). People write AI specifications as "rigid, exhaustive instructions" ("railway tracks") but give human colleagues "high-level intent."
- Abdollahpouri et al. (2026, *Who are we recommending to?*, RecSys '26, 10.1145/3773078.3831785). Verified (record, abstract). It names "dual-audience optimization" as a research agenda for agent-mediated recommendation.

The last bears directly on Hunt (2026c)'s distinction between a prompt read by the system alone and a specification "read by two audiences at once." The dual-audience idea has another owner. What remains Hunt's is treating it as a *person's competency*. AP2's "Intent Mandate," which "specifies the rules of engagement—price limits, timing, and other conditions" (Google Cloud blog, verified, web page), is the industrial form of a specification read by two audiences.

**Idempotent interpretation.** I found no prior construct with this name or this test (stability across a regenerated reply). It **survives** and is the competency most worth defending. One logical problem follows in §3.6 (P2b).

**COURSE version.** The algorithmacy section has none of the neighbour paragraphs that PAPER §2 has (DeVito, Leveson, Vaithilingam). Each competency is therefore presented as if it had no near relative, which a committee member from HCI will notice.

### 3.3 The interface as animation (PAPER §3; COURSE "The Stream as Text," "The Stream as Animation," "Why Animation Rather Than Text")

This section carries the thesis, so I take its deciding argument directly. PAPER §3.3 and COURSE, both drafted:

> "They differ on who sets the display, and that difference decides the argument… Reading research has no seat for the party who sets the timing; animation is defined by it."

**Problem 1: reading research does have a party who sets the timing.**
- Rapid serial visual presentation shows text one word at a time on the display's clock. Benedetto et al. (2015, *Rapid serial visual presentation in reading: The case of Spritz*, *Computers in Human Behavior*, 10.1016/j.chb.2014.12.043): verified (record only).
- Rayner, Schotter, Masson, Potter and Treiman (2016, *So much to read, so little time*, *Psychological Science in the Public Interest*, 10.1177/1529100615623267): verified (record only).
- Subtitle reading is reading at a pace a broadcaster sets: d'Ydewalle and De Bruycker (2007, *European Psychologist*, 10.1027/1016-9040.12.3.196), verified (record only).

What these find about regressions and comprehension is *unverified — check*. That they exist already defeats "no seat." The same fact defeats a second drafted sentence, PAPER §3.3 ¶2 and COURSE Analysis ¶2: "I found no study of a display that scrolls or reveals on its own clock." That sentence **dies** on three counts:
- RSVP is exactly such a display.
- Streaming-pacing studies exist, among them Zhu et al. (2026, *Just-in-Time Tokens*, CHI EA, 10.1145/3772363.3798936; verified, record, abstract).
- The paper's own Park and Lee (2024) is a study of a reply that reveals on its own clock. It is cited two sentences earlier.

**Problem 2: the deciding property is interest, not timing.** The text reading does have a timer; the distinction that remains is that the timer has *interests*. That property belongs to persuasion, advertising and dark-pattern research (Mathur et al., 2019, *Dark patterns at scale*, PACM HCI, 10.1145/3359183; verified, record only), not to animation.

The paper concedes the point in PAPER §7.3: a film's "'animator' is many hands (Frank, 2019), not a third party with interests, so the triad belongs to the interface, not to the cartoon." L. Stark (2024) supplies an interested animator; Lasseter does not. So the craft the paper then mines has no interested party in it (my reading).

The inference "an interested party sets the frames, *therefore* consult the animator's craft" does not follow. What follows is "an interested party sets the frames, therefore consult the literatures on interested framing" (sponsorship disclosure, persuasion knowledge, dark patterns). The craft can still be a *source of techniques*. It cannot be the *reason* the problem is an animation problem.

**Problem 3: the placement rule removes animation from the remedy.** The thesis makes timing the property that turns the stream into animation (Lasseter: the effect depends "entirely on the spacing of the poses"). The placement rule then holds back exactly that property: "pace, warmth or apparent thought" (PAPER §5.1; Table 1, "Held back: pace, warmth, persona").

What the three moves put on screen instead are labels, provisional states with a commit button, and an advance notice. None is timing. The cognition move says outright that it "takes anticipation's function, not its form as motion" (PAPER §5.2).

So the remedy keeps the craft's *functions* and drops its *medium* (my reading). An HCI referee will say the animation frame diagnoses but does not design. The paper needs one paragraph to own this. A defensible version: "the animation reading identifies what to withhold (timing spent on manner) and supplies the function of each move; the moves themselves are interface states, not motion."

That position is defensible. The current text implies more.

**What survives in §3.**
- The ratings-versus-behaviour evidence (Bhat; Tan; García García) is sound.
- Two neighbours belong beside it:
  - Zhou, Gallagher and Sterman (2025, *Thoughtful, confused, or untrustworthy*, C&C '25, 10.1145/3698061.3726907; verified, record, abstract): "speed is correlated with perceived humanness and trustworthiness of the AI tool, as well as the perceived quality of the generated text" (n = 297).
  - `gnewuch2022opposing`, verified (card): response delay in chatbots, carded and uncited. Its hand-check warns that the delay "is a wait before the whole reply, not a typing animation."
- Both strengthen §3.2 and the placement rule. Neither is cited.

**A rival frame the paper does not mention.** HCI already treats the *order and timing* in which AI output appears as a design variable with decision effects, with no animation frame. Three studies:
- Fogliato et al. (2022, *Who goes first?*, FAccT, 10.1145/3531146.3533193; verified, record, abstract). They studied "the display and sequencing of AI inferences within larger decision-making workflows."
- Yin et al. (2025, *Management Science*, 10.1287/mnsc.2022.01454; verified, record, abstract). "The timing of AI advice significantly affects diagnostic accuracy and calibration."
- Agudo et al. (2024, *Cognitive Research*, 10.1186/s41235-023-00529-3; verified, record, abstract). Advice given before the person's own judgment lowered accuracy when the AI was wrong.

This is the "pace, order and staging" thesis already measured on decisions. It should sit in §3 as the strongest form of the text-and-workflow reading, the rival the paper must beat. The current rival, word spacing, is the weakest form of that reading.

### 3.4 What animators know (PAPER §4; COURSE Foundations, craft paragraph)

This is outside my lens except on the borrowings into AI interfaces. Practitioner design systems now treat AI motion as a design material:
- SAP's Fiori "AI progress indicator" and "AI busy state" pages appeared in my web search; I did not read them (*unverified — check*).
- Red Hat's AI animation guideline, which I did read, confines itself to a decorative "sparkle" and tells designers: "Don't use animations that are exaggerated or over-the-top" (ux.redhat.com/ai-guidelines/animation; verified, web page).
- `grella2026signal`, verified (card), is the closest research case: a motion grammar for agent state that rejects the character reading. Carded, uncited.

Practice has adopted motion for AI interfaces, mostly as decoration or state display, and not selected by any account of the user's decision (my reading). That gap is real. Name it, and cite Grella as the contrast case.

### 3.5 The model (PAPER §5; COURSE "The Model: Two Rules and Three Moves")

**The selection rule does not select.** A technique passes if, "at home, it does work the viewer would otherwise do" and, "in the interface, it does the work of one of the three competencies." Three problems:
1. **Almost any non-character technique passes the first clause.** Squash and stretch is excluded by stipulation ("their home work is to give a character life"), not by the test. Stretch conveys mass and speed, which is work a viewer would otherwise do (my reading).
2. **The rule says nothing about which technique serves which competency.** Table 1's one-to-one pairing is asserted. The paper supplies a counter-example itself: Pinhanez (2017) applies *anticipation* to "an important action such as charging a credit card," giving "one more chance for the user to change her mind" (PAPER §5.2, Action). That is the action row's commit step served by the cognition row's technique. A rule that selects would predict that pairing or forbid it.
3. **The nearest prior selection scheme is not cited in the model section.** `jiang2026design`, verified (card): "a table of suggested techniques aligned with each visual task," offered as a "hypothesis" (GAP_CHECK_3; card hand-check: "It narrows 'new' for P1 and P7"). Also `novick2011communicative` (function × animation-type matrix; verified, card) and Zachary (1986), whose taxonomy holds that "Specific needs for assistance can then be tied to specific computational techniques" (GAP_CHECK_3 quotes the abstract; *unverified by me*).

GAP_CHECK_3 recommended naming these three. PAPER_v2 names Cavez, Kurian, Pinhanez and Zhang & Davis, not these.

Fix: state the selection rule as a *mapping hypothesis* in Jiang's sense, give a competency-by-technique table that allows several techniques per competency, and say which cells the paper predicts are empty. P1 and P7 then have something to test.

**The three moves against standard agent-UI practice.** This is the question I was asked to judge. Move by move:

**Perception: stage, label whose instruction or interest produced it, keep earlier ones on screen.**
- *Standard parts.*
  - Source citations and source cards in LLM answers (Cho & Lim's layouts are commercial layouts).
  - "Sponsored" labels on paid placements, required of advertisers in the United States: the FTC enforcement is described in Wang and Wang (2019, *ISR*, 10.1287/isre.2018.0811; verified, record, abstract).
  - Persistent chat history.
- *Tested parts, mostly against the move.*
  - Sponsorship disclosure on recommendation agents: Wang, Xu and Wang (2018, *Management Science*, 10.1287/mnsc.2017.2906; verified, record, abstract) and Wang and Wang (2019). Disclosure helps perceived integrity only for users who already know sponsorship is common.
  - Pooled disclosure effects: `eisend2020meta`, verified (card).
  - "Sponsored" labels on LLM shopping agents: Salvi et al. (2026), labels "do not significantly reduce persuasion."
  - AI-content labels: `gallegos2026labeling`, verified (card): "labels were believed and changed nothing downstream." Carded, uncited.
  - Citations raise trust "even when the citations were random": Ding et al. (2025, AAAI, 10.1609/aaai.v39i22.34550; verified, record, abstract).
- *New part.* The seat taxonomy (counterpart / rule / own input), the "instruction or interest" content of the label, and the regeneration-stability criterion. Rauchfleisch and Jungherr (2026), already cited, is the one study of an *instruction* label, and it is favourable.
- *Verdict.* The move narrows to "label the seat and the interest, not the source document," and its support goes from "narrowed" to "contested."

**Action: the person sets keys; in-betweens provisional until commit; the key's note travels.**
- *Standard parts.*
  - Plan-then-approve and co-planning: Magentic-UI (Mozannar et al., 2025, arXiv 2507.22358; verified, record, abstract) lists "co-planning, co-tasking, multi-tasking, action guards."
  - `feng2026cocoa` (editable plan, steps toggled between user and agent; verified, card).
  - Plover (Venkatesan et al., 2026, arXiv 2607.15193; verified, record, abstract): "persistent, inspectable, and revisable" plans.
  - Commit-before-pay in agentic checkout: Stripe's agentic-commerce guide, *unverified — check* (search summary only, page not read); AP2's Cart Mandate, verified (web page).
  - Intermediate confirmation points: Zhou et al. (2026, CHI, 10.1145/3772318.3790655; verified, record, abstract).
  - Constraint statements that travel to the merchant: AP2's Intent Mandate, verified (web page).
- *Tested parts, mostly against the move.*
  - `he2025plan`, verified (card). "User involvement in the planning stage caused a decrease plan quality, especially on tasks with a perfect plan" (locus 13, §5.2.2, p. 11). The structure "did not improve calibration" and "cost load and confidence" (card).
  - `dissanayake2026looks`, verified (card). "Simply leaving final approval to the user is therefore not sufficient" (locus 17, §6.2, p. 12). "34 (79%)" of failed silent-defect tasks drew confidence of 4 or 5 (locus 10).
  - Chen et al. (2026, *Comparing human oversight strategies for computer-use agents*, arXiv 2604.04918; verified, record, abstract). "Upfront approval inhibited runtime scrutiny."
  - The one favourable precedent: Fogliato et al. (2022). Radiologists who registered "provisional responses in advance of reviewing AI inferences" were less anchored on the AI. That supports the person setting a key *before* the AI's in-betweens, which is the opposite order from "commitments may follow a first provisional output."
- *New part.* The key's note reaching a *human* counterpart and being traceable by them (P3b). AP2 carries intent to the merchant's *system*. Whether a person on the other side can recover it has not, as far as I found, been studied.
- *Verdict.* The move is standard practice in form. P3a is not "untested": its nearest tests are null or negative. P3b survives.

**Cognition: cue the rule change and show what changed; land it between decisions.**
- *Standard parts.*
  - Amershi et al. (2019), verified (card): G18, "Notify users about changes. Inform the user when the AI system adds or updates its capabilities," and G14, "Update and adapt cautiously" (loci 23a–b, Table 1, p. 3). The card says: "P4 should not present the idea of telling users that the system has changed as new."
  - Mode annunciation on flight decks and automated cars.
- *Tested parts.*
  - `wang2023watch`, verified (card): all updates announced and all landed between blocks. Reported change followed real change only among the roughly 27–29% of participants who had learned the old patterns; reliance did not follow it at all (card, What the paper uses it for).
  - `bansal2019updates`, verified (card): a more accurate update lowered team score.
  - Mohanty, Lim and Luther (2025, *What lies beneath?*, CHI, 10.1145/3706598.3713751; verified, record, abstract): "challenges in noticing AI model updates" and "divergent folk theories."
  - Sarter, Mumaw and Wickens (2007, *Human Factors*, 10.1518/001872007x196685; verified, record, abstract). Pilots "frequently fail to … notice automatic mode changes" and "do not process mode annunciations in sufficient depth." This tests an explicit cue of a rule change in the field, and the cue did not secure detection.
  - Tinga et al. (2022, *Transportation Research Part F*, 10.1016/j.trf.2022.03.020; verified, record, abstract): "Anticipatory information supported understanding about upcoming changes without causing information overload or overreliance."
- *"Between decisions" has its own literature.* Interruptions placed at task breakpoints: Adamczyk and Bailey (2004, *If not now, when?*, CHI, 10.1145/985692.985727) and Iqbal and Bailey (2010, *Oasis*, TOCHI, 10.1145/1879831.1879833). Both verified (record only); findings *unverified — check*.
- *New part.* That the party changing the rule is interested and that two bound parties must detect it.
- *Verdict.* The move is guidance practice (G18) plus the breakpoint principle. P4a has strong prior evidence *against* a cue alone, from the human factors canon a TIES reader knows.

**What this does to the contribution.** Read as three new design moves, the contribution is mostly pre-empted. Read as (a) a principled reason these patterns belong on the decision and not the manner, (b) a placement-in-time rule, and (c) the extension of each to a triad with an interested operator, it survives. The paper writes as if (a) and (b) were new; they are partly anticipated by G14/G18, breakpoint research and "decision-critical moments" (Chen et al., 2026). Part (c) is the paper's own. I would make (c) the headline and put (a) and (b) in as the theory that organises existing patterns (my reading).

**COURSE version.**
- COURSE Table 1's action row omits "the key's note travels to the counterpart" ("the person sets keys; in-betweens provisional until commit; commitments may follow a first provisional output"). COURSE Table 2 still lists P3b, "The counterpart can trace a result to the person's intent." No move in the course paper produces P3b. That is an internal inconsistency.
- COURSE also drops the precedent paragraph (Pinhanez; Zhang & Davis; Kurian; Cavez) that PAPER §5.2 ends with. The course reader is never told that keyframes in an LLM tool, or anticipation before a chatbot charges a card, already exist.

### 3.6 Propositions (PAPER §6; COURSE Table 2)

I take only those my lens bears on.

**P2a.**
- *Support.* "Narrowed" understates the opposing evidence (Salvi et al., 2026; Gallegos et al., 2026; Wang & Wang, 2019; Ding et al., 2025). It should read "contested; the one instruction-label study is favourable (Rauchfleisch & Jungherr, 2026), sponsored and AI-content labels mostly null."
- *"A false label is believed."* This clause is a known result (Ding et al., 2025: random citations raised trust), not a prediction. The fail condition does not cover it. Either move it out of the proposition or give it its own fail condition.

**P2b.** The measure is "agreement across two replies shown together." Agreement is not accuracy. A label that is stable and false yields high agreement, and Ding et al. show people accept such labels. Idempotent interpretation as defined in §2 is a reading of *which party produced* an output that a second look would not change. So the measure must be agreement *and* accuracy against the known source. As written, P2b can pass while the competency fails (my reading).

**P3a.** "Support: untested" is wrong. Replace with "nearest tests mostly null or negative (He et al., 2025; Dissanayake et al., 2026; Chen et al., 2026); one favourable ordering result (Fogliato et al., 2022)." SKELETON_v2 itself recorded "one null, one untested preference" for P3a; PAPER_v2 dropped it.

**P3b.** Survives. Untested on people. Name AP2 as the industrial mechanism so that the proposition tests a real design.

**P4a.** The cited contrast ("instructions and prompts to verify did not reduce automation bias, though none announced a change of rule") is weaker than the direct evidence:
- mode annunciations announce changes of rule and often go unprocessed (Sarter et al., 2007; `bjorklund2006mode`);
- announced AI updates were tracked weakly (`wang2023watch`; Mohanty et al., 2025).

Cite them. P4a's support becomes "contrast: announced mode and model changes are often missed."

**P4b.** "Untested" should note the breakpoint literature (Adamczyk & Bailey, 2004; Iqbal & Bailey, 2010) as the precedent for timing a notice to a task boundary (findings *unverified — check*). Also note that `wang2023watch` sits wholly in P4b's favourable arm with no comparison (card).

**P4c.** "Untested; confidence can rise after wrong reliance (Bo et al., 2025)." Add `wang2023watch` locus 10: "the more people perceive the model explanations have changed, the more likely they feel the updated model's accuracy is increased." Perceived change raised perceived accuracy with accuracy held fixed, which is a calibration failure caused by the cue.

**P6.** "All the evidence above is dyadic." True of the human studies cited. Wadi and Ma (verified, card) and Allouah et al. (verified, record, abstract) are triadic but measure models, not people. Say that, so P6 reads as untested on people rather than unstudied.

**P7.** Amershi et al. (2019), verified (card), is the obvious "list of principles" arm. The card says to cite it "for P7 … as design guidance, not evidence of effect." Use it as the comparison condition.

### 3.7 Discussion and the first test (PAPER §7; COURSE Implications and Connection to Research Agenda)

**PAPER §7.1 omits the strongest evidence that cuts against the model.** The "four bodies of evidence" omit:
- the plan-approval nulls (He; Dissanayake; Chen), which cut against the action move;
- the sponsorship-label nulls (Salvi; Gallegos), which cut against the perception move;
- the annunciation misses (Sarter et al.; Bjorklund), which cut against the cognition move.

These are stronger contrasts than politeness and anthropomorphism, because they test the moves the paper recommends, not the manner it holds back.

**The proposed study tests the perception move only, in a dyad.** Participants supervise "a streamed AI response with planted errors." There is no operator, no counterpart, no binding and no rule change. The study therefore cannot touch P2–P4's triadic claims or P6 (my reading). That is acceptable for a first test if the paper says so.

**H2 has a near-twin in agent oversight.**
- Zhou et al. (2026) placed confirmation points by a decision-theoretic model and cut task time by 13.54% (verified, record, abstract).
- Chen et al. (2026) conclude that oversight depends on "aligning authority, timing, and attention with decision-critical moments" (verified, record, abstract).

"Breaks at decision units" is the streamed-reply form of the same idea. The study should cite both and say what the eye-tracking measures add (my reading: they show *whether attention arrives*, which both studies infer from behaviour).

**H3's manner arm.** Zhou, Gallagher and Sterman (2025) already varied text speed (n = 297) and found effects on perceived humanness and trust. H3's novelty is the detection measure, not the ratings. Say so.

**COURSE version.** Same design, same gaps. The course text's line that "The study carries the course's four topics in one design" is fair. Add one sentence saying the study does not test the triad.

### 3.8 Conclusion and the novelty sentence (PAPER §8; COURSE Conclusion)

> "I found no work that selects professional animation techniques through the competencies a person needs to decide through an opaque, binding, adaptive intermediary."

**Attempt to falsify.** I searched (appendix) for:
- animation or motion in LLM, chat and agent interfaces;
- streaming UX;
- agentic commerce;
- disclosure and provenance labels;
- mixed-initiative and editable plans;
- intent specification;
- model-update notification;
- timing of AI advice.

I also reread GAP_CHECK_3's 28 Consensus, 29 arXiv and 47 Crossref queries.

**Result.** I found no work that meets all three terms: professional animation techniques, selected by decision competencies, under an opaque, binding, adaptive intermediary. **The sentence survives as worded.**

**Why that is less than it looks.**
1. **Each term is the paper's own construct.** "The competencies a person needs to decide through an opaque, binding, adaptive intermediary" are algorithmacy's three competencies, defined here. A sentence saying no one has used the paper's own constructs is true almost by construction (my reading). Referees discount such sentences.
2. **Each pair of terms has an owner.**
   - Animation selected by what the receiver must do: Jiang et al. (2026); Cavez et al. (2026); Kurian (2025).
   - Decision-support techniques selected by what the decision-maker needs: Zachary (1986).
   - What a person needs when delegating to an AI, in three parts: Terry et al. (2023).
   - Interface techniques for an opaque, binding, adaptive agent: the agent-oversight work above.

   The sentence holds only in the intersection. It names two neighbours (Cavez; Pinhanez) and omits the two nearest: Jiang on the selection move and Terry on the competency side.
3. **Lachman (1997) is still unread** (known item). I found no Crossref record for it under the title in Note 10. It remains the most likely falsifier for the animation-onto-interfaces half and must be read before the sentence stands.
4. **The sentence lacks its search scope.** COURSE Note 10 gives search legs and dates, but the sentence in the text does not. Roger's own rule is "I found no work that does X in [sources, dates]." OpenAlex and Semantic Scholar answered 429 and DBLP was behind a bot check (GAP_CHECK_3), so the scope matters.

**Verdict: survives, but narrow.** Rewrite it to name the nearest neighbours on each side and the sources searched (Part 3 gives text).

**COURSE version.** The conclusion's novelty sentence names no neighbour at all. That is worse than PAPER, and a grader in human factors will read it as an unsupported claim.

### 3.9 Abstract and relevance statement (PAPER only)

The abstract says the paper "uses [the competencies] to select techniques from the animator's craft." Given §3.5 above, "select" claims more than the rule delivers. "To choose and place" is closer.

The relevance statement says the paper "extends theory on automation complacency and bias … to intermediaries that serve a third party." That is a fair and good claim. It would be stronger if it also named mode awareness, the HF construct the cognition move extends.

---

## 4. Part 2: research gaps (missing literatures)

For each: what it is, how I verified it, and what it changes.

### 4.1 Agentic commerce and interested intermediaries

**Works.**
- Wadi & Ma (2026), verified (card).
- Pattabhiramaiah et al. (2026), verified (card).
- `abdollahpouri2020multistakeholder`, verified (card).
- Allouah et al. (2025), verified (record, abstract).
- Salvi et al. (2026), verified (record, abstract).
- Abdollahpouri et al. (2026), verified (record, abstract).
- Hagiu & Jullien (2011), verified (record only).
- AP2 (Google Cloud blog, 16 September 2025), verified (web page).

**What it changes.**
- The triad is not "this paper's construction" (§3.2). The binding counterpart exists in protocol form.
- Allouah et al.'s "model updates can drastically reshuffle market shares" is direct evidence that the rule changes under the person (the premise of row 3), from the market side.

### 4.2 Sponsorship and AI disclosure labels

**Works.**
- Wang, Xu & Wang (2018), verified (record, abstract).
- Wang & Wang (2019), verified (record, abstract).
- `eisend2020meta`, verified (card).
- `gallegos2026labeling`, verified (card).
- Salvi et al. (2026), verified (record, abstract).
- Ding et al. (2025), verified (record, abstract).
- Epstein, Fang, Arechar & Rand (2023, *What label should be applied to content produced by generative AI?*, PsyArXiv, 10.31234/osf.io/v4mfz), verified (record only).
- Wittenberg et al. (2024, *Labeling AI-generated content*, 10.21428/e4baedd9.0319e3a6), verified (record only).

**What it changes.**
- The perception move's label is the most-tested element in the model, and the tests mostly show labels that are believed and change little.
- P2a's support becomes "contested."
- The paper must say why a seat-and-interest label should do better than a "Sponsored" label. Rauchfleisch & Jungherr are the only grounds offered.

### 4.3 Agent oversight, editable plans, confirmation points

**Works.**
- `he2025plan`, verified (card).
- `feng2026cocoa`, verified (card).
- `dissanayake2026looks`, verified (card).
- Magentic-UI (2025), verified (record, abstract).
- Plover (2026), verified (record, abstract).
- Chen et al. (2026), verified (record, abstract).
- Zhou et al. (2026), verified (record, abstract).
- Kim et al. (2026, *"Here, let me help"*, CHI, 10.1145/3772318.3791536), verified (record, abstract). This is a taxonomy of user interventions in web agents on shopping and travel tasks.
- Feng, Kim et al. (2025, *On the regulatory potential of user interfaces for AI agent governance*, arXiv 2512.00742), verified (record, abstract). It synthesises "six high-level interaction design patterns" from 22 agentic systems.

**What it changes.**
- The action move is standard practice. P3a has prior tests.
- Feng, Kim et al. is the natural source for a list of existing agent-UI patterns. The paper could map its three moves onto that list and show which cells are new.

### 4.4 Mode awareness and model-update awareness

**Works.**
- Sarter & Woods (1995), verified (record, abstract).
- Sarter & Woods (1997), verified (record, abstract).
- Sarter, Mumaw & Wickens (2007), verified (record, abstract).
- `bjorklund2006mode`, verified (card).
- `mumaw2001analysis`, verified (card).
- Tinga et al. (2022), verified (record, abstract).
- Hatherley (2025), verified (record, abstract).
- Mohanty et al. (2025), verified (record, abstract).
- `wang2023watch`, verified (card).
- `bansal2019updates`, verified (card).
- `amershi2019guidelines`, verified (card).

**What it changes.**
- For TIES this is the most important gap. Intuitive governance tracking is mode awareness for an interested operator's rule.
- The cognition move is mode annunciation timed to breakpoints.
- P4a has direct prior evidence against a cue alone.
- The eye-tracking study has a direct methodological ancestor: Sarter et al. (2007) and Bjorklund et al. (2006) tracked whether pilots *looked at* mode changes. Citing them gives the proposed gaze measures a validated precedent in the field the course is mapped to.

### 4.5 Timing and sequencing of AI advice

**Works.**
- Fogliato et al. (2022), verified (record, abstract).
- Yin et al. (2025), verified (record, abstract).
- Agudo et al. (2024), verified (record, abstract).
- Kokje et al. (2026, *Cognitive Research*, 10.1186/s41235-026-00707-z), verified (record, abstract).
- Aiyer & Yeung (2025, *Journal of Behavioral Decision Making*, 10.1002/bdm.70021), verified (record, abstract).

**What it changes.** This is the strongest version of the non-animation rival in §3: order and timing of AI output are already decision variables. The animation reading must show what it predicts that this literature does not. My suggestion: the effect of an *interested* party choosing the order.

### 4.6 Specification and intent in delegation to AI

**Works.**
- Terry et al. (2023), verified (record, abstract).
- Petridis et al. (2026), verified (record, abstract).
- `subramonyam2024bridging` (*Gulf of envisioning*), verified (card); carded, uncited.
- Tomašev, Franklin & Osindero (2026, *Intelligent AI delegation*, arXiv 2602.11865), verified (record, abstract). It names "clarity of intent" among delegation requirements.

**What it changes.** Intent specification needs these as neighbours. Its novelty narrows to the person-competency reading and the counterpart audience.

### 4.7 Streaming, pacing and dynamic text

**Works.**
- Zhu et al. (2026), verified (record, abstract).
- Xiao & Yang (2025, UIST, 10.1145/3746059.3747721), verified via GAP_CHECK_3 record.
- Zhou, Gallagher & Sterman (2025), verified (record, abstract).
- `gnewuch2022opposing`, verified (card).
- RSVP and subtitle reading: Benedetto et al. (2015); Rayner et al. (2016); d'Ydewalle & De Bruycker (2007). All verified (record only); contents *unverified — check*.

**What it changes.** "No study of a display that … reveals on its own clock" dies. "Reading research has no seat for the party who sets the timing" dies. The §3.3 argument has to rest on *interest*.

### 4.8 XAI on explanation versus disclosure (brief, for P2a's explanation arm)

**Works.**
- `vasconcelos2023explanations`, verified (card), already flags that "an explanation" is not one arm.
- Buçinca, Malaya & Gajos (2021, *To trust or to think*, PACM HCI, 10.1145/3449287), verified (record only).
- Bansal et al. (2021, *Does the whole exceed its parts?*, CHI, 10.1145/3411764.3445717), verified (record only).
- Liao & Wortman Vaughan (2024, *AI transparency in the age of LLMs*, *Harvard Data Science Review*, 10.1162/99608f92.8036d03b), verified (record only).

What each of the last three finds is *unverified — check*; they are the standard XAI references a referee will expect.

**What it changes.** P2a compares a disclosing label against "an explanation of the model." That arm needs a specified explanation type, or the proposition cannot fail cleanly.

---

## 5. Part 3: prose, only where it hides a reasoning problem

All targets below are `[DRAFTED]` text. Each replacement uses only sources verified in this review or already cited. New citations need cards before use.

**1. Novelty sentence** (PAPER §8; COURSE Conclusion). The current text hides the scope and the nearest neighbours.

- Original: "I found no work that selects professional animation techniques through the competencies a person needs to decide through an opaque, binding, adaptive intermediary [Note 9]; the nearest predecessors select animation by what a receiver missed (Cavez et al., 2026) or carry animation methods into chatbot design without such an account (Pinhanez, 2017)."
- Replacement: "In Consensus, arXiv, Crossref and web searches run on 3 and 4 December 2026, I found no work that selects the animator's techniques by what a person must do to decide through an intermediary that is opaque, binds both parties and changes its rule. Jiang et al. (2026) select animation techniques by the viewer's perceptual task, and Terry et al. (2023) set out what a person must align on when delegating to an AI; neither joins the two."

**2. Triad sentence** (PAPER §2). The current text claims a construction that exists elsewhere.

- Original: "The triads in the literature I reviewed are user, assistant and developer (Manzini et al., 2024) or customer, proxy and seller; none binds a counterpart together with the person, and the triad here is this paper's construction."
- Replacement: "Economics and recommender research already place an intermediary with interests of its own between a buyer and the sellers it ranks (Abdollahpouri et al., 2020; Hagiu & Jullien, 2011), and marketing calls agent-mediated exchange triadic (Pattabhiramaiah et al., 2026). What these accounts leave out is the person who decides inside the triad, bound together with a counterpart under the operator's rule; that person is this paper's subject."

**3. The deciding sentence** (PAPER §3.3; COURSE "Why Animation Rather Than Text"). It currently rests on a false generalisation.

- Original: "Reading research has no seat for the party who sets the timing; animation is defined by it."
- Replacement: "Reading research knows displays that set their own pace, such as rapid serial presentation and subtitles, but treats the pacer as neutral; animation, read as L. Stark reads it, gives the pacer interests."
- This sentence is offered only if Roger accepts the argument. It is his `[NEEDS]`.

**4. The regressions sentence** (PAPER §3.3 ¶2; COURSE Analysis ¶2). It currently claims an absence the paper's own sources contradict.

- Original: "I found no study of a display that scrolls or reveals on its own clock."
- Replacement: "Studies of displays that reveal text on their own clock measure fixations or speed (Park & Lee, 2024; Zhu et al., 2026); I found none that measures regressions and comprehension in a streamed AI reply."
- If Roger reads Benedetto et al. (2015) or Rayner et al. (2016) and they report regressions and comprehension under RSVP, cite them here and narrow further.

**5. DeVito sentence** (PAPER §2).

- Original: "DeVito (2021) comes closest among prior accounts: users of changing platforms keep re-theorizing how the platform works and decide whether to adapt, limit their use or leave."
- Replacement: "Human factors names the nearest construct: mode awareness, a supervisor's knowledge of 'the current and future status and behavior of the automation' (Sarter & Woods, 1997). DeVito (2021) shows the same tracking on social platforms, where users keep re-theorizing how the platform works and decide whether to adapt, limit their use or leave."

**6. P3a support line** (PAPER §6).

- Original: "*Support:* untested."
- Replacement: "*Support:* against. Editing an agent's plan lowered plan quality on four of six tasks (He et al., 2025), and approval at a final step did not secure scrutiny (Dissanayake et al., 2026)."

**7. P4a support line** (PAPER §6).

- Original: "*Support:* contrast; in the studies Parasuraman and Manzey (2010) review, instructions and prompts to verify did not reduce automation bias, though none announced a change of rule."
- Replacement: "*Support:* contrast. Pilots often missed or did not process announced mode changes (Sarter et al., 2007), and users who were told of a model update tracked the change only if they had learned the old model (Wang & Yin, 2023)."

---

## 6. Findings ranked, most damaging first

1. **The three moves are existing agent-UI patterns under new names, and the paper does not say so.**
   - Where: PAPER §5.2, §8; COURSE "The Model," Conclusion.
   - Quote: "Each part of the model has a precedent" (PAPER §5.2). The precedents named are animation precedents only.
   - Missing: sponsorship and citation labels (§4.2), plan-approve and intent mandates (§4.3; AP2), and G18 / mode annunciation (§4.4).
   - Fix: name the patterns and state the contribution as placement, rationale and triadic extension.
2. **The support column contradicts evidence already in the library.**
   - Where: PAPER §6 (P3a, P4a, P4b, P4c, P2a); COURSE Table 2.
   - P3a "untested," against `he2025plan`, `feng2026cocoa`, `dissanayake2026looks` (all carded).
   - P4a's contrast, against `wang2023watch`, `bansal2019updates`, `bjorklund2006mode`, `mumaw2001analysis`, `amershi2019guidelines` (all carded).
   - SKELETON_v2 had "one null, one untested preference" for P3a; the drafts lost it.
3. **The deciding argument for "animation rather than text" rests on a property the chosen craft lacks, and on a false claim about reading research.**
   - Where: PAPER §3.3; COURSE "Why Animation Rather Than Text."
   - Quotes: "Reading research has no seat for the party who sets the timing; animation is defined by it" and "I found no study of a display that scrolls or reveals on its own clock."
   - Against: PAPER §7.3, the film's animator is "not a third party with interests"; RSVP and subtitles; Park & Lee (2024).
   - The `[NEEDS]` here is load-bearing, more so than the author's note implies.
4. **The placement rule removes the property that makes the stream animation.**
   - Where: PAPER §5.1, Table 1 "Held back: pace, warmth, persona"; §5.2, "takes anticipation's function, not its form as motion."
   - The remedy keeps the craft's functions and drops its medium. Say so explicitly.
5. **"The triad here is this paper's construction" is false.**
   - Where: PAPER §2.
   - Against: Hagiu & Jullien (2011); `abdollahpouri2020multistakeholder`; `wadi2026whom`; `pattabhiramaiah2026agentic` (uncited, though "customer, proxy and seller" refers to it).
6. **Intuitive governance tracking omits mode awareness and update opacity.**
   - Where: PAPER §2, "DeVito (2021) comes closest"; COURSE Foundations, which has no human factors construct for it.
   - For a TIES submission and an HF course this is a visible gap.
7. **The selection rule does not determine the pairings in Table 1.**
   - Where: PAPER §5.1–5.2.
   - Pinhanez's anticipation-at-commit, cited in the action row, is a counter-example. Jiang et al. (2026), the nearest selection scheme, is carded and uncited.
8. **The novelty sentence survives only as a conjunction of the paper's own constructs, without scope or its nearest neighbours.**
   - Where: PAPER §8; COURSE Conclusion (worse: no neighbours).
   - Lachman (1997) still unread.
9. **P2b's measure can pass while the competency fails.**
   - Where: PAPER §6, "agreement across two replies shown together."
   - Agreement needs to be paired with accuracy against the known source.
10. **The proposed study cannot test the triad, and H2/H3 have near-twins.**
    - Where: PAPER §7.4; COURSE Agenda.
    - Near-twins: Zhou et al. (2026); Chen et al. (2026); Zhou, Gallagher & Sterman (2025).
11. **COURSE internal inconsistency.** Table 2's P3b has no producing move in COURSE Table 1, whose action row lacks "the key's note travels to the counterpart."
12. **Carded, relevant, uncited.** These were each hand-checked "index" and bear on claims the drafts make, yet neither draft cites them:
    - `gallegos2026labeling`
    - `eisend2020meta`
    - `gnewuch2022opposing`
    - `grella2026signal`
    - `jiang2026design`
    - `novick2011communicative`
    - `subramonyam2024bridging`
    - `abdollahpouri2020multistakeholder`
    - `pattabhiramaiah2026agentic`
    - `wadi2026whom`
    - `amershi2019guidelines`
13. **Small card inconsistency to fix before citing Amershi.** The `amershi2019guidelines` hand-check says "(G17, G18)", while the card's locus 23a gives the "Limit disruptive changes" wording as G14. Cite G14 and G18.

---

## 7. Closing

**Biggest genuine strength.** The placement rule's split between craft spent on the decision and craft spent on manner is a clean, testable idea. The agent-UI literature lacks it. That literature adds labels, plans and notices without asking whether each one informs the decision or only dresses the system. P5a/P5b, with Pak et al.'s signal-detection measures, turn that split into an experiment no one I found has run.

The triadic extension is genuinely open: P3b (the counterpart recovers the person's intent) and P6 (gains larger when the intermediary binds a counterpart). The machine-side literature (Wadi & Ma; Allouah et al.) and the protocol (AP2) make it timely rather than speculative.

**What only the author can supply.** Roger's own statement of *why* this is an animation problem and not a persuasion-design or workflow-sequencing problem. That is the `[NEEDS]` in §3.3. The evidence above leaves two honest positions:
1. the animation craft is a *source of functions* for a problem defined by interest; or
2. the animator's seat (someone who sets frames so a viewer reads them a certain way) is itself the construct, in which case Stark, not Lasseter, carries the thesis and the craft section shrinks.

Only Roger can say which he means. The novelty claim and the contribution statement follow from that choice. Lachman (1997) should be read before he makes it.

---

## Appendix: searches run for this review (4 December 2026)

No API keys and no contact details were sent.

**Consensus** (no filters; page sizes as given):
1. "disclosure labels for sponsored or paid recommendations by LLM shopping agents and conversational recommender systems effects on user choice" (30)
2. "user intervention, editable plans and confirmation before irreversible actions in LLM web agents human oversight interface" (30)
3. "notifying users of AI model updates and behavior changes, mental model and trust, human-AI interaction" (30)
4. "streaming token-by-token output of LLM chat responses effects on users reading, trust and comprehension" (25)
5. "users specifying intent, goals and constraints for autonomous AI agents: delegation interfaces and specification alignment" (25)
6. "mode awareness and automation surprises: operators detecting changes in automation behavior, human factors" (20)
7. "timing of AI advice presentation before or after human judgment affects reliance and decision accuracy in AI-assisted decision making" (15)

None returned a work that selects animation techniques by decision competencies.

**Crossref** (`query.bibliographic`, 2–3 rows), confirming records for:
- Buçinca et al. 2021; Bansal et al. 2021; Lai & Tan 2019
- Hagiu & Jullien 2007/2011; Epstein et al. 2023; Wittenberg et al. 2024
- Liao & Wortman Vaughan 2024; Allen, Guinn & Horvitz 1999; Sarter & Woods 1995
- Weisz et al. 2024 (*Design principles for generative AI applications*, CHI, 10.1145/3613904.3642466)
- Benedetto et al. 2015; Rayner et al. 2016; Zhou, Gallagher & Sterman 2025
- Iqbal & Bailey 2010; Adamczyk & Bailey 2004; Mathur et al. 2019; d'Ydewalle & De Bruycker 2007

Lachman (1997) under "Mapping character animation onto computer interfaces": no matching record. Several requests returned empty responses and were retried.

**Web search** (3 queries):
- agentic checkout confirmation;
- generative-AI design-pattern guidance (citations, plan previews);
- motion guidelines for AI interfaces;
- plus one on AP2 mandates.

**Pages fetched and read:**
- ux.redhat.com/ai-guidelines/animation
- Google Cloud blog, "Announcing Agent Payments Protocol (AP2)," 16 September 2025

Stripe and BigCommerce agentic-checkout pages, and SAP Fiori AI pages, were seen only as search summaries (*unverified — check*).

**Library read this session:**
- `BRIEF.md`, `COURSE_v2.md`, `PAPER_v2.md`, `SKELETON_v2.md`, `CHANGES_v2.md` in full; `library/GAP_CHECK_3.md` in full.
- Cards, in full: `feng2026cocoa`.
- Cards, "uses", loci or hand-check sections: `he2025plan`, `dissanayake2026looks`, `wang2023watch`, `horvitz1999principles`, `wadi2026whom`, `wu2026ads`, `eisend2020meta`, `gallegos2026labeling`, `gnewuch2022opposing`, `vasconcelos2023explanations`, `pattabhiramaiah2026agentic`, `amershi2019guidelines`, `bansal2019updates`, `subramonyam2024bridging`, `grella2026signal`, `jiang2026design`, `novick2011communicative`, `abdollahpouri2020multistakeholder`, `bjorklund2006mode`, `mumaw2001analysis`, `bucinca2020proxy`, `siskind2024would`, `kim2026discoverllm`.

**Not covered:**
- OpenAlex, Semantic Scholar and DBLP (not attempted; GAP_CHECK_3 records 429s and a bot check).
- Scholar Gateway (not attempted).
- Full texts of every work marked *record, abstract* or *record only*.
