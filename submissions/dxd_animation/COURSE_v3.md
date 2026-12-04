<!--
COURSE_v3, drafted by Claude (Opus 5.5) on 2026-12-04 under ruling R23 (Roger's definition of animation) and the
review package reviews/2026-12-04/SYNTHESIS.md. Same marking as v2:
- Roger's sentences appear unmarked and verbatim; changes to them are ~~old~~ **[C: new]**.
- His R23 definition (chat, 4 Dec) is carried in as his text, with spelling edits marked.
- Every passage Claude wrote sits between [DRAFTED] and [/DRAFTED]; [NEEDS: …] marks what only Roger can write.
- Flags are [Note n], written out under "Notes for the Author". CHANGES_v3.md lists every change from v2.
- Every quotation and number traces to a hand-checked card in library/cards.
-->

# Animate the Decision, Not the Character: Decision Experience Design for Opaque, Co-optive, Triadic Environments

Roger B. Hunt III

Bentley University

PHD1750-3 Independent Research Project (mapped to HF700-1 Foundations in Human Factors)

Professor Ericson [Note 1]

December 15, 2026 [Note 1]

---

## Introduction

Online retailers and their customers used to agree on the goal. If a shopper wanted a raincoat, the retailer built a simple, low-friction website to sell them that raincoat. Designer and buyer both knew the end goal before the interaction started. [Note 2]

That agreement breaks down when people solve problems using conversational agents like Claude or Grok. Suppose it is pouring outside and a commuter needs to figure out how to get to work dry. They might start out searching for raincoats, talk through the commute with an agent, and realize halfway through that an umbrella is what they actually need. If they land on a retail site engineered to push raincoat conversions, digital nudging tools (Weinmann, Schneider, & vom Brocke, 2016) collide with a shifting goal, and neither the site nor the user gets what they wanted. [Note 3]

[DRAFTED] The commuter's goal did not reverse; it formed. "Get to work dry" was the goal from the start, and the raincoat was a first guess at a means. Lee and Ariely (2006) found that shoppers often enter a store with abstract goals and make them concrete during the trip, and that once a goal is set, "consumers largely adhere to the goals they have set" (p. 61). The agent changes where that forming happens. Now let the agent do more than advise. *This is a second version of the case, not the first one continued:* the agent searches retailers, ranks their offers by rules that weigh what each retailer pays and what the agent's operator prefers, and places the order. It then binds both parties (the commuter's money and the retailer's terms) under a rule neither of them wrote. [/DRAFTED]

The metrics that built modern web design—conversion rates, page stickiness, and dark patterns—fail when the destination is moving. Choice architecture ~~proves~~ **[C: shows]** that how options are presented systematically shapes what people decide (Johnson et al., 2012). But the design problem today is not how to push someone toward a fixed finish line. Decision Experience Design (DXD) is the practice of building interfaces that help a user figure out what decision to make when the finish line is still being worked out.

Current chat and AI interfaces fall well short of supporting this work. Although models and interfaces change rapidly, three baseline conditions of the problem remain constant:

First, the user is a human being: biological, cognitive, and emotional. A separate body of research examines machine-to-machine agent experience; we bracket that literature here to focus on the human decider.

Second, the user environment is a platform that is opaque, co-optive, and triadic. Platforms coordinate activity by co-opting external actors, assets, and behaviors into organizational processes via algorithmic management (Stark & Vanden Broeck, 2024), while operating with an opacity rooted in corporate secrecy, technical specialization, and the scale of machine learning itself (Burrell, 2016). Demanding transparency does little to help the user decide, because peering inside a black box is not the same as understanding how a system exercises power across a relational environment (Ananny & Crawford, 2018). [Note 4]

Third, the design move required is an aesthetic shift: recognizing that when we engage large language models, we are engaging animations. Building on Teri Silvio's (2019) theory of animation as the projection of human agency and persona onto non-human objects, Luke Stark (2024) ~~demonstrates~~ **[C: argues]** that LLM chatbots function as animated characters that rely on stereotypes, obscure human labor, and manipulate emotion. [Note 5]

Animation means pixelated images telling a story. The way the user ~~enages~~ **[C: engages]** is through an image, even when ~~its~~ **[C: it's]** an image of text. How that text is displayed, in what order, with what content is animation. [Note 6]

[DRAFTED] On that definition, deciding through an AI intermediary is predominantly an animation problem rather than a text problem. The commuter never reads the agent's rule; the commuter sees a sequence of images: offers, words, marks and pauses, each set by the system that also generated the content. Algorithmacy says who sets that sequence and why it matters: an operator with interests of its own, binding a counterpart along with the person. The failures this predicts are familiar to human factors: people attend to what the display makes salient, miss changes they were not cued to see, and follow aids they should have checked (Parasuraman & Manzey, 2010). This is a dissertation framework paper with a proposed study. The Foundations section sets out algorithmacy, animation and the stream as text, and the perception, cognition and human factors research that bears on them. The Analysis argues for the animation reading and builds a model of two rules and three design moves. The last sections state the model as propositions and redesign my course study as its first, limited test. [/DRAFTED]

## Relevant Theoretical Foundations

### Algorithmacy

[DRAFTED] Algorithmacy belongs to a sequence. Oracy is the sensibility to navigate a direct dyad through speaking and hearing; literacy, the sensibility to read and write the texts that moderate a dyad; and algorithmacy, the sensibility to navigate an irreducible triad, in which an algorithm creates "an in-principle opaque, dynamic, mediated triad" (Hunt, 2026b). Hunt (2026b) puts the in-principle claim plainly: "I can tell you everything about the algorithm and you would not be any better off, while people who know nothing about it successfully navigate it." [Note 7]

The three conditions name what the setting withholds, and each competency is the work the person does in its place. The setting is opaque: the rule that produces a determination is hidden from the people it binds. The competency it asks for is **idempotent interpretation**, a reading of which party produced an output (the counterpart, the rule or one's own input) that is correct and that a second look, or a regenerated reply, would not change. The setting is co-optive: every input is evidence that two parties read. The competency is **intent specification**, fixing what one means so that those one is coordinated with can trace a result back to it. The setting is triadic: an operator sets the rule and changes it for reasons of its own. The competency is **intuitive governance tracking**, sensing that the rules are changing while they change, from the feel of results rather than from announcements. [Note 8]

The triad is not new to this paper. Wadi and Ma (2026) place a shopping agent "between two different principals whose interests diverge" (p. 1), and Pattabhiramaiah et al. (2026) call firm, customer and agent "a triadic exchange structure" (p. 1). What algorithmacy adds is the competency the structure asks of the person. Hunt (2026a) draws the design consequence: DXD must stop trying to turn users into "visual decoders of complex models," and "expertise in DXD centers instead on structural interventions that reshape the coordination environment." [/DRAFTED]

### Animation

[DRAFTED] Interface research defines animation as I do. Chevalier et al. (2016) adopt Bétrancourt and Tversky's definition: "any application which generates a series of frames, so that each frame appears as an alteration of the previous one, and where the sequence of frames is determined either by the designer or the user" (Section 2). A streamed reply meets it: each frame adds words to the last. The frames are already tuned for how the system seems. In Bhat's (2025) study, a reply typed out in real time raised ratings of the AI's competence, warmth and trustworthiness, while "no significant differences were found in perceived effectiveness" (p. 846); Bhat measured ratings, not behavior. Tan et al. (2026) varied the wait before the first word, with the stream itself fixed "at 25 tokens/second" (p. 4): participants rated slower replies as more thoughtful, while their "log-based interaction behaviors were robust to latency" (p. 2). García García et al. (2021) showed animated processing cues on identical output, with no persona in the cue, and people rated the animated system's performance higher.

Animators set frames so that a viewer understands an action. Lasseter (1987) reports that the effect an object gives depends "entirely on the spacing of the poses and not on the poses themselves" (p. 37), and defines staging as "the presentation of an idea so it is completely and unmistakably clear" (p. 38). McLaren called animation "the art of movements-that-are drawn" (McLaren, 1957, as cited in Joubert-Laurencin, 2014, pp. 95–96). Interface designers borrowed the craft. Chang and Ungar (1993) argued that animation offloads "some of the cognitive burden of interpreting the change to the perceptual system" (p. 46), and Gonzalez (1996) found that transitions changing "only one element in each display frame" produced more accurate decisions than abrupt ones, *F*(1, 78) = 5.84, *p* < .05 (pp. 29, 32). [/DRAFTED]

### The Stream as Text

[DRAFTED] My course proposal began from text (Hunt, 2026c). It compared the streamed reply to *scriptura continua*, Latin written without spaces between words, and asked what could do for AI output what word spacing did for reading (Saenger, 1997). [Note 9] Reading research shows that the display, not only the words, shapes understanding. Schotter et al. (2014) masked each word once the reader's eyes left it; readers almost stopped looking back, and "the inability to regress affected comprehension negatively" (p. 1218). They also hold that "control over the sequence and duration of word processing is the most important variable that supports reading" (p. 1218), and that when readers cannot reread, as in displays that present one word at a time on their own clock, understanding is poorer (p. 1224). Reading research, in other words, already studies text as a timed sequence of images. Streamed chatbot text changes where people look: Park and Lee (2024) found more fixations and larger saccades when a reply grew from the bottom of the screen than when it appeared at once (Tables 11–13). [Note 10] Cho and Lim (2026), using static screens, found that a card list of sources above the answer drew a first look after 0.96 s on average and bare links after 15.65 s, while trust did not differ reliably between layouts. [/DRAFTED]

### Perception, Attention and Cognition

[DRAFTED] Event segmentation theory holds that people perceive a boundary between events when their predictions briefly fail, and that boundaries regulate attention and memory (Zacks et al., 2007). Where a maker puts the breaks matters. Boltz found that commercials placed at event boundaries in a film improved later recall, "whereas commercials at nonboundaries impaired memory" (Boltz, 1992, as cited in Zacks et al., 2007, p. 279). Breaks can also hide change. In edit blindness, viewers missed cuts that kept scene and action continuous 32.4% of the time, against 9.4% for cuts with no continuity (Smith & Henderson, 2008, pp. 7–8). Attention, in Guided Search 6.0, follows a priority map in which bottom-up salience is "a very powerful but short-lived form of guidance" (Wolfe, 2021, p. 1069): a moving display can draw a look, not hold it.

Cognition adds a condition on intuition: "two conditions must be satisfied for skilled intuition to develop: an environment of sufficiently high validity and adequate opportunity to practice the skill" (Kahneman & Klein, 2009, p. 520). A rule that drifts lowers validity. [/DRAFTED]

### Human Factors: Monitoring, Reliance and Mode Awareness

[DRAFTED] Parasuraman and Manzey (2010) integrate automation complacency and automation bias as problems of attention. Complacency occurs "under conditions of multiple-task load" (p. 381); bias occurs in naive and expert users alike and "cannot be prevented by training or instructions" (p. 381). Two findings shape what a design can do. Complacency "is largely eliminated when automation reliability is varied over time" (p. 390), and operators who experienced an aid's failures were less complacent than those only told about them (p. 400). Looking is also not processing. Flight-deck research on mode awareness makes the point for changes of rule: pilots failed to look at the mode annunciation within 10 s of a mode change in 45% to 62% of cases, and "in only 1 of the 32 total cases did a pilot notice that the FMA was inappropriate" (Mumaw et al., 2001, p. 5). Endsley (2017) names the general risk: "as more autonomy is added to a system, and its reliability and robustness increase, the lower the situation awareness of human operators" (p. 5). With language models, Bo et al. (2025) tested reliance interventions on 397 people: none raised accuracy on either task, only a static reminder to verify raised appropriate reliance, on one task, and confidence rose more after wrong reliance than after right reliance on one task. [/DRAFTED]

## Analysis and Synthesis

### Why Animation Rather Than Text

[DRAFTED] The text reading treats the words as the object and the display as their carrier. The research above shows that the carrier changes what people understand, and reading research knows it: Schotter et al. (2014) put control over sequence and duration first. On the definition this paper uses, those studies are already studies of animated text. So the difference between the readings is not whether timing matters. It is what the maker controls.

In a book, the words are fixed before anyone reads them, and the reader controls the display. In a stream, one system generates the content, chooses its order and sets its display, frame by frame. Content is itself a frame choice: which offer appears, which source is shown first, what is said while the next part loads. The animator's question (what the viewer must see, in what order, so that the action reads) fits that object; the typographer's question (how to space fixed words) does not. The evidence agrees that all three properties move understanding, not only ratings: the transition between frames changed decision accuracy (Gonzalez, 1996), the order of sources changed when people saw them (Cho & Lim, 2026), removing earlier frames cost comprehension (Schotter et al., 2014), and where breaks fell changed recall (Boltz, 1992, as cited in Zacks et al., 2007). Manner, by contrast, moved ratings (Bhat, 2025; García García et al., 2021).

Animation does not supply the interests. A film's animator binds no viewer. Algorithmacy supplies the party that sets the frames for reasons of its own and binds a counterpart. The thesis therefore has two parts: the medium is animation, and the setting is algorithmacy's triad. [NEEDS: Roger to replace this paragraph with his own two or three sentences.] [/DRAFTED]

### The Model: Two Rules and Three Moves

[DRAFTED] Algorithmacy says which parts of the craft to use. May, Dean and Barnard (2003) report May and Barnard's (1995) argument that a craft transfers to interfaces economically only through "an intermediate psychological account" of its "consequences for the viewers' mental processing" (p. 332). [NEEDS: Roger: is algorithmacy offered as that account?] The **selection rule** carries a technique into a decision interface only if, at home, it controls what a viewer sees of a change (where, when and in what order) and, in the interface, it makes visible one of the three things the competencies need: the source of a determination, the person's commitments, or a change of rule. Squash and stretch, which Lasseter defines as "defining the rigidity and mass of an object" (p. 36), and appeal give a character body and life, and serve none of the three. The **placement rule** puts a selected technique on the decision and not on the system's manner: its pace, warmth or apparent thought.

The three moves follow from the competencies (Table 1). Each rests on a human factors construct.

*Perception: stage the determination and label whose it is.* The interface shows one determination at a time and labels whose instruction or interest produced it, and earlier determinations stay on screen (Schotter et al., 2014). The construct is change detection: a boundary that keeps continuity can hide a change (Smith & Henderson, 2008), and guidance raised the detection of tactile changes from 66% to 81% (Riggs & Sarter, 2016). In the commuter's case the agent shows the umbrella offer alone, marked as matching the limits the commuter set or as placed because the retailer paid. The label must be true; Wadi and Ma (2026) found sponsorship bias in shopping agents that "routine model updates do not resolve" (p. 7).

*Action: the person sets the keys.* In pose-to-pose animation the animator draws the key poses "and then draws the inbetweens" (Lasseter, 1987, p. 40); in studios, in-betweeners drew them (Frank, 2019, p. 3). In the model the person sets the keys and the agent draws between them; what it generates stays provisional until the person commits. Keys are of two kinds. Private keys, such as "under thirty dollars," bind the agent and stay with the commuter. Shared notes, such as "before nine," travel to the retailer, which needs them to fill the order. A shared price ceiling would tell the seller what the commuter will pay. The construct is the automation conundrum (Endsley, 2017): commitments keep the person in the loop where the agent's autonomy would otherwise lower awareness.

*Cognition: bound the change, then show it between moves.* Hunt (2026a) lists "issuing change alerts" among moves that "address legibility without shifting structural dynamics" and names "backward-compatible behavioral updates" as a structural move. The model follows the post: the primary move is a bounded, compatible update. Bansal et al. (2019) found that "a more accurate but incompatible classifier results in lower team performance than a less accurate but compatible classifier" (p. 2434). A cue is auxiliary: it shows what changed on a case where old and new differ, and it lands between decisions. Lasseter's rule for secondary action is that "the change must come before, or after, the move" (p. 42). The construct is mode awareness, where announcements alone often go unseen (Mumaw et al., 2001). A compatible update also keeps the environment valid enough for intuition to learn from (Kahneman & Klein, 2009), which is how the move serves a competency defined by the feel of results. [/DRAFTED]

**Table 1.** The animator's model of DXD, by course heading. [DRAFTED]

| | Perception | Action | Cognition |
|---|---|---|---|
| Setting | opaque | co-optive | triadic |
| What it withholds | the source of a determination | a private act | a rule that holds still |
| Competency | idempotent interpretation | intent specification | intuitive governance tracking |
| HF construct | change detection | the automation conundrum (out of the loop) | mode awareness |
| Craft at home | staging; one idea at a time | pose-to-pose; keys and in-betweens | secondary action (change before or after the move); anticipation |
| Design move | stage each determination; label whose instruction or interest produced it; keep earlier ones on screen | the person sets keys; private keys stay private, shared notes travel; in-betweens provisional until commit | bounded, backward-compatible update; a cue that shows what changed; land it between decisions |
| Held back | pace, warmth, persona | straight-ahead generation for commitments | the surprise gag; visible "thinking" |

[/DRAFTED]

### What Cuts Against the Model

[DRAFTED] Five bodies of evidence cut against the model. First, manner without a persona still moves judgments (Bhat, 2025; García García et al., 2021), so the placement rule is stated over manner, not over character.

Second, the claim that craft on manner raises ratings without raising discrimination has a direct contrast. Pak et al. (2025) varied only politeness in a chatbot's answers; the polite version gave "modestly higher sensitivity in detecting hallucinations and a more conservative response bias" (p. 2). Persona and anthropomorphism results are mixed: Gomez et al. (2024) found no persona effect on any measure, Krämer et al. (2025) found trust unchanged and intention to use lower, and only Konopka and Wiesche's (2026) apology raised a rating.

Third, a label can reassure rather than inform. Generic AI disclaimers did not change people's stated choice to verify (Knor et al., 2026); disclosing an operator's persuasive instruction roughly halved persuasion, while a bare AI-identity label did nothing measurable (Rauchfleisch & Jungherr, 2026). The labeler is often the interested party (Manzini et al., 2024).

Fourth, giving the person the keys has not yet improved outcomes. Editable task steps raised felt control with "no difference in task success or completion time" (Kazemitabaar et al., 2024, Section 1), and user-edited plans did not raise plan quality and lowered it on four of six tasks (He et al., 2025).

Fifth, the evidence is dyadic, and anticipation tested on robots raised confidence without accuracy: forethought "was not found to be a significant predictor of keyword match," yet viewers were surer of their readings, 5.69 against 5.20 on a 1–7 scale (Takayama et al., 2011, p. 74). [/DRAFTED]

## Implications

[DRAFTED] For research, the model is a set of propositions that can fail (Table 2). They predict direction, not size, which places them at the second of Poornikoo and Øvergård's (2024) four levels of predictive power. P0 tests the thesis itself: holding the information constant, display, order and content selection change what people detect and choose.

For design, the implication is to put the craft on the decision and keep it off the character. Boundaries go at decision units, labels say whose instruction or interest placed an item, private limits stay private, a rule change is bounded first and shown second, and pace, warmth and "thinking" stay off the decision.

For human factors practice, the implication is to measure discrimination and calibration, not ratings. Pak et al.'s (2025) signal-detection measures, sensitivity and response bias, are the model, and confidence must be scored against accuracy (Bo et al., 2025).

For organizations, whoever sets the labels and cues answers for their accuracy, and has a reason not to set them: people who disclosed using AI were trusted less (Schilke & Reimann, 2025).

The model has limits. No study has tested it, no instrument yet measures algorithmacy, the craft is read through Lasseter (1987), Frank (2019) and interface papers rather than through animators' handbooks, and one case carries the argument. Whether a cue is the kind of change alert Hunt (2026a) rejected is an open question that P4a puts to test. [/DRAFTED]

**Table 2.** Propositions. [DRAFTED]

| | Proposition | Fails if | Measure | Support so far |
|---|---|---|---|---|
| P0 | With information held constant, display, order and content selection change detection and choice, not only ratings | detection and choice do not differ | detection; choice; ratings | partial (Gonzalez, 1996; Schotter et al., 2014; Boltz, 1992) |
| P1 | Rule-selected techniques improve decisions more than principles applied wholesale | no difference | decision quality; techniques classified by coders blind to outcomes | untested |
| P2a | A label disclosing whose instruction or interest placed an item beats a bare label and an explanation | no gain over a bare label | attribution accuracy; decision; false-label arm | narrowed (Rauchfleisch & Jungherr, 2026) |
| P2b | Staged, labeled determinations give attributions that are both accurate and stable across regenerated replies | agreement or accuracy no higher | agreement and accuracy across two replies | untested |
| P3a | Fixed commitments with provisional in-betweens raise decision quality | no gain, or less scrutiny | quality against a set criterion | against on quality, for on felt control (Kazemitabaar et al., 2024; He et al., 2025) |
| P3b | From shared notes alone, the counterpart can trace a result to the person's intent without learning private keys | intent not traced, or private limits inferred | counterpart's statement of intent and limits | untested |
| P4a | A cue showing what changed adds detection to a bounded update | no gain over the bounded update alone | detection of the change | mixed (Riggs & Sarter, 2016, for; Mumaw et al., 2001, against) |
| P4b | Cued changes landed between decisions are detected more than changes inside one | no difference | detection | mixed (Boltz, 1992, for; Smith & Henderson, 2008, against for uncued changes) |
| P4c | Bounded, compatible updates give better calibration than unbounded updates with a cue | calibration no better | confidence against accuracy | for, on team score (Bansal et al., 2019) |
| P5a | Craft on manner raises ratings and reliance without raising discrimination | discrimination rises with manner | ratings; reliance; sensitivity | mixed (Pak et al., 2025, against) |
| P5b | Craft on the decision raises discrimination | no rise | sensitivity; error detection | untested |
| P5c | Staging at decision units improves calibration | calibration unchanged | confidence against accuracy | untested |
| P6 | The gains are larger when the intermediary binds a counterpart | no difference | P2–P4 outcomes, dyad against triad | untested |
| P7 | Designers given the competencies place techniques on the decision more often than designers given principles | no difference | coded placement in design briefs | untested |

[/DRAFTED]

## Connection to Research Agenda

[DRAFTED] This paper is the design arm of my dissertation on algorithmacy. [NEEDS: Roger: one sentence on where DXD sits among the three dissertation papers.] The dissertation argues that coordination through an algorithm is a mediated triad that literacy's constructs do not reach; this paper asks what a designer does once that triad is recognized.

It also revises my course proposal (Hunt, 2026c). [Note 11] The proposal argued that "observing AI in operation today is analogous to reading scriptura continua" and proposed "perceptual boundaries within AI-generated streams at points where users need to make decisions, or *decision spaces*," which "would serve three functions: 1) providing a visual target; 2) establishing event boundaries; and 3) facilitating efficient regression." The proposal was right about boundaries, attention and regressions. What changes is the frame: a decision space is the staging move of Table 1, a boundary placed in an animation by whoever sets its frames.

The first test keeps the proposal's design and sharpens it. Participants supervise streamed AI replies with planted errors, within subjects, in five conditions with equal total display time: a continuous stream; breaks at clause boundaries placed without regard to decisions; breaks at decision units, paced by the system; breaks at decision units, advanced by the reader; and a manner condition with a typing indicator and slower pace but no breaks. Errors sit in one decision unit in four, counterbalanced against break positions; error-free units yield false alarms, so detection is scored as sensitivity and bias. Five hypotheses follow. The proposal's own: "breaks at decision units will cause fixations and regressions to those points" (H1), which event segmentation theory predicts as an orienting response measurable "with measures of eye behaviors" (Zacks et al., 2007, p. 289). Breaks at decision units raise sensitivity more than clause breaks (H2, P5b). The manner condition raises ratings and confidence but not sensitivity (H3, P5a). Calibration is best with breaks at decision units (H4, P5c). Reader-paced breaks raise sensitivity over system-paced ones (H5, P0). H2 and H3 are the primary contrasts. By my computation, about 34 participants detect a within-subject effect of *d*z = 0.5 at α = .05 and 80% power, and about 90 detect *d*z = 0.3. A segmentation pre-test checks that the planted units are perceived as units, and a recall measure sits beside every gaze measure. The proposal named its own fail condition: "If arbitrary breaks yield similar improvements, the benefit may be attributed to something rather [*sic*] than segmentation."

The study carries the course's topics in one design: perception in where boundaries fall, action in when the supervisor intervenes, cognition in attribution and confidence, and human factors in detection and calibration. It does not test the triad. P6 needs a second study in which the agent binds a counterpart, such as a seller who pays for placement. [/DRAFTED]

## Conclusion

[DRAFTED] The commuter ends with an umbrella and a purchase, and between them is an agent that ranked, chose and committed for the commuter and for the retailer. The commuter saw none of that as text to be read. It came as a sequence of images whose content, order and display a party with interests had set. The animator's craft says how to work with such a sequence: stage one determination at a time and say whose it is, let the person set the keys, and keep the rule still between moves. The model offers propositions that say whether these moves help. Among the works I searched, the nearest predecessors select animation by what a receiver missed (Cavez et al., 2026) or carry animation methods into chatbot design (Pinhanez, 2017); I found none that selects techniques by the competencies a person needs to decide through an interested intermediary. [Note 12] [/DRAFTED]

## Statement on Generative AI Use

[DRAFTED] The author used Claude (Anthropic; Claude Code, models Fable 5.2 and Opus 5.5, November–December 2026) to search for and retrieve sources, to write notes on them, to check citations, quotations and numbers against the source texts, to organize a panel review of an earlier draft, and to draft the passages marked as drafted. The introduction's argument and wording and the definition of animation are the author's. [/DRAFTED] [Note 13]

## Notes for the Author

[DRAFTED]
1. VERIFY: instructor's name and title as the course lists them, and the due date.
2. FLAG: "Designer and buyer both knew the end goal": Lee & Ariely (2006) show shoppers arriving with unformed goals long before agents. The drafted paragraph after it reframes the case as goal formation (R16).
3. FLAG: Weinmann et al. (2016) is cited for a site "engineered to push raincoat conversions"; the IS nudging literature separates sales recommenders and dark patterns from nudging (bartosiak2026toward, §2.3.1, p. 7).
4. FLAG F7–F10: Burrell's term is "technical illiteracy"; D. Stark & Vanden Broeck write "activities"; give initials for the two Starks (D. Stark; L. Stark); Ananny & Crawford's argument concerns accountability (abstract read only). Stark & Vanden Broeck (2024) and Burrell (2016) have no cards; check these sentences against the sources.
5. FLAG: Silvio reaches the library only through L. Stark, and the attributions conflict: Stark (2024) cites Silvio 2019, p. 52; Maeda & Stark (2025) cite Silvio 2010 (maeda2025anthropomorphism, Caution). Check Silvio before submission.
6. FLAG (R23): your definition, carried in from chat; spelling edits marked, capitals added at sentence starts. "Pixelated" usually means visibly blocky; if you mean "rendered as pixels," a reader may take it the other way. Your call.
7. VERIFY: Hunt (2026b) is a manuscript; give page or section numbers for the two quotations. Self-citations re-lettered: 2026a = DXD post (was 2026b), 2026b = algorithmacy manuscript (was 2026c), 2026c = Spaces proposal (was 2026d).
8. FLAG (D4): your Paper 2 draft names and derives the competencies differently (asymmetric interpretation, intent specification, temporal tracking, from withheld conditions). Choose one wording for both papers. "Idempotent" is now defined over accuracy and stability (SYNTHESIS B9); keep or rename.
9. FLAG: Saenger (1997) is not held; cited for history only, as the proposal cites it. Rayner, Fischer & Pollatsek (1998) owed.
10. FLAG: Park & Lee (2024) report statistical errors and each movement type had its own topic; only the bottom-origin effect (Tables 11–13) is cited, and the top-descending type was not reported to differ from static text.
11. FLAG (D1, gates submission): `../phd1750_ericson/proposal.md` (approved 6 Oct) is the DIAL re-coding, and its README names the IJHCS article as the final paper. This section revises the Spaces proposal. Confirm with Professor Ericson which proposal this paper answers, and the date for the Hunt (2026c) entry.
12. OWED: Lachman (1997) must be read before the novelty sentence stands. Searches: Consensus, arXiv, Crossref, OpenCitations and web search, 3 December 2026.
13. FLAG: the AI-use statement must match what you did.
[/DRAFTED]

## References

[DRAFTED]

Ananny, M., & Crawford, K. (2018). Seeing without knowing: Limitations of the transparency ideal and its application to algorithmic accountability. *New Media & Society*, *20*(3), 973–989. https://doi.org/10.1177/1461444816676645

Bansal, G., Nushi, B., Kamar, E., Weld, D. S., Lasecki, W. S., & Horvitz, E. (2019). Updates in human-AI teams: Understanding and addressing the performance/compatibility tradeoff. *Proceedings of the AAAI Conference on Artificial Intelligence*, *33*(01), 2429–2437. https://doi.org/10.1609/aaai.v33i01.33012429

Bhat, M. (2025). How dynamic vs. static presentation shapes user perception and emotional connection to text-based AI. In *30th International Conference on Intelligent User Interfaces (IUI '25)* (pp. 846–860). ACM. https://doi.org/10.1145/3708359.3712131

Bo, J. Y., Wan, S., & Anderson, A. (2025). To rely or not to rely? Evaluating interventions for appropriate reliance on large language models. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems* (pp. 1–23). ACM. https://doi.org/10.1145/3706598.3714097

Burrell, J. (2016). How the machine 'thinks': Understanding opacity in machine learning algorithms. *Big Data & Society*, *3*(1), Article 2053951715622512. https://doi.org/10.1177/2053951715622512

Cavez, V., Zheng, M., Siddiqui, M., Olszewski, A. L., Setlur, S., Agrawala, M., & Subramonyam, H. (2026). *Tellimation: Making narrative gaps visible in children's storytelling with just-in-time animation* (arXiv:2610.07039v1). arXiv. https://doi.org/10.48550/arxiv.2610.07039

Chang, B.-W., & Ungar, D. (1993). Animation: From cartoons to the user interface. In *Proceedings of the 6th Annual ACM Symposium on User Interface Software and Technology* (pp. 45–55). ACM. https://doi.org/10.1145/168642.168647

Chevalier, F., Henry Riche, N., Plaisant, C., Chalbi, A., & Hurter, C. (2016). Animations 25 years later: New roles and opportunities. In *Proceedings of the International Working Conference on Advanced Visual Interfaces (AVI '16)* (pp. 280–287). ACM. https://doi.org/10.1145/2909132.2909255

Cho, J., & Lim, D. (2026). How source attribution visualization shapes user attention and preference: An eye-tracking study of four AI chatbot layouts. *Journal of Eye Movement Research*, *19*(4), Article 89. https://doi.org/10.3390/jemr19040089

Endsley, M. R. (2017). From here to autonomy: Lessons learned from human–automation research. *Human Factors*, *59*(1), 5–27. https://doi.org/10.1177/0018720816681350

Frank, H. (2019). *Frame by frame: A materialist aesthetics of animated cartoons* (D. Morgan, Ed.). University of California Press. https://doi.org/10.1525/luminos.65

García García, P., Costanza, E., Verame, J., Nowacka, D., & Ramchurn, S. D. (2021). Seeing (movement) is believing: The effect of motion on perception of automatic systems performance. *Human–Computer Interaction*, *36*(1), 1–51. https://doi.org/10.1080/07370024.2018.1453815

Gomez, C., Yin, J., Huang, C.-M., & Unberath, M. (2024). How large language model-powered conversational agents influence decision making in domestic medical triage contexts. *Frontiers in Computer Science*, *6*, Article 1427463. https://doi.org/10.3389/fcomp.2024.1427463

Gonzalez, C. (1996). Does animation in user interfaces improve decision making? In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems: Common Ground (CHI '96)* (pp. 27–34). ACM Press. https://doi.org/10.1145/238386.238396

He, G., Demartini, G., & Gadiraju, U. (2025). Plan-then-execute: An empirical study of user trust and team performance when using LLM agents as a daily assistant. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)* (pp. 1–22). ACM. https://doi.org/10.1145/3706598.3713218

Hunt, R. B., III. (2026a, September 30). *Decision experience design* [Substack post]. https://rogerhuntphdcand.substack.com/p/decision-experience-design

Hunt, R. B., III. (2026b). *Toward an account of algorithmacy: A triadic view of working through algorithms* [Manuscript in preparation].

Hunt, R. B., III. (2026c). *Spaces in the stream: How people see AI* [Unpublished paper proposal, PHD1750]. Bentley University. [Note 11]

Johnson, E. J., Shu, S. B., Dellaert, B. G. C., Fox, C., Goldstein, D. G., Häubl, G., Larrick, R. P., Payne, J. W., Peters, E., Schkade, D., Wansink, B., & Weber, E. U. (2012). Beyond nudges: Tools of a choice architecture. *Marketing Letters*, *23*(2), 487–504. https://doi.org/10.1007/s11002-012-9186-1

Joubert-Laurencin, H. (2014). André Martin, inventor of animation cinema: Prolegomena for a history of terms (L. Swanson, Trans.). In *Animating film theory* (pp. 85–97). Duke University Press. https://doi.org/10.1515/9781478091950-007 [VERIFY: add the book's editor from the title page]

Kahneman, D., & Klein, G. (2009). Conditions for intuitive expertise: A failure to disagree. *American Psychologist*, *64*(6), 515–526. https://doi.org/10.1037/a0016755

Kazemitabaar, M., Williams, J., Drosos, I., Grossman, T., Henley, A. Z., Negreanu, C., & Sarkar, A. (2024). Improving steering and verification in AI-assisted data analysis with interactive task decomposition. In *Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology (UIST '24)* (pp. 1–19). ACM. https://doi.org/10.1145/3654777.3676345

Knor, E. L., Reiss, M. V., Möller, J., & Merten, L. (2026). Determinants of verification behavior in generative search: Evidence from a conjoint experiment. *Computers in Human Behavior Reports*, *22*, Article 101056. https://doi.org/10.1016/j.chbr.2026.101056

Konopka, B., & Wiesche, M. (2026). Explainability in AI: Comparing human-like and system-like trust repair strategies. *Information Systems Frontiers*. Advance online publication. https://doi.org/10.1007/s10796-026-10751-1

Krämer, N., Kühn, T., & Horstmann, A. C. (2025). My AI is not my (virtual) friend: When anthropomorphic design cues in human-chatbot interactions do not foster trust. In *Proceedings of the 25th ACM International Conference on Intelligent Virtual Agents* (pp. 1–8). ACM. https://doi.org/10.1145/3717511.3747077

Lasseter, J. (1987). Principles of traditional animation applied to 3D computer animation. In *Proceedings of the 14th Annual Conference on Computer Graphics and Interactive Techniques* (pp. 35–44). ACM. https://doi.org/10.1145/37401.37407

Lee, L., & Ariely, D. (2006). Shopping goals, goal concreteness, and conditional promotions. *Journal of Consumer Research*, *33*(1), 60–70. https://doi.org/10.1086/504136

Manzini, A., Keeling, G., Marchal, N., McKee, K. R., Rieser, V., & Gabriel, I. (2024). Should users trust advanced AI assistants? Justified trust as a function of competence and alignment. In *The 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24)* (pp. 1174–1186). ACM. https://doi.org/10.1145/3630106.3658964

May, J., Dean, M. P., & Barnard, P. J. (2003). Using film cutting techniques in interface design. *Human–Computer Interaction*, *18*(4), 325–372. https://doi.org/10.1207/s15327051hci1804_1

Mumaw, R. J., Sarter, N. B., & Wickens, C. D. (2001). *Analysis of pilots' monitoring and performance on an automated flight deck* [Paper presentation]. 11th International Symposium on Aviation Psychology, Columbus, OH, United States.

Pak, R., Rovira, E., & McLaughlin, A. (2025). Polite AI mitigates user susceptibility to AI hallucinations. *Ergonomics*, *68*(10), 1735–1745. https://doi.org/10.1080/00140139.2024.2434604

Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors*, *52*(3), 381–410. https://doi.org/10.1177/0018720810376055

Park, H., & Lee, Y. (2024). The effect of text movement on eye movements in generative AI chatbots. *Archives of Design Research*, *37*(4), 181–197. https://doi.org/10.15187/adr.2024.08.37.4.181

Pattabhiramaiah, A., Mende, M., Gao, H., & Sridhar, S. (2026). Agentic AI and the new architecture of marketing relationships. *Journal of Marketing*. Advance online publication. https://doi.org/10.1177/00222429261481116

Pinhanez, C. S. (2017). Design methods for personified interfaces. In *Proceedings of the International Conference on Computer-Human Interaction Research and Applications (CHIRA 2017)* (pp. 27–38). SciTePress. https://doi.org/10.5220/0006487500270038

Poornikoo, M., & Øvergård, K. I. (2024). Model evaluation in human factors and ergonomics (HFE) sciences; case of trust in automation. *Theoretical Issues in Ergonomics Science*, *25*(4), 416–452. https://doi.org/10.1080/1463922x.2023.2233591

Rauchfleisch, A., & Jungherr, A. (2026). *Toward meaningful transparency for AI chatbots: Disclosing persuasive intent reduces persuasion* (arXiv:2608.11794v1). arXiv. https://doi.org/10.48550/arxiv.2608.11794

Riggs, S. L., & Sarter, N. (2016). The development and evaluation of countermeasures to tactile change blindness. *Human Factors*, *58*(3), 482–495. https://doi.org/10.1177/0018720815625739

Saenger, P. (1997). *Space between words: The origins of silent reading*. Stanford University Press. https://doi.org/10.1515/9781503619081 [Note 9]

Schilke, O., & Reimann, M. (2025). The transparency dilemma: How AI disclosure erodes trust. *Organizational Behavior and Human Decision Processes*, *188*, Article 104405. https://doi.org/10.1016/j.obhdp.2025.104405

Schotter, E. R., Tran, R., & Rayner, K. (2014). Don't believe what you read (only once): Comprehension is supported by regressions during reading. *Psychological Science*, *25*(6), 1218–1226. https://doi.org/10.1177/0956797614531148

Silvio, T. J. (2019). *Puppets, gods, and brands: Theorizing the age of animation from Taiwan*. University of Hawaii Press. https://doi.org/10.1515/9780824880989

Smith, T. J., & Henderson, J. M. (2008). Edit blindness: The relationship between attention and global change blindness in dynamic scenes. *Journal of Eye Movement Research*, *2*(2), Article 6, 1–17. https://doi.org/10.16910/jemr.2.2.6

Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory*, *5*(2), Article 26317877241257213. https://doi.org/10.1177/26317877241257213

Stark, L. (2024). Animation and artificial intelligence. In *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 1663–1671). ACM. https://doi.org/10.1145/3630106.3658995

Takayama, L., Dooley, D., & Ju, W. (2011). Expressing thought: Improving robot readability with animation principles. In *Proceedings of the 6th International Conference on Human-Robot Interaction (HRI '11)* (pp. 69–76). ACM. https://doi.org/10.1145/1957656.1957674

Tan, F. F.-Y., Messerschmidt, M. A., Yin, W., & Nov, O. (2026). The impact of response latency and task type on human-LLM interaction and perception. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)*. ACM. https://doi.org/10.1145/3772318.3790716

Wadi, D., & Ma, Y. (2026). *Whom do AI agents serve? Role-induced sponsorship bias in decision models and generative LLMs* (arXiv:2609.17989v4). arXiv. https://doi.org/10.48550/arXiv.2609.17989

Weinmann, M., Schneider, C., & vom Brocke, J. (2016). Digital nudging. *Business & Information Systems Engineering*, *58*(6), 433–436. https://doi.org/10.1007/s12599-016-0453-1

Wolfe, J. M. (2021). Guided Search 6.0: An updated model of visual search. *Psychonomic Bulletin & Review*, *28*(4), 1060–1092. https://doi.org/10.3758/s13423-020-01859-9


Zacks, J. M., Speer, N. K., Swallow, K. M., Braver, T. S., & Reynolds, J. R. (2007). Event perception: A mind–brain perspective. *Psychological Bulletin*, *133*(2), 273–293. https://doi.org/10.1037/0033-2909.133.2.273

[/DRAFTED]
