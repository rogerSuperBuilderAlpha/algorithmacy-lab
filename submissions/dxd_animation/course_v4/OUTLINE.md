# Outline for the course paper (v4)

Written by hand by Claude (Opus 5.5), 7 December 2026. Each paragraph names the model paragraph it follows
(P-numbers from the model analysis kept outside the repo, `~/iit-playground/dxd_animation_local/sbs_vera/MODEL.md`),
then one line per planned sentence: its move, its claim, and the card behind it. Keys are cards in
`../library/cards/` unless marked. Budget: about 5,500 body words (M4).

**Departure from the plan, stated:** the plan asked for one entry per sentence with the model sentence it
answers. Entries are one per sentence here, but they name the model *paragraph* and the sentence's move, not a
model sentence number, because the model analysis numbers moves within paragraphs (S1, S2…) and the course
paper's paragraphs are shorter.

## Title and abstract

Title: **Stop-Motion Lessons for Designing Conversational AI** (follows "Theatrical Improvisation: Lessons for
Organizations").
Abstract (~150 words, outside the count): metaphor stated; similarities and differences; three lessons;
each lesson in one clause; what is untested.

## 1. Introduction (~750 words; model P1–P6)

**¶1.1 (P1, standing shown by named authors).**
- S1 claim: conversational AI is now described as a performance staged for its user. Stark 2024 (chatbot as animated character); Jones 2026.
- S2 a second author: Stark's "final uncompensated animator" (the user does part of the animating). stark2024animation §3.1.
- S3 a third: designers already borrow from stage magic and puppetry for chatbots and robots. siskind2024would; pinhanez2017design; lewis2026invisible.

**¶1.2 (P2, gap in steps).**
- S1 design interest ahead of evidence: borrowings are many, tests few. schulz2019animation (27 robot studies, most use a few principles).
- S2 the borrowings come from drawn animation, live puppetry and magic. chang1993animation; bates1994role; pinhanez; siskind.
- S3 what drawn-animation principles do: make change on a screen easy to follow (Chang and Ungar). chang1993animation p. 46.
- S4 what they leave out: who moves the figure and what the audience knows about it. (my reading; Lewis et al. say Disney principles work at "low level animation mechanics", p. 1).
- S5 the disclosure studies, which do address that, disagree. luo2019frontiers; gallegos2026labeling; rauchfleisch2026toward.
- S6 consequently the need: an account of how a craft handles a hidden operator and a knowing audience.

**¶1.3 (P3, approach among prior transfers).**
- S1 I build on stop-motion animation to address it.
- S2 stop motion has entered HCI once, as a prototyping method. madill2025playing; Bonanni and Ishii 2009 (named in review §6, not carded — cite through GAP_CHECK_8? No: drop Bonanni, keep Madill).
- S3 I found no work that carries its craft to conversational AI (search record). GAP_CHECK_8.

**¶1.4 (P4, source chosen over a named rival for one property).**
- S1 why stop motion over drawn animation and live puppetry: one property, the hidden act between frames.
- S2 Tillis: the manipulation is "hidden away" between frames; all one sees is "the effect of its movement". tillis1999art pp. 191–192.
- S3 contrast: a live puppeteer moves the puppet in view (Tillis 1996 p. 113; bunraku); drawn animation has no made object to move (Tillis 1999 p. 190).
- S4 the AI user is in the same place: sees the reply, never its making.
- S5 limit: Ivins-Hulley gives the hidden act to animated film generally (¶6); I keep stop motion because its puppet is a made object the audience knows exists (Purves p. 104).
- S6 Cornelissen's test, met: two domains far apart, a correspondence at the level of structure (operator, figure, audience). cornelissen2004 p. 719 (model_search read).

**¶1.5 (P5, question, method, first claim).**
- S1 RQ: What can designers of conversational AI learn from stop-motion animators?
- S2 method: I read animators' teaching books and interviews and the scholarship on stop motion and puppetry, and drew out ten strategies on which they agree. REVIEW_RUN8 §4.
- S3 earlier borrowings took techniques; this one takes the relation between maker and audience.
- S4 first claim: the animators' aim is not to make the audience believe the puppet is alive but to make it respond while knowing it is made.

**¶1.6 (P6, roadmap).** Three sentences: define both; three lessons; implications, agenda, conclusion.

## 2. Relevant Theoretical Foundations (~1,500 words; model P7–P19)

**¶2.1 (P7–P9, widen both concepts in parallel).**
- S1 animation is usually pictured as drawings in motion; scholars give it a wider sense. Silvio via Stark.
- S2 Silvio's definition (projection outward), as Stark quotes it.
- S3 Stark applies it to chatbots: "a persuasive, sophisticated textual animation". stark2024animation p. 3.
- S4 R23: on a screen, text is an image of text; an AI reply is pictures in sequence that tell a story. (the paper's own premise; not a citation)
- S5 However, not all screen text is animated in this sense: a stored page is not; a reply composed for this user is. (my reading)
- S6 hook.

### 2.1 Defining Stop-Motion Animation (model P10–P12)

**¶2.2 (P10, short history naming teachers) → compressed.**
- S1 stop motion: a physical puppet moved by hand between exposures. shaw2017stop p. 1; purves.
- S2 puppets and the digital turn: printed replacement faces, digital rig removal. mihailova2021coraline p. 3; shaw p. 6; maselli2018evolution.
- S3 the teachers: Purves (2012), Shaw (2017), Gasek (2013), and studio heads in interviews (Knight). Note Purves edited guests; Shaw quotes Purves.

**¶2.3 (P11, definition by the craft's authorities).**
- S1 Purves: the animator steps into the black frame between exposures (p. 3) — quote p. 9 ("fluid continual performance … clumsy and disjointed affair").
- S2 "An animator is an actor, just a rather slow one" (p. 11)? Card summary has it; Loci item 5 does not. Use p. 11 "We have to tell the story of a movement more clearly" instead, or check text layer before quoting.
- S3 Knight: "Every shot is essentially a performance from beginning to end in slow motion." sarto2026why.

**¶2.4 (P12, compress into terms the paper carries).**
- S1 two features carried: the hidden act and the made figure.
- S2 the hidden act glossed (Tillis's "intangibly moved", p. 192).
- S3 the made figure glossed: audiences know; Purves p. 104 quote.
- S4 scholars name the audience's state: Wilson p. 150; Sussman p. 92 ("simultaneous belief and skepticism"); Ivins-Hulley ¶2. I call it double awareness.
- S5 the practitioners' phrase is "suspension of disbelief" (Purves p. 4); I keep the scholars' description because it keeps both halves.
- S6 rival: Coghlan argues the phrase fits human responses to machines less well (p. 9) and that the switch is between engagement and disengagement, not beliefs (p. 15 fn 22).
- S7 limit: no study measures this state in film audiences; the accounts are argument. One gaze study of live puppetry: Díaz Barriga, 20.67% (n = 10).
- S8 hook to AI.

### 2.2 Defining Algorithmacy and the AI Exchange (model P13–P19)

**¶2.5 (P13, target phenomenon in named cases).**
- S1 the AI exchange is staged: one system selects and orders what the user sees. epstein2015search; hur2026converting (run 7) — order changed choices.
- S2 the production is spread over many people: Stark's list (staff, raters, moderators, authors). stark2024animation §3.1.
- S3 a field case: Gnewuch et al.'s chatbot "Lisa" with a team behind it, stepping in in 60.8% of chats. gnewuch2024more p. 8.

**¶2.6 (P14, where target differs from source).**
- S1 Whereas the film audience bought a ticket to a fiction, the user came for an answer.
- S2 the film is fixed before anyone sees it; the reply is made for one user at one moment. (my reading; Knight "progressive rather than iterative" for contrast)
- S3 the AI user responds and so shapes the next frame; the film audience does not. stark §3.1, maeda §3.1.1 ("co-produced").

**¶2.7 (P15–P16, definitions surveyed, then the paper's own).**
- S1 I use algorithmacy, defined as navigating opaque, co-optive, irreducibly triadic environments (R24; Roger's term).
- S2 opaque: the user cannot see the making. maeda §3.1.3 ("it is the creation process and incentives that are opaque"); clark2023social §8.2 ("their controls are hidden").
- S3 co-optive: Stark and Vanden Broeck: on platforms actors "are co-opted" (p. 1). I extend it to the user who animates, unpaid (Stark §3.1) — my reading.
- S4 triadic: Clark and Fischer's three parties: the character, the people who interact with it, the authorities behind it (§10). Gnewuch's customers wrote to two addressees.
- S5 limit: this triangle (operator, figure, audience) is not the mediated triad of the wider algorithmacy work, where a third party binds two others; I use the narrower one.

**¶2.8 (P18–P19, summary and hook).**
- S1 summary: both domains have a hidden operator, a made figure and an audience; they differ in purpose, in fixity and in the audience's part.
- S2 hook: what animators do about the arrangement.

## 3. Analysis and Synthesis (~1,950 words; model P20–P45)

**¶3.1 (P20, a named debate the lessons settle).**
- S1 designers disagree on whether to show the operator. Peter et al. 2025 (remind users they are not talking to a human; friction); So et al. 2026 (hyper-anthropomorphism, Brecht); Siskind et al. 2024 (misdirection, multiple outs).
- S2 the evidence does not settle it: Luo (disclosure cut purchases 79.7%); Gallegos (AI label, no change, N 1,601); Rauchfleisch (instruction disclosure halved persuasion; preprint).

**¶3.2 (P21, announce three, in order).**
- S1 animators' books agree on ten strategies, which I group in three lessons, each building on the last.
- S2–S4 preview each lesson in one clause.
- S5 Table 1 pairs each strategy with its design question (Chang and Ungar's table form, p. 52).

### Lesson 1: Make Every Movement Readable (model P22–P24 pattern, plus pairs)

**¶3.3 craft paragraph (Lesson 3 skeleton, craft).**
- S1 rule: stop motion needs more frames to tell a movement (Purves p. 11 quote).
- S2 plan the whole film first; the story is planned "down to the smallest detail" (Shaw p. 45); Knight storyboards the entire film.
- S3 then shoot straight ahead, one performance (Shaw p. 30; Hittle p. 171).
- S4 act the character (Shaw p. 159).
- S5 give a gesture time to read: "five frames and a blink" (Purves p. 221); Purves asks for one important gesture and holds (Shaw p. 161).
- S6 lead with the eyes (Drilling, Shaw p. 209 — check; the card list gives Drilling p. 209 on flat screens; review §4 lists eyes: verify locus before writing).
- S7 leave things out: the mind "fills in the blanks" (Shaw p. 163).

**¶3.4 translation paragraph.**
- S1 In conversational AI, a readable movement is a reply whose steps the user can follow.
- S2 design questions: what is planned before the exchange; where the reply holds; what it leaves out for the user.
- S3 As in animation, a hold is a choice about where the audience's attention rests.

**¶3.5 case or contrast paragraph.**
- S1 evidence: a pause after each sentence helped comprehension (Masson 1983, F(1,30) = 5.42); readers who could not look back understood less (Schotter et al. 2014).
- S2 In contrast, display timing and form at normal reading rates made no reliable difference (Kang and Muter 1989; Rayner et al. 2016).
- S3 one field case: the same stored answers shown at once lost blind votes (Chen et al. 2026, preprint, −25.8 points) — a judgement, not understanding.

### Lesson 2: Hide the Moving, Show the Making

**¶3.6 craft paragraph.**
- S1 rule: move the puppet where the audience cannot see (Purves p. 3; Tillis p. 191).
- S2 show that the puppet is made: trick works "when you show how the trick is done by showing the apparent limits" (Purves p. 208); fingerprints (Sproxton p. 199); credits sequences (Mihailova 2021b p. 69).
- S3 hide the digital work, show the hand work: Laika's paratexts; Knight "Seeing the hands of artists at work" ; Shaw p. 6 thumbprints.
- S4 Voci: wonder persists when the trick is shown (p. 36).

**¶3.7 translation paragraph.**
- S1 The design question is which parts of the making to show and which to keep from view.
- S2 Animators hide one thing (the moving) and show another (the made figure); designers usually treat disclosure as one switch.
- S3 For a reply: show that it is made (a made figure, a system that composes) while not interrupting the reply at every step.

**¶3.8 case or contrast paragraph.**
- S1 Gnewuch: announcing a human colleague lengthened messages (8.75 vs 7.12 words).
- S2 Nasir: a robot announcing its operator changed no ratings (n = 29).
- S3 Metzger: a limits notice did not move trust (N = 594), and 282 did not recall it.
- S4 In contrast to the animators' method, these studies show the making once, at the start; none shows it the way a puppet shows it, throughout.
- S5 strategy 9 is where the transfer is most at risk: hiding the system's work while showing human work could mislead (Kaur Nagpal and Cotte: a human label works as a cue to oversight).

### Lesson 3: Judge Every Frame by Eye

**¶3.9 craft paragraph.**
- S1 rule: animators flick between the last and current frame (Haynes in Purves pp. 242–243).
- S2 the aptitude that matters most is "how good you are at seeing" (Drilling, Shaw p. 215).
- S3 tools: frame grabbers, replay (Shaw pp. 18, 22; Livingstone 2025 p. 379); earlier, shooting blind (Shaw pp. 183–184).

**¶3.10 translation and contrast.**
- S1 Designers judge replies by metrics and ratings; the strategy asks them to look at a reply as the user sees it, in order, and replay it.
- S2 In contrast to a film, a designer cannot see every reply: replies are generated per user. So the check becomes a sample.
- S3 the user's own replay: Schotter (look-back supports comprehension).

**Table 1** after ¶3.2 or at section end: ten rows — strategy | animators' source | design question for conversational AI | evidence on AI side.

## 4. Implications (~650 words; model Lesson 3 P33 role mapping + PC1–PC2)

**¶4.1 (P33, role mapping "X is like Y").**
- S1 the designer is like the animator; the user is like the audience; the reply is like the puppet's movement.
- S2 nuance: many animators (Stark's list), and the user also animates (co-optive).
- S3 the paper speaks to designers because they hold the animator's seat (position 1).

**¶4.2 what designers can do (PC2 managerial insights).**
- S1 First: plan holds at decision points.
- S2 Second: show the made figure throughout, not once.
- S3 Third: judge replies by eye in sequence, sampled.

**### Where the Transfer Stops** (Chang and Ungar's limits section, M2)

**¶4.3.**
- S1 the film audience consents to a fiction; the user may not know a fiction is offered. maeda §2.1 (Lonelygirl15 betrayal).
- S2 the animator's audience gains nothing from being fooled except pleasure; the designer's firm may gain from the user's trust. luo; stark §3.3 ("one-way").
- S3 Osler: knowing did not protect one companion-chatbot user (fn. 19).
- S4 the animator works alone on a fixed shot; the reply is generated anew.
- S5 strategy 9 may not transfer at all.

## 5. Connection to Research Agenda (~450 words; model PC3)

**¶5.1.**
- S1 "A next step … is to test" the strategies; my proposal begins with one: the hold.
- S2 the proposal: streamed AI output resembles text without word spaces (Saenger 1997, named as the proposal's source).
- S3 decision spaces: breaks at decision units; three functions.
- S4 reframed: a decision space is a hold placed where the user must decide.

**¶5.2.**
- S1 study: three conditions, equal numbers of breaks (continuous; arbitrary; at decision units).
- S2 measures: gaze (Cho and Lim 2026 shows layout changes gaze; Park and Lee 2024), regressions (Schotter), decisions.
- S3 expectation grounded in Zacks (event boundaries regulate attention and memory) and Masson (pause after sentences).
- S4 against: run 7's nulls at normal rates; the study would separate placement from number of breaks.
- S5 a later test for lesson 2: show the made figure throughout versus once.

## 6. Conclusion (~350 words; model PC4 + PC1)

- S1 what rests on sources: the ten strategies and the audience's double awareness.
- S2 what is new: the transfer to conversational AI.
- S3 what is untested: the strategies as a set; studies test disclosure and pacing alone, with mixed results.
- S4 last sentence: the most specific consequence (the hold as a design unit to test).
