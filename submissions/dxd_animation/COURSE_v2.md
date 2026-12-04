<!--
COURSE_v2, drafted by Claude (Opus 5.5) on 2026-12-04 from SKELETON_v2.md under rulings R9, R14–R16, R20–R22.
- Roger's sentences (COURSE_PAPER.md / SOURCE.md Pass 2; his PHD1750 proposal v2) appear unmarked and verbatim.
- Changes to his sentences are marked ~~old~~ **[C: new]**; each is listed in CHANGES_v2.md with reason and source.
- Every passage Claude wrote sits between [DRAFTED] and [/DRAFTED]. Claude's sentences read as machine-made
  (Pangram, 29 Sep 2026): Roger should cut them and rewrite in his own words where they carry the argument;
  [NEEDS: …] marks the sentences only he can write.
- Fact flags and open checks are numbered [Note n] and written out under "Notes for the author".
- Every quotation and number traces to a hand-checked card in library/cards (key given in CHANGES_v2.md).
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

[DRAFTED] The commuter's goal did not reverse; it formed. "Get to work dry" was the goal from the start, and the raincoat was a first guess at a means. Lee and Ariely (2006) found that shoppers often enter a store with abstract goals and make them concrete during the trip, and that once a goal is set, "consumers largely adhere to the goals they have set" (p. 61). The agent changes where that forming happens. Suppose the agent also does the shopping: it searches retailers, ranks their offers by rules that weigh what each retailer pays and what the agent's operator prefers, and places the order. It then binds both parties—the commuter's money and the retailer's terms—under a rule neither of them wrote. [/DRAFTED]

The metrics that built modern web design—conversion rates, page stickiness, and dark patterns—fail when the destination is moving. Choice architecture ~~proves~~ **[C: shows]** that how options are presented systematically shapes what people decide (Johnson et al., 2012). But the design problem today is not how to push someone toward a fixed finish line. Decision Experience Design (DXD) is the practice of building interfaces that help a user figure out what decision to make when the finish line is still being worked out.

Current chat and AI interfaces fall well short of supporting this work. Although models and interfaces change rapidly, three baseline conditions of the problem remain constant:

First, the user is a human being: biological, cognitive, and emotional. A separate body of research examines machine-to-machine agent experience; we bracket that literature here to focus on the human decider.

Second, the user environment is a platform that is opaque, co-optive, and triadic. Platforms coordinate activity by co-opting external actors, assets, and behaviors into organizational processes via algorithmic management (Stark & Vanden Broeck, 2024), while operating with an opacity rooted in corporate secrecy, technical specialization, and the scale of machine learning itself (Burrell, 2016). Demanding transparency does little to help the user decide, because peering inside a black box is not the same as understanding how a system exercises power across a relational environment (Ananny & Crawford, 2018). [Note 4]

Third, the design move required is an aesthetic shift: recognizing that when we engage large language models, we are engaging animations. Building on Teri Silvio's (2019) theory of animation as the projection of human agency and persona onto non-human objects, Luke Stark (2024) ~~demonstrates~~ **[C: argues]** that LLM chatbots function as animated characters that rely on stereotypes, obscure human labor, and manipulate emotion. [Note 5]

