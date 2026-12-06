# Reviewer 3: animation studies, puppetry and the theory of the frame

Reviewed: `COURSE_v2.md` and `PAPER_v2.md` (both read in full), with `SKELETON_v2.md` and `CHANGES_v2.md`.
I checked every claim below about what an animation source says against its card in `library/cards/` or its
text layer in `~/iit-playground/dxd_animation_local/pdfs/`, both read on 4 December 2026. I checked missing
works against Crossref (REST API) or Consensus on the same day. Where the content of a missing work comes from
my own recollection rather than a record I read, I mark it *content unverified — check*. "(my reading)" marks
my inferences.

---

## 1. Verdict

**Major revision.** The most important fix is to **decide what "animation" means, and then make the model use
that meaning.** The two drafts work with three different concepts of animation:

- Silvio and L. Stark's projection of personhood. This is the sense of the introduction's third condition.
- McLaren and Lasseter's craft of timing between frames. This is the sense of the foundations.
- The thesis's "frames set by a party with interests". This is the sense of the §3.3 argument.

The model holds back the first sense (persona). It also holds back the centre of the second sense (pace, which
is the craft's timing). Its three moves (a label, a commit/cancel step, an advance notice) need no moving image.
As written, "animation" licenses the paper's vocabulary, but the model does not depend on it. A referee from
animation studies will say the thesis "a streamed reply is predominantly an animation problem" is either
trivially true (under the broad HCI definition, any changing display is animation) or unsupported (under the
craft definition the paper cites, nobody manipulates the stream's interstices). Neither verdict is what the
author wants. Section 3 below offers a definition that would hold, and shows that the literatures this paper
leaves out (limited animation, kinetic typography, film editing, puppetry) already provide it.

---

## 2. Step 0: register and bar

**Register.** COURSE_v2 is an APA 7 doctoral course paper in the six required sections, a conceptual synthesis
with a proposed study, with "I" for the author's own acts and American spelling. PAPER_v2 is a TIES theoretical
article with a Relevance statement and twelve falsifiable propositions. Both are claim-first and plain. The
unmarked introduction (the raincoat case, the three baseline conditions, the DXD definition) is the author's,
and I do not propose rewording it. Where it contains a factual or logical problem I say so and give the source.

**Bar.** I hold the pieces to what an animation-studies or film-theory referee at TIES, or a committee member
from media studies, would require of a paper whose title names animation. The required standard: the craft is
described accurately at the level of the specific principle and its source; "animation" and "frame" are used
in one sense each, or the senses are kept apart; and the analogy's breaks are stated where they matter to the
argument. My prose suggestions are limited to [DRAFTED] text. Each must be plainer and more agent-ful than the
text it replaces, or I drop it.

---

## 3. Part 1: theoretical rigor and argument structure, section by section

### 3.1 Introduction (COURSE L26–46; PAPER §1, L28–46)

**The third baseline condition sets up the problem the model later runs from.** The author's own sentence
anchors the claim that "when we engage large language models, we are engaging animations" in "Teri Silvio's
(2019) theory of animation as the projection of human agency and persona onto non-human objects" and in L.
Stark's (2024) reading of chatbots as "animated characters" (COURSE L42; PAPER L44). That is the
anthropological sense of animation. Silvio's definition, as Stark quotes it, is "the projection of qualities
perceived as human—life, power, agency, will, personality, and so on—outside of the self, and into the sensory
environment, through acts of creation, perception, and interaction" (Stark 2024, p. 1664, card
`stark2024animation`). The model's placement rule then holds back exactly this: "pace, warmth, persona" (Table
1, "Held back"), "the system's manner: its pace, warmth or apparent thought" (PAPER §5.1, L98). Under the sense
of animation the introduction uses to establish that chatbots are animations, the model is an
anti-animation model. It aims to take the animated character out of the decision. That is a defensible design
position, and it is close to Maeda and L. Stark's (2025, p. 1670) "eschew anthropomorphic AI altogether"
(card locus). But it means the introduction's warrant for calling the problem an animation problem does not
carry into the model. A hostile referee will put it this way: "the paper proves that chatbots are animations in
Silvio's sense, then proposes to design them so that they are not." (My reading.)

**Fact flags on the author's sentence (not prose).** Two flags are already Notes 4–5 (Silvio unread; "argues"
for "demonstrates"). The problem is worse than those notes say:

1. *Which Silvio is cited is unsettled.* L. Stark (2024, p. 1664) attributes the definition to Silvio (2019,
   p. 52). Maeda and L. Stark (2025, p. 1662) attribute the same words to Silvio (2010), with no page (card
   `maeda2025anthropomorphism`, Caution "Silvio attribution conflict"). The library holds Silvio 2019 at
   metadata depth and Silvio 2010 at abstract depth (cards `silvio2019puppets`, `silvio2010animation`). The
   year in the author's sentence therefore rests on one secondary source that another paper by the same
   author contradicts. Note 5 does not mention the conflict.
2. *"onto non-human objects" is Stark's abstract, not Silvio.* The card `stark2024animation` records that the
   author's paraphrase echoes Stark's abstract ("onto objects in the environment") more closely than Silvio's
   definition as Stark quotes it ("into the sensory environment"). The correct value, as Stark quotes it, is
   "into the sensory environment, through acts of creation, perception, and interaction" (p. 1664). The
   difference matters to this paper. Silvio's formulation (as quoted) includes *perception* and *interaction*
   as acts of animating, so the viewer and the user animate too. That supports the action row better than
   "onto non-human objects" does.
3. *The title of Silvio 2010 states the rival the paper never engages.* "Animation: The New Performance?"
   sets animation against performance (card abstract). L. Stark ends by calling for research on where AI
   systems sit "on the continuum between performance and animation" (p. 1669, locus), and he quotes Silvio's
   concession that "in practice, performance and animation are [hard] to separate" (p. 1668). A streamed reply
   produced in real time is a strong candidate for the *performance* pole: it is live, unrepeatable (a
   regeneration gives a different reply) and produced in front of its audience. Neither draft mentions
   performance. See Part 2, §4.6.

