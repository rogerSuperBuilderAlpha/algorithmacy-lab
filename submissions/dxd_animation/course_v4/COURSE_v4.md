<!--
COURSE_v4: the course paper (HF700/PHD1750), written in full by Claude (Opus 5.5) on 7 December 2026 at Roger's
request ("I need a full version of the paper written up section by section…"), against Vera and Crossan (2004)
as the model (R40, M1–M4) and under the six course headings (R20). EVERY SENTENCE BELOW IS DRAFTED BY CLAUDE;
none is Roger's. Sources and weights: EVIDENCE.md. Positions taken for Roger to overrule: CHANGES_v4.md.
Per-paragraph checks: LEDGER.md. Not checked by any AI detector, and no result is promised.
-->

# Stop-Motion Lessons for Designing Conversational AI

Roger Hunt

## Abstract

This paper uses stop-motion animation as a source of lessons for the design of conversational AI. In both
settings an audience watches a made figure move while the people who move it stay out of view. I set out the
similarities and differences between the two settings and draw three lessons from animators' teaching books,
their interviews and the scholarship on their craft. The first lesson is to make every movement readable: plan
the whole, give each gesture time, and leave gaps the audience can fill. The second is to hide the moving and
show the making, so that the audience knows the figure is made and responds to it anyway. The third is to
judge every frame by eye, as the audience will see it. I turn each of the ten strategies behind these lessons
into a design question and state where the transfer stops. The strategies have not been tested as a set; the
studies I found test disclosure and pacing alone, with mixed results.

## Introduction

Writers on conversational AI have begun to describe a chatbot as a character staged for its user. Stark (2024)
argues that ChatGPT and similar systems "can be best understood as animated characters" (p. 1663), moved by
people the user never meets: the company's staff, the raters who tuned the model, contracted content
moderators and the authors of the training text. Stark counts the user among them as "the final uncompensated
animator" (p. 1667), because the user's prompts set each exchange going. Jones (2026) reaches the same view
from sociolinguistics: voice chatbots seem human because engineers, designers, users and company spokespeople
animate them together. Designers have also borrowed from the stage. Pinhanez (2017) proposed methods from
puppetry and film animation for chatbots, Siskind et al. (2024) derived ten principles from stage magicians
and applied them to a robot's conversation, and Lewis et al. (2026) drew principles from puppetry manuals for
the design of robot movement.

These borrowings are many and their tests are few. Schulz et al. (2019) found 27 user studies of robots moved
by animation techniques; 18 of them used at least one of Disney's twelve principles of animation, and four of
the twelve appeared in none (Table 4). The principles taken from drawn animation do one job well. Chang and
Ungar (1993) used them to make change on a screen easy to follow, handing part of the "cognitive burden" of
interpreting a change to the user's perception (p. 46). Lewis et al. (2026) observe that the same principles
address "low level animation mechanics" (p. 1). They concern how the figure moves, not who moves it or what
the audience knows about that person. The studies that do address what the user knows disagree. Telling
customers that a sales caller was a chatbot cut purchases "by more than 79.7%" (Luo et al., 2019, p. 937);
labelling a persuasive message as written by AI did not reduce its effect (Gallegos et al., 2026); and telling
users what a chatbot had been instructed to do cut its persuasive effect from 13.1 to 6.3 points, where a
label saying that it was an AI changed nothing (Rauchfleisch & Jungherr, 2026, a preprint). Design therefore
lacks an account of how a hidden maker, a made figure and a knowing audience can be arranged on purpose.

To contribute such an account, I build on stop-motion animation. Stop motion has entered human–computer
interaction as a prototyping method: Madill et al. (2025) shot stop-motion films of robot figurines to test
group movements "without programming robots" (§5.1.2) before coding the movements into three robot dogs. I
found no work that carries the animators' craft to conversational AI, in phrase searches of Crossref, arXiv,
Consensus and OpenAlex and a web search on 5 December 2026.

I chose stop motion over drawn animation and live puppetry for one property: the animator's hand acts where
the audience cannot see. Tillis (1999) states it exactly. The manipulation of a stop-motion puppet "does not
take place in front of the audience … but is, quite literally, hidden away, taking place as it does between
the individual frames of film" (p. 191), so that "all one can see with a stop-action figure is the effect of
its movement" (p. 192). A live puppeteer works in view, even when the audience's attention is drawn away from
the puppeteer (Tillis, 1996, p. 113), and a drawn figure has no made object behind it to move (Tillis, 1999,
p. 190). The user of conversational AI stands where the stop-motion audience stands: the user sees each reply
and never its making. Ivins-Hulley (2008) extends the hidden act to animated film in general (¶6). I keep stop
motion because its puppet is also an object that the audience knows exists, which Purves (2012) counts as
"much of the appeal of stop motion" (p. 104). The comparison also meets the two conditions Cornelissen (2004)
sets for a metaphor that can advance theory: the two domains are distant, and a correspondence can be built
between them (p. 719). Here the correspondence is a structure, not a surface: a hidden operator, a made figure
and an audience.