[DRAFTED] This paper argues that deciding through such an intermediary is predominantly an animation problem rather than a text problem. A streamed reply can be read as text that needs better reading aids, or as frames whose pace, order and staging a party with interests of its own has set. The second reading is the one that explains what goes wrong for the decider, and it points to a body of craft that already knows how to work with frames. [NEEDS: Roger's own one- or two-sentence statement of this thesis, to replace the drafted one.] [/DRAFTED]

[DRAFTED] The argument matters for human factors because the failures it predicts are the familiar ones of automation use: people attend to what the display makes salient, accept advice they should have checked, and grow confident without growing accurate (Parasuraman & Manzey, 2010). The paper is a dissertation framework paper with a proposed study. The next section sets out the foundations: algorithmacy, the stream read as text, the stream read as animation, and what perception, cognition and human factors research say about each. The analysis then argues for the animation reading, builds a model with two rules and three design moves, and sets the model against the evidence that cuts against it. The last sections state the implications as testable propositions and connect them to my research agenda, including the eye-tracking study proposed for this course. [/DRAFTED]

## Relevant Theoretical Foundations

### Algorithmacy

[DRAFTED] Algorithmacy belongs to a sequence. Oracy is the sensibility to navigate a direct dyad through speaking and hearing; literacy, the sensibility to read and write the texts that moderate a dyad; and algorithmacy, the sensibility to navigate an irreducible triad, in which an algorithm creates "an in-principle opaque, dynamic, mediated triad" (Hunt, 2026c). Hunt (2026c) puts the in-principle claim plainly: "I can tell you everything about the algorithm and you would not be any better off, while people who know nothing about it successfully navigate it." [Note 6]

The three conditions name what the setting withholds, and each competency is the work the person does in its place. The setting is opaque: the rule that produces a determination is hidden from the people it binds. The competency it asks for is **idempotent interpretation**—a reading of which party produced an output (the counterpart, the rule or one's own input) that a second look, or a regenerated reply, would not change. The setting is co-optive: every input is evidence that two audiences read. The competency it asks for is **intent specification**—fixing what one means so that those one is coordinated with can trace a result back to it. The setting is triadic: an operator sets the rule and changes it for reasons of its own. The competency it asks for is **intuitive governance tracking**—sensing that the rules are changing while they change, from the feel of results rather than from announcements. Hunt (2026b) draws the design consequence: DXD expertise "centers instead on structural interventions that reshape the coordination environment." If knowing everything about the algorithm leaves a person no better off, explaining the algorithm cannot be the design move. [/DRAFTED]

### The Stream as Text

[DRAFTED] My course proposal began from text (Hunt, 2026d). It compared the streamed reply to *scriptura continua*, Latin written without spaces between words, and asked what structural element could do for AI output what word spacing did for reading (Saenger, 1997). [Note 7] Reading research supports the premise that the display, and not only the words, shapes understanding. Schotter, Tran and Rayner (2014) held sentences constant and masked each word with x's once the reader's eyes left it. Readers almost stopped looking back, and they answered comprehension questions less accurately than in normal reading; "the inability to regress affected comprehension negatively" (p. 1218). Streamed chatbot text changes how people look at it. Park and Lee (2024) had 36 adults read replies that appeared in four ways and found more fixations and larger saccades when the reply grew from the bottom of the screen than when it appeared at once (Tables 11–13). Cho and Lim (2026) found that where a chatbot places its sources decides when people see them: a card list above the answer drew a first look after 0.96 s on average, bare links after 15.65 s. [Note 8] [/DRAFTED]

### The Stream as Animation

[DRAFTED] The same reply can be read as animation. L. Stark (2024) argues that ChatGPT and similar chatbots "can be best understood as animated characters" (p. 1663). In a streamed reply the frames are literal, and someone sets them. Wu and Masson (2026) call the word-by-word reveal "a happy accident resulting from the underlying technology" and such reveals "glorified progress bars" (pp. 1–2). Yet the frames are already being tuned, and for how the system seems. In Bhat's (2025) study, a reply typed out in real time raised ratings of the AI's competence, warmth and trustworthiness, while "no significant differences were found in perceived effectiveness" (p. 846). Tan et al. (2026) varied response latency: participants rated slower replies as more thoughtful, while their "log-based interaction behaviors were robust to latency" (p. 2). They conclude that latency is "a tunable design variable with ethical implications" (p. 1). García García et al. (2021) showed animated processing cues on identical output and found that people rated the animated system's performance higher; the cue had no persona at all. [/DRAFTED]

[DRAFTED] Animators set frames for a different purpose: so that a viewer understands an action. Lasseter (1987) reports that the effect an object gives depends "entirely on the spacing of the poses and not on the poses themselves" (p. 37), and defines staging as "the presentation of an idea so it is completely and unmistakably clear" (p. 38). McLaren put the same point in a phrase that animators adopted as a motto: animation is "the art of movements-that-are drawn," and what happens between frames matters more than what is on them (McLaren, 1957, as transcribed in Joubert-Laurencin, 2014, pp. 95–96). The craft's methods are about the passage between states: staging one idea at a time, posing the key moments and filling in between them, and anticipating a change so that the viewer expects it before it occurs (Lasseter, 1987, pp. 38–42). Interface designers borrowed these methods for screens. Chang and Ungar (1993) argued that animation offloads "some of the cognitive burden of interpreting the change to the perceptual system" (p. 46), and Gonzalez (1996) found that gradual transitions changing "only one element in each display frame" produced more accurate decisions than abrupt ones, F(1, 78) = 5.84, p < .05 (pp. 29, 32). [/DRAFTED]

### Perception, Attention and Cognition

[DRAFTED] Two accounts of perception bear on a stream. Event segmentation theory holds that people perceive a boundary between events when their predictions about what comes next briefly fail, and that boundaries regulate attention and memory (Zacks et al., 2007). Boundaries that viewers perceive help them remember; breaks imposed elsewhere can hurt (Zacks & Tversky, 2003, as cited in Zacks et al., 2007). Guided Search 6.0 describes attention as directed by a priority map fed by five sources, one of which, bottom-up salience, is driven by the stimulus rather than the viewer's goal and is "a very powerful but short-lived form of guidance" (Wolfe, 2021, p. 1069). Wolfe adds that "it is obvious we can search effectively without becoming stuck on some salient pop-up ad on the webpage" (p. 1074), which is a caution against claiming that a moving display holds the eye.

Cognition adds two problems. People lose track of what came from the AI. A week after a writing task, Zindulka et al. (2026) found that people attributed an AI's idea that they had written up themselves to the AI in only 37.7% of cases (model-based), below chance, and people "systematically overestimated their performance" (p. 3). And the competency called intuitive has conditions. Kahneman and Klein (2009) hold that "two conditions must be satisfied for skilled intuition to develop: an environment of sufficiently high validity and adequate opportunity to practice the skill" (p. 520), and warn that "high subjective confidence is not a good indication of validity" (p. 522). [/DRAFTED]

### Human Factors: Attention, Reliance and Calibration

[DRAFTED] Parasuraman and Manzey (2010) integrate the research on automation complacency and automation bias and argue that both arise when attention shifts away from what an aid handles, under multiple-task load (p. 381). Two of their findings shape what a design can do. Experience of an aid's failures raised checking more than being told that it could fail, and in the studies they review, instructions and prompts to verify did not reduce automation bias. They also caution that looking is not processing: participants who sampled every source of information still followed wrong advice. Recent work on language models agrees that confidence and accuracy part easily. Bo, Wan and Anderson (2025) tested reliance interventions on 397 people and found that none raised accuracy on either task, while on one task confidence rose more after wrong reliance than after right reliance. [Note 9] [/DRAFTED]

## Analysis and Synthesis

### Why Animation Rather Than Text

[DRAFTED] The text reading and the animation reading agree on what happens to the eye: the display shapes looking and understanding. They differ on who sets the display, and that difference decides the argument. In the text reading, the stream is writing with poor spacing, and the remedy belongs to the reader or to a neutral typographer. In the animation reading, the pace, the typing-out, the "thinking" indicator and the order in which parts appear are frames chosen by a party with interests of its own. The evidence above shows that those choices already move ratings without moving behaviour (Bhat, 2025; Tan et al., 2026), and that a processing cue with no persona raises judged performance on identical output (García García et al., 2021). Reading research has no seat for the party who sets the timing; animation is defined by it. [NEEDS: Roger to confirm this is his argument, and to state it in his own sentences.]

Two further arguments do less work than I first expected. The first is that the unit of a decision is an event, not a word. That holds, but it holds in both readings: Zacks et al. (2007) apply one segmentation account to film and to narrative text, and report similar results for stories presented "as texts and as films" (p. 282). The event is the right unit for design whichever reading one takes. The second is that what fails in a stream is looking back. Schotter et al. (2014) show that removing what was read costs comprehension, but their mask was triggered by the reader's own eyes; no study I found tests a display that scrolls or reveals on its own clock. The claim that streaming constrains regressions is an analogy, and the proposed study is built to test it. [/DRAFTED]

### The Model: Two Rules and Three Moves

[DRAFTED] The animation reading gives a designer a craft, and algorithmacy says which parts of it to use. The **selection rule** carries a technique into a decision interface only if, at home, it does work the viewer would otherwise do—reading a change, expecting the next action, seeing the one idea that matters—and, in the interface, it does the work of one of the three competencies. A technique chosen by rule must still be legible: in Cavez et al.'s (2026) system, which selected animations by what a child's story had missed, adults decoded the selected animations with 49.6% accuracy against 20% chance (p. 15). The **placement rule** puts the technique on the decision—its sources, its commitments, its changes of rule—and not on the character's manner: its pace, warmth or apparent thought.

The three moves follow from the competencies (Table 1). For idempotent interpretation, the interface stages one determination at a time and labels whose instruction or interest produced it; earlier determinations stay on screen, because removing what was read costs understanding (Schotter et al., 2014). In the commuter's case the agent shows the umbrella offer alone, marked as matching the limits the commuter set or as placed because the retailer paid. For intent specification, the person sets the key poses—"under thirty dollars, before nine"—and what the agent generates between them stays provisional until the person commits, as Lasseter's (1987) animator drew the poses and left the in-betweens to others (p. 40). For intuitive governance tracking, the interface cues a change of rule before it lands and lands it between decisions, never inside one; Lasseter's rule was that a change made during a major movement goes unnoticed, so "the change must come before, or after, the move" (p. 42). [/DRAFTED]

**Table 1.** The animator's model of DXD, by course heading. [DRAFTED]

| | Perception | Action | Cognition |
|---|---|---|---|
| Setting | opaque | co-optive | triadic |
| What it withholds | the source of a determination | a private act | a rule that holds still |
| Competency | idempotent interpretation | intent specification | intuitive governance tracking |
| Craft at home | staging; one idea at a time | pose-to-pose; keys and in-betweens | anticipation; change before or after the move |
| Design move | stage each determination; label whose instruction or interest produced it; keep earlier ones on screen | the person sets keys; in-betweens provisional until commit; commitments may follow a first provisional output | cue the rule change and show what changed; land it between decisions |
| Held back | pace, warmth, persona | straight-ahead generation for commitments | the surprise gag; visible "thinking" |

[/DRAFTED]

### What Cuts Against the Model

[DRAFTED] Four bodies of evidence cut against the model, and each changes a claim. First, manner without a persona still moves judgments. García García et al. (2021) found the effect with a bare processing cue, and Bhat (2025) with typed-out text. The placement rule therefore has to be stated over manner, not over character: pace and process display belong on the side the rule holds back.

Second, the claim that craft spent on manner raises ratings without improving decisions has direct contrasts. Pak, Rovira and McLaughlin (2025) varied only politeness markers in a chatbot's answers; participants using the polite version showed "modestly higher sensitivity in detecting hallucinations and a more conservative response bias" (p. 2). Zhang and Abdullah (2026) report a small positive correlation between perceived anthropomorphism and expert-benchmarked decision quality (r = .18 to .24), a correlation and not an effect of a manipulated persona. Other studies found persona and apology manipulations raised ratings but not reliance or accuracy, and several manipulations were not perceived (Gomez et al., 2024; Konopka & Wiesche, 2026; Krämer et al., 2025). The dissociation is a bet, not a finding.

Third, a label can reassure rather than inform. Generic AI disclaimers did not change people's stated choice to verify an answer, and citing a trusted broadcaster lowered it by about six points (Knor et al., 2026, N = 1,417). Cho and Lim (2026) found that source layout moved attention without moving trust. A seat label helps only if it is true and says something the person can use; Rauchfleisch and Jungherr (2026) found that disclosing an operator's persuasive instruction roughly halved persuasion, while a bare AI-identity label was practically equivalent to no label, because 98% to 99% of participants already knew they faced an AI. The labeller is often the interested party (Manzini et al., 2024).

Fourth, the model's evidence is dyadic. No study I found binds a counterpart together with the person, so the triad that motivates the paper is untested. And the craft's anticipation, tested on robots, raised viewers' confidence without raising accuracy: forethought was not a significant predictor of correct readings, yet viewers were surer of them, 5.69 against 5.20 on a 1–7 scale (Takayama et al., 2011, p. 74). That is the gap Kahneman and Klein (2009) warn about, and it is why the cognition move cues the rule, not the motion.

Where the analogy breaks also matters. An animated film binds no one, and its "animator" is many hands, not a third party (Frank, 2019); the triad belongs to the interface. A film is finished before it is seen, while an agent draws its in-betweens live. The craft can also deceive: Tan et al. (2026) write that manipulating response speed "sits uneasily between positive friction and potential deception" (§5.5). [/DRAFTED]

## Implications

[DRAFTED] For research, the model is a set of propositions that can fail (Table 2). Following Poornikoo and Øvergård (2024), they predict direction, not size; each names its measure and the result that would refute it. P2 to P5 are split so that each part can fail alone.

For design, the implication is to put the craft on the decision and keep it off the character. Boundaries go at decision units, labels say whose instruction or interest placed an item, generated content between a person's commitments stays provisional, and a rule change is announced before it lands. Pace, warmth and a "thinking" display stay off the decision.

For human factors practice, the implication is to measure discrimination and calibration, not ratings. Pak et al.'s (2025) signal-detection measures—sensitivity to wrong answers and response bias—are the model, and confidence has to be scored against accuracy, as Bo et al. (2025) show it can move without it.

For organizations, whoever sets the labels and cues answers for their accuracy. Disclosure has a cost for the discloser—people who disclosed using AI were trusted less (Schilke & Reimann, 2025)—so the party best placed to label has a reason not to. [/DRAFTED]

**Table 2.** Propositions. [DRAFTED]

| | Proposition | Fails if | Measure | Support so far |
|---|---|---|---|---|
| P1 | Rule-selected techniques improve decisions more than principles applied wholesale | no difference | decision quality; liking measured | untested |
| P2a | A label disclosing whose instruction or interest placed an item beats a bare label and an explanation | no gain over a bare label | attribution accuracy; decision outcome; false-label arm | narrowed (Rauchfleisch & Jungherr, 2026) |
| P2b | Staged, labelled determinations give stable attributions across regenerated replies | agreement no higher | agreement across two replies | untested |
| P3a | Fixed commitments with provisional in-betweens raise decision quality | no gain, or less scrutiny | quality against a set criterion | untested |
| P3b | The counterpart can trace a result to the person's intent | counterpart cannot state it | counterpart's statement of intent | untested |
| P4a | An explicit cue before a rule change raises detection over silence | detection unchanged | detection against a calibrated standard | contrast: prompts to verify failed (Parasuraman & Manzey, 2010) |
| P4b | Changes landed between decisions are detected more than changes inside one | no difference | detection | untested |
| P4c | Cued changes give better-calibrated confidence | calibration unchanged | confidence against accuracy | untested |
| P5a | Craft on manner raises ratings and reliance without raising discrimination | discrimination rises with manner | ratings; reliance; sensitivity | mixed (Pak et al., 2025, against) |
| P5b | Craft on the decision raises discrimination | no rise | sensitivity; error detection | untested |
| P6 | The gains are larger when the intermediary binds a counterpart | no difference | P2–P4 outcomes, dyad against triad | untested |
| P7 | Designers given the competencies place techniques on the decision more often than designers given a list of principles | no difference | coded placement in design briefs | untested |

[/DRAFTED]

## Connection to Research Agenda

[DRAFTED] This paper is the design arm of my dissertation on algorithmacy. [NEEDS: Roger: one sentence on where DXD sits among the three dissertation papers.] The dissertation argues that coordination through an algorithm is a mediated triad that literacy's constructs do not reach; this paper asks what a designer does once that triad is recognized, and answers with a model the dissertation's measures can test.

It also revises my course proposal (Hunt, 2026d). The proposal argued that "observing AI in operation today is analogous to reading scriptura continua" and proposed "perceptual boundaries within AI-generated streams at points where users need to make decisions, or *decision spaces*," which "would serve three functions: 1) providing a visual target; 2) establishing event boundaries; and 3) facilitating efficient regression." The proposal was right about boundaries, attention and regressions. What changes is the frame. A decision space is not a space between words but a boundary placed in an animation by a party that sets the timing; it is the staging move of Table 1, and pace and typing indicators are manner, which the model holds back.

The first test keeps the proposal's design and adds one arm. Participants supervise a streamed AI response with planted errors under four conditions: a continuous stream; a stream broken at arbitrary points; a stream broken at decision units, with an equal number of breaks; and a manner arm with a typing indicator and slower pace but no decision content. Four hypotheses follow. The proposal's own: "breaks at decision units will cause fixations and regressions to those points" (H1). Breaks at decision units raise error detection more than arbitrary breaks (H2, P5b). The manner arm raises ratings and confidence but not detection (H3, P5a). Calibration is best in the decision-unit arm (H4, P4c). Three checks come from the foundations: a segmentation pre-test that the planted units are perceived as units (Zacks et al., 2007); a recall measure beside every gaze measure, because looking is not processing (Parasuraman & Manzey, 2010); and earlier content kept on screen in every arm (Schotter et al., 2014). The proposal named its own fail condition: "If arbitrary breaks yield similar improvements, the benefit may be attributed to something rather than segmentation." If the manner arm raises detection, P5a fails.

The study carries the course's four topics in one design: perception in where boundaries fall and what draws the eye, action in when the supervisor intervenes, cognition in attribution and confidence, and human factors in detection and calibration under automation. [/DRAFTED]

## Conclusion

[DRAFTED] The commuter ends with an umbrella and a purchase, and between them is an agent that ranked, chose and committed for the commuter and for the retailer. Read as text, the agent's reply needs better spacing. Read as animation, it is a sequence of frames whose timing a party with interests has set, and the animator's craft says how to work with such frames: stage one determination at a time and say whose it is, let the person set the keys, and change the rule between moves. The model offers no proof that these moves help; it offers propositions that say how to find out. I found no work that selects professional animation techniques through the competencies a person needs to decide through an opaque, binding, adaptive intermediary [Note 10]. [/DRAFTED]

## Statement on Generative AI Use

[DRAFTED] The author used Claude (Anthropic; Claude Code, models Fable 5.2 and Opus 5.5, November–December 2026) to search for and retrieve sources, to write notes on them, to check citations, quotations and numbers against the source texts, and to draft the passages marked as drafted. The introduction's argument and wording are the author's. [/DRAFTED] [Note 11]

## Notes for the Author

[DRAFTED]
1. VERIFY: instructor's name and title as the course lists them, and the due date.
2. FLAG (S10 §2): "Designer and buyer both knew the end goal" — Lee & Ariely (2006) show shoppers arriving with unformed goals long before agents. The drafted paragraph after it reframes the case as goal formation (R16); you may prefer to cut or soften this sentence.
3. FLAG (S10 §2): Weinmann et al. (2016) is cited for a site "engineered to push raincoat conversions"; the IS nudging literature separates sales recommenders and dark patterns from nudging (bartosiak2026toward, §2.3.1, p. 7).
4. FLAG F7–F10 (carried from v1): Burrell's term is "technical illiteracy"; D. Stark & Vanden Broeck write "activities"; give initials for the two Starks; Ananny & Crawford's argument concerns accountability (abstract read only). Stark & Vanden Broeck (2024) and Burrell (2016) have no cards in this paper's library; check these sentences against the sources before submission.
5. FLAG F2–F3: Stark argues rather than demonstrates (changed); Silvio's definition reaches the library only through Stark (Silvio unread).
6. VERIFY: Hunt (2026c) is a manuscript; give page or section numbers for the two quotations.
7. FLAG: Saenger (1997) is not held (no Bentley e-book); it is cited only for the history, as the proposal cites it. Rayner, Fischer & Pollatsek (1998) is owed (ScienceDirect CAPTCHA) and is not cited until read.
8. FLAG: Park & Lee (2024) report statistical errors (swapped F rows in §5.2(1); p = .060 printed as .052 and counted as an effect; one-tailed t-tests unstated), and each movement type had its own topic. Only the bottom-origin effect from Tables 11–13 is cited.
9. FLAG: Bo et al.'s (2025) "calibration" is a change in a 1–5 confidence rating; their LSAT accuracy figures disagree between text and figure and are not cited.
10. OWED: Lachman (1997), an MIT thesis that maps character animation onto computer interfaces, must be read before this novelty sentence stands. Searches: Consensus, arXiv, Crossref, OpenCitations and web search, 3 December 2026; OpenAlex and Semantic Scholar did not answer.
11. FLAG: the AI-use statement must match what you did; edit it after your revision.
12. Your introduction paragraphs on McLaren and the three properties of animation (COURSE_PAPER.md lines 47–57) are not carried into this version: the McLaren date and wording were wrong (F1; corrected source now in the Foundations), "literal missing frames" and "locks in" are contradicted by Frank (2019) and Hoerl (2015), and "must learn" has no source. CHANGES_v2.md lists each. Restore any of them in your own words if you want them.
13. Course-proposal of record: `../phd1750_ericson/proposal.md` (approved 6 Oct) is the DIAL re-coding; the Spaces proposal v2 cited here as Hunt (2026d) is a different document. Confirm which one Professor Ericson approved for this paper, and the date for the Hunt (2026d) entry.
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

Frank, H. (2019). *Frame by frame: A materialist aesthetics of animated cartoons* (D. Morgan, Ed.). University of California Press. https://doi.org/10.1525/luminos.65

García García, P., Costanza, E., Verame, J., Nowacka, D., & Ramchurn, S. D. (2021). Seeing (movement) is believing: The effect of motion on perception of automatic systems performance. *Human–Computer Interaction*, *36*(1), 1–51. https://doi.org/10.1080/07370024.2018.1453815

Gomez, C., Yin, J., Huang, C.-M., & Unberath, M. (2024). How large language model-powered conversational agents influence decision making in domestic medical triage contexts. *Frontiers in Computer Science*, *6*, Article 1427463. https://doi.org/10.3389/fcomp.2024.1427463

Gonzalez, C. (1996). Does animation in user interfaces improve decision making? In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems: Common Ground (CHI '96)* (pp. 27–34). ACM Press. https://doi.org/10.1145/238386.238396

Hunt, R. B., III. (2026b, September 30). *Decision experience design* [Substack post]. https://rogerhuntphdcand.substack.com/p/decision-experience-design

Hunt, R. B., III. (2026c). *Toward an account of algorithmacy: A triadic view of working through algorithms* [Manuscript in preparation].

Hunt, R. B., III. (2026d). *Spaces in the stream: How people see AI* [Unpublished paper proposal, PHD1750]. Bentley University. [Note 13]

Johnson, E. J., Shu, S. B., Dellaert, B. G. C., Fox, C., Goldstein, D. G., Häubl, G., Larrick, R. P., Payne, J. W., Peters, E., Schkade, D., Wansink, B., & Weber, E. U. (2012). Beyond nudges: Tools of a choice architecture. *Marketing Letters*, *23*(2), 487–504. https://doi.org/10.1007/s11002-012-9186-1

Joubert-Laurencin, H. (2014). André Martin, inventor of animation cinema: Prolegomena for a history of terms (L. Swanson, Trans.). In *Animating film theory* (pp. 85–97). Duke University Press. https://doi.org/10.1515/9781478091950-007

Kahneman, D., & Klein, G. (2009). Conditions for intuitive expertise: A failure to disagree. *American Psychologist*, *64*(6), 515–526. https://doi.org/10.1037/a0016755

Knor, E. L., Reiss, M. V., Möller, J., & Merten, L. (2026). Determinants of verification behavior in generative search: Evidence from a conjoint experiment. *Computers in Human Behavior Reports*, *22*, Article 101056. https://doi.org/10.1016/j.chbr.2026.101056

Konopka, B., & Wiesche, M. (2026). Explainability in AI: Comparing human-like and system-like trust repair strategies. *Information Systems Frontiers*. Advance online publication. https://doi.org/10.1007/s10796-026-10751-1

Krämer, N., Kühn, T., & Horstmann, A. C. (2025). My AI is not my (virtual) friend: When anthropomorphic design cues in human-chatbot interactions do not foster trust. In *Proceedings of the 25th ACM International Conference on Intelligent Virtual Agents* (pp. 1–8). ACM. https://doi.org/10.1145/3717511.3747077

Lasseter, J. (1987). Principles of traditional animation applied to 3D computer animation. In *Proceedings of the 14th Annual Conference on Computer Graphics and Interactive Techniques* (pp. 35–44). ACM. https://doi.org/10.1145/37401.37407

Lee, L., & Ariely, D. (2006). Shopping goals, goal concreteness, and conditional promotions. *Journal of Consumer Research*, *33*(1), 60–70. https://doi.org/10.1086/504136

Manzini, A., Keeling, G., Marchal, N., McKee, K. R., Rieser, V., & Gabriel, I. (2024). Should users trust advanced AI assistants? Justified trust as a function of competence and alignment. In *The 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24)* (pp. 1174–1186). ACM. https://doi.org/10.1145/3630106.3658964

Pak, R., Rovira, E., & McLaughlin, A. (2025). Polite AI mitigates user susceptibility to AI hallucinations. *Ergonomics*, *68*(10), 1735–1745. https://doi.org/10.1080/00140139.2024.2434604

Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors*, *52*(3), 381–410. https://doi.org/10.1177/0018720810376055

Park, H., & Lee, Y. (2024). The effect of text movement on eye movements in generative AI chatbots. *Archives of Design Research*, *37*(4), 181–197. https://doi.org/10.15187/adr.2024.08.37.4.181

Poornikoo, M., & Øvergård, K. I. (2024). Model evaluation in human factors and ergonomics (HFE) sciences; case of trust in automation. *Theoretical Issues in Ergonomics Science*, *25*(4), 416–452. https://doi.org/10.1080/1463922x.2023.2233591

Rauchfleisch, A., & Jungherr, A. (2026). *Toward meaningful transparency for AI chatbots: Disclosing persuasive intent reduces persuasion* (arXiv:2608.11794v1). arXiv. https://doi.org/10.48550/arxiv.2608.11794

Saenger, P. (1997). *Space between words: The origins of silent reading*. Stanford University Press. https://doi.org/10.1515/9781503619081 [Note 7]

Schilke, O., & Reimann, M. (2025). The transparency dilemma: How AI disclosure erodes trust. *Organizational Behavior and Human Decision Processes*, *188*, Article 104405. https://doi.org/10.1016/j.obhdp.2025.104405

Schotter, E. R., Tran, R., & Rayner, K. (2014). Don't believe what you read (only once): Comprehension is supported by regressions during reading. *Psychological Science*, *25*(6), 1218–1226. https://doi.org/10.1177/0956797614531148

Silvio, T. J. (2019). *Puppets, gods, and brands: Theorizing the age of animation from Taiwan*. University of Hawaii Press. https://doi.org/10.1515/9780824880989

Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory*, *5*(2), Article 26317877241257213. https://doi.org/10.1177/26317877241257213

Stark, L. (2024). Animation and artificial intelligence. In *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 1663–1671). ACM. https://doi.org/10.1145/3630106.3658995

Takayama, L., Dooley, D., & Ju, W. (2011). Expressing thought: Improving robot readability with animation principles. In *Proceedings of the 6th International Conference on Human-Robot Interaction (HRI '11)* (pp. 69–76). ACM. https://doi.org/10.1145/1957656.1957674

Tan, F. F.-Y., Messerschmidt, M. A., Yin, W., & Nov, O. (2026). The impact of response latency and task type on human-LLM interaction and perception. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)*. ACM. https://doi.org/10.1145/3772318.3790716

Weinmann, M., Schneider, C., & vom Brocke, J. (2016). Digital nudging. *Business & Information Systems Engineering*, *58*(6), 433–436. https://doi.org/10.1007/s12599-016-0453-1

Wolfe, J. M. (2021). Guided Search 6.0: An updated model of visual search. *Psychonomic Bulletin & Review*, *28*(4), 1060–1092. https://doi.org/10.3758/s13423-020-01859-9

Wu, J., & Masson, D. (2026). *AInimation: Animating from prompt to AI-generated responses* (arXiv:2607.18507v1). arXiv. https://doi.org/10.48550/arxiv.2607.18507

Zacks, J. M., Speer, N. K., Swallow, K. M., Braver, T. S., & Reynolds, J. R. (2007). Event perception: A mind–brain perspective. *Psychological Bulletin*, *133*(2), 273–293. https://doi.org/10.1037/0033-2909.133.2.273

Zhang, Q., & Abdullah, F. (2026). AI chatbot anthropomorphism and consumer decision-making: A dual-pathway calibration model. *Behavioral Sciences*, *16*(8), 1269. https://doi.org/10.3390/bs16081269

Zindulka, T., Goller, S., Fernandes, D., Welsch, R., & Buschek, D. (2026). The AI memory gap: Users misremember what they created with AI or without. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)* (pp. 1–22). ACM. https://doi.org/10.1145/3772318.3791494
[/DRAFTED]