**The drafted thesis sentence** ("deciding through such an intermediary is predominantly an animation problem
rather than a text problem", COURSE L44, PAPER L46) is a known [NEEDS] item. From this lens, the gap is
load-bearing. It is not a wording issue: the sentence cannot be written until the author picks which of the
three senses of animation it asserts (§3.3 below).

### 3.2 Foundations: the stream as text (COURSE L56–58; PAPER §3.1, L64–66)

This section states the rival frame fairly, with one exception that decides the §3.3 argument. **Reading
research does have a seat for whoever controls the timing.** The paper's own anchor source frames its study as
a reply to display-paced reading. Schotter, Tran and Rayner (2014) begin from the speed-reading apps that show
words "one at a time" (RSVP). They hold that the reader's "control over the sequence and duration of word
processing is the most important variable that supports reading" (p. 1218, card `schotter2014dont` locus 3).
They conclude that comprehension suffers "in the trailing-mask paradigm and in the RSVP method generally" (p.
1224, locus 18). They cite Masson (1983) for comprehension in RSVP that "falls apart" beyond a single sentence
(note 1, p. 1225, locus 22). The card's own hand-check says: "the problem with RSVP, in their account, is that
the display takes that control from the reader". RSVP is a display that reveals text on its own clock, and a
designer sets that clock. The text reading therefore already contains the variable that §3.3 says only the
animation reading has. Section 3.3 below follows from this.

### 3.3 Foundations: the stream as animation, and "Why Animation Rather Than Text" (COURSE L60–64, L78–82; PAPER §3.2–3.3, L68–78)

This is the paper's hinge, and from my lens it is the weakest point. Four problems, in order of damage.

**(a) "Reading research has no seat for the party who sets the timing; animation is defined by it" (COURSE L80;
PAPER L74). Both halves fail as stated.**

- *First half.* As shown in §3.2, the RSVP and speed-reading line of reading research studies the display that
  takes timing from the reader, and the paper's own source (Schotter et al., 2014) sits in that line. Further
  records: Masson (1983), *Memory & Cognition*, doi:10.3758/bf03196973 (*verified*, Crossref); Rubin and Turano
  (1992), "Reading without saccadic eye movements", *Vision Research*, doi:10.1016/0042-6989(92)90032-e
  (*verified*); Benedetto et al. (2015), "Rapid serial visual presentation in reading: The case of Spritz",
  *Computers in Human Behavior*, doi:10.1016/j.chb.2014.12.043 (*verified*); Rayner, Schotter, Masson, Potter
  and Treiman (2016), "So much to read, so little time", *Psychological Science in the Public Interest*,
  doi:10.1177/1529100615623267 (*verified*). The 2016 abstract, read via Crossref, says that the research
  "shows that there is a trade-off between speed and accuracy" for speed-reading apps. Text history also has
  interested setters of the display. The paper's own Saenger citation is a history of scribes who decided where
  spaces went, and newspaper layout and advertorial typography are text-side cases where a party with
  commercial interests sets the display (my reading). The contrast "the remedy belongs to the reader or to a
  neutral typographer" (COURSE L80) sets up a neutral typographer that the text tradition does not assume.
- *Second half.* No animation source in the library defines animation by an *interested* party who sets the
  timing.
  - McLaren's lines make the animator's material "the invisible interstices that lie between frames"
    (Joubert-Laurencin, 2014, n. 12, p. 96, card locus 11). That is the maker's craft, with no interest in the
    viewer's choices.
  - The HCI definition the field uses, Bétrancourt and Tversky via Chevalier et al. (2016), says the sequence
    of frames "is determined either by the designer or the user" (card `chevalier2016animations` locus 2). The
    user can be the setter, so being set by an interested party is not definitional.
  - Frank's (2019) studio animator is a production apparatus whose single name is "synecdochic" (p. 81, card
    locus 12).

  The quality that does separate the two readings is not "a party sets the timing". It is *a party whose
  interests diverge from the viewer's, and whose display binds the viewer.* That is a claim about the
  intermediary's political economy, not about the medium. It holds equally of RSVP set by an advertiser, of a
  slot machine's reel timing, or of a broadcaster's edit. Animation is one medium in which it can occur. (My
  reading.)

**(b) "In a streamed reply the frames are literal, and someone sets them" (COURSE L62; PAPER L70).** Under the
broad HCI definition, yes: each display state alters the previous one (Chevalier et al., locus 2). Under the
craft definitions the paper cites, a referee will say no, for three reasons.

- A token stream *accumulates*. Each state contains the last and adds to it. A cel frame *replaces* the last:
  in Frank's account each frame is a photograph of a stack of cels (p. 4, locus 5). An accumulating display is
  a drawing being drawn, not a figure moving (my reading).
- Nobody manipulates the interstices. Wu and Masson (2026), whom the paper quotes, call the token reveal "a
  happy accident resulting from the underlying technology" and "glorified progress bars" (§2.1, card
  `wu2026ainimation`). By McLaren's definition, a stream whose timing is an accident of inference latency is
  not yet animation. It *becomes* animation when a designer crafts its timing, and the placement rule forbids
  exactly that for pace.
- The sentence "Yet the frames are already being tuned, and for how the system seems" (COURSE L62; PAPER L70)
  rests on Bhat (2025), Tan et al. (2026) and García García et al. (2021). All three are *researchers'*
  laboratory manipulations. None documents an operator tuning a deployed stream's timing for impression. The
  claim that operators tune frames is a hypothesis about industry practice that no card supports (my reading
  of the three cards' scopes). That inference is what turns "someone sets them" into "a party with interests
  sets them". It should be stated as a hypothesis, or anchored in a source on deployed products.

**(c) The "frame" in this argument has three meanings, and the argument moves between them.** In McLaren and
Frank, the frame is the photogram: Frank: "one photograph at a time, one frame at a time" (p. 2, locus 1). In
the HCI definition it is a display state. In the analysis it is the interpretive frame: SKELETON_v2 speaks of
"the text frame" and "the animation frame" (§3.1), and the drafts carry the idea as "read as text / read as
animation" (COURSE L156; PAPER L169). The conclusion's "Read as animation, it is a sequence of frames"
(COURSE L156; PAPER §8) slides from the second meaning to the first. A film theorist will notice. Use "display
state" for the second and keep "frame" for the first (Part 3, R1).

**(d) Limited animation collapses the binary that §3.3 needs.** The library holds Ruddell (2008, full text). She
reports Lamarre's account that limited animation "includes lesser frames than full animation" and requires "a
certain technique of 'reading' on behalf of the viewer, 'one that entails scanning, re-reading, searching
information'" (ms pp. 6–7, card `ruddell2008from` loci 2–3). Frank (2019) adds that limited animation succeeds
"because of a top-down, coordinated effort both to exploit the comic possibilities of stillness and to ramp up
the speed of the intervening movements" (p. 78, locus 9). On these accounts, the animation tradition most like
a stream (few changes, long holds, text-like accumulation) is one the viewer *reads*. "Animation rather than
text" is a false choice, and the craft itself says so. Section 3.3 already concedes that event segmentation
"holds in both readings" (Zacks et al., p. 282). Read together, the limited-animation literature and the RSVP
literature say the same about timing control. What remains of the thesis is (a)'s political-economy claim,
which is real and important but is not a claim about animation.

**The two arguments the drafts demote (COURSE L82; PAPER L76) contain a falsifiable novelty claim.** "No study
I found tests a display that scrolls or reveals on its own clock" (COURSE L82), and "I found no study of a
display that scrolls or reveals on its own clock" (PAPER L76). RSVP is such a display, and the studies above test
it, including comprehension costs from the loss of regressions (Schotter et al. locus 18 and note 1, citing
Masson 1983). The sentence must narrow to what is true. Possibly: no study tests a display that *accumulates*
text on its own clock while keeping earlier text on screen. I did not search for that, so the author should run
the search before writing the narrower sentence.

### 3.4 Foundations: the craft (COURSE L64; PAPER §4, L80–88)

The craft is mostly quoted accurately. Every quotation I checked against the Lasseter text layer and the cards
matches. The accuracy problems are about *attribution*, *which principle*, and *what the principle is for*.

1. **Most of the "Lasseter" craft is Thomas and Johnston at second hand.** The Lasseter card records that the
   staging definition (locus 10), "one idea … at a time" (locus 11), anticipation (loci 8–9) and "The change
   must come before, or after, the move" (loci 16–17) all end on Lasseter's reference [26], Thomas and Johnston
   (1981). "depend entirely on the spacing of the poses" (locus 5) ends on [30], Whitaker and Halas. The card's
   Caution says to cite these "as Thomas and Johnston (1981), as cited in Lasseter (1987)". The drafts write
   "Lasseter (1987) reports" and "Lasseter's rule was" (COURSE L64, L88; PAPER §4, §5.2). PAPER §1.1 discloses
   that Thomas and Johnston was not read, which is honest. But the "Craft at home" row of Table 1 rests
   entirely on that unread book, through one 10-page paper. This is worse than the known item "Thomas and
   Johnston unread" suggests. All three selected techniques reach the paper second-hand. The year, subtitle and
   publisher of the 1981 edition are also unchecked (card `thomas1981illusion`).
2. **"Change before or after the move" is secondary action, not anticipation.** Table 1's craft row for
   cognition reads "anticipation; change before or after the move". In Lasseter the second clause sits in §2.10
   (Secondary Action), about a facial expression that changes during a body move: "the danger is not that the
   expression will dominate the scene, but that it will never be seen" (text layer, §2.10, p. 42). The fit to
   a rule change is actually better than the drafts say: in Lasseter, the rule change is the subordinate change
   that a major move swallows. But the row names the wrong principle. Lasseter's passage also says the change
   "must also be staged to be obvious, though secondary" (same passage). That supports the cue-and-show half of
   the move.
3. **The in-betweens were not drawn "by assistants" in Frank's account.** PAPER §4 (L82): "Studio production
   split the 'extremes,' the key poses, from the in-betweens drawn by assistants (Frank, 2019, p. 3)". Frank
   writes that the head animator oversaw the extremes "and he often had assistant animators to aid him in the
   task", while "in-betweeners" drew the intermediary poses (p. 3, card `frank2019frame` locus 4). The correct
   wording: "from the in-betweens drawn by in-betweeners". Lasseter does say "his assistant who will be doing
   the inbetweens later" (p. 40, locus 13). That is Lasseter's usage, not Frank's.
4. **"Animators set frames so that a viewer understands an action without seeing how it was made" (PAPER §4,
   L82)** is true of the Disney industrial tradition. It is false of the tradition the paper takes its motto
   from. Century (2022, card `century2022norman`) reads McLaren's *Lines* films as "visualizing the 'invisible
   interstices'" (p. 40, locus 4). McLaren's credo is to keep "at a minimum the technical mechanism standing
   between my conception and the finished work" and to handle "personally the mechanisms that do remain" (p.
   29, loci 9–10). The paper's epigraphic animator refused the studio division of hands that the action row
   borrows. The Century card says so in as many words: "the paper … takes its epigraph on animation from an
   animator who refused the studio method that row 2 of the model borrows." Neither draft cites Century. The
   paper should either acknowledge the tension or stop presenting McLaren and the Disney pipeline as one craft.
