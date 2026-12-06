<!--
PAPER_v2 (Theoretical Issues in Ergonomics Science), drafted by Claude (Opus 5.5) on 2026-12-04 from
SKELETON_v2.md, together with COURSE_v2.md (R12, R20). Same claims and citations as COURSE_v2; this version adds
the abstract, the relevance statement, a note on sources, the craft and the three rows at full depth, and the
propositions with fail conditions.
- Roger's sentences appear unmarked and verbatim; edits are marked ~~old~~ **[C: new]** (CHANGES_v2.md, part A).
- Every passage Claude wrote sits between [DRAFTED] and [/DRAFTED]; [NEEDS: …] marks what only Roger can write.
- Flags are [Note n], written out at the end.
- Venue (venue/TIES.md): ≤ 10,000 words including references, tables and captions; a "Relevance to human
  factors / ergonomics theory" statement after the abstract; double-anonymous review; British spelling and single
  quotation marks at copyedit. American spelling is kept in this working draft.
-->

# Animate the Decision, Not the Character: Decision Experience Design for Opaque, Co-optive, Triadic Environments

[NEEDS: anonymised title page for double-anonymous review; author details on a separate page.]

## Abstract

[DRAFTED] People increasingly decide through AI intermediaries that search, rank and commit on their behalf. Such an intermediary is opaque, co-optive and triadic: it hides the rule that produces its determinations, it turns every input into evidence that two parties read, and it serves an operator who changes the rule for reasons of its own. This paper argues that deciding through such an intermediary is predominantly an animation problem rather than a text problem. A streamed reply can be read as text in need of reading aids, but reading research and attention research do not separate the two readings; what separates them is that the pace, order and staging of the reply are frames set by a party with interests. From algorithmacy, a proposed competency for coordinating through an interested algorithmic third party, the paper takes three competencies—idempotent interpretation, intent specification and intuitive governance tracking—and uses them to select techniques from the animator's craft: staging with labelled sources, key poses with provisional in-betweens, and anticipated change between decisions. A placement rule puts these techniques on the decision and keeps them off the system's manner. The model is stated as twelve propositions with fail conditions, set against evidence that cuts against it, and tied to a proposed eye-tracking study of supervising a streamed AI reply. [/DRAFTED]

**Keywords:** decision experience design; animation; algorithmacy; human–AI interaction; automation bias; calibration

## Relevance to Human Factors/Ergonomics Theory

[DRAFTED] The paper brings a body of craft knowledge—the animator's methods for making a viewer understand a change—into human factors theory through an account of the receiver, as May, Dean and Barnard (2003) argued such transfer requires. It extends theory on automation complacency and bias (Parasuraman & Manzey, 2010) to intermediaries that serve a third party, and it offers propositions at the first two levels of predictive power that Poornikoo and Øvergård (2024) set out for evaluating human factors models. [/DRAFTED]

## 1. Introduction

Online retailers and their customers used to agree on the goal. If a shopper wanted a raincoat, the retailer built a simple, low-friction website to sell them that raincoat. Designer and buyer both knew the end goal before the interaction started. [Note 1]

That agreement breaks down when people solve problems using conversational agents like Claude or Grok. Suppose it is pouring outside and a commuter needs to figure out how to get to work dry. They might start out searching for raincoats, talk through the commute with an agent, and realize halfway through that an umbrella is what they actually need. If they land on a retail site engineered to push raincoat conversions, digital nudging tools (Weinmann, Schneider, & vom Brocke, 2016) collide with a shifting goal, and neither the site nor the user gets what they wanted. [Note 2]

[DRAFTED] The commuter's goal did not reverse; it formed. "Get to work dry" was the goal from the start, and the raincoat was a first guess at a means. Lee and Ariely (2006) found that shoppers often enter a store with abstract goals and make them concrete during the trip, and that once a goal is set, "consumers largely adhere to the goals they have set" (p. 61). The agent changes where that forming happens. Suppose the agent also does the shopping: it searches retailers, ranks their offers by rules that weigh what each retailer pays and what the agent's operator prefers, and places the order. It then binds both parties—the commuter's money and the retailer's terms—under a rule neither of them wrote. People notice such interests when they show: in Farmer and Harding's (2026) studies, a visible profit motive lowered what customers would pay on an AI sales agent's advice. [/DRAFTED]

The metrics that built modern web design—conversion rates, page stickiness, and dark patterns—fail when the destination is moving. Choice architecture ~~proves~~ **[C: shows]** that how options are presented systematically shapes what people decide (Johnson et al., 2012). But the design problem today is not how to push someone toward a fixed finish line. Decision Experience Design (DXD) is the practice of building interfaces that help a user figure out what decision to make when the finish line is still being worked out.

Current chat and AI interfaces fall well short of supporting this work. Although models and interfaces change rapidly, three baseline conditions of the problem remain constant:

First, the user is a human being: biological, cognitive, and emotional. A separate body of research examines machine-to-machine agent experience; we bracket that literature here to focus on the human decider.

Second, the user environment is a platform that is opaque, co-optive, and triadic. Platforms coordinate activity by co-opting external actors, assets, and behaviors into organizational processes via algorithmic management (Stark & Vanden Broeck, 2024), while operating with an opacity rooted in corporate secrecy, technical specialization, and the scale of machine learning itself (Burrell, 2016). Demanding transparency does little to help the user decide, because peering inside a black box is not the same as understanding how a system exercises power across a relational environment (Ananny & Crawford, 2018). [Note 3]

Third, the design move required is an aesthetic shift: recognizing that when we engage large language models, we are engaging animations. Building on Teri Silvio's (2019) theory of animation as the projection of human agency and persona onto non-human objects, Luke Stark (2024) ~~demonstrates~~ **[C: argues]** that LLM chatbots function as animated characters that rely on stereotypes, obscure human labor, and manipulate emotion. [Note 4]