The research question I seek to answer is: What can designers of conversational AI learn from stop-motion
animators? I read the teaching books of two animators, Purves (2012) and Shaw (2017), interviews with animators
and a studio head, and the scholarship on stop motion and puppetry, and I drew out ten strategies on which
these sources agree. Earlier transfers to interfaces and robots took the animator's techniques for motion.
This paper takes the relation that the animator builds with the audience. The animators' aim, as their
sources describe it, is not that the audience believes the puppet is alive. It is that the audience responds
to the puppet while knowing that it is made.

I begin by defining stop-motion animation and algorithmacy, the condition of the user in the AI exchange. I
then draw three lessons from animators' practice and turn each of their strategies into a design question. The
paper closes with the implications for designers, the places where the transfer stops, and the study that
would test the first lesson.

## Relevant Theoretical Foundations

Animation is usually pictured as drawings set in motion, but scholars use the word for a wider practice. Stark
(2024) takes his definition from the anthropologist Teri Silvio: animation is "the projection of qualities
perceived as human—life, power, agency, will, personality, and so on—outside of the self, and into the sensory
environment, through acts of creation, perception, and interaction" (Silvio, as cited in Stark, 2024, p. 1664).
On that definition a chatbot's reply is "a persuasive, sophisticated textual animation" (Stark, 2024, p. 1665).
The claim is less strange on a screen than in print. On a screen, text is an image of text, and a reply is a
sequence of images, composed for one user, that tells a story. Not all screen text is animation in this sense.
A stored web page is the same for every reader; a reply is made in response to one user at the moment of
asking. The two definitions that follow give the paper its two terms.

### Defining Stop-Motion Animation

Stop-motion animation is the craft of moving a physical puppet by hand between single exposures, so that the
projected frames show the puppet moving on its own. Shaw (2017) describes it as "three-dimensional (3D)
character animation" (p. 1) with puppets and clay. Digital tools have changed the craft. Animators now see each
new frame beside the last on a computer (Shaw, 2017, pp. 18, 22), rigs that hold a puppet in the air are removed
digitally (p. 178), and since *Coraline* (2009) the studio Laika has printed thousands of replacement faces
(Mihailova, 2021a, p. 3). The core act has not changed. Travis Knight, Laika's chief executive, describes it
plainly: "You move an object a little bit, take a picture, and repeat" (Sarto, 2026).

Animators describe themselves as performers who work in a gap. Purves (2012), an animator and director,
compares the animator to a stage magician: the black frame between exposures "does not register with the
audience, and allows the animator … to step in and tinker with the puppets" (p. 3). "An animator's job," he
writes, "is to convince the viewer that there is a fluid continual performance happening, when the reality is
a clumsy and disjointed affair" (p. 9). He calls the animator "an actor, just a rather slow one" (p. 11).
Knight says the same of a single shot, which "is essentially a performance from beginning to end in slow
motion" (Sarto, 2026). The performance cannot be revised once it is shot: "You can't go back and change
things" (Knight, in Sarto, 2026), and Shaw (2017) calls it "a one-off, just like a stage performance" (p. 169).

Two features of the craft carry through this paper: the hidden act and the made figure. The hidden act is
Tillis's point: stop-motion puppets are "tangible objects that are intangibly moved" (1999, p. 192). The made
figure is the other half, because audiences know that a stop-motion puppet is a puppet. Purves (2012) writes
that "much of the appeal of stop motion is that we are aware that these characters are puppets" and that being
taken in by them anyway "is all part of the satisfying complicity with the film-makers" (p. 104). Scholars
describe the same state from the audience's side. Wilson (2018) writes that the audience's acceptance of the
objects' apparent life "is accompanied by the knowledge that an external, invisible force is responsible for
their actions" (p. 150), and Sussman (1999), writing on the eighteenth-century chess automaton, names "the
observer's simultaneous belief and skepticism" (p. 92). I call this state double awareness: knowing that the
figure is made and responding to it anyway. Practitioners speak instead of disbelief suspended; audiences,
Purves (2012) writes, "are happy to go along with this, having their disbelief suspended as far as possible"
(p. 4). I keep the scholars' description because it names both halves. Not everyone accepts that the state
carries over to machines. Coghlan (2024) finds it "less apt to describe human responses to machines as
involving a 'willing suspension of disbelief'" (p. 9) and argues that people switch between emotional
engagement and disengagement, not between beliefs (p. 15, n. 22). None of these accounts measures an audience.
The one measurement I found comes from live puppetry, where Díaz Barriga (2024) tracked the gaze of ten people
watching a recorded puppet play: although puppeteers are commonly thought to be disregarded, the viewers looked
at them for 20.67% of the performance on average (pp. 198, 201).