5. **The McLaren line is a programmatic, dated definition.** "McLaren put the same point in a phrase that
   animators adopted as a motto" (COURSE L64; PAPER L82). The card says the lines "long served as a flag for
   the small world of animation" (Joubert-Laurencin p. 89, locus 8). They belonged to André Martin's campaign to
   define animation cinema as work "felt and arranged frame by frame" (p. 86, locus 4), and the institutional
   frame-by-frame restriction ended in 1980 (n. 9, p. 95, locus 13). The card's guidance is that "a referee
   from animation studies will know the definition as a dated and programmatic one". "Motto" is acceptable; the
   drafts should not use the line as a definition of the medium. COURSE L64 introduces it as "the same point"
   as Lasseter's spacing claim, and the two are close enough. The citation form "(McLaren, 1957, as transcribed
   in Joubert-Laurencin, 2014, pp. 95–96)" is correct, with one caveat: 1957 is a date of printing, not of
   writing (card, Caution).
6. **The interface papers are reported fairly** (Chang & Ungar; Thomas & Calder; Gonzalez; Dragicevic et al.).
   I checked Chang and Ungar's "passive medium" against locus 11 and the surprise gag against locus 12; both
   hold.

### 3.5 The model: the selection rule as a reading of the craft (COURSE L84–88; PAPER §5.1, L90–98)

The selection rule keeps a technique only if "at home, it does work the viewer would otherwise do—reading a
change, expecting the next action, seeing the one idea that matters". Read against the craft, the rule
misclassifies techniques in both directions.

- **Pose-to-pose fails the rule it is selected by.** At home, pose-to-pose is a *production* method, not
  something the viewer sees: "the animator plans his actions, figures out just what drawings will be needed …
  and then draws the inbetweens" (Lasseter, p. 40, locus 12). Its home work is the animator's planning and the
  studio's division of labour (Frank, p. 3; Tschang & Goldstein 2010, card `tschang2010outsourcing`). It does no
  work the *viewer* would otherwise do. By the paper's own rule it should not be carried in. What the action
  row actually borrows is a division of authorship, and that needs a different warrant (see §3.7).
- **Squash and stretch passes the rule it is excluded by.** PAPER §5.1 (L96): "Squash and stretch, appeal and
  the exaggeration of a persona fail the rule, because their home work is to give a character life." Lasseter
  defines squash and stretch as "Defining the rigidity and mass of an object by distorting its shape during an
  action" (p. 36, text layer). He uses stretch to "relieve the strobing effect" when an object's positions do
  not overlap "and the eye perceives seperate images" (sic; p. 37, Figure 4c and the paragraph before it).
  Harrison et al. (2011, card `harrison2011kineticons`, full text) carry it into GUIs as "defining the rigidity
  and mass of an object". At home, then, it does perceptual work the viewer would otherwise do: tracking a fast
  change as one object. That is the first item in the rule's own list. Appeal ("anything that a person likes to
  see", Lasseter §2.11) does fail. The sentence should drop squash and stretch, or argue the exclusion on other
  grounds.
- **Timing is the craft's centre, and the placement rule holds it back.** The foundations rest the craft on
  timing:
  - Lasseter: the effect "depend[s] entirely on the spacing of the poses and not on the poses themselves" (p.
    37).
  - McLaren: the interval matters more than the frame.
  - Lasseter on timing (p. 37, text layer, citing [30]): "Proper timing is critical to making ideas readable … If
    too little time is spent, the movement may be finished before the audience notices it, thus wasting the
    idea".

  Table 1 puts "pace" under "Held back" in the perception column, and COURSE L119 says "Pace … stay[s] off the
  decision". In the craft, timing is not manner; it is how the meaning is made. The paper conflates two things
  the craft keeps apart: *timing for readability* (the anticipation must be long enough "for the audience to
  know exactly what is coming next", Lasseter p. 38, text layer) and *timing for character* (the typing-out that
  makes a system seem thoughtful, Tan et al.). The placement rule should hold back the second and *select* the
  first. For example, hold a determination on screen long enough to be read before the next one arrives, which
  is the limited-animation hold (Frank p. 75 on holds; Ruddell on stillness). As written, the model gives away
  the one technique that makes it an animation model. (My reading.)