[DRAFTED] This paper argues that deciding through such an intermediary is predominantly an animation problem rather than a text problem. [NEEDS: Roger's own statement of the thesis.] Section 2 sets out the environment and the person through algorithmacy. Section 3 compares the stream read as text with the stream read as animation and argues for the second. Section 4 sets out what animators know and what interface designers tested when they borrowed it. Section 5 states the model: a selection rule, a placement rule and three design moves. Section 6 states the propositions, Section 7 sets the model against the evidence that cuts against it and proposes a first test, and Section 8 concludes. [/DRAFTED]

### 1.1 Sources

[DRAFTED] The paper is conceptual. I built it from 238 sources each read in full where a copy could be obtained, with every quotation and number checked against the source text by a second reader and by me (the library and its checks are available from the author). The craft is read through Lasseter (1987), McLaren as transcribed by Joubert-Laurencin (2014), Frank (2019) and the interface papers that borrowed from animation; Thomas and Johnston's book, the source most of these papers cite, was not read, and I cite it only as others quote it. [Note 5] [/DRAFTED]

## 2. The Environment and the Person

[DRAFTED] Algorithmacy belongs to a sequence. Oracy is the sensibility to navigate a direct dyad through speaking and hearing; literacy, the sensibility to read and write the texts that moderate a dyad; and algorithmacy, the sensibility to navigate an irreducible triad, in which an algorithm creates "an in-principle opaque, dynamic, mediated triad" (Hunt, 2026c). Hunt (2026c) puts the in-principle claim plainly: "I can tell you everything about the algorithm and you would not be any better off, while people who know nothing about it successfully navigate it." [Note 6]

The three conditions name properties of the setting, and each is easy to see once the agent does the commuter's shopping. The setting is **opaque**: the rule that produces a determination is hidden from the people it binds. It is **co-optive**: the platform enlists outside actors and their inputs into its own processes (Stark & Vanden Broeck, 2024), so every input is evidence that two parties read. [Note 12] It is **triadic**: the two parties and the intermediary form one unit, and the third seat—the operator—sets the rule and changes it for reasons of its own. The triads in the literature I reviewed are user, assistant and developer (Manzini et al., 2024) or customer, proxy and seller; none binds a counterpart together with the person, and the triad here is this paper's construction.

Each condition withholds something, and each competency names the work the person does in its place. The opaque setting withholds the source of a determination: one output, several possible causes. The competency it asks for is **idempotent interpretation**—reaching, from an output that looks the same whatever produced it, a reading of which party produced it (the counterpart, the rule or one's own input) that a second look, or a regenerated reply, would not change. In computing, an operation is idempotent when doing it twice gives the result of doing it once; the term describes the reading the person needs, not the output. The co-optive setting withholds a private act. The competency it asks for is **intent specification**—fixing what one means so that those one is coordinated with can trace a result back to it. Hunt (2026c) separates it from prompting: a prompt addresses the system alone, while a specification is read by two audiences at once. The label has other owners—Leveson (2000) uses "intent specifications" for a kind of software specification, and Vaithilingam et al. (2025) for a store of a user's intent kept by an AI system—but here it names a person's competency. The triadic setting withholds a rule that holds still. The competency it asks for is **intuitive governance tracking**—sensing that the rules governing a coordination are changing while they change, from the feel of results rather than from announcements. DeVito (2021) comes closest among prior accounts: users of changing platforms keep re-theorizing how the platform works and decide whether to adapt, limit their use or leave. Her users face a platform and an audience; no counterpart shares the binding determination with them.

One response to these withholdings is to teach people to read the system. Hunt (2026b) rejects that response for DXD: its expertise "centers instead on structural interventions that reshape the coordination environment." If knowing everything about the algorithm leaves a person no better off, explanation cannot be the design move. The design move is to take the work into the interface, and the question is what that interface should look like. [/DRAFTED]

## 3. The Interface as Animation

### 3.1 The Stream as Text

[DRAFTED] One answer starts from text. An earlier proposal of mine compared the streamed reply to *scriptura continua*, Latin written without spaces between words, and asked what structural element could do for AI output what word spacing did for reading (Hunt, 2026d; Saenger, 1997). [Note 7] Reading research supports the premise that the display, and not only the words, shapes understanding. Schotter, Tran and Rayner (2014) held sentences constant and masked each word with x's once the reader's eyes left it. Readers almost stopped looking back, and they answered comprehension questions less accurately than in normal reading; "the inability to regress affected comprehension negatively" (p. 1218). Streamed chatbot text changes how people look at it. Park and Lee (2024) had 36 adults read replies that appeared in four ways and found more fixations and larger saccades when the reply grew from the bottom of the screen than when it appeared at once (Tables 11–13). [Note 8] Cho and Lim (2026) found that where a chatbot places its sources decides when people see them: a card list above the answer drew a first look after 0.96 s on average, bare links after 15.65 s, while trust ratings did not differ between layouts. [/DRAFTED]

### 3.2 The Stream as Animation

[DRAFTED] The same reply can be read as animation. L. Stark (2024) argues that ChatGPT and similar chatbots "can be best understood as animated characters" (p. 1663), and Maeda and L. Stark (2025) add that "animation disguises—or at least distracts from—this fact" (p. 1663) of the labor behind the character. In a streamed reply the frames are literal, and someone sets them. Wu and Masson (2026) call the word-by-word reveal "a happy accident resulting from the underlying technology" and such reveals "glorified progress bars" (pp. 1–2). Yet the frames are already being tuned, and for how the system seems. In Bhat's (2025) study, a reply typed out in real time raised ratings of the AI's competence, warmth and trustworthiness, while "no significant differences were found in perceived effectiveness" (p. 846). Tan et al. (2026) varied response latency: participants rated slower replies as more thoughtful, while their "log-based interaction behaviors were robust to latency" (p. 2). They conclude that latency is "a tunable design variable with ethical implications" (p. 1). García García et al. (2021) showed animated processing cues on identical output and found that people rated the animated system's performance higher, with no persona in the cue at all. [/DRAFTED]

### 3.3 Why Animation Rather Than Text

[DRAFTED] The two readings agree on what happens to the eye: the display shapes looking and understanding. They differ on who sets the display, and that difference decides the argument. In the text reading, the stream is writing with poor spacing, and the remedy belongs to the reader or to a neutral typographer. In the animation reading, the pace, the typing-out, the "thinking" indicator and the order in which parts appear are frames chosen by a party with interests of its own. Those choices already move ratings without moving behavior (Bhat, 2025; Tan et al., 2026), and a processing cue with no persona raises judged performance on identical output (García García et al., 2021). Reading research has no seat for the party who sets the timing; animation is defined by it. [NEEDS: Roger to confirm this is his argument and state it in his own sentences.]

Two further arguments do less work than they first seem to. The first is that the unit of a decision is an event, not a word. Event segmentation theory holds that people perceive a boundary where their predictions about what comes next briefly fail, and that boundaries regulate attention and memory (Zacks et al., 2007). That holds in both readings: Zacks et al. apply one segmentation account to film and to narrative text, and report similar results for stories presented "as texts and as films" (p. 282). The event is the right unit for design whichever reading one takes. The second is that what fails in a stream is looking back. Schotter et al. (2014) show that removing what was read costs comprehension, but their mask was triggered by the reader's own eyes; I found no study of a display that scrolls or reveals on its own clock. That a stream constrains regressions is an analogy, and the study proposed in Section 7.4 is built to test it.

Attention research sets a further limit. Guided Search 6.0 describes attention as directed by a priority map fed by five sources, one of which, bottom-up salience, is driven by the stimulus rather than the viewer's goal and is "a very powerful but short-lived form of guidance" (Wolfe, 2021, p. 1069); Wolfe treats it as obvious that people are not stuck on "some salient pop-up ad on the webpage" (p. 1074). A moving display can draw a look; the claim that it holds the viewer needs other evidence. What the animation reading adds is not a stronger perceptual effect but an agent: someone chooses where the boundaries fall and what moves. [/DRAFTED]

## 4. What Animators Know

[DRAFTED] Animators set frames so that a viewer understands an action without seeing how it was made. Lasseter (1987) reports that the effect an object gives depends "entirely on the spacing of the poses and not on the poses themselves" (p. 37), and quotes Thomas and Johnston's demonstration that the same two drawings of a head read as a blow, a twitch, a crisp order or an appraisal depending on how many drawings lie between them. McLaren put the point in a phrase animators adopted as a motto: animation is "the art of movements-that-are drawn," and what happens between frames matters more than what is on them (McLaren, 1957, as transcribed in Joubert-Laurencin, 2014, pp. 95–96). The work between the frames was also divided among many hands. Studio production split the "extremes," the key poses, from the in-betweens drawn by assistants (Frank, 2019, p. 3), and the drawings were "manipulated by so many hands … that they are propulsed into being more by the communal machinery … than by any single human being" (Jean Charlot, quoted in Frank, 2019, p. 85).

Three of the craft's methods matter here. Staging is "the presentation of an idea so it is completely and unmistakably clear," with one idea seen at a time (Lasseter, 1987, p. 38). In pose-to-pose animation the animator "plans his actions, figures out just what drawings will be needed to animate the business, makes the drawings concentrating on the poses, relates them to each other in size and action, and then draws the inbetweens" (p. 40); when the computer became the in-betweener, it could make a value "shoot in the wrong direction just before (or just after) the large change in value" (p. 41), and keyframe animation could not be approached "exactly as one would pose-to-pose hand drawn animation" (p. 40). Anticipation leads the audience "to expect it before it actually occurs" (p. 38), and a change made during a major movement goes unnoticed: "The change must come before, or after, the move" (p. 42).

Interface designers carried these methods into screens, with mixed results. Chang and Ungar (1993) began from the observation that when a screen jumps, the causal connection between its old and new state "is not immediately clear" (p. 45), and argued that animation offloads "some of the cognitive burden of interpreting the change to the perceptual system" (p. 46). Thomas and Calder (2001) noted that for changes a user did not make directly, "it may not be obvious just what has changed or how the change came about" (p. 209). Gonzalez (1996) supplies the one test against decisions: transitions changing "only one element in each display frame" produced more accurate decisions than abrupt ones, F(1, 78) = 5.84, p < .05 (pp. 29, 32); her tasks had one correct answer and one user. The other experiments are less encouraging. Thomas and Calder found "no significant difference in execution time between the four feedback conditions" (p. 215), and participants rated the animation "fun to use" without agreeing that it improved productivity (p. 219). Dragicevic et al. (2011), after testing slow in and slow out on object tracking, warned that interface work has been dominated by principles from general animation "that may not necessarily transfer to interaction design" (p. 2017). May and Gamble (2014) tested a film-editing rule, collocation, on map interfaces and found it helped on intermediate steps of a task.

Robotics borrowed the craft for a different end: to make a machine readable and appealing. Schulz, Torresen and Herstad (2019) reviewed robot studies that used animation techniques and noted that the principles "were not verified scientifically" (p. 12:2). Takayama, Dooley and Ju (2011) found that a robot's forethought "was not found to be a significant predictor of keyword match" in viewers' descriptions of its activity, yet viewers were surer of their readings, 5.69 against 5.20 on a 1–7 scale (p. 74). Szafir, Mutlu and Fong (2014) found that anticipation, which lengthened each flight of an assistive flyer, "significantly lowered composite scores for several primitives" (pp. 361–362), though participants preferred the robot that flew with the manipulations (p. 363). Dragan, Holladay and Srinivasa (2014) modeled motion meant to deceive, in which the observer "will not only be wrong, but will be confidently wrong" (p. 4). The craft helps a viewer see a change; whether it helps a decider is a separate question, and on the robot evidence anticipation spent on the character can raise confidence without raising accuracy. [/DRAFTED]

## 5. The Model

### 5.1 Two Rules

[DRAFTED] The animation reading gives a designer a craft, and algorithmacy says which parts of it to use. May, Dean and Barnard (2003) argued that a craft reaches interface design "economically" only through "an intermediate psychological account" of what it does to the receiver (p. 332). Here the account of the receiver is algorithmacy, and it is proposed, not validated.

The **selection rule** carries a technique into a decision interface only if, at home, it does work the viewer would otherwise do—reading a change, expecting the next action, seeing the one idea that matters—and, in the interface, it does the work of one of the three competencies. Squash and stretch, appeal and the exaggeration of a persona fail the rule, because their home work is to give a character life. A technique chosen by rule must still be legible: in Cavez et al.'s (2026) system, which selected animations by what a child's story had missed, adults decoded the selected animations with 49.6% accuracy against 20% chance (p. 15).

The **placement rule** puts the technique on the decision—its sources, its commitments, its changes of rule—and not on the system's manner: its pace, warmth or apparent thought. The rule is stated over manner rather than character because manner without a persona still moves judgment (Bhat, 2025; García García et al., 2021). The animation frame also says what a designer must not do. "The appeal and charisma of the animated character itself often pushes the actual living labor of their animators into the background or offstage" (L. Stark, 2024, p. 1666), and Maeda and L. Stark (2025) hold that "technical guardrails are needed to prevent excessive animation in high-risk contexts" (p. 1670). A paper that tells designers to animate better has to answer them; selection and placement are the answer offered here. [/DRAFTED]

### 5.2 Three Moves

[DRAFTED] **Perception: stage the determination and label whose it is.** Lasseter's demonstration is the perceptual form of the problem: a film viewer sees the in-betweens, while the user of an agent sees only the extremes—what was asked and what came back—and the same two extremes fit different meanings. The interface stages each determination on its own and labels whose instruction or interest produced it. In the commuter's case the agent shows the umbrella offer alone and marks it either as matching the limits the commuter set or as placed because the retailer paid. The label says who moved and leaves the model unexplained, which is what makes the reading idempotent: asked again, the agent returns the same offer with the same mark, or a different offer with a different mark, and either way the commuter knows which seat changed. Earlier determinations stay on screen, because removing what was read costs understanding (Schotter et al., 2014). A label must also be true and say something usable. Lewis et al. (2026) warn that observers of a robot that was calibrating "might interpret its motion as a shrug of apathy" (p. 8), and a correct-looking citation can be produced after the answer rather than before it (Wallat et al., 2025).

**Action: the person sets the keys.** The person is not only a viewer. L. Stark (2024) counts among a chatbot's animators "the individual human user interacting with the system" (p. 1667), so the animator is a seat several parties fill: the operator, the retailers whose offers and payments shape what the agent says, and the commuter all animate the agent. A person who fixes a few commitments and leaves an agent to generate what lies between them stands where Lasseter's animator stood. The move has three parts. Content the agent generates between keys is provisional, tied to the last key the way Thomas and Calder's (2001) telltale shows an object where it will go "if the change is committed, but with a telltale corner stretched back to its original position" (p. 210), until the person commits or cancels. Where the in-betweens drift, the person adds a key; commitments may also follow a first provisional output, since goals form during a choice (Lee & Ariely, 2006). And the key's note travels with the commitment: the commuter's "before nine" reaches the retailer with the order. Two precedents built parts of this for one user. Zhang and Davis (2026) let writers "specify different types of narrative constraints at selected moments in a story, then use AI to generate intervening prose" (p. 1), and Pinhanez (2017) applied anticipation to "an important action such as charging a credit card," giving "one more chance for the user to change her mind" (p. 31). The model adds the counterpart.

**Cognition: change the rule between moves.** The interface cues a change of rule before it lands, as an explicit statement that shows what changed on a case where old and new differ, and lands it between decisions, never inside one. In the commuter's case the agent says, before it starts ranking paid placements differently, that the ranking is about to change, and it never changes the rule in the middle of a purchase. The move takes anticipation's function, not its form as motion, because the robot evidence shows motion cues raising confidence without accuracy (Takayama et al., 2011). It also has a condition. Kahneman and Klein (2009) hold that "two conditions must be satisfied for skilled intuition to develop: an environment of sufficiently high validity and adequate opportunity to practice the skill" (p. 520), with feedback that is "rapid and unequivocal" (p. 524), and they warn that "high subjective confidence is not a good indication of validity" (p. 522). An intermediary whose rule drifts without notice lowers the validity of the cues a person learns from; a cue that is reliable and placed between decisions is the condition under which tracking can be intuitive at all. Chang and Ungar (1993) proposed anticipation for collaborative software, where "remote users often will initiate actions" (p. 54); here the remote party is the operator, and the action is a change of rule. [/DRAFTED]

**Table 1.** The animator's model of DXD. [DRAFTED]

| | Perception | Action | Cognition |
|---|---|---|---|
| Setting | opaque | co-optive | triadic |
| What it withholds | the source of a determination | a private act | a rule that holds still |
| Competency | idempotent interpretation | intent specification | intuitive governance tracking |
| Craft at home | staging; one idea at a time | pose-to-pose; keys and in-betweens | anticipation; change before or after the move |
| Design move | stage each determination; label whose instruction or interest produced it; keep earlier ones on screen | the person sets keys; in-betweens provisional until commit; the key's note travels to the counterpart | cue the rule change and show what changed; land it between decisions |
| Held back | pace, warmth, persona | straight-ahead generation for commitments | the surprise gag; visible "thinking" |

[/DRAFTED]

[DRAFTED] Each move passes the test Hunt (2026b) set for DXD: the perception move labels who moved and leaves the model unexplained, the action move gives the person a channel and a way to refuse, and the cognition move changes when and how the rule changes rather than asking the person to read change logs. Each part of the model has a precedent. Pinhanez (2017) drew chatbot design methods from puppetry and animation, Zhang and Davis (2026) put keyframes and model-generated in-betweens into a writing tool, Kurian (2025) chose Disney techniques through what children can perceive at each stage of development, and Cavez et al. (2026) selected animations by what a receiver had missed. [/DRAFTED]

## 6. Propositions

[DRAFTED] The propositions predict direction, not size, at the first two of Poornikoo and Øvergård's (2024) levels. Each names the result that would refute it. P2 to P5 are split so that each part can fail alone. [/DRAFTED]

[DRAFTED]
**P1 (selection).** Techniques that pass the selection rule improve decision quality more than animation principles applied wholesale. *Fails if* decision quality does not differ. *Measure:* decision quality against a criterion set in advance; liking measured, not held equal; a legibility check of each technique. *Support:* untested.

**P2a (disclosing label).** A label disclosing whose instruction or interest placed an item improves attribution and decisions more than a bare seat label or an explanation of the model; a false label is believed. *Fails if* the disclosing label does no better than the bare one. *Measure:* attribution accuracy against the known source; decision outcome; a false-label arm. *Support:* narrowed. Disclosing an operator's persuasive instruction roughly halved persuasion, while an AI-identity label did nothing measurable (Rauchfleisch & Jungherr, 2026); generic disclaimers did not change the stated choice to verify, and trusted-source citations lowered it (Knor et al., 2026).

**P2b (stable attribution).** Staged, labelled determinations give attributions that agree across regenerated replies. *Fails if* agreement is no higher than with unstaged output. *Measure:* agreement across two replies shown together. *Support:* untested; unaided attribution is poor and overconfident (Zindulka et al., 2026).

**P3a (key poses).** Fixed commitments with provisional in-betweens raise decision quality. *Fails if* quality does not rise, or scrutiny of the generated content falls. *Measure:* decision quality; time and actions spent checking. *Support:* untested.

**P3b (traceable intent).** With the key's note carried to the counterpart, the counterpart can trace a result to the person's intent. *Fails if* the counterpart cannot state the intent behind the order. *Measure:* the counterpart's statement of intent, scored against the person's keys. *Support:* untested.

**P4a (cued change).** An explicit cue before a rule change raises detection of the change over a silent change. *Fails if* detection does not rise. *Measure:* detection, scored against what a calibrated supervisor would check. *Support:* contrast; in the studies Parasuraman and Manzey (2010) review, instructions and prompts to verify did not reduce automation bias, though none announced a change of rule.

**P4b (between moves).** Changes landed between decisions are detected more often than changes landed inside one. *Fails if* there is no difference. *Measure:* detection rate. *Support:* untested; information just before an event boundary can be recalled less well afterwards (Zacks et al., 2007), which may work against comparing old and new rules.

**P4c (calibration).** Cued changes give confidence better matched to accuracy. *Fails if* calibration does not improve. *Measure:* the match between confidence and accuracy. *Support:* untested; confidence can rise after wrong reliance (Bo et al., 2025).

**P5a (manner).** Craft spent on manner raises ratings and reliance without raising discrimination between right and wrong output. *Fails if* discrimination rises with manner. *Measure:* ratings; reliance; signal-detection sensitivity and bias. *Support:* mixed (Section 7.1).

**P5b (decision craft).** Craft spent on the decision raises discrimination between right and wrong output. *Fails if* sensitivity does not rise. *Measure:* sensitivity; error detection. *Support:* untested.

**P6 (boundary).** The gains in P2 to P4 are larger when the intermediary binds a counterpart than when it advises one person. *Fails if* the gains are equal or smaller. *Measure:* P2–P4 outcomes, dyad against triad. *Support:* untested; all the evidence above is dyadic.

**P7 (designers).** Designers given the three competencies place techniques on the decision more often than designers given a list of principles. *Fails if* placement does not differ. *Measure:* coded placement in design briefs. *Support:* untested.
[/DRAFTED]

## 7. Discussion

### 7.1 What Cuts Against the Model

[DRAFTED] Four bodies of evidence cut against the model, and each changes a claim. First, manner without a persona still moves judgments (Bhat, 2025; García García et al., 2021), which is why the placement rule is stated over manner.

Second, P5a has direct contrasts. Pak, Rovira and McLaughlin (2025) varied only politeness markers in a chatbot's answers; participants using the polite version showed "modestly higher sensitivity in detecting hallucinations and a more conservative response bias" (p. 2). Zhang and Abdullah (2026) report a small positive correlation between perceived anthropomorphism and expert-benchmarked decision quality (r = .18 to .24), a correlation and not an effect of a manipulated persona. Other studies found that persona, apology and anthropomorphic cues raised ratings but not reliance or accuracy, and several manipulations were not perceived (Gomez et al., 2024; Konopka & Wiesche, 2026; Krämer et al., 2025). The dissociation is a bet.

Third, a label can reassure rather than inform (Knor et al., 2026), source layout can move attention without moving trust (Cho & Lim, 2026), and the labeller is often the interested party (Manzini et al., 2024). Disclosure also costs the discloser: people who disclosed using AI were trusted less (Schilke & Reimann, 2025). The perception move works only if labels are accurate, and the accountability for that accuracy lies with the operator.

Fourth, the evidence is dyadic, and the triad that motivates the paper is untested (P6). Takayama et al.'s (2011) confidence result is the only direct evidence that anticipation raises confidence without accuracy, and it concerns a robot, not an interface. [/DRAFTED]

### 7.2 The Surprise Gag

[DRAFTED] The craft can deceive. Chang and Ungar (1993) warned that anticipation can suggest one action and deliver another (p. 53); Tan et al. (2026) write that manipulating response speed "sits uneasily between positive friction and potential deception" (§5.5); and Dragan, Holladay and Srinivasa (2014) built robot motion that "tricks the observer into believing that the robot is not moving towards its actual goal" (p. 1). The placement rule is this paper's answer: a label that says whose interest placed an item, a preview that can be cancelled and a cue that a rule will change are statements about the coordination that can be true or false, while a thinking indicator and a warm voice are statements about a character. The rule does not make the craft safe. [/DRAFTED]

### 7.3 Where the Analogy Breaks

[DRAFTED] An animated film binds no one: nothing a viewer does is evaluated, and no viewer's choice binds another. Its "animator" is many hands (Frank, 2019), not a third party with interests, so the triad belongs to the interface, not to the cartoon. A cartoon is passive and an interface interactive (Chang & Ungar, 1993), and an agent draws its in-betweens live, while a film is finished before anyone sees it; Lasseter's computer in-betweener, which overshoots between keys, is the nearest case in the craft, and puppetry, which animates live, may be closer still (Lewis et al., 2026). Perception also limits what showing more can do. Hoerl (2015) argues that the motion seen in film at normal speed is real and that its vanishing when the projector slows "does nothing to show that the appearance of it at normal speed must be illusory" (p. 690). Inspecting one output of an intermediary, as one would inspect a frame, hides what the decision needs; who moved, and whether the rule moved, are properties of the sequence. [/DRAFTED]

### 7.4 A First Test

[DRAFTED] The model's first test comes from my course proposal (Hunt, 2026d), which proposed "perceptual boundaries within AI-generated streams at points where users need to make decisions, or *decision spaces*." In the model, a decision space is the staging move: a boundary placed at a decision unit by whoever sets the timing. Participants supervise a streamed AI response with planted errors under four conditions: a continuous stream; a stream broken at arbitrary points; a stream broken at decision units, with an equal number of breaks; and a manner condition with a typing indicator and slower pace but no decision content. The proposal's hypothesis is that "breaks at decision units will cause fixations and regressions to those points" (H1). The model adds that breaks at decision units raise error detection more than arbitrary breaks (H2, P5b), that the manner condition raises ratings and confidence but not detection (H3, P5a), and that calibration is best with breaks at decision units (H4, P4c). Three checks follow from Sections 3 and 7.1: a segmentation pre-test that the planted units are perceived as units (Zacks et al., 2007); a recall measure beside every gaze measure, because participants who sampled every source still followed wrong advice (Parasuraman & Manzey, 2010); and earlier content kept on screen in every condition (Schotter et al., 2014). The proposal named its own fail condition: "If arbitrary breaks yield similar improvements, the benefit may be attributed to something rather than segmentation." If the manner condition raises detection, P5a fails. [/DRAFTED]

### 7.5 Limits

[DRAFTED] No study has tested the model, no instrument yet measures algorithmacy, and the craft is read through Lasseter (1987), Frank (2019) and the interface papers rather than through the animators' own handbooks. The paper brackets agent experience and works one case. The propositions concern single decisions; how the moves interact over a long relationship with an operator, as people learn its habits, is outside them. [/DRAFTED]

## 8. Conclusion

[DRAFTED] The commuter ends with an umbrella and a purchase, and between them is an agent that ranked, chose and committed for the commuter and for the retailer. Read as text, the agent's reply needs better spacing. Read as animation, it is a sequence of frames whose timing a party with interests has set, and the animator's craft says how to work with such frames: stage one determination at a time and say whose it is, let the person set the keys, and change the rule between moves. None of these moves asks the commuter to read the algorithm. I found no work that selects professional animation techniques through the competencies a person needs to decide through an opaque, binding, adaptive intermediary [Note 9]; the nearest predecessors select animation by what a receiver missed (Cavez et al., 2026) or carry animation methods into chatbot design without such an account (Pinhanez, 2017). [/DRAFTED]

## Declaration of Interest and AI Use

[DRAFTED] The author reports no conflicts of interest. [NEEDS: confirm.] The author used Claude (Anthropic; Claude Code, models Fable 5.2 and Opus 5.5, November–December 2026) to search for and retrieve sources, to write notes on them, to check citations, quotations and numbers against the source texts, and to draft passages of this paper. [NEEDS: check against the TIES and Taylor & Francis AI policy, venue/TIES.md §7.] [/DRAFTED] [Note 10]

## Notes for the Author

[DRAFTED]
1. FLAG (S10 §2, CHANGES_v2 C1): unformed goals predate agents (Lee & Ariely, 2006); the drafted paragraph reframes the case as goal formation (R16).
2. FLAG (C2): Weinmann et al. for a site engineered to push conversions; nudging literature separates sales recommenders and dark patterns from nudging.
3. FLAG F7–F10 (C3).
4. FLAG F2–F3 (A2, C4).
5. VERIFY: "238 sources" is the library count on 4 Dec 2026; the paper cites fewer. Reword to what the reviewer needs, and anonymize "available from the author" for review.
6. VERIFY: Hunt (2026c) page or section numbers. For double-anonymous review, self-citations (Hunt 2026b–d) must be anonymized.
7. FLAG: Saenger (1997) not held; cited for history only. Rayner, Fischer & Pollatsek (1998) owed.
8. FLAG: Park & Lee (2024) statistical errors and topic confound (CHANGES_v2; RUN_REPORT run 6); only the bottom-origin effect from Tables 11–13 is cited.
9. OWED: Lachman (1997) must be read before the novelty sentence stands; search legs and dates as in COURSE_v2 Note 10.
10. FLAG: the AI-use statement must match what you did.
11. Length: see CHANGES_v2.md part G for the count against the 10,000-word cap.
12. FLAG: Stark & Vanden Broeck (2024) and Burrell (2016) have no cards in this paper's library; their sentences in your introduction and the drafted gloss in §2 rest on your earlier reading (F7–F10). Card them or check them against the source before submission.
[/DRAFTED]

## References

[DRAFTED]

Ananny, M., & Crawford, K. (2018). Seeing without knowing: Limitations of the transparency ideal and its application to algorithmic accountability. *New Media & Society*, *20*(3), 973–989. https://doi.org/10.1177/1461444816676645

Bhat, M. (2025). How dynamic vs. static presentation shapes user perception and emotional connection to text-based AI. In *30th International Conference on Intelligent User Interfaces (IUI '25)* (pp. 846–860). ACM. https://doi.org/10.1145/3708359.3712131

Bo, J. Y., Wan, S., & Anderson, A. (2025). To rely or not to rely? Evaluating interventions for appropriate reliance on large language models. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems* (pp. 1–23). ACM. https://doi.org/10.1145/3706598.3714097

Burrell, J. (2016). How the machine 'thinks': Understanding opacity in machine learning algorithms. *Big Data & Society*, *3*(1), Article 2053951715622512. https://doi.org/10.1177/2053951715622512

Cavez, V., Zheng, M., Siddiqui, M., Olszewski, A. L., Setlur, S., Agrawala, M., & Subramonyam, H. (2026). *Tellimation: Making narrative gaps visible in children's storytelling with just-in-time animation* (arXiv:2610.07039v1). arXiv. https://doi.org/10.48550/arxiv.2610.07039

Chang, B.-W., & Ungar, D. (1993). Animation: From cartoons to the user interface. In *Proceedings of the 6th Annual ACM Symposium on User Interface Software and Technology* (pp. 45–55). ACM. https://doi.org/10.1145/168642.168647

Cho, J., & Lim, D. (2026). How source attribution visualization shapes user attention and preference: An eye-tracking study of four AI chatbot layouts. *Journal of Eye Movement Research*, *19*(4), Article 89. https://doi.org/10.3390/jemr19040089

DeVito, M. A. (2021). Adaptive folk theorization as a path to algorithmic literacy on changing platforms. *Proceedings of the ACM on Human-Computer Interaction*, *5*(CSCW2), Article 339. https://doi.org/10.1145/3476080

Dragan, A., Holladay, R., & Srinivasa, S. (2014). An analysis of deceptive robot motion. In *Robotics: Science and Systems X*. Robotics: Science and Systems Foundation. https://doi.org/10.15607/rss.2014.x.010

Dragicevic, P., Bezerianos, A., Javed, W., Elmqvist, N., & Fekete, J.-D. (2011). Temporal distortion for animated transitions. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '11)* (pp. 2009–2018). ACM. https://doi.org/10.1145/1978942.1979233

Farmer, M., & Harding, R. D. (2026). Artificial persuasion: Profit motives and the persuasiveness of AI sales agents. *Journal of Personal Selling & Sales Management*, *46*(4), 383–403. https://doi.org/10.1080/08853134.2026.2688067

Frank, H. (2019). *Frame by frame: A materialist aesthetics of animated cartoons* (D. Morgan, Ed.). University of California Press. https://doi.org/10.1525/luminos.65

García García, P., Costanza, E., Verame, J., Nowacka, D., & Ramchurn, S. D. (2021). Seeing (movement) is believing: The effect of motion on perception of automatic systems performance. *Human–Computer Interaction*, *36*(1), 1–51. https://doi.org/10.1080/07370024.2018.1453815

Gomez, C., Yin, J., Huang, C.-M., & Unberath, M. (2024). How large language model-powered conversational agents influence decision making in domestic medical triage contexts. *Frontiers in Computer Science*, *6*, Article 1427463. https://doi.org/10.3389/fcomp.2024.1427463

Gonzalez, C. (1996). Does animation in user interfaces improve decision making? In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems: Common Ground (CHI '96)* (pp. 27–34). ACM Press. https://doi.org/10.1145/238386.238396

Hoerl, C. (2015). Seeing motion and apparent motion. *European Journal of Philosophy*, *23*(3), 676–702. https://doi.org/10.1111/j.1468-0378.2012.00565.x

Hunt, R. B., III. (2026b, September 30). *Decision experience design* [Substack post]. https://rogerhuntphdcand.substack.com/p/decision-experience-design

Hunt, R. B., III. (2026c). *Toward an account of algorithmacy: A triadic view of working through algorithms* [Manuscript in preparation].

Hunt, R. B., III. (2026d). *Spaces in the stream: How people see AI* [Unpublished paper proposal, PHD1750]. Bentley University.

Johnson, E. J., Shu, S. B., Dellaert, B. G. C., Fox, C., Goldstein, D. G., Häubl, G., Larrick, R. P., Payne, J. W., Peters, E., Schkade, D., Wansink, B., & Weber, E. U. (2012). Beyond nudges: Tools of a choice architecture. *Marketing Letters*, *23*(2), 487–504. https://doi.org/10.1007/s11002-012-9186-1

Joubert-Laurencin, H. (2014). André Martin, inventor of animation cinema: Prolegomena for a history of terms (L. Swanson, Trans.). In *Animating film theory* (pp. 85–97). Duke University Press. https://doi.org/10.1515/9781478091950-007

Kahneman, D., & Klein, G. (2009). Conditions for intuitive expertise: A failure to disagree. *American Psychologist*, *64*(6), 515–526. https://doi.org/10.1037/a0016755

Knor, E. L., Reiss, M. V., Möller, J., & Merten, L. (2026). Determinants of verification behavior in generative search: Evidence from a conjoint experiment. *Computers in Human Behavior Reports*, *22*, Article 101056. https://doi.org/10.1016/j.chbr.2026.101056

Konopka, B., & Wiesche, M. (2026). Explainability in AI: Comparing human-like and system-like trust repair strategies. *Information Systems Frontiers*. Advance online publication. https://doi.org/10.1007/s10796-026-10751-1

Krämer, N., Kühn, T., & Horstmann, A. C. (2025). My AI is not my (virtual) friend: When anthropomorphic design cues in human-chatbot interactions do not foster trust. In *Proceedings of the 25th ACM International Conference on Intelligent Virtual Agents* (pp. 1–8). ACM. https://doi.org/10.1145/3717511.3747077

Kurian, N. (2025). Once upon an AI: Six scaffolds for child-AI interaction design, inspired by Disney. *International Journal of Child-Computer Interaction*, *46*, Article 100788. https://doi.org/10.1016/j.ijcci.2025.100788

Lasseter, J. (1987). Principles of traditional animation applied to 3D computer animation. In *Proceedings of the 14th Annual Conference on Computer Graphics and Interactive Techniques* (pp. 35–44). ACM. https://doi.org/10.1145/37401.37407

Lee, L., & Ariely, D. (2006). Shopping goals, goal concreteness, and conditional promotions. *Journal of Consumer Research*, *33*(1), 60–70. https://doi.org/10.1086/504136

Leveson, N. G. (2000). Intent specifications: An approach to building human-centered specifications. *IEEE Transactions on Software Engineering*, *26*(1), 15–35. https://doi.org/10.1109/32.825764

Lewis, C., Collins, S., Hanson, A., Smith, J., & Williams, T. (2026). *Invisible strings: Deriving puppetry principles and their hidden connections to robot behavior design* (arXiv:2607.03289). arXiv. https://doi.org/10.48550/arxiv.2607.03289

Maeda, T., & Stark, L. (2025). Anthropomorphism as social affordance: Charting the co-animation of chatbots into social "agents." *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society*, *8*(2), 1661–1673. https://doi.org/10.1609/aies.v8i2.36664

Manzini, A., Keeling, G., Marchal, N., McKee, K. R., Rieser, V., & Gabriel, I. (2024). Should users trust advanced AI assistants? Justified trust as a function of competence and alignment. In *The 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24)* (pp. 1174–1186). ACM. https://doi.org/10.1145/3630106.3658964

May, J., Dean, M. P., & Barnard, P. J. (2003). Using film cutting techniques in interface design. *Human–Computer Interaction*, *18*(4), 325–372. https://doi.org/10.1207/s15327051hci1804_1

May, J., & Gamble, T. (2014). Collocating interface objects: Zooming into maps. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '14)* (pp. 2085–2094). ACM. https://doi.org/10.1145/2556288.2557279

Pak, R., Rovira, E., & McLaughlin, A. (2025). Polite AI mitigates user susceptibility to AI hallucinations. *Ergonomics*, *68*(10), 1735–1745. https://doi.org/10.1080/00140139.2024.2434604

Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors*, *52*(3), 381–410. https://doi.org/10.1177/0018720810376055

Park, H., & Lee, Y. (2024). The effect of text movement on eye movements in generative AI chatbots. *Archives of Design Research*, *37*(4), 181–197. https://doi.org/10.15187/adr.2024.08.37.4.181

Pinhanez, C. S. (2017). Design methods for personified interfaces. In *Proceedings of the International Conference on Computer-Human Interaction Research and Applications (CHIRA 2017)* (pp. 27–38). SciTePress. https://doi.org/10.5220/0006487500270038

Poornikoo, M., & Øvergård, K. I. (2024). Model evaluation in human factors and ergonomics (HFE) sciences; case of trust in automation. *Theoretical Issues in Ergonomics Science*, *25*(4), 416–452. https://doi.org/10.1080/1463922x.2023.2233591

Rauchfleisch, A., & Jungherr, A. (2026). *Toward meaningful transparency for AI chatbots: Disclosing persuasive intent reduces persuasion* (arXiv:2608.11794v1). arXiv. https://doi.org/10.48550/arxiv.2608.11794

Saenger, P. (1997). *Space between words: The origins of silent reading*. Stanford University Press. https://doi.org/10.1515/9781503619081

Schilke, O., & Reimann, M. (2025). The transparency dilemma: How AI disclosure erodes trust. *Organizational Behavior and Human Decision Processes*, *188*, Article 104405. https://doi.org/10.1016/j.obhdp.2025.104405

Schotter, E. R., Tran, R., & Rayner, K. (2014). Don't believe what you read (only once): Comprehension is supported by regressions during reading. *Psychological Science*, *25*(6), 1218–1226. https://doi.org/10.1177/0956797614531148

Schulz, T., Torresen, J., & Herstad, J. (2019). Animation techniques in human-robot interaction user studies: A systematic literature review. *ACM Transactions on Human-Robot Interaction*, *8*(2), Article 12, 1–22. https://doi.org/10.1145/3317325

Silvio, T. J. (2019). *Puppets, gods, and brands: Theorizing the age of animation from Taiwan*. University of Hawaii Press. https://doi.org/10.1515/9780824880989

Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory*, *5*(2), Article 26317877241257213. https://doi.org/10.1177/26317877241257213

Stark, L. (2024). Animation and artificial intelligence. In *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 1663–1671). ACM. https://doi.org/10.1145/3630106.3658995

Szafir, D., Mutlu, B., & Fong, T. (2014). Communication of intent in assistive free flyers. In *Proceedings of the 2014 ACM/IEEE International Conference on Human-Robot Interaction (HRI '14)* (pp. 358–365). ACM. https://doi.org/10.1145/2559636.2559672

Takayama, L., Dooley, D., & Ju, W. (2011). Expressing thought: Improving robot readability with animation principles. In *Proceedings of the 6th International Conference on Human-Robot Interaction (HRI '11)* (pp. 69–76). ACM. https://doi.org/10.1145/1957656.1957674

Tan, F. F.-Y., Messerschmidt, M. A., Yin, W., & Nov, O. (2026). The impact of response latency and task type on human-LLM interaction and perception. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)*. ACM. https://doi.org/10.1145/3772318.3790716

Thomas, B. H., & Calder, P. (2001). Applying cartoon animation techniques to graphical user interfaces. *ACM Transactions on Computer-Human Interaction*, *8*(3), 198–222. https://doi.org/10.1145/502907.502909

Vaithilingam, P., Kim, M., Acosta-Parenteau, F.-C., Lee, D., Mhedhbi, A., Glassman, E. L., & Arawjo, I. (2025). *Semantic Commit: Helping users update intent specifications for AI memory at scale* (arXiv:2504.09283). arXiv.

Wallat, J., Heuss, M., de Rijke, M., & Anand, A. (2025). Correctness is not faithfulness in retrieval augmented generation attributions. In *Proceedings of the 2025 International ACM SIGIR Conference on Innovative Concepts and Theories in Information Retrieval (ICTIR)* (pp. 22–32). ACM. https://doi.org/10.1145/3731120.3744592

Weinmann, M., Schneider, C., & vom Brocke, J. (2016). Digital nudging. *Business & Information Systems Engineering*, *58*(6), 433–436. https://doi.org/10.1007/s12599-016-0453-1

Wolfe, J. M. (2021). Guided Search 6.0: An updated model of visual search. *Psychonomic Bulletin & Review*, *28*(4), 1060–1092. https://doi.org/10.3758/s13423-020-01859-9

Wu, J., & Masson, D. (2026). *AInimation: Animating from prompt to AI-generated responses* (arXiv:2607.18507v1). arXiv. https://doi.org/10.48550/arxiv.2607.18507

Zacks, J. M., Speer, N. K., Swallow, K. M., Braver, T. S., & Reynolds, J. R. (2007). Event perception: A mind–brain perspective. *Psychological Bulletin*, *133*(2), 273–293. https://doi.org/10.1037/0033-2909.133.2.273

Zhang, C., & Davis, A. (2026). Narrative keyframing for generative creative writing. In *Proceedings of the 39th Annual ACM Symposium on User Interface Software and Technology (UIST '26)* (pp. 1–19). ACM. https://doi.org/10.1145/3830398.3830586

Zhang, Q., & Abdullah, F. (2026). AI chatbot anthropomorphism and consumer decision-making: A dual-pathway calibration model. *Behavioral Sciences*, *16*(8), 1269. https://doi.org/10.3390/bs16081269

Zindulka, T., Goller, S., Fernandes, D., Welsch, R., & Buschek, D. (2026). The AI memory gap: Users misremember what they created with AI or without. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)* (pp. 1–22). ACM. https://doi.org/10.1145/3772318.3791494
[/DRAFTED]