### Defining Algorithmacy and the AI Exchange

As in stop motion, what the user of conversational AI sees has been selected and ordered by someone else, and
the order matters. Epstein and Robertson (2015) held search results constant and varied only their order, and
the order moved people's stated voting preferences; Hur et al. (2026) varied only the position of an option and
changed people's commitment to it. The production behind a reply is spread across many people. Stark's (2024)
list of ChatGPT's animators runs from OpenAI's technical staff through the people who rated its outputs,
including "the low-paid Kenyan content moderators contracted by the company" (p. 1667), to every author of the
training text. Some services put people directly behind the character. Gnewuch et al. (2024) studied a service
chatbot that introduced itself as "Lisa, an automated chatbot" while a team of employees worked behind the
scenes; the employees stepped in for the chatbot in 60.8% of chats (p. 8).

The AI exchange differs from a film in three ways. First, whereas the film audience chose a fiction, the user
came for an answer and may not know that a fiction is on offer. Second, a film is finished before anyone sees
it, while a reply is made for one user at the moment of asking; no one, the designer included, sees every reply
before the user does. Third, the user's own words shape the next reply. Maeda and Quan-Haase (2024) describe
the chatbot's contribution as "co-produced with the user" (§3.1.1), and Stark (2024) counts the user as an
animator. A film audience completes the illusion in the mind; the user also changes what appears on the screen.

I name the condition of the user in this exchange algorithmacy: navigating opaque, co-optive, irreducibly
triadic environments. Each of the three terms has a source in the literature on AI. On opacity, Maeda and
Quan-Haase (2024) note that with characters and animations "it is the creation process and incentives that are
opaque" (§3.1.3), and Clark and Fischer (2023) find that what sets social robots apart from puppets is that
"their controls are hidden, making the principals harder to identify" (§8.2). On co-optation, Stark and Vanden
Broeck (2024) write that "whereas actors in hierarchies command, in markets they contract, and in networks
collaborate, on platforms they are co-opted" (p. 1). I extend the term to the user who, in Stark's (2024)
account, animates the character without pay; neither source makes this connection, and it is my reading. On
the triad, Clark and Fischer (2023) count three parties to a social robot: the character, "the people who
interact with" it, and "the authorities responsible" for it, "the designers, makers, and owners" (§10).
Gnewuch et al.'s (2024) customers show the third party at work: told in a welcome message that a human
colleague would read what the chatbot could not answer, they wrote 8.75 words a message against 7.12 with no
disclosure (Table 2, p. 10). The triangle I use is narrower than the mediated triad of the wider work on
algorithmacy, in which a third party binds two others. Here the three are operator, figure and audience.

In summary, the two settings share a structure: a hidden operator, a made figure and an audience. They differ
in what the audience came for, in whether the work is fixed before it is seen, and in the audience's part in
making it. I turn now to what animators do with the structure that both settings share.

## Analysis and Synthesis

Designers disagree about how much of the operator to show. Peter et al. (2025) ask designers to "remind users
that they do not in fact interact with another human" through neutral language and "a certain level of
friction" (Design and Development). So et al. (2026) argue that the chat interface "hides crucial differences
between humans and LLMs" (§1) and propose making the differences visible, in part by pushing human cues to
excess, after Brecht. Siskind et al. (2024) recommend misdirection and other principles of stage magic, which
keep the method out of view. The disclosure studies cited above do not settle the question: telling users who
or what they are talking to has cut purchases, changed nothing, and halved persuasion, depending on what was
disclosed.

The animators' sources answer a different question: not whether to show the operator, but what to show and
when. Their books and interviews agree on ten strategies, which I group into three lessons, each building on
the one before. The first lesson is to make every movement readable. The second is to hide the moving of the
puppet and show that the puppet is made. The third is to judge every frame by eye, as the audience will see it.
Table 1 pairs each strategy with the design question it raises for conversational AI, in the form of Chang and
Ungar's (1993) summary table of animation principles (p. 52).

**Table 1.** *Ten strategies of stop-motion animators and the design questions they raise*