- **The craft's home function for staging is the maker's control of attention.** Lasseter's own sentence:
  "Staging, anticipation and timing are all integral to directing the eye" (p. 38, text layer). Before it: "the
  audience's eye must be led to exactly where it needs to be at the right moment". At home, the selected
  techniques are the animator's instruments for steering the viewer, the same power §3.3 objects to when an
  interested party holds it. The selection rule asks *what* a technique does but not *who holds it*. All three
  moves except the person's keys are implemented by the operator, who is the interested party. PAPER §7.1 and
  COURSE "Third" concede that "the labeller is often the interested party". But the model has no rule that
  answers it. The rule needs a third clause on control: a technique is carried in only if the party it serves
  can see it being used (my reading). Without such a clause, the model is an attention-direction toolkit handed
  to the party the thesis distrusts.

**May, Dean and Barnard's warrant points to film editing, not animation.** PAPER §5.1 rests the transfer warrant
on May, Dean and Barnard (2003), "Using film cutting techniques in interface design", which requires "an
intermediate psychological account" of the receiver (p. 332). That warrant comes from *editing*. The model's
moves are also closer to editing than to animation: a boundary placed at an event unit is a cut, and a change
landed between moves is a change made at a cut. The library holds the film-editing evidence in full text, and
neither draft uses it (see Part 2, §4.4).

### 3.6 The three moves (COURSE L88, Table 1; PAPER §5.2, L100–121)

**Perception: stage and label.** "Lasseter's demonstration is the perceptual form of the problem: a film viewer
sees the in-betweens, while the user of an agent sees only the extremes" (PAPER L102). The Lasseter card's
hand-check narrowed exactly this use to "an analogy to idempotent interpretation, not an instance of it". The
draft keeps it as an analogy, which is right. One accuracy point: the in-between table is Thomas and Johnston
quoted by Lasseter (card locus 6), so "Lasseter's demonstration" should be "Thomas and Johnston's demonstration,
as Lasseter quotes it". PAPER §4 L82 gets this right ("quotes Thomas and Johnston's demonstration"); §5.2
L102 drops it.

The move itself, a static label that stays on screen, involves no motion. Lewis et al. (2026) get their
calibration example right (p. 8, locus 7). But the card notes that their fix is "consistent affective displays"
aligned with the states "designers want audiences to interpret" (locus 9). The puppetry source therefore
recommends exactly the designer-chosen reading that the perception move is meant to prevent. Cite it as a
warning, not as support (PAPER L102 nearly does).

**Action: the person sets the keys.** The analogy has two structural problems that the craft sources state
outright.

- *An agent does not in-between.* In the craft, an in-between is constrained by the two extremes it lies
  between: it is an interpolation, and the timing chart fixes it (Lasseter p. 40, locus 13). What an agent
  generates between a person's commitments (searching, ranking, choosing a retailer) is not an interpolation
  between them. It is new action. Lasseter's name for working "from his first drawing … one drawing after
  another, getting new ideas as he goes along" is **straight ahead action** (p. 40, text layer, §2.6).
  Autoregressive generation is straight ahead by construction (my reading). Table 1 lists "straight-ahead
  generation for commitments" as held back, but the agent's process between keys *is* straight ahead. The
  model therefore asks for pose-to-pose *control* over a straight-ahead *process*, which is the situation
  Lasseter's computer in-betweener exposes: spline in-betweens "shoot in the wrong direction" and need extra
  keys to "lock" them (pp. 40–41, loci 14–15). PAPER L104's "Where the in-betweens drift, the person adds a key"
  is the right lesson. The drafts should say plainly that the agent's in-betweens are *less* constrained than a
  spline's, not more.
- *The power relation is inverted.* Tschang and Goldstein (2010) is held in full text and uncited. In their
  case, the party that sets the keys is the client with "almost complete authority" (p. 141, locus 14), and the
  in-betweens are drawn by a dependent contractor. Their card says: "In the paper's row 2 the person sets the
  keys and the stronger party, the intermediary, draws what lies between. The paper borrows the division of
  hands, not the power relation." The craft's division of hands works because authority sits with the key
  holder. In the commuter case it sits with the in-betweener's operator. This is the most important break in
  the action row, and neither draft states it.

**Cognition: change the rule between moves.** The craft source is secondary action (§3.4, item 2). The move is
the best-grounded of the three, because film editing tested the craft rule empirically. Smith and Henderson
(2008, card `smith2008edit`, full text) found that viewers missed 25.1% to 32.4% of cuts that kept scene or
action continuity, against 9.4% with no continuity (pp. 7–8). This is a measured version of "a change in the
middle of a major move will go unnoticed". It also shows that the knowledge is double-edged: editors use it to
*hide* changes. An operator who wants a rule change unnoticed has the same rule, read backwards. PAPER §7.2
("The Surprise Gag") should say that the cognition move's craft source is also the craft's recipe for
concealment. P4b gains a directly relevant prior (an n of 7, from film, under instruction to detect).

**Many hands (PAPER L104; COURSE L113; PAPER §7.3 L131).** The drafts make two uses of the plural animator, and
the two pull against each other.

- §5.2: "the animator is a seat several parties fill: the operator, the retailers …, and the commuter all
  animate the agent." L. Stark (2024) supports the user as animator ("the final uncompensated animator", p.
  1667) and the plural (staff, raters, moderators). The retailers are the paper's own step. Maeda and L. Stark
  (2025) support it better than Stark (2024) does: their network includes "corporate actors" that "subordinate
  safety to profit" and "market forces" as mediators (pp. 1663, 1667, card loci). Cite them for the retailer.
- §7.3: "Its 'animator' is many hands (Frank, 2019), not a third party with interests, so the triad belongs to
  the interface, not to the cartoon." This overstates Frank. Her card records that the hands' interests "do
  conflict, as the strikes of 1937 and 1941 show (pp. 4, 74)". It also records a case that crosses firms (the
  1980s Popeye colorization, delegated by Turner to Entercolor and a studio in Korea, pp. 76–77). Chapter 3
  opens on the Fleischer in-betweeners, who answered a doubled quota with a slowdown (p. 74, locus 7): interested
  hands whose interests showed on screen. Tschang and Goldstein add outsourcing across firms. What the film
  lacks is not interested parties among the hands. It lacks *binding*: nothing the viewer does is evaluated,
  and no viewer's choice binds another. PAPER §7.3's first sentence already states that. Its second sentence
  should be cut or corrected (Part 3, R4).

**The triad is mapped inconsistently.** The paper's triad is the person, the counterpart (retailer) and the
intermediary, with the operator in the third seat (PAPER §2, L56). The animation triad (Stark, Silvio) is
viewer, character, animator. In the commuter case the retailer is both a bound counterpart and an animator
(through paid placement), the operator is the animator and the third seat, and the agent is the character. That
gives four roles, not three, and two of them (retailer, operator) fill two seats each. The analogy does not
preserve the structure that §2 and Table 1 ("triadic → cognition") rest on. Puppetry theory has a vocabulary for
exactly this mismatch (Part 2, §4.3): the ratio of performers to objects, and the distance between performer
and object. Stark's "numerical disjunct" (p. 1664) is that ratio under another name. The paper would be stronger
saying that the intermediary has a high performer-to-object ratio with mixed interests, than saying it is a
triad. (My reading.)

**"Each part of the model has a precedent" (PAPER L121).** This is accurate, and it should be weighed against
the novelty sentence (§3.9).

### 3.7 Propositions (COURSE Table 2; PAPER §6)

