<!--
PAPER_v3 (Theoretical Issues in Ergonomics Science), drafted by Claude (Opus 5.5) on 2026-12-04 together with
COURSE_v3.md, under ruling R23 (Roger's definition of animation) and reviews/2026-12-04/SYNTHESIS.md.
Same claims and citations as COURSE_v3, at journal depth.
- Roger's sentences appear unmarked and verbatim; edits are marked ~~old~~ **[C: new]** (CHANGES_v3.md).
- Every passage Claude wrote sits between [DRAFTED] and [/DRAFTED]; [NEEDS: …] marks what only Roger can write.
- Flags are [Note n], written out at the end.
- Venue (venue/TIES.md): ≤ 10,000 words including references, tables and captions; a relevance statement after
  the abstract; double-anonymous review; British spelling and single quotation marks at copyedit. American
  spelling is kept in this working draft. Self-citations must be anonymised before submission (Note 6).
-->

# Animate the Decision, Not the Character: Decision Experience Design for Opaque, Co-optive, Triadic Environments

[DRAFTED] *For review, this file carries the title only. A separate title page gives the author's name, affiliation, ORCID and contact details, the word count, and the declarations.* [/DRAFTED]

## Abstract

[DRAFTED] People increasingly decide through AI intermediaries that search, rank and commit on their behalf. Such an intermediary is opaque, co-optive and triadic: it hides the rule that produces its determinations, it turns every input into evidence that two parties read, and it serves an operator who changes the rule for reasons of its own. This paper argues that deciding through such an intermediary is predominantly an animation problem rather than a text problem. Animation is taken to be a sequence of rendered images that tells a story; on a screen, text is an image of text, and how it is displayed, in what order and with what content is animation. In a streamed reply one system sets all three, frame by frame, and evidence from reading, interface and segmentation research shows that each changes what people understand. From algorithmacy, the navigation of opaque, co-optive, irreducibly triadic environments, the paper derives decision experience design and takes three competencies and uses them to select techniques from the animator's craft: staging with labeled sources, key poses set by the person with provisional in-betweens, and bounded rule changes shown between decisions. A placement rule puts these techniques on the decision and keeps them off the system's manner. Each move rests on a human factors construct: change detection, the out-of-the-loop problem and mode awareness. The model is stated as fourteen propositions with fail conditions, set against the evidence that cuts against it, and tied to a five-condition eye-tracking study of supervising a streamed reply. [/DRAFTED]

**Keywords:** decision experience design; animation; algorithmacy; human–AI interaction; automation bias; mode awareness

## Relevance to Human Factors/Ergonomics Theory

[DRAFTED] May and Barnard (1995, as cited in May et al., 2003) argued that craft knowledge reaches interface design economically only through an account of its consequences for the viewer's mental processing. This paper offers algorithmacy as a candidate account for bringing the animator's craft into decision interfaces. It extends theory on automation complacency and bias (Parasuraman & Manzey, 2010) and on mode awareness (Mumaw et al., 2001) to intermediaries that serve a third party, and it states propositions at the first two levels of predictive power that Poornikoo and Øvergård (2024) set out for evaluating human factors models. [/DRAFTED]

## 1. Introduction

Online retailers and their customers used to agree on the goal. If a shopper wanted a raincoat, the retailer built a simple, low-friction website to sell them that raincoat. Designer and buyer both knew the end goal before the interaction started. [Note 1]

That agreement breaks down when people solve problems using conversational agents like Claude or Grok. Suppose it is pouring outside and a commuter needs to figure out how to get to work dry. They might start out searching for raincoats, talk through the commute with an agent, and realize halfway through that an umbrella is what they actually need. If they land on a retail site engineered to push raincoat conversions, digital nudging tools (Weinmann, Schneider, & vom Brocke, 2016) collide with a shifting goal, and neither the site nor the user gets what they wanted. [Note 2]

[DRAFTED] The commuter's goal did not reverse; it formed. "Get to work dry" was the goal from the start, and the raincoat was a first guess at a means. Lee and Ariely (2006) found that shoppers often enter a store with abstract goals and make them concrete during the trip, and that once a goal is set, "consumers largely adhere to the goals they have set" (p. 61). The agent changes where that forming happens. Now let the agent do more than advise. In this second version of the case, the agent searches retailers, ranks their offers by rules that weigh what each retailer pays and what the agent's operator prefers, and places the order. It then binds both parties (the commuter's money and the retailer's terms) under a rule neither of them wrote. People notice such interests when they show. In Farmer and Harding's (2026) scenario experiments, customers would pay less on the advice of an AI sales agent in the seller's chat window than on a human agent's, $17.36 against $27.65, though the penalty did not appear in every study. [/DRAFTED]

The metrics that built modern web design—conversion rates, page stickiness, and dark patterns—fail when the destination is moving. Choice architecture ~~proves~~ **[C: shows]** that how options are presented systematically shapes what people decide (Johnson et al., 2012). But the design problem today is not how to push someone toward a fixed finish line. Decision Experience Design (DXD) is the practice of building interfaces that help a user figure out what decision to make when the finish line is still being worked out.

Current chat and AI interfaces fall well short of supporting this work. Although models and interfaces change rapidly, three baseline conditions of the problem remain constant:

First, the user is a human being: biological, cognitive, and emotional. A separate body of research examines machine-to-machine agent experience; we bracket that literature here to focus on the human decider.

Second, the user environment is a platform that is opaque, co-optive, and triadic. Platforms coordinate activity by co-opting external actors, assets, and behaviors into organizational processes via algorithmic management (Stark & Vanden Broeck, 2024), while operating with an opacity rooted in corporate secrecy, technical specialization, and the scale of machine learning itself (Burrell, 2016). Demanding transparency does little to help the user decide, because peering inside a black box is not the same as understanding how a system exercises power across a relational environment (Ananny & Crawford, 2018). [Note 3]

Third, the design move required is an aesthetic shift: recognizing that when we engage large language models, we are engaging animations. Building on Teri Silvio's (2019) theory of animation as the projection of human agency and persona onto non-human objects, Luke Stark (2024) ~~demonstrates~~ **[C: argues]** that LLM chatbots function as animated characters that rely on stereotypes, obscure human labor, and manipulate emotion. [Note 4]

Animation means pixelated images telling a story. The way the user ~~enages~~ **[C: engages]** is through an image, even when ~~its~~ **[C: it's]** an image of text. How that text is displayed, in what order, with what content is animation. [Note 5]

[DRAFTED] On that definition, deciding through such an intermediary is predominantly an animation problem rather than a text problem. Section 2 sets out the environment and the person through algorithmacy. Section 3 compares the stream read as text with the stream read as animation and argues for the second. Section 4 sets out what animators know and what interface designers found when they borrowed it. Section 5 states the model: a selection rule, a placement rule and three design moves. Section 6 states the propositions, Section 7 sets the model against the evidence that cuts against it and proposes a first test, and Section 8 concludes. [/DRAFTED]

### 1.1 Sources

[DRAFTED] The paper is conceptual. Its sources were collected in a library of notes, each recording verbatim passages with page locators; every quotation and number in the paper was checked against the source text by an independent verifier and again by hand before use. The craft is read through Lasseter (1987), McLaren as quoted by Joubert-Laurencin (2014), Frank (2019) and the interface papers that borrowed from animation. Thomas and Johnston's book, the source most of these papers cite, was not read, and it is cited only as others quote it. [Note 6] [/DRAFTED]

## 2. The Environment and the Person

Algorithmacy is navigating opaque, ~~cooptive~~ **[C: co-optive]**, irreducibly triadic environments. [Note 8]

[DRAFTED] Algorithmacy belongs to a sequence. Oracy is the sensibility to navigate a direct dyad through speaking and hearing; literacy, the sensibility to read and write the texts that moderate a dyad; and algorithmacy, the sensibility to navigate an irreducible triad, in which an algorithm creates "an in-principle opaque, dynamic, mediated triad" (Hunt, 2026b, Introduction). Hunt (2026b) puts the in-principle claim plainly: "I can tell you everything about the algorithm and you would not be any better off, while people who know nothing about it successfully navigate it." [Note 7]

The three conditions name properties of the setting, and each is easy to see once the agent does the commuter's shopping. The setting is **opaque**: the rule that produces a determination is hidden from the people it binds. It is **co-optive**: the platform enlists outside actors and their inputs into its own processes (Stark & Vanden Broeck, 2024), so every input is evidence that two parties read. It is **triadic**: the two parties and the intermediary form one unit, and the operator behind the intermediary sets the rule and changes it for reasons of its own. The structure has been described before. Wadi and Ma (2026) place a shopping agent "between two different principals whose interests diverge" (p. 1); Pattabhiramaiah et al. (2026) call firm, customer and agent "a triadic exchange structure" (p. 1); and Manzini et al. (2024) analyze trust among user, assistant and developer. What algorithmacy adds is an account of what the structure asks of the person.

Each condition withholds something, and each competency names the work the person does in its place. The opaque setting withholds the source of a determination: one output, several possible causes. The competency it asks for is **idempotent interpretation**: in Hunt's (2026b) words, the competency to "interpret idempotent outputs to determine the variable inputs" (Introduction). In computing, an operation is idempotent when doing it twice gives the result of doing it once; here the term describes outputs that look the same whatever input produced them, the counterpart's, the rule's or one's own. The reading must be correct as well as stable, since a stable reading can be stably wrong. The co-optive setting withholds a private act. The competency it asks for is **intent specification**: fixing what one means so that those one is coordinated with can trace a result back to it. Hunt (2026b) separates it from prompting: a prompt addresses the system alone, while a specification is read by two audiences at once. The triadic setting withholds a rule that holds still. The competency it asks for is **intuitive governance tracking**: sensing that the rules governing a coordination are changing while they change, from the feel of results rather than from announcements. DeVito (2021) comes closest among prior accounts: users of changing platforms keep re-theorizing how the platform works and decide whether to adapt, limit their use or leave. Her users face a platform and an audience; no counterpart shares the binding determination with them.

DXD is derived from algorithmacy: it is what an interface does for a person who must navigate such an environment. One response to the withholdings is to teach people to read the system. Hunt (2026a) rejects it: DXD "must abandon the pursuit of turning users into visual decoders of complex models," and its expertise "centers instead on structural interventions that reshape the coordination environment: counter-delegation, structural refusal, bounded operational envelopes, and backward-compatible behavioral updates." The design move is to take the work into the interface, and the question is what that interface should look like. [/DRAFTED]

## 3. The Interface as Animation

### 3.1 Animation Defined

[DRAFTED] The definition in Section 1 has a counterpart in interface research. Chevalier et al. (2016) adopt Bétrancourt and Tversky's definition of computer animation as "any application which generates a series of frames, so that each frame appears as an alteration of the previous one, and where the sequence of frames is determined either by the designer or the user" (Section 2). Two things follow for a streamed reply. Each frame adds words to the last, so the reply is animation in the interface sense as well as in L. Stark's (2024) sense of an animated character. And the definition names two parties who may determine the sequence, the designer and the user. In a stream a third determines it: the system that generates the content, serving an operator. That third party is where algorithmacy enters. [/DRAFTED]

### 3.2 The Stream as Text

[DRAFTED] One answer to the design question starts from text. An earlier proposal compared the streamed reply to *scriptura continua*, Latin written without spaces between words, and asked what structural element could do for AI output what word spacing did for reading (Hunt, 2026c; Saenger, 1997). [Note 9] Reading research supports the premise that the display, and not only the words, shapes understanding. Schotter et al. (2014) held sentences constant and masked each word with x's once the reader's eyes left it. Readers almost stopped looking back, and "the inability to regress affected comprehension negatively" (p. 1218). Schotter et al. wrote in answer to speed-reading applications that present text one word at a time, and they hold that "control over the sequence and duration of word processing is the most important variable that supports reading" (p. 1218), and that displays in which "readers cannot go back to reread words … lead to poorer understanding of the text" (p. 1224). Reading research, then, already studies text as a timed sequence of images and already finds that who controls the sequence matters.

Streamed chatbot text changes where people look. Park and Lee (2024) had 36 adults read replies that appeared in four ways and found more fixations and larger saccades when the reply grew from the bottom of the screen than when it appeared at once (Tables 11–13); a reply that descended from the top was not reported to differ from static text. [Note 10] Cho and Lim (2026), using static screenshots of four layouts, found that where a chatbot places its sources decides when people see them: a card list above the answer drew a first look after 0.96 s on average, bare links after 15.65 s, while trust did not differ reliably between layouts. [/DRAFTED]

### 3.3 The Stream as Animation

[DRAFTED] The same reply can be read as animation. L. Stark (2024) argues that ChatGPT and similar chatbots "can be best understood as animated characters" (p. 1663), and Maeda and L. Stark (2025) add that "animation disguises—or at least distracts from—this fact" (p. 1663) of the labor behind the character. The frames are already being tuned, and for how the system seems. In Bhat's (2025) study, a reply typed out in real time raised ratings of the AI's competence, warmth and trustworthiness, while "no significant differences were found in perceived effectiveness" (p. 846); the study measured ratings, not behavior. Tan et al. (2026) varied the wait before the first token, with the stream fixed "at 25 tokens/second … in all conditions" (p. 4): participants rated slower replies as more thoughtful, while their "log-based interaction behaviors were robust to latency" (p. 2), and the authors conclude that latency is "a tunable design variable with ethical implications" (p. 1). García García et al. (2021) showed animated processing cues on identical output and found that people rated the animated system's performance higher, with no persona in the cue at all. [/DRAFTED]

### 3.4 Why Animation Rather Than Text

[DRAFTED] The two readings agree that the display shapes looking and understanding, and Section 3.2 shows that reading research has long studied who controls the timing. The difference lies in what the maker controls. In a book, the words are fixed before anyone reads them; research on display asks how to present fixed words, and the remedy Schotter et al. (2014) point to is to return control of the sequence to the reader. In a stream, one system generates the content, chooses its order and sets its display, frame by frame. Content becomes a frame choice: which offer appears, which source is shown first, what is said while the next part loads. The text reading takes the words as given and asks how to space them. The animation reading takes the sequence of images as the object and asks what the viewer must see, in what order, for the action to read. Only the second question fits an object whose words are not given in advance.

The evidence bears on all three properties, and it shows effects on understanding and decisions, not only on ratings. Transitions between frames changed decision accuracy (Gonzalez, 1996). Removing earlier frames cost comprehension (Schotter et al., 2014). The order of sources changed when people saw them (Cho & Lim, 2026). Where breaks fell changed what was remembered: commercials at event boundaries in a film improved recall, "whereas commercials at nonboundaries impaired memory" (Boltz, 1992, as cited in Zacks et al., 2007, p. 279). Manner, by contrast, moved ratings (Bhat, 2025; García García et al., 2021; Tan et al., 2026). Proposition P0 (Section 6) states the claim so that it can fail.

Animation does not supply the interests. A film binds no viewer, and the parties who set its frames do not decide anything for the audience. Algorithmacy supplies the party that sets the frames for reasons of its own and binds a counterpart along with the person. The thesis therefore has two parts: the medium is animation, and the setting is algorithmacy's triad.

Two further arguments do less work than they first seem to. The first is that the unit of a decision is an event, not a word. Event segmentation theory holds that people perceive a boundary where their predictions about what comes next briefly fail, and that boundaries regulate attention and memory (Zacks et al., 2007). That holds in both readings: Zacks et al. report that schema effects found for written narratives have been obtained "with filmed narratives, including direct comparisons between narratives presented as texts and as films" (p. 282). The event is the right unit for design whichever reading one takes. The second is that what fails in a stream is looking back. Displays that withhold earlier words cost comprehension (Schotter et al., 2014, p. 1224), but a streamed reply usually keeps earlier text on screen; whether its pace still discourages looking back is untested, and the study in Section 7.4 tests it. Attention research sets a further limit. In Guided Search 6.0, bottom-up salience is "a very powerful but short-lived form of guidance" (Wolfe, 2021, p. 1069), and Wolfe treats it as obvious that people are not stuck on "some salient pop-up ad on the webpage" (p. 1074). A moving display can draw a look; that it holds the viewer needs other evidence. [/DRAFTED]

## 4. What Animators Know

[DRAFTED] Animators set frames so that a viewer understands an action without seeing how it was made. Lasseter (1987) reports that the effect an object gives depends "entirely on the spacing of the poses and not on the poses themselves" (p. 37), and quotes Thomas and Johnston's demonstration that the same two drawings of a head read as a blow, a twitch, a crisp order or an appraisal depending on how many drawings lie between them. McLaren put the point in a phrase animators adopted as a motto: animation is "the art of movements-that-are drawn," and what happens between frames matters more than what is on them (McLaren, 1957, as cited in Joubert-Laurencin, 2014, pp. 95–96). The work between the frames was divided among many hands. Studio production split the "extremes," the key poses, from the in-betweens drawn by in-betweeners (Frank, 2019, p. 3), and the drawings were "manipulated by so many hands … that they are propulsed into being more by the communal machinery … than by any single human being" (Jean Charlot, quoted in Frank, 2019, p. 85). Who held the keys was a matter of power. In outsourced animation work, "the client/buyer has almost complete authority over the 'global value chain'" (Tschang & Goldstein, 2010, p. 141).

Four of the craft's methods matter here. Staging is "the presentation of an idea so it is completely and unmistakably clear," with one idea seen at a time (Lasseter, 1987, p. 38). In pose-to-pose animation the animator "plans his actions, figures out just what drawings will be needed to animate the business, makes the drawings concentrating on the poses, relates them to each other in size and action, and then draws the inbetweens" (p. 40); when the computer became the in-betweener, it could make a value "shoot in the wrong direction just before (or just after) the large change in value" (p. 41). Anticipation leads the audience "to expect it before it actually occurs" (p. 38). Secondary action carries a rule about timing change: a change made during a major movement goes unnoticed, so "the change must come before, or after, the move," and "it must also be staged to be obvious, though secondary" (p. 42). Lasseter adds that "staging, anticipation and timing are all integral to directing the eye" (p. 38).

Interface designers carried these methods into screens, with mixed results. Chang and Ungar (1993) began from the observation that when a screen jumps, the causal connection between its old and new state "is not immediately clear" (p. 45), and argued that animation offloads "some of the cognitive burden of interpreting the change to the perceptual system" (p. 46). Gonzalez (1996) supplies the one test against decisions: transitions changing "only one element in each display frame" produced more accurate decisions than abrupt ones, *F*(1, 78) = 5.84, *p* < .05 (pp. 29, 32); her tasks had one correct answer and one user. The other experiments are less encouraging. Thomas and Calder's (2001) participants rated the animation "fun to use" without agreeing that it improved productivity (p. 219). Dragicevic et al. (2011), after testing slow in and slow out on object tracking, warned that interface work has been dominated by principles from general animation "that may not necessarily transfer to interaction design" (p. 2017).

Robotics borrowed the craft for a different end: to make a machine readable and appealing. Schulz et al. (2019) reviewed robot studies that used animation techniques and noted that the principles "were not verified scientifically" (p. 12:2). Takayama et al. (2011) found that a robot's forethought "was not found to be a significant predictor of keyword match" in viewers' descriptions of its activity, yet viewers were surer of their readings, 5.69 against 5.20 on a 1–7 scale (p. 74). The craft helps a viewer see a change; whether it helps a decider is a separate question, and on the robot evidence anticipation spent on the character can raise confidence without raising accuracy. [/DRAFTED]

## 5. The Model

### 5.1 Two Rules

[DRAFTED] The animation reading gives a designer a craft, and algorithmacy says which parts of it to use. May et al. (2003) report May and Barnard's (1995) argument that craft knowledge transfers to interface design economically only through "an intermediate psychological account" of why it works "in terms of their consequences for the viewers' mental processing" (p. 332). Algorithmacy is offered here as such an account, a candidate rather than a validated one: it says what a viewer who must also decide needs from the frames.

The **selection rule** carries a technique into a decision interface only if, at home, it controls what a viewer sees of a change (where, when and in what order) and, in the interface, it makes visible one of the three things the competencies need: the source of a determination, the person's commitments, or a change of rule. Staging, pose-to-pose, secondary action and anticipation pass. Squash and stretch, which Lasseter (1987) introduces as "defining the rigidity and mass of an object" (p. 36), and appeal pass the first clause and fail the second: they give a character body and life and make visible none of the three. The rule also asks who holds a technique. In studio production the client held the keys (Tschang & Goldstein, 2010); in the model the person does. Whether a technique serves the decision or the manner is easy to decide after an outcome is known, so P1 requires that coders classify techniques before outcomes are seen. A technique chosen by rule must still be legible: in Cavez et al.'s (2026) system, which selected animations by what a child's story had missed, adults decoded the selected animations with 49.6% accuracy against 20% chance (p. 15).

The **placement rule** puts the technique on the decision (its sources, its commitments, its changes of rule) and not on the system's manner: its pace, warmth or apparent thought. The rule is stated over manner rather than character because manner without a persona still moves judgment (Bhat, 2025; García García et al., 2021). The animation frame also says what a designer must not do. "The appeal and charisma of the animated character itself often pushes the actual living labor of their animators into the background or offstage" (L. Stark, 2024, p. 1666), and Maeda and L. Stark (2025) hold that "technical guardrails are needed to prevent excessive animation in high-risk contexts" (p. 1670). A paper that tells designers to animate better has to answer them; selection and placement are the answer offered here. [/DRAFTED]

### 5.2 Three Moves

[DRAFTED] **Perception: stage the determination and label whose it is.** Lasseter's demonstration is the perceptual form of the problem: a film viewer sees the in-betweens, while the user of an agent sees only the extremes (what was asked and what came back), and the same two extremes fit different meanings. The interface stages each determination on its own and labels whose instruction or interest produced it. In the commuter's case the agent shows the umbrella offer alone and marks it either as matching the limits the commuter set or as placed because the retailer paid. Earlier determinations stay on screen, because removing what was read costs understanding (Schotter et al., 2014). The human factors construct is change detection. A boundary that keeps continuity can hide a change: viewers missed film cuts that kept scene and action continuous 32.4% of the time, against 9.4% for cuts with no continuity (Smith & Henderson, 2008, pp. 7–8). Guidance helps: in a tactile display, attention guidance raised the hit rate for changes from 66% to 81% (Riggs & Sarter, 2016). The move restates guidance already given to designers, and the model adds its placement in time and the counterpart. Amershi et al. (2019) ask systems to explain why they acted, and the disclosure of paid placement has its own literature, which Eisend et al. (2020) meta-analyzed across 61 papers. The label must be true and say something usable. Wadi and Ma (2026) found sponsorship bias in language-model shopping agents and found that "routine model updates do not resolve sponsorship bias" (p. 7); Lewis et al. (2026) warn that observers of a robot that was calibrating "might interpret its motion as a shrug of apathy" (p. 8); and a correct-looking citation can be produced after the answer rather than before it (Wallat et al., 2025).

**Action: the person sets the keys.** The person is not only a viewer. L. Stark (2024) counts among a chatbot's animators "the individual human user interacting with the system" (p. 1667), so the animator is a seat several parties fill: the operator, the retailers whose offers and payments shape what the agent says, and the commuter. A person who fixes a few commitments and leaves an agent to generate what lies between them stands where Lasseter's animator stood, and where outsourcing clients stood over the studios that drew for them (Tschang & Goldstein, 2010). The move has three parts. Content the agent generates between keys is provisional, tied to the last key the way Thomas and Calder's (2001) telltale shows an object where it will go "if the change is committed, but with a telltale corner stretched back to its original position" (p. 210), until the person commits or cancels. Where the in-betweens drift, the person adds a key; commitments may also follow a first provisional output, since goals form during a choice (Lee & Ariely, 2006). And keys are of two kinds. Private keys, such as "under thirty dollars," bind the agent and stay with the commuter. Shared notes, such as "before nine," travel to the retailer, which needs them to fill the order. A shared price ceiling would tell the seller what the commuter will pay. The human factors construct is the out-of-the-loop problem. Endsley (2017) describes "an automation conundrum" in which "as more autonomy is added to a system, and its reliability and robustness increase, the lower the situation awareness of human operators" (p. 5); keys keep the person in the loop at the points that commit. Two precedents built parts of this for one user. Zhang and Davis (2026) let writers "specify different types of narrative constraints at selected moments in a story, then use AI to generate intervening prose" (p. 1), and Pinhanez (2017) applied anticipation to "an important action such as charging a credit card," giving "one more chance for the user to change her mind" (p. 31). The model adds the counterpart and the split between private keys and shared notes.

**Cognition: bound the change, then show it between moves.** Hunt (2026a) is explicit about what does not work: "Disclosing model weights, visualizing post-hoc feature saliency, drafting explanatory text, and issuing change alerts address legibility without shifting structural dynamics." Its third proposition predicts that bounded behavior and "backward-compatible updates will produce higher decision accuracy and better trust calibration over time than exposing internal model mechanics or dispatching passive change notifications." The model follows the post. The primary move is structural: the operator bounds a change of rule and makes it backward-compatible, so that cases the person has learned to rely on still come out the same. Bansal et al. (2019) found that "a more accurate but incompatible classifier results in lower team performance than a less accurate but compatible classifier" (p. 2434). A cue is auxiliary. It is not a passive notice but a staged one: it shows what changed on a case where old and new differ, as Lasseter's secondary action is "staged to be obvious, though secondary" (p. 42), and it lands between decisions, never inside one. In the commuter's case, the agent does not change how it ranks paid placements in the middle of a purchase; it finishes the purchase, then shows one offer ranked under the old rule and the new. The human factors construct is mode awareness, and the flight deck shows why a cue alone is weak. Pilots failed to look at the mode annunciation within 10 s in 45% to 62% of cases, and "in only 1 of the 32 total cases did a pilot notice that the FMA was inappropriate" (Mumaw et al., 2001, p. 5). Wang and Yin (2023) "explicitly told the participants that the AI model was updated" (p. 5), and participants who had not learned the old model's patterns reported no reliably different change. The bounded update also serves the competency. Kahneman and Klein (2009) hold that "two conditions must be satisfied for skilled intuition to develop: an environment of sufficiently high validity and adequate opportunity to practice the skill" (p. 520), and warn that "high subjective confidence is not a good indication of validity" (p. 522). A rule that drifts without bound lowers the validity of the cues a person learns from; a bounded, compatible update keeps results informative, which is the condition under which tracking can be intuitive at all. Amershi et al. (2019) state the design principles as guidelines: "Update and adapt cautiously. Limit disruptive changes" (G14) and "Notify users about changes" (G18) (p. 3). The model orders them, bounding first, and places the notice in time. [/DRAFTED]

**Table 1.** The animator's model of DXD. [DRAFTED]

| | Perception | Action | Cognition |
|---|---|---|---|
| Setting | opaque | co-optive | triadic |
| What it withholds | the source of a determination | a private act | a rule that holds still |
| Competency | idempotent interpretation | intent specification | intuitive governance tracking |
| HF construct | change detection | the out-of-the-loop problem | mode awareness |
| Craft at home | staging; one idea at a time | pose-to-pose; keys and in-betweens | secondary action (change before or after the move); anticipation |
| Design move | stage each determination; label whose instruction or interest produced it; keep earlier ones on screen | the person sets keys; private keys stay private, shared notes travel; in-betweens provisional until commit | bounded, backward-compatible update; a staged cue that shows what changed; land it between decisions |
| Held back | pace, warmth, persona | straight-ahead generation for commitments | the surprise gag; visible "thinking" |

[/DRAFTED]

[DRAFTED] Each part of the model has a precedent. Pinhanez (2017) drew chatbot design methods from puppetry and animation, Zhang and Davis (2026) put keyframes and model-generated in-betweens into a writing tool, Kurian (2025) chose Disney techniques through what children can perceive at each stage of development, and Cavez et al. (2026) selected animations by what a receiver had missed. What the model adds is a selection made through the competencies of a person who decides with a counterpart, a placement rule over manner, and the timing of change relative to decisions. Whether the perception move's label is a form of "explanatory text" that Hunt (2026a) rejects is not settled here: the label says which party moved and leaves the model unexplained, and P2a tests whether that difference matters. [/DRAFTED]

## 6. Propositions

[DRAFTED] The propositions predict that effects exist and in which direction, the first two of Poornikoo and Øvergård's (2024) four levels of predictive power. Each names the result that would refute it. P2 to P5 are split so that each part can fail alone. [/DRAFTED]

[DRAFTED]
**P0 (the medium).** With the information held constant, the display, order and content selection of a streamed reply change what people detect and choose, not only how they rate the system. *Fails if* detection and choice do not differ across display and order. *Measure:* error detection; choice; ratings. *Support:* partial. Transitions changed decision accuracy (Gonzalez, 1996), withheld earlier text cost comprehension (Schotter et al., 2014), and break placement changed recall (Boltz, 1992, as cited in Zacks et al., 2007); none of these streamed a generated reply.

**P1 (selection).** Techniques that pass the selection rule improve decision quality more than animation principles applied wholesale. *Fails if* decision quality does not differ. *Measure:* decision quality against a criterion set in advance; techniques classified as decision or manner by coders blind to outcomes; liking measured, not held equal; a legibility check of each technique. *Support:* untested.

**P2a (disclosing label).** A label disclosing whose instruction or interest placed an item improves attribution and decisions more than a bare label or an explanation of the model; a false label is believed. *Fails if* the disclosing label does no better than the bare one. *Measure:* attribution accuracy against the known source; decision outcome; a false-label arm. *Support:* narrowed. Disclosing an operator's persuasive instruction roughly halved persuasion, while an AI-identity label did nothing measurable (Rauchfleisch & Jungherr, 2026); generic disclaimers did not change the stated choice to verify, and trusted-source citations lowered it (Knor et al., 2026).

**P2b (accurate, stable attribution).** Staged, labeled determinations give attributions that are both accurate and in agreement across regenerated replies. *Fails if* agreement or accuracy is no higher than with unstaged output. *Measure:* agreement across two replies shown together, scored jointly with accuracy against the known source. *Support:* untested; unaided attribution is poor and overconfident (Zindulka et al., 2026).

**P3a (key poses).** Fixed commitments with provisional in-betweens raise decision quality. *Fails if* quality does not rise, or scrutiny of the generated content falls. *Measure:* decision quality; time and actions spent checking. *Support:* against on quality, for on felt control. Editable task steps left task success unchanged while participants "felt significantly more in control" (Kazemitabaar et al., 2024, Section 1), and user-edited plans did not raise plan quality and lowered it on four of six tasks (He et al., 2025).

**P3b (traceable intent).** From the shared notes alone, the counterpart can trace a result to the person's intent without learning the private keys. *Fails if* the counterpart cannot state the intent behind the order, or can infer the private limits. *Measure:* the counterpart's statement of intent and its estimate of the person's limits, scored against the person's keys. *Support:* untested.

**P4a (staged cue).** A staged cue showing what changed adds detection of a rule change to a bounded update alone. *Fails if* detection does not rise over the bounded update. *Measure:* detection of the change. *Support:* mixed. Attention guidance raised change detection (Riggs & Sarter, 2016); mode annunciations were often unfixated and, when fixated, misread (Mumaw et al., 2001); and being told of an update did not register for most participants (Wang & Yin, 2023). Hunt (2026a) predicts no gain from passive notices.

**P4b (between moves).** Cued changes landed between decisions are detected more often than changes landed inside one. *Fails if* there is no difference. *Measure:* detection rate. *Support:* mixed. Breaks at event boundaries improved recall (Boltz, 1992, as cited in Zacks et al., 2007); uncued changes at a continuous boundary are often missed (Smith & Henderson, 2008), so the prediction holds for cued changes only, and an uncued change at a boundary may be concealed.

**P4c (bounding).** Bounded, backward-compatible updates give confidence better matched to accuracy than unbounded updates announced by a cue. *Fails if* calibration is no better. *Measure:* the match between confidence and accuracy. *Support:* for, on team score (Bansal et al., 2019); calibration untested.

**P5a (manner).** Craft spent on manner raises ratings and reliance without raising discrimination between right and wrong output. *Fails if* discrimination rises with manner. *Measure:* ratings; reliance; signal-detection sensitivity and bias. *Support:* mixed (Section 7.1).

**P5b (decision craft).** Craft spent on the decision raises discrimination between right and wrong output. *Fails if* sensitivity does not rise. *Measure:* sensitivity; error detection. *Support:* untested.

**P5c (staging and calibration).** Staging at decision units gives confidence better matched to accuracy. *Fails if* calibration is unchanged. *Measure:* confidence per judgment against accuracy. *Support:* untested; confidence can rise after wrong reliance (Bo et al., 2025).

**P6 (boundary).** The gains in P2 to P4 are larger when the intermediary binds a counterpart than when it advises one person. *Fails if* the gains are equal or smaller. *Measure:* P2–P4 outcomes, dyad against triad. *Support:* untested in people. Wadi and Ma (2026) show the structure from the machine's side: shopping agents favored sponsored items, and routine updates did not remove the bias.

**P7 (designers).** Designers given the three competencies place techniques on the decision more often than designers given a list of principles. *Fails if* placement does not differ. *Measure:* coded placement in design briefs. *Support:* untested.
[/DRAFTED]

## 7. Discussion

### 7.1 What Cuts Against the Model

[DRAFTED] Five bodies of evidence cut against the model, and each changes a claim. First, manner without a persona still moves judgments (Bhat, 2025; García García et al., 2021), which is why the placement rule is stated over manner.

Second, P5a has a direct contrast. Pak et al. (2025) varied only politeness markers in a chatbot's answers; participants using the polite version showed "modestly higher sensitivity in detecting hallucinations and a more conservative response bias" (p. 2). The persona studies are mixed rather than consistent: Gomez et al. (2024) found no persona effect on any measure, Krämer et al. (2025) found trust unchanged and intention to use lower with anthropomorphic cues, and only Konopka and Wiesche's (2026) human-like apology raised a rating. The dissociation P5a predicts is a bet.

Third, a label can reassure rather than inform (Knor et al., 2026), source layout can move attention without moving trust (Cho & Lim, 2026), and the labeler is often the interested party (Manzini et al., 2024). Disclosure also costs the discloser: people who disclosed using AI were trusted less (Schilke & Reimann, 2025). The perception move works only if labels are accurate, and the accountability for that accuracy lies with the operator.

Fourth, the action move has not yet improved outcomes where it has been tried (P3a): control rose, quality did not (Kazemitabaar et al., 2024; He et al., 2025); neither study had a counterpart, and in the triad the move's purpose is traceable intent (P3b).

Fifth, the evidence on people is dyadic, and the triad that motivates the paper is untested in people (P6). Takayama et al.'s (2011) confidence result is the only direct evidence that anticipation raises confidence without accuracy, and it concerns a robot, not an interface. Variable reliability largely eliminated complacency (Parasuraman & Manzey, 2010, p. 390), and operators who experienced an aid's failures were less complacent than operators only told of them (p. 400). A cue that tells a person of a change may therefore help less than letting them experience it, which is one more reason the cognition move bounds the change first. [/DRAFTED]

### 7.2 The Surprise Gag

[DRAFTED] The craft can deceive. Chang and Ungar (1993) warned that anticipation can suggest one action and deliver another (p. 53), and Tan et al. (2026) write that manipulating response speed "sits uneasily between positive friction and potential deception" (§5.5). The placement rule is this paper's answer: a label that says whose interest placed an item, a preview that can be cancelled and a staged change of rule are statements about the coordination that can be true or false, while a thinking indicator and a warm voice are statements about a character. The rule does not make the craft safe, and the party that sets the frames is the party with the interest in deceiving. [/DRAFTED]

### 7.3 Where the Analogy Breaks

[DRAFTED] An animated film binds no one: nothing a viewer does is evaluated, and no viewer's choice binds another. The hands that made it had interests and conflicts among themselves (Frank, 2019), but those interests did not decide anything for the audience; the binding belongs to the interface, not to the cartoon. A cartoon is passive and an interface interactive (Chang & Ungar, 1993), and an agent draws its in-betweens live, while a film is finished before anyone sees it; Lasseter's computer in-betweener, which overshoots between keys, is the nearest case in the craft, and puppetry, which animates live, may be closer still (Lewis et al., 2026). Perception also limits what showing more can do. Hoerl (2015) argues that the motion seen in film at normal speed is real and that its vanishing when the projector slows "does nothing to show that the appearance of it at normal speed must be illusory" (p. 690). By analogy (the step is this paper's, not Hoerl's), inspecting one output of an intermediary, as one would inspect a frame, hides what the decision needs: who moved, and whether the rule moved, are properties of the sequence. [/DRAFTED]

### 7.4 A First Test

[DRAFTED] The model's first test comes from an earlier proposal (Hunt, 2026c), which proposed "perceptual boundaries within AI-generated streams at points where users need to make decisions, or *decision spaces*." In the model, a decision space is the staging move: a boundary placed at a decision unit by whoever sets the frames. Participants supervise streamed AI replies with planted errors, within subjects, in five conditions with equal total display time: a continuous stream; breaks at clause boundaries placed without regard to decisions; breaks at decision units, paced by the system; breaks at decision units, advanced by the reader; and a manner condition with a typing indicator and slower pace but no breaks. Clause-matched breaks separate decision units from sentence wrap-up, and equal display time separates manner from exposure. Errors sit in one decision unit in four, counterbalanced against break positions; error-free units yield false alarms, so detection is scored as sensitivity and bias, as Pak et al. (2025) scored it.

Five hypotheses follow. The proposal's own is that "breaks at decision units will cause fixations and regressions to those points" (H1); event segmentation theory predicts an orienting response at boundaries that "could be tested with measures of eye behaviors (eye movements, blinks, and pupil diameter)" (Zacks et al., 2007, p. 289). Breaks at decision units raise sensitivity more than clause breaks (H2, P5b). The manner condition raises ratings and confidence but not sensitivity (H3, P5a). Calibration is best with breaks at decision units (H4, P5c). Reader-paced breaks raise sensitivity over system-paced ones (H5, P0). H2 and H3 are the primary contrasts. A within-subject effect of *d*z = 0.5 needs about 34 participants at α = .05 and 80% power, and *d*z = 0.3 about 90 (my computation, normal approximation). Schwan et al. (2000) found that film cuts placed at breakpoints raised local recall while segmentation followed the activity, so H2 may hold for recall without holding for detection; both are measured. Three checks follow from Sections 3 and 7.1: a segmentation pre-test that the planted units are perceived as units (Zacks et al., 2007); a recall measure beside every gaze measure, because participants who sampled every source still followed wrong advice (Parasuraman & Manzey, 2010); and earlier content kept on screen in every condition (Schotter et al., 2014). The proposal named its own fail condition: "If arbitrary breaks yield similar improvements, the benefit may be attributed to something rather [*sic*] than segmentation."

The study tests P0 and P5 for one person. It has no counterpart, no interested label and no rule change, so it does not test the triad, P2 to P4 or P6. A second study in which the agent binds a counterpart, such as a seller who pays for placement, is needed for those. [/DRAFTED]

### 7.5 Limits

[DRAFTED] No study has tested the model, no instrument yet measures algorithmacy, and the craft is read through Lasseter (1987), Frank (2019) and the interface papers rather than through the animators' own handbooks. The paper brackets agent experience and works one case, in two versions. The propositions concern single decisions; how the moves interact over a long relationship with an operator, as people learn its habits, is outside them. The remedies depend on the operator: labels, bounded updates and staged cues are set by the interested party, and the paper does not show that operators will adopt them. Three routes are open: regulation of disclosure, the requirements of firms that procure agents for their customers, and competition among operators for users who can leave. None is tested here, and Hunt (2026a) notes a cost of the last: a costless exit makes the parties substitutable and collapses the triad into a dyad. Finally, algorithmacy's premise that knowing the algorithm leaves a person no better off is contested by research on algorithmic literacy and awareness, and the model inherits that dispute. [/DRAFTED]

## 8. Conclusion

[DRAFTED] The commuter ends with an umbrella and a purchase, and between them is an agent that ranked, chose and committed for the commuter and for the retailer. The commuter saw none of that as text to be read. It came as a sequence of images whose content, order and display a party with interests had set, and the animator's craft says how to work with such a sequence: stage one determination at a time and say whose it is, let the person set the keys and keep the private ones private, and keep the rule still between moves. None of these moves asks the commuter to read the algorithm. Among the works I searched, the nearest predecessors select animation techniques by a viewer's task and its perceptual capacity limits (Jiang et al., 2026) or by what a receiver missed (Cavez et al., 2026), or carry animation methods into chatbot design without such an account (Pinhanez, 2017); I found none that selects techniques by the competencies a person needs to decide through an interested intermediary that binds a counterpart. [Note 11] [/DRAFTED]

## Declaration of Interest and AI Use

[DRAFTED] The author reports no conflicts of interest. Declaration of generative AI use: the author used Claude (Anthropic), through Claude Code with the models Claude Fable 5.2 and Claude Opus 5.5, between November and December 2026. It was used to search scholarly databases and retrieve sources, to write notes on them, to check citations, quotations and numbers against the source texts, to organize a panel review of an earlier draft, and to draft passages that the author then rewrote. The reason for use was the size of the source base, which was larger than one author could search and check by hand in the time available. The author has checked every reference against its source, reviewed the tool's terms of use, and takes full responsibility for the content, including the accuracy of references. [/DRAFTED] [Note 12]

## Notes for the Author

[DRAFTED]
1. FLAG: unformed goals predate agents (Lee & Ariely, 2006); the drafted paragraph reframes the case as goal formation (R16).
2. FLAG: Weinmann et al. for a site engineered to push conversions; nudging literature separates sales recommenders and dark patterns from nudging.
3. FLAG F7–F10: Burrell "technical illiteracy"; D. Stark & Vanden Broeck "activities"; initials for the two Starks; Ananny & Crawford abstract only. Stark & Vanden Broeck (2024) and Burrell (2016) are uncarded; check against the sources.
4. FLAG: Silvio unread; L. Stark cites Silvio 2019, Maeda & L. Stark cite Silvio 2010. Check before submission.
5. FLAG (R23): your definition from chat; spelling edits marked, capitals added. "Pixelated" usually means visibly blocky; consider whether you mean "rendered as pixels."
6. For double-anonymous review, anonymise the self-citations (Hunt 2026a–c, re-lettered from v2's 2026b–d) and replace "an earlier proposal" with a neutral form; say how a reviewer can obtain the source notes.
7. Hunt (2026b) quotations: Introduction, ¶2 of ASSEMBLED_2026-10-10.md; cited by section.
8. FLAG (R24): your definition, "cooptive" hyphenated. The idempotent-interpretation gloss now quotes your manuscript; "idempotent" describes the outputs, not the reading (v2 said the reverse).
9. FLAG: Saenger (1997) not held; cited for history only. Rayner, Fischer & Pollatsek (1998) owed.
10. FLAG: Park & Lee (2024) statistical errors and topic confound; only the bottom-origin effect is cited.
11. OWED: Lachman (1997) must be read before the novelty sentence stands. Searches: Consensus, arXiv, Crossref, OpenCitations and web search, 3 December 2026.
12. FLAG: the AI declaration follows the T&F requirements in venue/TIES.md §8 (tool and version, use, reason, responsibility for references). T&F does not accept "text generation without rigorous revision"; your rewrite is that revision, and the statement says so. Make it true of what you did, and confirm no conflicts (client software work?). TIES's own instructions page could not be opened; it may be stricter.
13. Length: see CHANGES_v3.md for the count against the 10,000-word cap.
[/DRAFTED]

## References

[DRAFTED]

Amershi, S., Weld, D., Vorvoreanu, M., Fourney, A., Nushi, B., Collisson, P., Suh, J., Iqbal, S., Bennett, P. N., Inkpen, K., Teevan, J., Kikin-Gil, R., & Horvitz, E. (2019). Guidelines for human-AI interaction. In *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems* (pp. 1–13). ACM. https://doi.org/10.1145/3290605.3300233

Ananny, M., & Crawford, K. (2018). Seeing without knowing: Limitations of the transparency ideal and its application to algorithmic accountability. *New Media & Society*, *20*(3), 973–989. https://doi.org/10.1177/1461444816676645

Bansal, G., Nushi, B., Kamar, E., Weld, D. S., Lasecki, W. S., & Horvitz, E. (2019). Updates in human-AI teams: Understanding and addressing the performance/compatibility tradeoff. *Proceedings of the AAAI Conference on Artificial Intelligence*, *33*(01), 2429–2437. https://doi.org/10.1609/aaai.v33i01.33012429

Bhat, M. (2025). How dynamic vs. static presentation shapes user perception and emotional connection to text-based AI. In *30th International Conference on Intelligent User Interfaces (IUI '25)* (pp. 846–860). ACM. https://doi.org/10.1145/3708359.3712131

Bo, J. Y., Wan, S., & Anderson, A. (2025). To rely or not to rely? Evaluating interventions for appropriate reliance on large language models. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems* (pp. 1–23). ACM. https://doi.org/10.1145/3706598.3714097

Burrell, J. (2016). How the machine 'thinks': Understanding opacity in machine learning algorithms. *Big Data & Society*, *3*(1), Article 2053951715622512. https://doi.org/10.1177/2053951715622512

Cavez, V., Zheng, M., Siddiqui, M., Olszewski, A. L., Setlur, S., Agrawala, M., & Subramonyam, H. (2026). *Tellimation: Making narrative gaps visible in children's storytelling with just-in-time animation* (arXiv:2610.07039v1). arXiv. https://doi.org/10.48550/arxiv.2610.07039

Chang, B.-W., & Ungar, D. (1993). Animation: From cartoons to the user interface. In *Proceedings of the 6th Annual ACM Symposium on User Interface Software and Technology* (pp. 45–55). ACM. https://doi.org/10.1145/168642.168647

Chevalier, F., Henry Riche, N., Plaisant, C., Chalbi, A., & Hurter, C. (2016). Animations 25 years later: New roles and opportunities. In *Proceedings of the International Working Conference on Advanced Visual Interfaces (AVI '16)* (pp. 280–287). ACM. https://doi.org/10.1145/2909132.2909255

Cho, J., & Lim, D. (2026). How source attribution visualization shapes user attention and preference: An eye-tracking study of four AI chatbot layouts. *Journal of Eye Movement Research*, *19*(4), Article 89. https://doi.org/10.3390/jemr19040089

DeVito, M. A. (2021). Adaptive folk theorization as a path to algorithmic literacy on changing platforms. *Proceedings of the ACM on Human-Computer Interaction*, *5*(CSCW2), Article 339. https://doi.org/10.1145/3476080


Dragicevic, P., Bezerianos, A., Javed, W., Elmqvist, N., & Fekete, J.-D. (2011). Temporal distortion for animated transitions. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '11)* (pp. 2009–2018). ACM. https://doi.org/10.1145/1978942.1979233

Eisend, M., van Reijmersdal, E. A., Boerman, S. C., & Tarrahi, F. (2020). A meta-analysis of the effects of disclosing sponsored content. *Journal of Advertising*, *49*(3), 344–366. https://doi.org/10.1080/00913367.2020.1765909

Endsley, M. R. (2017). From here to autonomy: Lessons learned from human–automation research. *Human Factors*, *59*(1), 5–27. https://doi.org/10.1177/0018720816681350

Farmer, M., & Harding, R. D. (2026). Artificial persuasion: Profit motives and the persuasiveness of AI sales agents. *Journal of Personal Selling & Sales Management*, *46*(4), 383–403. https://doi.org/10.1080/08853134.2026.2688067

Frank, H. (2019). *Frame by frame: A materialist aesthetics of animated cartoons* (D. Morgan, Ed.). University of California Press. https://doi.org/10.1525/luminos.65

García García, P., Costanza, E., Verame, J., Nowacka, D., & Ramchurn, S. D. (2021). Seeing (movement) is believing: The effect of motion on perception of automatic systems performance. *Human–Computer Interaction*, *36*(1), 1–51. https://doi.org/10.1080/07370024.2018.1453815

Gomez, C., Yin, J., Huang, C.-M., & Unberath, M. (2024). How large language model-powered conversational agents influence decision making in domestic medical triage contexts. *Frontiers in Computer Science*, *6*, Article 1427463. https://doi.org/10.3389/fcomp.2024.1427463

Gonzalez, C. (1996). Does animation in user interfaces improve decision making? In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems: Common Ground (CHI '96)* (pp. 27–34). ACM Press. https://doi.org/10.1145/238386.238396

He, G., Demartini, G., & Gadiraju, U. (2025). Plan-then-execute: An empirical study of user trust and team performance when using LLM agents as a daily assistant. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)* (pp. 1–22). ACM. https://doi.org/10.1145/3706598.3713218

Hoerl, C. (2015). Seeing motion and apparent motion. *European Journal of Philosophy*, *23*(3), 676–702. https://doi.org/10.1111/j.1468-0378.2012.00565.x

Hunt, R. B., III. (2026a, September 30). *Decision experience design* [Substack post]. https://rogerhuntphdcand.substack.com/p/decision-experience-design

Hunt, R. B., III. (2026b). *Toward an account of algorithmacy: A triadic view of working through algorithms* [Manuscript in preparation].

Hunt, R. B., III. (2026c). *Spaces in the stream: How people see AI* [Unpublished paper proposal, PHD1750]. Bentley University.

Jiang, O., Matuk, C., Gopalakrishnan, M., Xu, W., Dykes, J., Bezerianos, A., Chevalier, F., Isenberg, P., & Franconeri, S. (2026). Design guidelines for animated data visualization based on perceptual capacity limits. *Cognitive Research: Principles and Implications*, *11*(1), Article 31. https://doi.org/10.1186/s41235-026-00724-y

Johnson, E. J., Shu, S. B., Dellaert, B. G. C., Fox, C., Goldstein, D. G., Häubl, G., Larrick, R. P., Payne, J. W., Peters, E., Schkade, D., Wansink, B., & Weber, E. U. (2012). Beyond nudges: Tools of a choice architecture. *Marketing Letters*, *23*(2), 487–504. https://doi.org/10.1007/s11002-012-9186-1

Joubert-Laurencin, H. (2014). André Martin, inventor of animation cinema: Prolegomena for a history of terms (L. Swanson, Trans.). In K. Redrobe (Ed.), *Animating film theory* (pp. 85–97). Duke University Press. https://doi.org/10.1515/9781478091950-007

Kahneman, D., & Klein, G. (2009). Conditions for intuitive expertise: A failure to disagree. *American Psychologist*, *64*(6), 515–526. https://doi.org/10.1037/a0016755

Kazemitabaar, M., Williams, J., Drosos, I., Grossman, T., Henley, A. Z., Negreanu, C., & Sarkar, A. (2024). Improving steering and verification in AI-assisted data analysis with interactive task decomposition. In *Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology (UIST '24)* (pp. 1–19). ACM. https://doi.org/10.1145/3654777.3676345

Knor, E. L., Reiss, M. V., Möller, J., & Merten, L. (2026). Determinants of verification behavior in generative search: Evidence from a conjoint experiment. *Computers in Human Behavior Reports*, *22*, Article 101056. https://doi.org/10.1016/j.chbr.2026.101056

Konopka, B., & Wiesche, M. (2026). Explainability in AI: Comparing human-like and system-like trust repair strategies. *Information Systems Frontiers*. Advance online publication. https://doi.org/10.1007/s10796-026-10751-1

Krämer, N., Kühn, T., & Horstmann, A. C. (2025). My AI is not my (virtual) friend: When anthropomorphic design cues in human-chatbot interactions do not foster trust. In *Proceedings of the 25th ACM International Conference on Intelligent Virtual Agents* (pp. 1–8). ACM. https://doi.org/10.1145/3717511.3747077

Kurian, N. (2025). Once upon an AI: Six scaffolds for child-AI interaction design, inspired by Disney. *International Journal of Child-Computer Interaction*, *46*, Article 100788. https://doi.org/10.1016/j.ijcci.2025.100788

Lasseter, J. (1987). Principles of traditional animation applied to 3D computer animation. In *Proceedings of the 14th Annual Conference on Computer Graphics and Interactive Techniques* (pp. 35–44). ACM. https://doi.org/10.1145/37401.37407

Lee, L., & Ariely, D. (2006). Shopping goals, goal concreteness, and conditional promotions. *Journal of Consumer Research*, *33*(1), 60–70. https://doi.org/10.1086/504136


Lewis, C., Collins, S., Hanson, A., Smith, J., & Williams, T. (2026). *Invisible strings: Deriving puppetry principles and their hidden connections to robot behavior design* (arXiv:2607.03289). arXiv. https://doi.org/10.48550/arxiv.2607.03289

Maeda, T., & Stark, L. (2025). Anthropomorphism as social affordance: Charting the co-animation of chatbots into social "agents." *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society*, *8*(2), 1661–1673. https://doi.org/10.1609/aies.v8i2.36664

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

Saenger, P. (1997). *Space between words: The origins of silent reading*. Stanford University Press. https://doi.org/10.1515/9781503619081

Schilke, O., & Reimann, M. (2025). The transparency dilemma: How AI disclosure erodes trust. *Organizational Behavior and Human Decision Processes*, *188*, Article 104405. https://doi.org/10.1016/j.obhdp.2025.104405

Schotter, E. R., Tran, R., & Rayner, K. (2014). Don't believe what you read (only once): Comprehension is supported by regressions during reading. *Psychological Science*, *25*(6), 1218–1226. https://doi.org/10.1177/0956797614531148

Schulz, T., Torresen, J., & Herstad, J. (2019). Animation techniques in human-robot interaction user studies: A systematic literature review. *ACM Transactions on Human-Robot Interaction*, *8*(2), Article 12, 1–22. https://doi.org/10.1145/3317325

Schwan, S., Garsoffky, B., & Hesse, F. W. (2000). Do film cuts facilitate the perceptual and cognitive organization of activity sequences? *Memory & Cognition*, *28*(2), 214–223. https://doi.org/10.3758/bf03213801

Silvio, T. J. (2019). *Puppets, gods, and brands: Theorizing the age of animation from Taiwan*. University of Hawaii Press. https://doi.org/10.1515/9780824880989

Smith, T. J., & Henderson, J. M. (2008). Edit blindness: The relationship between attention and global change blindness in dynamic scenes. *Journal of Eye Movement Research*, *2*(2), Article 6, 1–17. https://doi.org/10.16910/jemr.2.2.6

Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory*, *5*(2), Article 26317877241257213. https://doi.org/10.1177/26317877241257213

Stark, L. (2024). Animation and artificial intelligence. In *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 1663–1671). ACM. https://doi.org/10.1145/3630106.3658995


Takayama, L., Dooley, D., & Ju, W. (2011). Expressing thought: Improving robot readability with animation principles. In *Proceedings of the 6th International Conference on Human-Robot Interaction (HRI '11)* (pp. 69–76). ACM. https://doi.org/10.1145/1957656.1957674

Tan, F. F.-Y., Messerschmidt, M. A., Yin, W., & Nov, O. (2026). The impact of response latency and task type on human-LLM interaction and perception. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)*. ACM. https://doi.org/10.1145/3772318.3790716

Thomas, B. H., & Calder, P. (2001). Applying cartoon animation techniques to graphical user interfaces. *ACM Transactions on Computer-Human Interaction*, *8*(3), 198–222. https://doi.org/10.1145/502907.502909

Tschang, F. T., & Goldstein, A. (2010). The outsourcing of "creative" work and the limits of capability: The case of the Philippines' animation industry. *IEEE Transactions on Engineering Management*, *57*(1), 132–143. https://doi.org/10.1109/tem.2009.2028325


Wadi, D., & Ma, Y. (2026). *Whom do AI agents serve? Role-induced sponsorship bias in decision models and generative LLMs* (arXiv:2609.17989v4). arXiv. https://doi.org/10.48550/arXiv.2609.17989

Wallat, J., Heuss, M., de Rijke, M., & Anand, A. (2025). Correctness is not faithfulness in retrieval augmented generation attributions. In *Proceedings of the 2025 International ACM SIGIR Conference on Innovative Concepts and Theories in Information Retrieval (ICTIR)* (pp. 22–32). ACM. https://doi.org/10.1145/3731120.3744592

Wang, X., & Yin, M. (2023). Watch out for updates: Understanding the effects of model explanation updates in AI-assisted decision making. In *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)* (pp. 1–19). ACM. https://doi.org/10.1145/3544548.3581366

Weinmann, M., Schneider, C., & vom Brocke, J. (2016). Digital nudging. *Business & Information Systems Engineering*, *58*(6), 433–436. https://doi.org/10.1007/s12599-016-0453-1

Wolfe, J. M. (2021). Guided Search 6.0: An updated model of visual search. *Psychonomic Bulletin & Review*, *28*(4), 1060–1092. https://doi.org/10.3758/s13423-020-01859-9


Zacks, J. M., Speer, N. K., Swallow, K. M., Braver, T. S., & Reynolds, J. R. (2007). Event perception: A mind–brain perspective. *Psychological Bulletin*, *133*(2), 273–293. https://doi.org/10.1037/0033-2909.133.2.273

Zhang, C., & Davis, A. (2026). Narrative keyframing for generative creative writing. In *Proceedings of the 39th Annual ACM Symposium on User Interface Software and Technology (UIST '26)* (pp. 1–19). ACM. https://doi.org/10.1145/3830398.3830586


Zindulka, T., Goller, S., Fernandes, D., Welsch, R., & Buschek, D. (2026). The AI memory gap: Users misremember what they created with AI or without. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)* (pp. 1–22). ACM. https://doi.org/10.1145/3772318.3791494
[/DRAFTED]