| Lesson | Strategy | Animators' sources | Design question for conversational AI | Evidence on the AI side |
|---|---|---|---|---|
| 1. Make every movement readable | 1. Plan the whole film before shooting | Shaw (2017, p. 45); Knight (Sarto, 2026) | What is fixed before the exchange begins? | none found |
| | 2. Shoot straight ahead; the shot is one performance | Shaw (2017, pp. 30, 169) | Does a reply unfold as one performance or arrive whole? | Chen et al. (2026), judgement only |
| | 3. Act the character | Purves (2012, p. 11); Shaw (2017, p. 159) | Whose manner does the reply carry? | none found |
| | 4. Give a gesture time to read | Purves (2012, p. 221); Shaw (2017, p. 161) | Where does a reply pause, and for how long? | Masson (1983); Kang and Muter (1989) |
| | 5. Lead with the eyes | Shaw (2017, p. 218) | What does the reply signal before it acts? | Takayama et al. (2011), robots |
| | 6. Leave things out | Shaw (2017, p. 163) | What is left for the user to supply? | none found |
| 2. Hide the moving, show the making | 7. Move the puppet where the audience cannot see | Purves (2012, p. 3); Tillis (1999, p. 191) | Which parts of the making stay out of view? | none found |
| | 8. Show that the puppet is made | Purves (2012, pp. 104, 208); Mihailova (2021b, p. 69) | How does the user learn, throughout, that the speaker is made? | Gnewuch et al. (2024); Nasir et al. (2022); Metzger et al. (2024) |
| | 9. Hide the digital work, show the hand work | Shaw (2017, p. 6); Knight (Sarto, 2026) | Whose work is shown, and what will the user infer from it? | Kaur Nagpal and Cotte (2026) |
| 3. Judge every frame by eye | 10. Compare frame with frame, and replay | Purves (2012, pp. 242–243); Shaw (2017, pp. 184, 215) | How do designers read replies as users meet them, and can users look back? | Schotter et al. (2014) |

### Lesson 1: Make Every Movement Readable

Stop motion must tell each movement more plainly than other animation does. Purves (2012) explains that it
"needs more frames to explain the action than most animation" and that animators "have to tell the story of a
movement more clearly" (p. 11). The sources describe six strategies to that end. Animators plan the whole film
first: "the story is planned down to the smallest detail before you start a shot" (Shaw, 2017, p. 45), and Laika
storyboards "the entire film before bringing it to life" (Knight, in Sarto, 2026). They then shoot straight
ahead, from the first frame of a shot to the last (Shaw, 2017, p. 30). They act the character, as "the director
and the actor" at once (Shaw, 2017, p. 159). They give a gesture time to read. Purves's rule on set was "five
frames and a blink" (2012, p. 221), and in Shaw's book he asks for "one really important gesture" in place of
four: "Let it breathe—let it have time!" (Shaw, 2017, p. 161). They lead with the eyes, because, in the
masterclass that closes Shaw's book, "the eyes almost always move first. They indicate what action is going to
come next" (Shaw, 2017, p. 218). And they leave things out, because the mind "fills in the blanks" (Shaw, 2017,
p. 163).

In conversational AI, a readable movement is a reply whose steps the user can follow and act on. Each strategy
becomes a question for the designer. Planning the film asks what the designer fixes before the exchange begins:
the character's manner, the shape of a typical reply, the points at which it asks the user to decide. Shooting
straight ahead asks whether a reply should unfold as one continuous performance or arrive whole. Acting the
character asks whose manner the reply carries. Giving a gesture time asks where a reply should pause, so that
one consequential point registers before the next begins. Leading with the eyes asks what the reply signals
before it acts. A robot that first glanced where it would move made viewers surer of what it would do
next, though not more often right (Takayama et al., 2011). Leaving things out asks what the reply should leave for the user to supply. As in
animation, each pause decides where the audience's attention rests.

Reading research supports the pause and the reader's control over it, and little more. Masson (1983) found that
a pause between sentences improved comprehension even when each word was shown for the same time,
F(1, 30) = 5.42 (p. 272). Schotter et al. (2014) masked each word as soon as the reader's eyes left it, so that
a look back found only a row of xs, and readers answered comprehension questions less accurately than in normal
reading (p. 1221). In contrast, the display itself made no reliable difference at normal reading rates. Kang and
Muter (1989) found comprehension of 56, 57, 56 and 52% across four display-paced formats with content and total
time held constant, and Rayner et al. (2016) conclude that the costs of such displays come from running faster
than the reader and from removing pauses. One field study bears on how a reply is judged, not on how it is
understood. When a server fault made stored answers fill the screen in a median of 0.3 seconds instead of
unfolding, those answers lost 25.8 points of their chance of winning a blind vote (Chen et al., 2026, a
preprint). The first lesson therefore rests on the craft and on reading studies of pauses. Whether a pause
placed at a decision helps a user decide has not been tested.

### Lesson 2: Hide the Moving, Show the Making