From my lens, only P1, P5a and P5b test anything about *animation*. P2–P4 test labels, commit/cancel and
advance notice, which a static interface can deliver. That is not a flaw in the propositions. It is evidence
for §1's verdict: the model's content is information design under an interested intermediary, and its animation
is vocabulary.

- **P1's comparison, "animation principles applied wholesale"**, needs a named comparator. Wholesale lists
  exist: Chang and Ungar's solidity, exaggeration and reinforcement (1993); Chevalier et al.'s 23 roles (2016);
  Harrison et al.'s kineticons (2011). Name one, or P1 cannot fail.
- **P5a's "manner" should be split into timing for character and timing for readability** (§3.5). Otherwise
  a result in which a readable hold raises discrimination would falsify P5a for the wrong reason.
- **The proposition the thesis needs is missing.** No proposition tests whether attributing control of timing
  to an interested party changes judgment when the timing is held constant. That is the only claim that
  separates the paper's animation reading from the RSVP-informed text reading (§3.3a). A P0 would read: "The
  same display timing, attributed to an operator with a stake in the outcome, lowers reliance and raises
  checking more than when it is attributed to the reader's own pacing or to the network." Farmer and Harding
  (2026, cited at PAPER L34) found that a visible profit motive lowered willingness to pay. That is the nearest
  evidence, on advice rather than timing.

### 3.8 The proposed study (COURSE L148–152; PAPER §7.4)

The four arms are continuous, arbitrary breaks, decision-unit breaks, and manner (typing indicator, slower pace).
As a test of an *animation* model, the design has three gaps.

1. **No arm manipulates an animation technique the model selects.** None has a staged label, keys with
   provisional in-betweens, or a cued rule change. Breaks at decision units are cuts or holds, and both the
   proposal's text reading and the animation reading predict H1 and H2. The test cannot discriminate the two
   readings, which is the paper's own central claim.