Animators hide one thing and show another. They move the puppet where no one can see, in the black frame
between exposures (Purves, 2012, p. 3; Tillis, 1999, p. 191), yet they let the audience see that the puppet is
made. Purves (2012) writes that the trick works best "when you show how the trick is done by showing the
apparent limits" (p. 208), and the producer David Sproxton, quoted in the same book, says that paint strokes or
fingerprints on screen "subconsciously remind the audience that this is hand made" (p. 199). Studios show the
making outside the film as well: every Laika feature since *Coraline* has a credits sequence that takes the
audience "behind the set curtain" (Mihailova, 2021b, p. 69). The third strategy of this lesson is selective.
Studios now hide their digital work and show their hand work. Shaw (2017) reports that printed faces have made
stop-motion films "so slick as to often make them indistinguishable from CGI, to the extent that animators
include thumbprints to try to regain the handmade look" (p. 6), and Knight says that "Seeing the hands of
artists at work feels more special now than ever" (Sarto, 2026). Showing the making does not end the effect.
Voci (2023) observes of makers who put their own hands on screen that "the sense of wonder persists, even when
we are reminded of" the trick (p. 36).

The design question is which parts of the making to show and which to keep from view. Designers usually treat
disclosure as one switch, set once: a label, a disclaimer, an opening sentence. Animators split it. They keep
the act of moving out of sight and keep the madeness of the figure in sight throughout. For a reply, the
parallel is to leave the generation of each sentence unseen, as it already is, and to show throughout the
exchange that the speaker is a made figure, composed by a system and by the people behind it. The first lesson
decides where a reply pauses; the second decides what the user can see of the making at those pauses.

The studies of AI disclosure show the making once, at the start, and their results differ. Gnewuch et al.
(2024) told 8,966 customers in a welcome message that a human colleague would read what the chatbot could not
answer, and the customers wrote longer messages. Nasir et al. (2022) had a robot tell participants that a human
controlled it; with 29 participants across three conditions, the disclosure made no significant difference to
how they trusted or perceived the robot (§V-C). Metzger et al. (2024) showed 594 participants a notice of a
chatbot's limits before a conversation; the notice did not change their trust, and 282 of them could not
identify it afterwards (§4.1). In contrast to these single disclosures, a puppet shows its madeness in every
frame, and I found no study that tests a disclosure carried through an exchange in that way. The third strategy
carries the most risk. Kaur Nagpal and Cotte (2026) argue that a label naming a human in the loop works because
readers infer that "Someone competent reviewed this" (Table 1, p. 2307). A design that hides the system's work
and shows people's work could invite that inference where it is false.

### Lesson 3: Judge Every Frame by Eye

Animators check their work by looking at it as the audience will. The animator Richard Haynes, in Purves's
book, says: "I always flick between the last and current frame … I can see whether I'm right or wrong"
(Purves, 2012, pp. 242–243). In the masterclass that closes Shaw's book, the aptitude that matters most is
named as "how good you are at seeing" (Shaw, 2017, p. 215). Tools have changed what can be seen. Shaw (2017)
recalls assisting on shots made "'blind'—no frame grabber, just markers on a monitor from a video assist
camera" (p. 184); animators now shoot to software that shows the live frame and plays back each move (pp. 18,
22). The check is still the eye, and the eye still has limits: working from "a two-dimensional image on a flat
screen", the masterclass warns, an animator can "animate yourself into a corner" (p. 209).

For conversational AI, the strategy asks designers to judge replies as the user meets them: in order, in
context, and played back. Here the transfer meets its plainest limit. An animator can look at every frame,
because the film is fixed. A designer cannot look at every reply, because each is made anew for each user.
Judging by eye therefore becomes judging a sample of whole exchanges, read in sequence. The strategy also has a
form on the user's side. Readers check their own understanding by looking back: skilled readers make
regressions 10 to 15% of the time (Rayner et al., 2016, p. 9), and blocking those regressions lowered
comprehension in Schotter et al.'s (2014) experiment. A reply the user can look back over gives the user the
animator's flick between frames.

## Implications

The designer of a conversational AI system is like the animator, the user is like the audience, and the reply
is like the puppet's movement. The mapping needs two adjustments. The animator is many people: Stark's (2024)
list makes the designer one of a crowd. And the user is also an animator, because the user's words set each
reply in motion. I address the paper to designers because they hold the animator's seat: they decide what is
planned, what is shown and what is checked.

Three things follow for designers, one from each lesson. First, they can plan where a reply pauses and place
the pause where the user must decide, not at an arbitrary interval. Second, they can show the user that the
speaker is made throughout the exchange, not only in an opening label, and test whether that sustained showing
does what single disclosures have not reliably done. Third, they can judge their system by reading samples of
whole exchanges as users meet them. Each of these is a design question with a test, not a finding.

### Where the Transfer Stops