2. **Pacing control is the missing factor.** The animation-versus-text question (§3.3a) is a question of who
   controls the clock. Add a factor that crosses system pacing with reader pacing (for example, the reply reveals
   on its own clock against advancing on the reader's key press), at matched average rates. The multimedia
   literature treats pacing as a moderator: Berney and Bétrancourt's (2016) meta-analysis of 61 studies reports
   "substantial effect sizes when the animation was system-paced (g = 0.309)" (abstract, Consensus record,
   doi:10.1016/j.compedu.2016.06.005, *verified*). The direction may run against the paper's intuition, which
   is all the more reason to measure it.
3. **Film editing has already run the arbitrary-versus-boundary comparison.** Schwan, Garsoffky and Hesse (2000,
   card `schwan2000do`, full text) placed cuts at breakpoints or between them. Segmentation "was largely
   unaffected by the occurrence of cuts" (abstract), overall recall did not differ, and the one effect was more
   recall where a cut coincided with a breakpoint (pp. 219–221). The authors read this as cuts *accentuating*
   boundaries the content already has. That is a sharper rival to H2 than the proposal's fail condition. It
   predicts that decision-unit breaks help only locally, and only where the content already has a decision
   boundary. The pre-test in COURSE L150 (Zacks) is the right instrument; Schwan et al. are the right prior.
   Wu and Masson (2026) also piloted a word-by-word baseline and dropped it as too weak (§5, card). The
   continuous-stream arm should say why it is a fair baseline.

### 3.9 Where the analogy breaks (COURSE L113; PAPER §7.3)

PAPER §7.3 is the strongest passage in either draft from my lens, and COURSE L113 compresses it too far. Three
corrections:

- The Frank sentence (§3.6 above).
- **Hoerl is extended past what he says.** "Inspecting one output of an intermediary, as one would inspect a
  frame, hides what the decision needs; who moved, and whether the rule moved, are properties of the sequence"
  (PAPER L131). The Hoerl card's Caution: "'No frame has the motion; the sequence does.' The first half
  paraphrases Hoerl's non-dissectivity fairly … The second half is not his. Hoerl puts the motion in cinematic
  images, re-identifiable particulars that persist and move … he never says that a sequence moves or has the
  motion." Hoerl also grants that slowing the projector "establishes" a real fact, that cinematic motion "lacks
  continuity" (EV p. 15, locus 11). Showing the frames reveals something true; it does not reveal nothing. And
  Hoerl writes about live-action projection, never about animation (card). The sentence after the Hoerl
  citation should be marked as the paper's analogy (Part 3, R5).
- **"puppetry, which animates live, may be closer still (Lewis et al., 2026)"** is the most important sentence
  in §7.3, and it is left as an aside. If puppetry is closer, the craft the paper should be reading is
  puppetry's, not Disney's. Puppetry has the visible operator (bunraku), the ratio of performers to objects,
  and the audience that "erases" the operator. Lewis et al. quote a puppeteer: "the puppeteer completely
  disappears, even though they're right there" (p. 8, locus 8). That is the paper's opacity condition in one
  sentence, from a performer. See Part 2, §4.3.

**The novelty sentence** (COURSE L156; PAPER §8). It is narrowed and Lachman is owed (known). It is in more
danger than the notes say, because the nearest predecessors already select animation by what a receiver must
do:

- Wu and Masson (2026) set design goals including "G3 verify the interpretation of the prompt" and select one
  animation per prompt–response relation (card). That is selection by a user's verification task, for AI
  responses.
- Cavez et al. (2026) select by what a receiver missed.
- Kurian (2025) selects by the developmental stage of the child.
- Pinhanez (2017) applies anticipation to a binding act (a credit card charge) with a chance to cancel (p. 31).

What survives is selection *through algorithmacy's three competencies*. Since the competencies are the paper's
own construct, that novelty is true by definition and carries little weight with a referee. The novelty worth
claiming is the *placement* rule: craft on the decision, not the character. None of the four precedents states
it. (My reading.)

### 3.10 Where the two versions differ, from this lens

- COURSE omits Maeda and L. Stark entirely, so it never answers the strongest objection from its own anchor
  literature ("guardrails … to prevent excessive animation", p. 1670). PAPER §5.1 answers it. COURSE should
  borrow that paragraph; it is short.
- COURSE omits the squash-and-stretch exclusion. That is lucky, since the exclusion is wrong (§3.5).
- COURSE compresses "Where the analogy breaks" into four sentences (L113) and keeps the Frank overstatement in a
  stronger form ("not a third party") without the binding point that rescues PAPER §7.3.
- PAPER §1.1 ("238 sources each read in full where a copy could be obtained") will draw an animation referee's
  fire. The library's animation-theory core is metadata-only: Wells, Furniss, LaMarre, Bukatman, Ngai, McCloud,
  Silvio 2019 and Thomas and Johnston (INDEX F1, "read: metadata"). Cholodenko and Silvio 2010 are abstract-only.
  The sentence is literally true but implies a depth the animation side does not have. §7.5 states the limit
  correctly; §1.1 should match it.

---

## 4. Part 2: research gaps and missing literatures

For each literature I say what it would change. A label of *verified* means I found a database record today;
the content I attribute comes from the record's abstract, or from a card, or is marked *content unverified —
check*.

### 4.1 Theories of animation as a medium

- **Held in the library but unused or unread:** Wells (1998) *Understanding Animation*; Furniss (2008) *Art in
  Motion*; Cholodenko (2014) "'First Principles' of Animation"; LaMarre (2009) *The Anime Machine*; Bukatman
  (2012) *The Poetics of Slumberland*; Ngai (2004) "Animatedness". All carded; all metadata or abstract only
  (INDEX F1). Cholodenko's registry text states his first principle: "not only is animation a form of film but
  all film, film 'as such,' is a form of animation" (card `cholodenko2014first`). If the paper takes that
  maximal view, "animation rather than text" becomes trivially true for any moving display and loses its
  contrast. The paper must say why it does not take that view.
- **Torre (2017), *Animation – Process, Cognition and Actuality*, Bloomsbury, doi:10.5040/9781501308178**
  (*verified*, Crossref; its chapter titles include "Processing Animation" and "Reading Animation"). A
  process-and-cognition theory of animation, the nearest thing in animation studies to the paper's receiver
  account. *Content unverified — check.* It would supply the definition §3.3 lacks, from inside the field.
- **Buchan (ed.) (2013), *Pervasive Animation*, Routledge, doi:10.4324/9780203152577** (*verified*). Animation
  beyond film, including screens and interfaces. *Content unverified — check.* It would place the claim that a
  chat interface is animation in a literature that already argues animation is everywhere, which both supports
  the thesis and threatens its novelty.
- **Gunning (2007), "Moving away from the index: Cinema and the impression of reality", *differences*,
  doi:10.1215/10407391-2006-022** (*verified*). Film theory of the impression of motion. *Content unverified —
  check.* It would pair with Hoerl and give the paper a film-studies account of why a moving display persuades.
- **Crafton (1993), *Before Mickey*, University of Chicago Press, doi:10.7208/chicago/9780226231020.001.0001**
  (*verified*; Frank's n. 4 names it as "the definitive account of the industrialization of the animation
  process", card `frank2019frame`). Early animation's lightning sketches show a drawing being drawn by a visible
  hand (*content unverified — check*). A streamed reply that writes itself out is a lightning sketch more than a
  cel cartoon. If Crafton documents how early animation figured its maker on screen, that would give the
  "typing-out" a precise lineage: it stages an author (my reading).
- **Manovich (2001), *The Language of New Media*.** Crossref returned no record for my queries
  (*unverified — check*). His claim that digital cinema is a particular case of animation would bear directly
  on whether digital displays are animation by default.

**What this changes:** the paper needs one paragraph that says which theory of animation it adopts and why. It
also needs to concede that under the broadest theories the thesis is trivial, and under the narrowest
(McLaren's frame-by-frame) the stream does not yet qualify.

### 4.2 Limited animation

- **Ruddell (2008)**, held in full text, unused (§3.3d).
- **Frank (2019), pp. 75–78** on limited animation and holds, held, unused for this point.
- **LaMarre (2009)**, metadata only.
- **Steinberg (2012), *Anime's Media Mix*, ch. 1 "Limiting Movement, Inventing Anime", University of Minnesota
  Press, doi:10.5749/minnesota/9780816675494.003.0001** (*verified*). *Content unverified — check.* By its title,
  a history of limited animation as an economic choice: movement limited to save labour.

**What this changes:** limited animation is the craft tradition closest to a stream. It has few changes, long
holds and text-like accumulation, and it asks the viewer to read. Its design vocabulary (the hold, stillness,
the economy of change) is what the perception move actually does when it keeps earlier determinations on
screen. Adopting it would (a) dissolve the false text/animation binary, (b) give the placement rule a positive
use of timing (holds for readability), and (c) connect the craft to political economy. If Steinberg's account is
as the title suggests, limited animation is timing set by a party's economic interest, which is the paper's
thesis in a historical case.

### 4.3 Puppetry and object theatre

- **Lewis et al. (2026)** and **Pinhanez (2017)** are cited, both from robotics or HCI.
- **Kaplin (1999), "A Puppet Tree: A Model for the Field of Puppet Theatre", *TDR*,
  doi:10.1162/105420499760347306** (*verified*). The Crossref abstract: Kaplin "proposes a new theory of puppet
  theatre based on distance and ratio—where distance is the degree of separation between performer and object,
  and ratio the number of objects compared to the number of performers."
- **Bell (1999), "Puppets, Masks, and Performing Objects at the End of the Century", *TDR*,
  doi:10.1162/105420499760347298** (*verified*). *Content unverified — check.*
- **Posner, Orenstein and Bell (eds.) (2014), *The Routledge Companion to Puppetry and Material Performance*,
  doi:10.4324/9781315850115** (*verified*). *Content unverified — check.*
- **Tillis (1996), "The Actor Occluded: Puppet Theatre and Acting Theory", *Theatre Topics*,
  doi:10.1353/tt.1997.0014** (*verified*). Tillis's *Toward an Aesthetics of the Puppet* appears in Crossref only
  as a 1994 *Theatre Journal* record (doi:10.2307/3208478, likely a review). *Content unverified — check.*

**What this changes:** Kaplin's two dimensions are the analytic tool the triad section lacks (§3.6). An LLM
agent has very high distance (the operator is out of sight, mediated by code) and a ratio of many performers
(staff, raters, retailers, user) to one object. That is Stark's "numerical disjunct" given a scale. The paper
could then *locate* the intermediary instead of asserting a triad, which also answers the four-roles problem.
Puppetry also offers the live, interactive and visible-operator traditions (bunraku) that §7.3 says are
"closer still". Bunraku's visible operators bear directly on the perception move's "label whose instruction
produced it", which is a design for making the operator visible on stage (my reading). Pinhanez (2017) already
takes this step for chatbots (card, "Puppetry").

### 4.4 Film editing and continuity (held, full text, uncited in v2)

- **Smith and Henderson (2008)**, edit blindness (§3.6). Supports P4b and the concealment reading of the
  cognition move.
- **Schwan, Garsoffky and Hesse (2000)**, cuts at breakpoints (§3.8). The rival hypothesis for H2.
- **Magliano and Zacks (2011)**, abstract only: discontinuities in action had the biggest effect on viewers'
  event segmentation (card).
- **Smith (2012)**, "The Attentional Theory of Cinematic Continuity", metadata only.

**What this changes:** the model's moves are cuts and holds placed at event units. Editing is the craft with a
tested receiver account (May, Dean & Barnard's warrant is about film cutting), so editing, not character
animation, is the craft the transfer argument can cite with evidence. The paper could keep "animation" for the
frame-level claim and cite editing for the moves.

### 4.5 The animated interface (HCI)

- **Tversky, Morrison and Bétrancourt (2002), "Animation: can it facilitate?", *IJHCS*,
  doi:10.1006/ijhc.2002.1017** (*verified*; abstract read via Consensus). The abstract: "the research on the
  efficacy of animated over static graphics is not encouraging"; where animation seems superior, "scrutiny
  reveals lack of equivalence"; animations "are often too complex or too fast to be accurately perceived"; and
  "many continuous events are conceived of as sequences of discrete steps."
- **Berney and Bétrancourt (2016)**, meta-analysis (§3.8), and **Ploetzner, Berney and Bétrancourt (2020;
  2021)** (*verified*, Consensus). Their abstracts report that animation beats static pictures mainly "if the
  features of the displayed changes had to be learned."
- **Chevalier et al. (2016)**, held in full text, removed from v2 (CHANGES B5), and now needed for the
  definition (§3.3a).
- **Heer and Robertson (2007)**, metadata only.
- **Harrison et al. (2011)**, held in full text (§3.5).
- **Robertson et al. (2008), "Effectiveness of animation in trend visualization", *IEEE TVCG*,
  doi:10.1109/tvcg.2008.125** (*verified*; content unverified — check).
- **Bederson and Boltman (1999/2003)**, animated zooming and mental maps (*verified*, doi:10.1109/infvis.1999.801854).
- **Baecker and Small (1990)**, "Animation at the interface": no Crossref record found (*unverified — check*);
  Chevalier et al. build on it (card).

**What this changes:** this is the literature a TIES referee will expect. Its main finding cuts directly against
the paper. Tversky et al.'s *congruence* and *apprehension* principles predict that a decision, which people
conceive as discrete steps, is better shown as staged static states than as animation. That is close to what
the perception move does (stage one determination, keep it on screen). The paper's best design is, in this
literature's terms, a *static* display sequence. The paper should say so, and argue that the animation reading
earns its place by naming who controls the sequence, not by recommending motion. Ploetzner et al.'s condition
(animation helps when the change itself must be learned) gives the cognition move its one clear case for
motion: showing *what changed* in a rule.

### 4.6 Kinetic typography, time-based text and motion graphics

- **Ford, Forlizzi and Ishizaki (1997), "Kinetic typography", *CHI '97 EA*, doi:10.1145/1120212.1120387**
  (*verified*).
- **Lee, Forlizzi and Hudson (2002), "The kinetic typography engine", *UIST*, doi:10.1145/571985.571997**
  (*verified*).
- **Forlizzi, Lee and Hudson (2003), "The kinedit system", *CHI*, doi:10.1145/642611.642677** (*verified*).
- **Lee, Jun, Forlizzi and Hudson (2006)**, "Using kinetic typography to convey emotion in text-based
  interpersonal communication", *DIS*, doi:10.1145/1142405.1142414 (*verified*). The abstract: "kinetic
  typography—text that moves or changes over time" conveyed four emotions, rated "quite consistently by 66
  participants".
- **Hillner (2005), "Text in (e)motion", *Visual Communication*, doi:10.1177/1470357205053394** (*verified*).
- **Lee and Park (2023)**, "What drives the learning benefits of moving text?", *Humanities and Social Sciences
  Communications*, doi:10.1057/s41599-023-01646-6 (*verified*). The abstract: moving text "has properties that
  derive from both literacy and orality", and its benefit comes "not from the movement itself but from 'a shared
  thinking process' between instructor and learner through sequential presentation of text".
- **Betancourt (2018), *Typography and Motion Graphics*, Routledge, doi:10.4324/9780367029302** (*verified*;
  content unverified — check).
- Brownie, *Transforming Type*: no record found (*unverified — check*).

**What this changes:** this is the literature on exactly the object the paper studies, text that changes over
time, and the paper never names it. Its existence ends the binary. A streamed reply is time-based typography,
and kinetic typography is the field that already studies how timing in text carries tone, emotion and
attention. The Lee et al. (2006) emotion result is the manner effect (Bhat; Tan) found twenty years earlier in
text. Lee and Park's orality/literacy framing fits the paper's own oracy → literacy → algorithmacy sequence
(§2): a stream has properties of speech (sequential, paced by the speaker) and of writing (persistent,
re-readable). That is a better account of why the stream sits between the paper's two readings than "animation
rather than text". It also gives the algorithmacy sequence a medium-theoretic anchor it now lacks (my reading).

### 4.7 Animacy perception

- **Heider and Simmel (1944)**, held as metadata only.
- **Scholl and Tremoulet (2000), "Perceptual causality and animacy", *Trends in Cognitive Sciences*,
  doi:10.1016/s1364-6613(00)01506-0** (*verified*; content unverified — check).

**What this changes:** García García et al.'s result, a persona-free motion cue that raised judged performance,
is the finding that §7.1 treats as a surprise and that forces the placement rule onto "manner". The animacy
literature predicts it: simple motion is read as agency without any character. Citing it would turn a patch
("stated over manner, not over character") into a principle: *motion itself animates, in Silvio's sense*, so
any motion on the decision risks the projection the paper wants to avoid. That sharpens P5a and explains the
Takayama confidence result (my reading).

### 4.8 Performance and liveness

- **Auslander, *Liveness: Performance in a Mediatized Culture*, Routledge (2002 record
  doi:10.4324/9780203006955; 3rd ed. 2022 doi:10.4324/9781003031314)** (*verified*; content unverified — check).
- **Silvio (2010)**, held at abstract depth: the animation/performance contrast is its title question.

**What this changes:** the streamed reply's "liveness" (it is generated as you watch, and differs on each
regeneration) is the property that lets the operator change the rule mid-stream. Silvio's performance pole, and
Stark's "continuum between performance and animation" (p. 1669), give the paper a second axis. The intermediary
is a *live* animation, a puppet show, not a film. That is the break §7.3 identifies ("an agent draws its
in-betweens live"). It is not a weakness of the analogy; it is where the real theory is.

---

## 5. Part 3: prose, only where it hides a reasoning problem

All revisions below replace [DRAFTED] text. None touches the author's unmarked sentences or quotations.

**R1. The "frame" slide** (COURSE L156; PAPER §8). The equivocation sits in this sentence.
- Original: "Read as animation, it is a sequence of frames whose timing a party with interests has set"
- Revision: "Read as animation, it is a sequence of display states whose timing a party with interests can
  set"
- Why: "frames" invites the photogram reading that §3.3 cannot support, and "has set" asserts the unsupported
  industry claim (§3.3b).

**R2. The hinge sentence** (COURSE L80; PAPER L74).
- Original: "Reading research has no seat for the party who sets the timing; animation is defined by it."
- Revision: "Reading research asks whether the reader or the display controls the timing (Schotter et al.,
  2014); it does not ask whose interests the display's timing serves. Animation theory names the animator who
  sets it."
- Why: the original is false in its first clause (RSVP) and overstated in its second. The revision keeps the
  argument's direction and makes the contrast one the sources support. The author should confirm this is his
  argument (it is a [NEEDS] item).

**R3. The novelty claim on displays** (COURSE L82; PAPER L76).
- Original (PAPER): "I found no study of a display that scrolls or reveals on its own clock."
- Revision: "Display-paced reading has been studied as rapid serial visual presentation, which shows one word
  at a time and removes regressions (Schotter et al., 2014; Masson, 1983); I found no study of a display that
  adds text on its own clock while keeping earlier text on screen [NEEDS: confirm after a search]."
- Why: the original is falsified by the paper's own source.

**R4. Many hands** (PAPER §7.3 L131; COURSE L113).
- Original (PAPER): "Its 'animator' is many hands (Frank, 2019), not a third party with interests, so the triad
  belongs to the interface, not to the cartoon."
- Revision: "Its animator is many hands, and their interests conflicted, as studio strikes and slowdowns show
  (Frank, 2019, pp. 4, 74); but nothing they did bound the viewer, so the triad belongs to the interface, not
  to the cartoon."
- Why: the original contradicts Frank. The revision keeps the conclusion on the ground that actually supports
  it, binding.

**R5. Hoerl** (PAPER §7.3).
- Original: "Inspecting one output of an intermediary, as one would inspect a frame, hides what the decision
  needs; who moved, and whether the rule moved, are properties of the sequence."
- Revision: "By analogy, which Hoerl does not draw, inspecting one output of an intermediary shows a part
  without the property the decision needs: who moved, and whether the rule moved, show only across outputs."
- Why: the original reads as Hoerl's claim; the card says the second half is not his.

**R6. Squash and stretch** (PAPER §5.1 L96).
- Original: "Squash and stretch, appeal and the exaggeration of a persona fail the rule, because their home
  work is to give a character life."
- Revision: "Appeal and the exaggeration of a persona fail the rule, because their home work is to make a
  character likeable."
- Why: squash and stretch passes the rule (Lasseter p. 36: "Defining the rigidity and mass of an object";
  p. 37: relieving strobing).

**R7. Attribution of the craft** (COURSE L88; PAPER §5.2 L106).
- Original (COURSE): "Lasseter's rule was that a change made during a major movement goes unnoticed"
- Revision: "Thomas and Johnston's rule, as Lasseter (1987) gives it for secondary action, was that a change made
  during a major movement goes unnoticed"
- Why: the passage ends on Lasseter's [26], and it belongs to secondary action, not anticipation.

**R8. Frank's in-betweeners** (PAPER §4 L82).
- Original: "from the in-betweens drawn by assistants (Frank, 2019, p. 3)"
- Revision: "from the in-betweens drawn by in-betweeners (Frank, 2019, p. 3)"
- Why: factual correction against locus 4.

---

## 6. Findings ranked, most damaging first

1. **The model does not depend on animation** (both files; Table 1 "Held back: pace, warmth, persona"; COURSE
   L119 "Pace, warmth and a 'thinking' display stay off the decision"). It holds back persona (the
   introduction's sense, Silvio and Stark) and timing (the craft's sense, McLaren and Lasseter p. 37). The three
   moves need no motion. §3.1, §3.5, §3.7.
2. **The hinge claim is false in its first half and overstated in its second** (COURSE L80; PAPER §3.3 L74:
   "Reading research has no seat for the party who sets the timing; animation is defined by it"). RSVP research,
   including the paper's own Schotter et al. (locus 3, locus 18), is about display-controlled timing. No
   animation source defines animation by an interested setter, and Chevalier et al.'s definition allows "the
   designer or the user". §3.3a.
3. **A falsifiable novelty claim fails** (COURSE L82: "no study I found tests a display that scrolls or reveals
   on its own clock"; PAPER L76). RSVP studies: Masson 1983; Rubin & Turano 1992; Benedetto et al. 2015; Rayner
   et al. 2016. §3.3.
4. **The action row inverts the craft's power relation and misnames the agent's process** (PAPER §5.2 L104;
   COURSE L88). The key holder has authority in the craft (Tschang & Goldstein p. 141) but not in the commuter
   case. The agent's generation is straight-ahead (Lasseter p. 40), not in-betweening. And pose-to-pose fails
   the paper's own selection rule (it does no viewer work). §3.5, §3.6.
5. **The selection rule has no clause on who holds the craft** (PAPER §5.1; COURSE L86). At home, staging,
   anticipation and timing are "integral to directing the eye" (Lasseter p. 38). The model hands them to the
   interested operator. §3.5.
6. **Missing literatures the thesis depends on**: kinetic typography and time-based text (the paper's actual
   object); limited animation (dissolves the binary; Ruddell and Frank held but unused); the animated interface
   (Tversky et al. 2002 predicts that staged static states beat animation for decisions); film editing (held in
   full text, uncited; tested versions of two of the three moves); puppetry theory (Kaplin's distance and ratio
   fix the triad). Part 2.
7. **"Many hands … not a third party with interests" contradicts Frank** (PAPER §7.3 L131; COURSE L113). Frank
   records the conflicting interests: strikes (pp. 4, 74), the slowdown (p. 74), outsourcing across firms (pp.
   76–77). §3.6, R4.
8. **The craft row is Thomas and Johnston at second hand, attributed to Lasseter** (COURSE L64, L88; PAPER §4,
   §5.2). Loci 5, 8–11 and 16–17 end on [26] or [30]. The known "T&J unread" item is worse than stated: all
   three selected techniques depend on it. §3.4.
9. **Silvio's year and wording are unsettled** (COURSE L42; PAPER L44; author's text, flag only). Stark 2024
   says 2019 p. 52; Maeda and Stark 2025 say 2010. As Stark quotes it, the definition reads "into the sensory
   environment, through acts of creation, perception, and interaction", not "onto non-human objects". Note 5
   omits the conflict. §3.1.
10. **The proposed study cannot discriminate the two readings** (COURSE L150; PAPER §7.4). No arm manipulates a
    selected technique or the pacing controller. Schwan et al. (2000) is an uncited prior and rival for H2.
    §3.8.
11. **Squash and stretch is excluded on a misreading** (PAPER §5.1 L96). Lasseter p. 36 and p. 37; Harrison
    et al. §3.5, R6.
12. **"Change before or after the move" is filed under anticipation** (Table 1, cognition column, both files).
    It is secondary action (Lasseter §2.10, p. 42). §3.4.
13. **"Frame" is used in three senses** (COURSE L62, L156; PAPER L70, §8). §3.3c, R1.
14. **Hoerl is extended to "properties of the sequence"** (PAPER §7.3). The card's Caution says the second half
    is not his. §3.9, R5.
15. **"The frames are already being tuned"** (COURSE L62; PAPER L70) rests on laboratory manipulations, not on
    deployed operators. §3.3b.
16. **McLaren is presented as the craft's definition, not a 1950s programmatic flag** (COURSE L64; PAPER L82).
    His practice also refused the studio division of hands that the action row borrows (Century, card loci
    9–10). §3.4.
17. **Frank's "assistants"** (PAPER §4 L82): she says in-betweeners. R8.
18. **PAPER §1.1's "238 sources each read in full where a copy could be obtained"** overstates the depth of the
    animation-theory core (metadata only). §3.10.
19. **The Maeda and L. Stark answer is missing from COURSE** (only PAPER §5.1 has it). §3.10.

---

## 7. Closing

**Biggest genuine strength.** The placement rule, *put the craft on the decision, not on the character*. I found
it nowhere in the precedents (Pinhanez; Wu & Masson; Kurian; Cavez et al.; Chang & Ungar). It is a real and
useful idea. It also answers the strongest critics in the anchor literature (Stark; Maeda & Stark) without
dismissing them. PAPER §7.3, "Where the analogy breaks", is the best-reasoned passage in either draft, and its
aside on puppetry points to where the paper's theory actually lies. If the author restates the placement rule
in terms of *timing for readability versus timing for character*, and grounds it in limited animation and
puppetry rather than in Disney feature practice, the paper would offer animation studies as much as it borrows.

**The one thing only the author can supply.** Which sense of "animation" he means. Is it Silvio's projection of
personhood (his own third condition), McLaren's crafted interval (his own motto), or the political economy of
who controls a display's clock (his §3.3 argument)? No reviewer can choose this for him, and the thesis sentence
marked [NEEDS] cannot be written until he does. A second, smaller item: he has watched these streams as a
designer and a user. Has he seen a deployed product whose reveal timing was set for impression rather than by
latency? One documented case would turn the hypothesis in finding 15 into evidence.