The comparison fails in four places. First, the film audience consents to a fiction, while a user may not know
that a character is being performed. Maeda and Quan-Haase (2024) recall viewers of an online video series who
learned that its main character was "a role performed by an actress" and "expressed resentment and
disappointment" (§2.1). Second, the animation audience is taken in for pleasure, while a firm may gain from a
user's trust in ways the user does not see. Luo et al.'s (2019) chatbot, when it did not disclose itself, sold
at a rate of 0.237 against 0.251 for the company's best human callers (Table 3, p. 942). Stark (2024) adds that
in interactive animation "the chain of influence is only one-way, from the creators of the animated character
through it to the responses and self-conceptualization of the audience" (p. 1668). Third, double awareness is
not a safeguard. In the criminal case Osler (2026) analyses, the defendant seemed both to experience his
companion chatbot as a person who loved him and to recognize it as "an algorithmically programmed bot" (p. 15,
n. 19). Fourth, the selective showing of the second lesson may not transfer at all. In a film, hiding the
digital work and showing the hand work flatters the craft; in a commercial service, it shapes what the user
infers about oversight.

## Connection to Research Agenda

A logical next step is to test the lessons, and my proposal for this course, "Spaces in the Stream: How People
See AI" (Hunt, 2026), already designs a test of the first. The proposal compares streamed AI output to
*scriptura continua*, writing without spaces between words. It proposes perceptual breaks at decision units,
which it calls decision spaces, and gives them three functions: a visual target, an event boundary, and a point
from which the reader can look back efficiently. Read through the craft, a decision space is a hold: a pause the
designer places where the user must decide, the animator's "five frames and a blink" set at the point of
consequence.

The proposal's study compares three conditions with the same number of breaks: a continuous stream, breaks at
arbitrary points, and breaks at decision units. Holding the number of breaks constant separates where a pause
falls from whether there is one, which the reading studies above did not do for AI output. The study would
measure where people look, how often they look back, and what they decide. There are grounds to expect
placement to matter. Zacks et al. (2007) argue that perceived boundaries between events regulate attention and
memory; Masson (1983) found that a pause between sentences helped comprehension; Park and Lee (2024) found that
the way a chatbot's reply moves on screen changed readers' eye movements; and Cho and Lim (2026) found, with 23
participants, that the layout of a chatbot's sources changed how soon people first looked at them. There are also grounds to
expect no effect: display timing made no reliable difference to comprehension at normal reading rates (Kang &
Muter, 1989; Rayner et al., 2016). A second study could then test the second lesson, comparing a single opening
disclosure with a sign of madeness carried through the whole exchange.

## Conclusion

This paper asked what designers of conversational AI can learn from stop-motion animators. The answer rests on
two kinds of ground. The ten strategies and the audience's double awareness rest on sources: the teaching books
of Purves and Shaw, interviews with animators and a studio head, and scholarship on puppets and animation. Those
sources have limits. Shaw quotes Purves, so the two books are not independent, and none of the scholarly
accounts of double awareness measures an audience. The transfer to conversational AI is new; I found no earlier
work that makes it. What remains untested is the set of strategies as design: the studies I found test
disclosure or pacing alone, and their results are mixed. The strategy closest to a test is the hold. If breaks
placed at decision units help users decide better than the same number of breaks placed at random, the
animator's rule about giving a gesture time to read has a measurable counterpart in the design of
conversational AI.

## References

Chang, B.-W., & Ungar, D. (1993). Animation: From cartoons to the user interface. In *Proceedings of the 6th
Annual ACM Symposium on User Interface Software and Technology (UIST '93)* (pp. 45–55). ACM.
https://doi.org/10.1145/168642.168647

Chen, Z., Zhu, D., & Zheng, L. N. (2026). *Worth the wait? How response time and streaming shape judgments of
generative AI answers and chatbot engagement* [Preprint]. arXiv. https://doi.org/10.48550/arxiv.2611.33050

Cho, J., & Lim, D. (2026). How source attribution visualization shapes user attention and preference: An
eye-tracking study of four AI chatbot layouts. *Journal of Eye Movement Research, 19*(4), Article 89.
https://doi.org/10.3390/jemr19040089

Clark, H. H., & Fischer, K. (2023). Social robots as depictions of social agents. *Behavioral and Brain
Sciences, 46*, Article e21. https://doi.org/10.1017/s0140525x22000668

Coghlan, S. (2024). Anthropomorphizing machines: Reality or popular myth? *Minds and Machines, 34*(3), Article
25. https://doi.org/10.1007/s11023-024-09686-w

Cornelissen, J. P. (2004). What are we playing at? Theatre, organization, and the use of metaphor.
*Organization Studies, 25*(5), 705–726. https://doi.org/10.1177/0170840604042411

Díaz Barriga, A. (2024). In your sight and in your mind: The puppeteer as cognitive guide in Koryū Nishikawa V
and Tom Lee's *Shank's Mare*. *Theatre Topics, 34*(3), 197–207. https://doi.org/10.1353/tt.2024.a942001

Epstein, R., & Robertson, R. E. (2015). The search engine manipulation effect (SEME) and its possible impact on
the outcomes of elections. *Proceedings of the National Academy of Sciences, 112*(33), E4512–E4521.
https://doi.org/10.1073/pnas.1419828112

Gallegos, I. O., Shani, C., Shi, W., Bianchi, F., Gainsburg, I., Jurafsky, D., & Willer, R. (2026). Labeling
messages as AI-generated does not reduce their persuasive effects. *PNAS Nexus, 5*(2), pgag008.
https://doi.org/10.1093/pnasnexus/pgag008

Gnewuch, U., Morana, S., Hinz, O., Kellner, R., & Maedche, A. (2024). More than a bot? The impact of disclosing
human involvement on customer interactions with hybrid service agents. *Information Systems Research, 35*(3),
936–955. https://doi.org/10.1287/isre.2022.0152

Hunt, R. (2026). *Spaces in the stream: How people see AI* [Unpublished paper proposal]. PHD1750, Bentley
University.

Hur, E. Y., Woolley, K., & Tu, Y. (2026). Converting preference to actual commitment: The role of option
presentation order. *Journal of the Academy of Marketing Science, 54*(3), 948–967.
https://doi.org/10.1007/s11747-026-01150-8

Ivins-Hulley, L. (2008). The ontology of performance in stop animation. *Animation Studies Journal, 3*(1).
https://doi.org/10.64864/3b14900e-8d04-4a01-ad22-580bd867ebf6

Jones, R. H. (2026). Animating AI: Language variation and "enoughness" in voice user interfaces. *Annual Review
of Applied Linguistics, 46*, 34–55. https://doi.org/10.1017/s0267190526100312

Kang, T. J., & Muter, P. (1989). Reading dynamically displayed text. *Behaviour & Information Technology, 8*(1),
33–42. https://doi.org/10.1080/01449298908914536

Kaur Nagpal, G., & Cotte, J. (2026). Human in the loop, or perceived oversight? The psychological inference that
drives AI credibility. *Psychology & Marketing, 43*(9), 2305–2316. https://doi.org/10.1002/mar.70174

Lewis, C., Collins, S., Hanson, A., Smith, J., & Williams, T. (2026). *Invisible strings: Deriving puppetry
principles and their hidden connections to robot behavior design* [Preprint]. arXiv.
https://doi.org/10.48550/arxiv.2607.03289

Luo, X., Tong, S., Fang, Z., & Qu, Z. (2019). Frontiers: Machines vs. humans: The impact of artificial
intelligence chatbot disclosure on customer purchases. *Marketing Science, 38*(6), 937–947.
https://doi.org/10.1287/mksc.2019.1192

Madill, P., Newton, M., Zhao, H., Lian, Y., McKendrick, Z., Finn, P., Nittala, A. S., & Sharlin, E. (2025).
Playing with robots: Performing arts techniques for designing and understanding robot group movement. In
*Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems* (pp. 1–20). ACM.
https://doi.org/10.1145/3706598.3713996

Maeda, T., & Quan-Haase, A. (2024). When human-AI interactions become parasocial: Agency and anthropomorphism in
affective design. In *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency*
(pp. 1068–1077). ACM. https://doi.org/10.1145/3630106.3658956

Masson, M. E. J. (1983). Conceptual processing of text during skimming and rapid sequential reading. *Memory &
Cognition, 11*(3), 262–274. https://doi.org/10.3758/BF03196973

Metzger, L., Miller, L., Baumann, M., & Kraus, J. (2024). Empowering calibrated (dis-)trust in conversational
agents: A user study on the persuasive power of limitation disclaimers vs. authoritative style. In
*Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems* (pp. 1–19). ACM.
https://doi.org/10.1145/3613904.3642122

Mihailova, M. (2021a). *Coraline*: A twitchy, witchy girl in stop-motion land. In M. Mihailova (Ed.),
*Coraline: A closer look at studio LAIKA's stop-motion witchcraft* (pp. 1–18). Bloomsbury Academic.
https://doi.org/10.5040/9781501347894-006

Mihailova, M. (2021b). Armatures in the closet: *Coraline* and the history of stop motion. In M. Mihailova
(Ed.), *Coraline: A closer look at studio LAIKA's stop-motion witchcraft* (pp. 59–76). Bloomsbury Academic.
https://doi.org/10.5040/9781501347894.ch-003

Nasir, J., Oppliger, P., Bruno, B., & Dillenbourg, P. (2022). Questioning Wizard of Oz: Effects of revealing the
wizard behind the robot. In *2022 31st IEEE International Conference on Robot and Human Interactive
Communication (RO-MAN)* (pp. 1385–1392). IEEE. https://doi.org/10.1109/ro-man53752.2022.9900718

Osler, L. (2026). Hallucinating with AI: Distributed delusions and "AI psychosis." *Philosophy & Technology,
39*(1), Article 30. https://doi.org/10.1007/s13347-026-01034-3

Park, H., & Lee, Y. (2024). The effect of text movement on eye movements in generative AI chatbots. *Archives
of Design Research, 37*(4), 181–197. https://doi.org/10.15187/adr.2024.08.37.4.181

Peter, S., Riemer, K., & West, J. D. (2025). The benefits and dangers of anthropomorphic conversational agents.
*Proceedings of the National Academy of Sciences, 122*(22), e2415898122. https://doi.org/10.1073/pnas.2415898122

Pinhanez, C. S. (2017). Design methods for personified interfaces. In *Proceedings of the International
Conference on Computer-Human Interaction Research and Applications (CHIRA 2017)* (pp. 27–38). SciTePress.
https://doi.org/10.5220/0006487500270038

Purves, B. (2012). *Stop motion: Passion, process and performance*. Routledge.
https://doi.org/10.4324/9780080555799

Rauchfleisch, A., & Jungherr, A. (2026). *Toward meaningful transparency for AI chatbots: Disclosing persuasive
intent reduces persuasion* [Preprint]. arXiv. https://doi.org/10.48550/arxiv.2608.11794

Rayner, K., Schotter, E. R., Masson, M. E. J., Potter, M. C., & Treiman, R. (2016). So much to read, so little
time: How do we read, and can speed reading help? *Psychological Science in the Public Interest, 17*(1), 4–34.
https://doi.org/10.1177/1529100615623267

Sarto, D. (2026, July 10). Why Travis Knight waited 16 years to make 'Wildwood.' *Animation World Network*.
https://www.awn.com/animationworld/why-travis-knight-waited-16-years-make-wildwood

Schotter, E. R., Tran, R., & Rayner, K. (2014). Don't believe what you read (only once): Comprehension is
supported by regressions during reading. *Psychological Science, 25*(6), 1218–1226.
https://doi.org/10.1177/0956797614531148

Schulz, T., Torresen, J., & Herstad, J. (2019). Animation techniques in human-robot interaction user studies: A
systematic literature review. *ACM Transactions on Human-Robot Interaction, 8*(2), 1–22.
https://doi.org/10.1145/3317325

Shaw, S. (2017). *Stop motion: Craft skills for model animation* (3rd ed.). Routledge.
https://doi.org/10.1201/9781315771366

Siskind, S. R., Nichols, E., & Gomez, R. (2024). Would you be impressed: Applying principles of magic to chatbot
conversations. *Frontiers in Robotics and AI, 11*, Article 1256937. https://doi.org/10.3389/frobt.2024.1256937

So, J., Cheng, C., & Krishna Murthy, S. (2026). Beyond anthropomorphism: A spectrum of interface metaphors for
LLMs. In *Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems* (pp. 1–7). ACM.
https://doi.org/10.1145/3772363.3798591

Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory, 5*(2), 1–24.
https://doi.org/10.1177/26317877241257213

Stark, L. (2024). Animation and artificial intelligence. In *Proceedings of the 2024 ACM Conference on Fairness,
Accountability, and Transparency* (pp. 1663–1671). ACM. https://doi.org/10.1145/3630106.3658995

Sussman, M. J. (1999). Performing the intelligent machine: Deception and enchantment in the life of the Automaton
Chess Player. *TDR/The Drama Review, 43*(3), 81–96. https://doi.org/10.1162/105420499760347342

Takayama, L., Dooley, D., & Ju, W. (2011). Expressing thought: Improving robot readability with animation
principles. In *Proceedings of the 6th International Conference on Human-Robot Interaction (HRI '11)*
(pp. 69–76). ACM. https://doi.org/10.1145/1957656.1957674

Tillis, S. (1996). The actor occluded: Puppet theatre and acting theory. *Theatre Topics, 6*(2), 109–119.
https://doi.org/10.1353/tt.1997.0014

Tillis, S. (1999). The art of puppetry in the age of media production. *TDR/The Drama Review, 43*(3), 182–195.
https://doi.org/10.1162/105420499760347405

Voci, P. (2023). Para-animation in practice and theory: The animateur, the embodied gesture and enchantment.
*Animation, 18*(1), 23–41. https://doi.org/10.1177/17468477231155543

Wilson, E. (2018). "Diagrams of motion": Stop-motion animation as a form of kinetic sculpture in the short films
of Jan Švankmajer and the Brothers Quay. *Animation, 13*(2), 148–161. https://doi.org/10.1177/1746847718782890
