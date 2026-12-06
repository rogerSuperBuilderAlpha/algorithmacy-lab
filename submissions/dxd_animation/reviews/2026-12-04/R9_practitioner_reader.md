# R9 — Practitioner reader: a product designer who builds AI agent interfaces

Reviewer lens: an intelligent non-academic reader who designs the screens of AI agents for a living and would
have to act on these papers. Files read in full: `COURSE_v2.md`, `PAPER_v2.md`, `SKELETON_v2.md`,
`CHANGES_v2.md`, and the brief. Sources checked in this task: the text layers of Lasseter (1987), Thomas and
Calder (2001), Pinhanez (2017) and Cavez et al. (2026); the cards `amershi2019guidelines`,
`mumaw2001analysis`, `riggs2016development`, `eisend2020meta`, `wadi2026whom`, `kim2026discoverllm`,
`wheeler2026what`, `balaskas2026when`, `farmer2026artificial`, `endsley2017from` and `horvitz1999principles`
(Hand-check sections); Crossref records for the outside works named in Part 2. I edited nothing but this file.

---

## 1. Verdict

**Major revisions (both versions).** The single most important fix: **show one worked screen**, the
commuter's agent drawn as three or four key frames, with the three moves visible on it. Without it, a designer
cannot tell what "animate the decision" asks them to build. The three moves turn out to be a provenance label,
a preview-and-commit pattern and a change notice. These are interaction patterns, not motion, and existing
human-AI guidelines already name two of them (Amershi et al., 2019, G14 and G18, carded in this library but cited
in neither paper). The paper has to show on a screen what the animation frame adds to those patterns. As
written, a practitioner finishes it agreeing with every move and unsure what to do differently on Monday.

## 2. Step 0: register and bar

- **Register.** COURSE_v2 is an APA 7 student paper in the course's six sections, a dissertation framework
  paper with a proposed study. Its "I" marks the author's acts. PAPER_v2 is a TIES theoretical article with a
  relevance statement and twelve propositions. Both are claim-first conceptual syntheses. Roger's introduction
  is conversational and case-led (the raincoat, the commuter), and the drafted body is dense and citation-led.
- **Bar.** Can a reader from outside the field state the thesis, follow the case and build from the model? I
  read prose only where it hides a reasoning problem or where it loses a reader. Rewrites are offered **only
  for `[DRAFTED]` text**, in plainer words than the original. No rewrite may be more nominalized or more
  agentless than the sentence it replaces. Roger's unmarked text, quotations and `~~old~~ **[C: new]**` edits
  are off-limits for wording. Where his text is wrong I say what is wrong and give the source.

---

## 3. Part 1: theoretical rigor and argument structure, section by section

### 3.0 Can I state the thesis after one read?

Almost, but only because of the **title**. "Animate the Decision, Not the Character" is the clearest sentence
in either paper. I could act on it: put the motion and staging on the thing being decided, not on the bot's
personality. The thesis sentence the body offers is a different claim: "deciding through such an intermediary
is predominantly an animation problem rather than a text problem" (PAPER abstract and §1 ¶8; COURSE
Introduction ¶8). For a designer that sentence goes nowhere. "Animation problem" against "text problem" is a
framing contest between two academic readings of the stream. It does not tell me what to change. I got as far
as "so the stream is animation" and then had to wait until §5 (PAPER) or "The Model" (COURSE) to learn that
the answer is labels, previews and change notices.

A second problem sits underneath: **"animation" means two things and the paper slides between them.**

1. L. Stark's sense: a chatbot is an animated *character*, with human agency projected onto it (Intro ¶7, Roger;
   §3.2).
2. The animator's sense of *frames, timing and in-betweens*: spacing, staging, pose-to-pose, anticipation (§4).

The title's "Not the Character" uses sense 1. The selection rule and the three moves use sense 2. To a
product designer, "animation" means sense 2 in its everyday form, motion design: transitions, easing,
skeleton loaders, the typing shimmer. Then the delivered moves are mostly not motion at all. The cognition
move says outright that it "takes anticipation's function, not its form as motion" (PAPER §5.2 ¶3). The
perception move is a text label. The action move is a constraint editor with a commit button. So the reader
is told the problem is animation and handed solutions that are not animation. That step needs to be written
out. The animation frame earns its place as **a way of asking who sets the frames and where changes land**,
not as a motion vocabulary. If that is the thesis, it should be said in those words where the thesis sits.
(My reading.) The `[NEEDS: thesis]` gap is therefore **load-bearing, more than the author's list suggests**.
The thesis sentence has to choose between "the problem is animation" and "use the animator's craft, aimed at
the decision". Only the second tells a designer what to do.

**The two versions.** COURSE's drafted thesis paragraph (Introduction ¶8) adds a sentence that helps: "A
streamed reply can be read as text that needs better reading aids, or as frames whose pace, order and staging
a party with interests of its own has set." PAPER moves that idea to the abstract and leaves §1 ¶8 with the
bare claim plus the roadmap. On one read, COURSE's version is easier to follow.

### 3.1 Introduction (both versions)

**The commuter case: is it clear?** Roger's two opening paragraphs are the best writing in either paper, and
the case is immediately clear: it is pouring, the commuter starts looking for raincoats, and while talking it
through with an agent realizes an umbrella is the right buy. A designer recognizes it at once.

Then the case quietly becomes **a different scenario**. In Roger's paragraph the commuter talks to an agent
and then "land[s] on a retail site engineered to push raincoat conversions", so the agent advises and a website
sells. In the drafted paragraph that follows, "the agent also does the shopping: it searches retailers, ranks
their offers … and places the order." That second setup, a buying agent that binds both parties, is the one the
whole model needs. But the move from "agent helps me think, website sells" to "agent buys for me" happens in a
single "Suppose" sentence. I had to re-read to see that the retail site had dropped out of the story. Both
versions need one sentence marking the switch, saying the paper now follows the agent that buys.

**Is it believable?** Mostly yes, with three seams a practitioner will poke:

1. **The goal "get to work dry" admits non-purchase answers.** The answers include a rideshare, a later train
   or working from home. An agent that really helps goal formation, which is DXD's own definition (Intro ¶4,
   Roger: "help a user figure out what decision to make when the finish line is still being worked out"),
   would surface those. The case narrows to buying something, and the paper never says why. One clause would
   fix it ("suppose the commuter decides to buy").
2. **Timing.** It is pouring *now*. In COURSE the keys are "under thirty dollars, before nine", in PAPER "before
   nine". So the agent orders an umbrella for delivery before nine. That works with same-hour delivery, but
   the reader has to supply it. Say "delivered before nine".
3. **How common is the umbrella switch?** The library's `kim2026discoverllm` card reports that "only 4/75
   conversations (5.3%) contained a genuine preference reversal", and its hand-check says intent is modelled
   as narrowing. That supports the drafted reframing ("The commuter's goal did not reverse; it formed") and
   argues against reading the case as a reversal. Roger's "realize halfway through that an umbrella is what they
   actually need" reads as a switch. The drafted gloss already handles this. I would keep it, and I flag it here
   so nobody reverts to "reversal".

**Who are the three in the triad?** This is where I got lost for the first time. The intro names a commuter,
an agent, retailers and the agent's operator: four parties. §2 then says "the two parties and the intermediary
form one unit, and the third seat—the operator—sets the rule". So is the triad commuter–retailer–agent, with
the operator in a "third seat"? Or commuter–retailer–operator, with the agent as a medium? "Seat" is never
defined. Manzini's triad (user, assistant, developer) is a different three again. A designer needs **a figure:
four boxes (commuter, agent, retailer, operator) with arrows for who sets the rule, who pays, who binds whom
and what each sees.** Nothing in either paper would help a reader more. (PAPER §2 ¶2; COURSE Foundations,
Algorithmacy ¶2.)

**Roger's text, facts only** (no rewording proposed):

- "The metrics that built modern web design—conversion rates, page stickiness, and dark patterns". Dark
  patterns are design techniques, not metrics. The list mixes categories. Flag only; the author may want
  "metrics and techniques".
- The opening claim "Designer and buyer both knew the end goal" is already flagged (C1, Lee & Ariely). I agree
  the flag stands.

### 3.2 Foundations / §2 Environment and person

**Algorithmacy** (PAPER §2 ¶1; COURSE Foundations ¶1). As a non-academic I followed the oracy → literacy →
algorithmacy sequence easily. The Hunt (2026c) line "I can tell you everything about the algorithm and you would
not be any better off, while people who know nothing about it successfully navigate it" is the most quotable
sentence in the paper and the one I would repeat to my team.

**The three withholdings** (PAPER §2 ¶3). This is where a practitioner reader starts to struggle:

- "The opaque setting withholds the source of a determination." I got this after a second read: one output,
  several possible causes.
- "The co-optive setting withholds a private act." I did not get this until I worked it out. It means that
  nothing I type to the agent is private: the platform and the retailer both read it. The sentence should say
  that.
- "The triadic setting withholds a rule that holds still." Clear.

**"Idempotent interpretation" is a trap for engineers and designers.** In product teams "idempotent" is an API
word: send the request twice and get the same effect. A designer will read the competency as a product
requirement that regenerate gives the same result. LLM products cannot meet that at nonzero temperature. The
paper says "the term describes the reading the person needs, not the output", but §5.2 then defines the move
in output terms: "asked again, the agent returns the same offer with the same mark, or a different offer with a
different mark" (PAPER §5.2 ¶1). That brings the reader straight back to the output reading. See 3.5 for the
logic gap.

**"Intent specification"** is clear, and the paper names its other owners (Leveson; Vaithilingam et al.). Good.

**"Intuitive governance tracking"** is clear as a name. The DeVito comparison is the most useful related-work
sentence in §2 for a practitioner, because it names a behaviour I see in users: re-theorizing, adapting or
leaving.

**COURSE vs PAPER.** COURSE compresses the three competencies into one paragraph and drops the "withholds"
framing from the body, though Table 1 keeps a "What it withholds" row. COURSE's reader therefore meets "a
private act" first in the table, with no gloss. Either add the gloss or drop the row in COURSE.

### 3.3 The stream as text / the stream as animation (PAPER §3.1–3.2; COURSE Foundations)

These sections are clear and well evidenced, and the facts are useful to me as a designer. Cho and Lim's 0.96 s
against 15.65 s first look at sources, and Bhat's "no significant differences were found in perceived
effectiveness" alongside higher ratings, are exactly the kind of numbers a design team argues from. Tan et
al.'s "a tunable design variable with ethical implications" is the bridge sentence to practice.

**Missing step for a builder.** Section 3.2 shows that pace, typing-out and thinking indicators move ratings.
The model later puts "pace, warmth, persona" and "visible 'thinking'" in the "Held back" row (Table 1). **What
should I do with the stream itself?** Turn streaming off and show the reply at once? Keep a neutral progress
bar? Stream at a fixed rate? Users read a blank screen as frozen. The papers never say what a "held back"
stream looks like. The thesis is about the stream, yet the stream is the one surface the model gives no
positive instruction for. The manner arm of the proposed study (typing indicator plus slower pace) tests the
negative only. (PAPER §5.1 ¶3, Table 1; COURSE Table 1.)

### 3.4 Why animation rather than text (PAPER §3.3; COURSE Analysis ¶1–2)

The argument is "they differ on who sets the display". I find it persuasive, and as a designer I know it is
true, because I am the person who sets the display. That observation has a consequence the paper does not
draw: **the designer reading this paper works for the party with interests.** I return to this under the
action and perception moves. The `[NEEDS: confirm argument]` gap is load-bearing, because the whole selection
rule rests on it.

PAPER's "Two further arguments do less work than they first seem to" paragraph is honest. To a practitioner it
reads as the paper arguing with itself. COURSE's version ("than I first expected") is at least owned. Either way
the paragraph is useful, because it heads off the obvious "isn't this just event segmentation?" objection.

The Wolfe paragraph (PAPER §3.3 ¶3; COURSE Perception ¶1) ends "What the animation reading adds is not a
stronger perceptual effect but an agent: someone chooses where the boundaries fall and what moves." That is the
clearest one-line version of the thesis anywhere in PAPER, and it is buried at the end of §3. (My reading:
promote it.)

### 3.5 What animators know (PAPER §4; COURSE Foundations "The Stream as Animation" ¶2)

PAPER §4 is the section I enjoyed most and learned most from. The Lasseter in-betweens demonstration and the
Thomas and Calder telltale are concrete. I checked the telltale quotation against the source text: the object
"is shown in the position it will adopt if the change is committed, but with a telltale corner stretched back
to its original position" (Thomas & Calder, 2001, text layer around p. 210). It is accurate. **The telltale is
the nearest thing to a worked screen in either paper, and it sits in the source rather than the paper.** Thomas
and Calder have a figure (Fig. 13, "Previewing an alignment operation", p. 211). The paper should borrow the
idea and draw its own: the commuter's provisional umbrella order with a "telltale" back to the last committed
key.

**A factual problem in COURSE (drafted text).** COURSE Model ¶2 says the person sets the keys "as Lasseter's
(1987) animator drew the poses and left the in-betweens to others (p. 40)". Lasseter's text says the
pose-to-pose animator "makes the drawings concentrating on the poses, relates them to each other in size and
action, and then draws the inbetweens". The timing chart then "tells himself, or his assistant who will be
doing the inbetweens later, how he wanted the timing to be" (Lasseter, 1987, text layer, the pose-to-pose
passage). So Lasseter's animator draws the in-betweens himself *or* hands them to an assistant. "Left the
in-betweens to others" overstates it. PAPER gets the division of labour from Frank (2019, p. 3) instead, which
the source supports. Rewrite in Part 3.

**Lasseter's "change must come before, or after, the move" has a context the paper should use.** The
sentence is about a change of facial expression during a major body move. The danger "is not that the
expression will dominate the scene, but that it will never be seen. The change must come before, or after, the
move. A change in the middle of a major move will go unnoticed, and value intended will be lost. It must also be
staged to be obvious, though secondary" (Lasseter, 1987, text layer; the paper gives p. 42). The last sentence,
"staged to be obvious", supports the cognition move's *cue*, not only its timing. Neither paper quotes it, and it
is a gift. (Checked against the text layer this session.)

**The robot paragraph** (PAPER §4 ¶4) carries the key practitioner warning, that motion craft can raise
confidence without raising accuracy. It is strong.

**COURSE** reduces §4 to one paragraph. The course reader therefore never meets the telltale, Thomas and
Calder, Dragicevic's transfer warning or the robot evidence. Yet COURSE's "What Cuts Against the Model" relies
on Takayama. For the course this is acceptable at the length allowed. It does mean COURSE's moves rest on less
craft than PAPER's.

### 3.6 The Model: two rules (PAPER §5.1; COURSE Analysis "The Model")

**Selection rule.** I could apply it to a list of techniques. "Squash and stretch, appeal and the exaggeration
of a persona fail the rule" is the kind of concrete exclusion that helps. Give two more inclusions and two more
exclusions from current agent UIs, for example: a skeleton loader (manner, fails); a "thinking" shimmer
(manner, fails); a diff highlight on a changed ranking (decision, passes); an animated "added to cart" fly-in
(fails? passes?). That would turn the rule into something a team can argue over.

**Placement rule.** "On the decision—its sources, its commitments, its changes of rule—and not on the
system's manner: its pace, warmth or apparent thought." This is the paper's most actionable sentence. Promote
it and pair it with the title.

**Skipped step.** The selection rule needs a technique to "do the work of one of the three competencies". But
the competencies are the *person's* work, and the paper's own premise (Hunt 2026b) is that the design should
take that work into the interface. So does a technique pass when it *does* the competency for the person
(the label tells me who placed the offer) or when it *supports* the person doing it (the staging lets me work
it out)? The perception move does the former and the cognition move the latter. A designer applying the rule
to a new technique will not know which test to use. (My reading.)

### 3.7 The three moves: could I build them? (PAPER §5.2, Table 1; COURSE Model ¶2, Table 1)

Here is what I would need to build each move, and what the paper gives.

**Move 1, perception: stage the determination and label whose it is.**

- *Given:* show one offer at a time; label it as "matching the limits you set" or "placed because the retailer
  paid"; keep earlier offers on screen.
- *Missing:*
  1. **What a "determination" is in a real agent UI.** One offer? One ranking? One sentence of a streamed
     reply? A tool call? Section 7.4's study breaks a streamed *reply* at "decision units", while §5.2 stages
     *offers*. Those are different objects, and nobody says how to find decision units in a live LLM stream
     (structured output? tool-call boundaries?).
  2. **A label vocabulary.** The commuter example has two values. Real offers are mixed: the umbrella matches
     the commuter's limits *and* the retailer paid for placement *and* the operator prefers that retailer. What
     does the label say then? Is it a ranked list of reasons? Percentages? This is the first question any team
     would ask.
  3. **Where the label's truth comes from.** The operator builds the system that emits the label, and the
     paper's §7.1 notes "the labeller is often the interested party". The library's `wadi2026whom` card shows
     how deep this goes. AI shopping agents discount "Sponsored" listings very differently depending on who the
     system prompt names as employer. Gemini's sponsorship penalty was 50.2 points when employed by a traveler
     and 29.2 points when employed by a platform (card, Study 1). Whether the label "placed because the retailer
     paid" is even computable depends on the operator's prompt, which the user cannot see. A designer needs to
     know what has to be logged and exposed for the label to be true.
  4. **The idempotence logic gap.** "Asked again, the agent returns the same offer with the same mark, or a
     different offer with a different mark, and either way the commuter knows which seat changed." There is a
     third case: a *different* offer with the *same* mark. The rule did not change, the retailer did not pay
     differently and the commuter changed nothing, yet the output differs, because the model samples. The
     paper's list of sources (counterpart, rule, own input) leaves out the model's own variability. In that
     case the commuter cannot tell "which seat changed" because none did. The move needs a fourth label value
     ("varies on regeneration") or an argument for why sampling noise does not matter. (My reading; PAPER §5.2
     ¶1.)
- *Prior art the move should cite:* Amershi et al. (2019) G11, "Make clear why the system did what it did"
  (card, locus 16), and the sponsored-content disclosure literature (see Part 2). The move differs from G11 in
  a way the paper never states: it names *whose interest*, not *why the model*. That is a real distinction and
  should be said in one sentence.

**Move 2, action: the person sets the keys.**

- *Given:* keys are commitments such as "under thirty dollars, before nine"; generated content between keys is
  provisional until commit; the person can add a key; the key's note travels to the retailer.
- *Missing:*
  1. **What a key looks like.** Typed in natural language and extracted by the agent? Chips I edit? A form? If
     the agent extracts the keys, the agent (the operator's system) has just "drawn" the key, and the person
     is back to only seeing extremes.
  2. **What "provisional" looks like.** Greyed? A telltale? A countdown? Pinhanez's credit-card anticipation
     ("one more chance for the user to change her mind", verified in the text layer) is a concrete precedent.
     Show it on the commuter screen.
  3. **A practical flaw: the key's note can hurt the commuter.** In PAPER §5.2 ¶2, "the commuter's 'before
     nine' reaches the retailer with the order". In COURSE the key is "under thirty dollars, before nine". If
     "under thirty dollars" travels to the retailer, the commuter has just told the seller their maximum price.
     Any pricing team would use that. The intent-specification competency says the person fixes what they mean
     "so that those one is coordinated with can trace a result back to it". The paper never asks which keys the
     person should *not* send. That is a serious gap for anyone building it: the move needs a split between
     keys kept private to the agent and notes shared with the counterpart. (My reading. Farmer & Harding's
     card concerns the seller's AI agent and willingness to pay, a related but different setting, and does not
     settle this.)
  4. **Granularity of commit.** One commit for the whole order, or per key? Wheeler et al. (2026), carded and
     uncited, report respondents asking "ask for my approval before confirming any appointment" (card,
     hand-check), so a commit point is something users ask for. Its hand-check also notes "only 8.8% of coded
     answers ask to keep approval". That is a warning that users may not want to set keys at all.
- *COURSE vs PAPER inconsistency.* COURSE's Table 1 row 2 says "commitments may follow a first provisional
  output" and drops "the key's note travels to the counterpart". Yet COURSE's Table 2 keeps **P3b, "The
  counterpart can trace a result to the person's intent"**. COURSE therefore tests a design element its own
  model does not contain. Either add the travelling note to COURSE's model paragraph and table or drop P3b from
  COURSE.

**Move 3, cognition: change the rule between moves.**

- *Given:* cue a change before it lands, show what changed on a case where old and new differ, and land it
  between decisions.
- *Missing:*
  1. **How the interface knows a rule changed.** For the agent's UI to cue a change, the operator's backend
     has to emit a change event: a new ranking weight, a new system prompt, a model upgrade. Most rule changes
     in practice are model releases nobody announces. The `wadi2026whom` card shows exactly that: across three
     successive Gemini Flash releases the employer-by-sponsorship interaction grew from β = 0.975 to 1.124 to
     5.243. That is a silent rule change, made by a release rather than a decision, and it is the best example
     the cognition move could have. Neither paper uses it.
  2. **What "between decisions" means in time.** Between purchases? Between sessions? If the commuter leaves
     a cart open for two days, is that "inside" a decision?
  3. **What the cue looks like.** "An explicit statement that shows what changed on a case where old and new
     differ": that is a before/after diff on a sample offer. Draw it.
  4. **The commuter example appears only in PAPER.** COURSE's cognition move (Model ¶2) has no commuter
     instance, so the case does not run through COURSE's third move.
- *Prior art the move must meet:* Amershi et al. (2019), G14, "Update and adapt cautiously. Limit disruptive
  changes when updating and adapting the AI system's behaviors", and G18, "Notify users about changes. Inform
  the user when the AI system adds or updates its capabilities" (card, loci 23a–23b). The card's own guidance
  is that "P4 should not present the idea of telling users that the system has changed as new … What P4 adds is
  a test, and timing between decisions." Neither paper cites Amershi. A practitioner reviewer will raise G18
  within a minute of reading §5.2 ¶3. (Note: the card's Hand-check names "G17 'Limit disruptive changes …'"
  while its locus 23a assigns that wording to G14. Check Table 1 of the source before citing a number.)
- *HF prior art with evidence against a bare cue:* the mode-awareness literature. The carded and uncited
  Mumaw, Sarter and Wickens study found that pilots "'fail' to verify mode changes on the FMA in 30-60% of
  cases, calling into question the effectiveness of the green-box cue", and "even when pilots do fixate the mode
  annunciation, they often fail to understand the implications" (card, loci 30–31). When the annunciation was
  changed silently, "in only 1 of the 32 total cases did a pilot notice" (locus 25). This is the strongest
  existing evidence on P4a, and it bears on the claim directly: a cue that announces a mode change is often not
  looked at and, when looked at, not understood. It strengthens the paper's "show what changed on a case where
  old and new differ" clause, because that clause is about implications, which is what the pilots missed. It
  also means P4a's "Support" cell should cite this rather than only Parasuraman & Manzey's prompts to verify.
  The `riggs2016development` card adds a detection result for an advance timing cue: hit rate 66% with no
  countermeasure against 81% with attention guidance. The hand-check says to cite it only for "the detection
  half under a non-diagnostic timing cue".

**Table 1 as a build spec.** Table 1 is the most useful object in either paper for me, and it is still a
taxonomy, not a spec. To build from it I would want one more row, **"On the commuter's screen"**, with one
concrete line per column: "Umbrella, $24, 'Placed: retailer paid for top spot; also fits your limit'"; "Keys:
≤ $30 · delivered by 9:00 [private] / 'deliver by 9' [sent to retailer]; draft order greyed until Confirm";
"Before your next order: 'Ranking now favours partner retailers. Example: yesterday's #1 is now #3.'" The
values are my illustration, not claims about any source.

### 3.8 Propositions (PAPER §6; COURSE Table 2)

From a practitioner's chair, the propositions are the part of the paper I would hand to a research partner.
Splitting P2–P5 so that each can fail alone is good practice. Three problems:

1. **The premise and the measure disagree.** DXD's premise is that "the finish line is still being worked
   out" (Intro ¶4, Roger). Yet P1, P3a and several others measure "decision quality against a criterion set in
   advance". If the commuter's goal forms during the interaction, what is the criterion? Was the umbrella the
   "right" decision? This is the question any team trying to A/B test DXD would hit first. The papers need one
   sentence on how decision quality is scored when the goal forms: against the person's goal as stated at the
   end? Against an expert's judgment of fit to the final goal? (My reading.)
2. **P2a bundles two predictions with one fail condition.** "A label disclosing whose instruction or interest
   placed an item improves attribution and decisions more than a bare seat label or an explanation of the model;
   a false label is believed." The fail condition covers only the first half. The second half ("a false label
   is believed") is a prediction that the move can be turned into a weapon, and it deserves its own number and
   fail condition. A designer would read it as the most important warning in the list.
3. **P3b depends on the counterpart wanting the intent.** "The counterpart can trace a result to the person's
   intent." In a market, the retailer's use of that intent may be against the person (see the
   reservation-price flaw above). P3b should say what the counterpart does with the traced intent, or it
   measures something no one would design for.

P6, "gains are larger when the intermediary binds a counterpart", is the proposition the whole paper exists for,
and every piece of evidence is dyadic (PAPER §7.1 ¶4 says so). That is honest, and it is also the point where
a practitioner asks why the first test is dyadic too (next section).

### 3.9 First test (PAPER §7.4; COURSE Connection to Research Agenda ¶3)

**The commuter does not appear in the study.** The test is "Participants supervise a streamed AI response with
planted errors". There is no shopping, no counterpart, no operator and no rule change. It tests a version of
the perception move (staging by breaks) and the manner hold-back (P5a). It tests nothing of the action move or
the cognition move, and nothing triadic. As a reader I had followed the commuter for the whole paper and
expected the study to put him in the lab. It would help to say, in one sentence, why the first test is the
dyadic staging test and what the triadic test would be: a simulated shopping agent with a sponsored offer, a
labelled vs unlabelled arm and a mid-session ranking change. That would let the commuter run through to the
end.

**The manner arm confounds two things.** The arm has "a typing indicator and slower pace". If it moves
ratings, which of the two did it? Tan et al. varied latency alone and Bhat varied typing-out alone, so the
literature the paper cites separates them. Either split them or say why they are bundled.

**"Decision units" in a generic reply.** What is a decision unit in a streamed answer with planted errors?
The planted errors are presumably the decisions (accept or catch). Then the "decision-unit breaks" fall exactly
where the errors are, and H2 (more error detection with decision-unit breaks) may be a cueing effect: the
break says "look here". The proposal's own fail condition ("If arbitrary breaks yield similar improvements…")
does not catch this, because arbitrary breaks will not point at the errors. A control with breaks at
decision units that contain *no* planted error would. (My reading.)

### 3.10 Discussion, limits, conclusion (PAPER §7.1–7.5, §8; COURSE "What Cuts Against", Conclusion)

"What Cuts Against the Model" is the section that would most raise my trust as a practitioner. Pak et al.'s
polite-AI result, where the polite version was "modestly" *more* sensitive to hallucinations, is exactly the
evidence that keeps a design team honest about "never add warmth".

**The incentive problem is stated and then dropped.** COURSE Implications ¶4: "the party best placed to label
has a reason not to" (Schilke & Reimann). PAPER §7.1 ¶3: "the accountability for that accuracy lies with the
operator." For the person who would build this, that is the whole question. I work for the operator. Why would
my product lead ship "placed because the retailer paid"? The papers' answer is implicit (honest labels serve
the user). A practitioner needs at least one of three things: a business case, a regulatory driver, or the
admission that DXD is a design ethic and adoption depends on someone other than the operator. Name which one.
(Sponsored-content disclosure rules are the obvious external driver; see Part 2, unverified for the legal
specifics.)

**Conclusion.** PAPER and COURSE share the same first paragraph, and it is good. It brings the commuter back
and states the three moves in one sentence each: "stage one determination at a time and say whose it is, let
the person set the keys, and change the rule between moves." That sentence, together with the title, *is* the
practitioner's thesis. If it appeared in §1 the paper would be easy to follow from the start.

---

## 4. Part 2: research gaps (missing literatures and sources)

Each item says what it would change. "Carded" means a hand-checked card in `library/cards/` that I read in
this task. Outside works are labelled *verified* only where I found a Crossref record in this task.

1. **Human-AI interaction guidelines.** Amershi et al. (2019), *carded, full text, hand-checked*
   (`amershi2019guidelines`). **Changes:** the cognition move's novelty narrows to timing and testing, as the
   card itself says. The perception move must say how "whose interest" differs from G11's "why". The card also
   offers P7 a non-straw "principles list" arm. This is the most damaging omission for a practitioner audience,
   because these guidelines are what practitioners already use.
2. **Mode awareness and automation surprises (core HF/E for TIES).** Mumaw et al. (2001), *carded, full
   text* (`mumaw2001analysis`), and Sarter and Woods (1995), "How in the world did we ever get into that mode?
   Mode error and awareness in supervisory control", *Human Factors* (*verified*: Crossref record,
   doi:10.1518/001872095779049516; not read). **Changes:** the cognition move is the agent version of an
   uncommanded mode transition, and TIES referees will know this literature. The FMA data argue that an
   announcement alone is often not seen and, when seen, not understood. That strengthens the "show what changed
   on a case" clause and moves P4a's support from "contrast" to "cuts against a bare cue".
3. **Change detection countermeasures.** Riggs and Sarter (2016), *carded* (`riggs2016development`).
   Simons and Rensink (2005), "Change blindness: past, present, and future", *Trends in Cognitive Sciences*,
   9(1), 16–20 (*verified*: Crossref, doi:10.1016/j.tics.2004.11.006; not read). **Changes:** Lasseter's
   "a change in the middle of a major move will go unnoticed" is an animator's statement of change blindness.
   Citing the perception literature on it would give P4b a real mechanism and probably evidence, where it now
   rests on a craft maxim and an analogy.
4. **Sponsored-content and native-advertising disclosure.** Eisend et al. (2020), *carded, full text*
   (`eisend2020meta`): its hand-check reports that a disclosure label raises recognition (r = .255, k = 50) and
   understanding of intent (r = .257, k = 63) and lowers credibility (r = −.132). Wojdynski and Evans,
   "Going native: Effects of disclosure position and language on the recognition and evaluation of online native
   advertising", *Journal of Advertising*, 45(2), 157–168 (*verified*: Crossref,
   doi:10.1080/00913367.2015.1115380; findings not read, *unverified — check*). **Changes:** the label "placed
   because the retailer paid" *is* a sponsored-content disclosure. This literature has pooled evidence that P2a
   currently marks "narrowed". It also has evidence on label position and wording, exactly what a designer needs
   in order to build the label, and the credibility cost matches the Schilke & Reimann point.
5. **Agentic commerce and sponsorship bias inside the agent.** Wadi and Ma (2026), *carded, full text*
   (`wadi2026whom`), and the other F10/F16 cards (`balaskas2026when`, `wheeler2026what`, `kim2026discoverllm`).
   **Changes:** this is the commuter's exact situation, and it is the only library evidence that is not dyadic
   in the paper's sense (agent between shopper and advertiser). It gives the cognition move its best example
   (rule drift across releases). It also gives the perception move its hardest problem: the agent reads the
   sponsorship label before the person does, so the operator's prompt decides the weighting. It would let P6
   cite something other than "untested". The hand-check on Wadi asks for "a 42% cut in the penalty, not
   'roughly half'", so quote it exactly.
6. **Mixed-initiative interfaces.** Horvitz (1999), *carded, metadata only* (`horvitz1999principles`; not read).
   **Changes:** the action move's commit/cancel and "provisional until commit" sit squarely in this tradition.
   Cite it only after reading it.
7. **Practitioner motion guidance (unverified — check).** Platform motion guidelines (Material Design
   "motion", Apple Human Interface Guidelines) are what designers will hold the selection rule against. They
   are not scholarly sources and I did not check them. **Changes:** one sentence placing the selection rule
   against "motion should be informative/functional" guidance would answer the practitioner's "isn't this what
   we already do?"
8. **Dark patterns.** Roger's intro names dark patterns. The scholarly literature (for example Gray et al.,
   2018, CHI, "The dark (patterns) side of UX design"; *unverified — check*: my Crossref query failed) would
   anchor the "manner" hold-back as a counter-dark-pattern ethic. **Changes:** the placement rule would sit
   inside a literature practitioners know.

---

## 5. Part 3: the prose (drafted passages only)

### 5.1 Which drafted passages read as machine-written or uniform

- **The "X without Y" drumbeat.** By my reading, PAPER uses the "raises A without raising B" construction four
  times: "move ratings without moving behavior" (§3.3), "raise confidence without raising accuracy" (§4),
  "raises ratings and reliance without raising discrimination" (P5a), "move attention without moving trust"
  (§7.1). COURSE does the same four times. Each is true, but repeated, they become a cadence. Keep one per
  section.
- **Paragraphs ending on epigrams.** "The dissociation is a bet." "The rule does not make the craft safe."
  "The model adds the counterpart." "The event is the right unit for design whichever reading one takes."
  "Reading research has no seat for the party who sets the timing; animation is defined by it." Five sections
  close on a quotable line, and it reads as a pattern.
- **Self-narration.** "Two further arguments do less work than they first seem to." "Four bodies of evidence
  cut against the model, and each changes a claim." "A paper that tells designers to animate better has to
  answer them; selection and placement are the answer offered here." "The model offers no proof that these
  moves help; it offers propositions that say how to find out." These describe the paper's own care, which the
  repo's style rules ask to cut.
- **Abstract nouns doing the work of people.** "every input is evidence that two parties read"; "withholds a
  private act"; "the third seat"; "which seat changed". "Seat" is never defined, and it carries a lot.
- **Uniform paragraph shape in §5.2.** Each move opens with a bold imperative, gives the craft source, gives
  the commuter case, then gives a caveat with a citation. The repetition helps scanning. It also makes the three
  paragraphs read as generated from one template. A drawn figure would break that.

### 5.2 Which unmarked (Roger's own) passages read most alive

Not for rewording, just to say what works so it is kept:

- "Suppose it is pouring outside and a commuter needs to figure out how to get to work dry. They might start
  out searching for raincoats, talk through the commute with an agent, and realize halfway through that an
  umbrella is what they actually need." This is the best paragraph in either paper. It is concrete, timed and
  human.
- "Decision Experience Design (DXD) is the practice of building interfaces that help a user figure out what
  decision to make when the finish line is still being worked out." It is a definition a designer can repeat.
- "First, the user is a human being: biological, cognitive, and emotional." It is short, and it lands.
- "recognizing that when we engage large language models, we are engaging animations." It is the provocation
  that makes a designer keep reading.
- Roger's own words quoted from Hunt (2026c): "I can tell you everything about the algorithm and you would not
  be any better off, while people who know nothing about it successfully navigate it."

The contrast between these and the drafted body is the strongest signal in the manuscript. Roger's sentences
are about a person in the rain, and the drafted ones are about determinations, seats and competencies.

### 5.3 Exact rewrites, drafted text only, ranked by value to a reader

1. **PAPER abstract, sentence 2.**
   - Original: "Such an intermediary is opaque, co-optive and triadic: it hides the rule that produces its
     determinations, it turns every input into evidence that two parties read, and it serves an operator who
     changes the rule for reasons of its own."
   - Rewrite: "Such an intermediary is opaque, co-optive and triadic: it hides the rule it uses to rank and
     choose, it lets a second party read everything the person enters, and it works for an operator who can
     change that rule for reasons of its own."
2. **PAPER abstract, sentence 4.**
   - Original: "A streamed reply can be read as text in need of reading aids, but reading research and
     attention research do not separate the two readings; what separates them is that the pace, order and
     staging of the reply are frames set by a party with interests."
   - Rewrite: "A streamed reply can be treated as text that needs reading aids or as animation. Reading and
     attention research fit both. What decides between them is that someone with interests of their own sets
     the reply's pace, order and staging."
3. **PAPER §2 ¶3 (co-optive).**
   - Original: "The co-optive setting withholds a private act."
   - Rewrite: "In a co-optive setting nothing the person enters is private: the platform and the counterpart
     both read it."
4. **PAPER §2 ¶3 (idempotent).**
   - Original: "**idempotent interpretation**—reaching, from an output that looks the same whatever produced
     it, a reading of which party produced it (the counterpart, the rule or one's own input) that a second look,
     or a regenerated reply, would not change."
   - Rewrite: "**idempotent interpretation**—working out which party produced an output (the counterpart, the
     rule or one's own input), when the output looks the same whatever produced it, and reaching the same answer
     on a second look or a regenerated reply."
5. **PAPER §5.2 ¶1 (the label and idempotence; also fixes the logic gap in 3.7).**
   - Original: "The label says who moved and leaves the model unexplained, which is what makes the reading
     idempotent: asked again, the agent returns the same offer with the same mark, or a different offer with a
     different mark, and either way the commuter knows which seat changed."
   - Rewrite: "The label names who put the offer there and does not explain the model. If the commuter asks
     again and gets a different offer, the label shows whether the commuter's limits, the retailer's payment or
     the operator's rule put it there [NEEDS: what the label says when none of them changed and the model simply
     sampled a different reply]."
6. **COURSE Model ¶2 (factual fix, Lasseter).**
   - Original: "as Lasseter's (1987) animator drew the poses and left the in-betweens to others (p. 40)."
   - Rewrite: "as Lasseter's (1987) animator drew the poses first and then the in-betweens, or left a timing
     chart for an assistant to draw them (p. 40)."
7. **PAPER §5.2 ¶2 (seats).**
   - Original: "so the animator is a seat several parties fill: the operator, the retailers whose offers and
     payments shape what the agent says, and the commuter all animate the agent."
   - Rewrite: "so several parties animate the agent: the operator, the retailers whose offers and payments
     shape what it says, and the commuter."
8. **PAPER §2 ¶3 (opening).**
   - Original: "Each condition withholds something, and each competency names the work the person does in its
     place."
   - Rewrite: "Each condition takes something away from the person, and each competency is the work the person
     does to make up for it."
9. **PAPER Relevance statement, sentence 1.**
   - Original: "The paper brings a body of craft knowledge—the animator's methods for making a viewer understand
     a change—into human factors theory through an account of the receiver, as May, Dean and Barnard (2003)
     argued such transfer requires."
   - Rewrite: "The paper brings the animator's methods for making a viewer understand a change into human
     factors theory. May, Dean and Barnard (2003) argued that such a transfer needs an account of the person
     receiving the display, and the paper supplies one."
10. **PAPER §5.1 ¶3 (self-narration).**
    - Original: "A paper that tells designers to animate better has to answer them; selection and placement are
      the answer offered here."
    - Rewrite: "Selection and placement are this paper's answer to that warning."
11. **PAPER §3.3 ¶2 / COURSE Analysis ¶2 (self-narration).**
    - Original (PAPER): "Two further arguments do less work than they first seem to."
    - Rewrite: "Two other arguments for the animation reading are weaker."
12. **PAPER §7.1 ¶2 / COURSE "What Cuts" ¶2 (epigram).**
    - Original: "The dissociation is a bet." (COURSE: "The dissociation is a bet, not a finding.")
    - Rewrite: "That manner moves ratings but not discrimination is not yet shown."
13. **COURSE Conclusion (self-narration).**
    - Original: "The model offers no proof that these moves help; it offers propositions that say how to find
      out."
    - Rewrite: "No study yet shows that these moves help; Table 2 says what would show it."
14. **PAPER §7.1 ¶1 / COURSE "What Cuts" ¶1 (narration).**
    - Original: "Four bodies of evidence cut against the model, and each changes a claim."
    - Rewrite: "Four sets of findings cut against the model."
15. **COURSE spelling.** COURSE Analysis ¶1, "without moving behaviour": American spelling is the paper's
    register, so use "behavior" (PAPER already has it).

I left the `[NEEDS]` sentence in §3.3 ("Reading research has no seat for the party who sets the timing;
animation is defined by it.") alone. It is the thesis's hinge, and only Roger should write it.

---

## 6. Findings ranked, most damaging first

1. **No worked screen; the moves cannot be built from the text.** Both versions, §5.2 / "The Model", Table 1.
   "stage each determination; label whose instruction or interest produced it; keep earlier ones on screen".
   It never says what a determination is in a live stream, what the label says for mixed reasons, what a key or
   a provisional state looks like, or how the UI learns of a rule change. Fix: one figure of three or four key
   frames of the commuter's agent, plus a Table 1 row "On the commuter's screen".
2. **"Animation" means two things, and the delivered moves are not motion.** PAPER §1 ¶8, §5.2 ¶3 ("takes
   anticipation's function, not its form as motion"). The thesis sentence promises an animation answer and the
   model delivers labels, commits and notices. Fix: Roger's thesis sentence should say that the animation frame
   is a way of asking who sets the frames and where changes land. PAPER §3.3 ¶3 already has the line: "What the
   animation reading adds is not a stronger perceptual effect but an agent".
3. **Amershi et al. (2019) G14/G18 uncited, and carded.** PAPER §5.2 ¶3; COURSE Model ¶2. "cue the rule
   change". A practitioner or HCI referee will say this already exists. The card states what P4 adds (timing,
   a test). Cite and narrow.
4. **The mode-awareness literature is missing, and its evidence cuts against a bare cue.** PAPER P4a
   "*Support:* contrast; … none announced a change of rule". Mumaw et al. (carded) studied exactly an
   announcement of an automation mode change. Pilots failed to verify in 30–60% of cases, and when they looked
   they often missed the implications. Cite; it supports "show what changed on a case".
5. **The key's note can leak the commuter's reservation price.** PAPER §5.2 ¶2, "the key's note travels
   with the commitment"; COURSE keys "under thirty dollars, before nine". The model needs private keys versus
   shared notes. P3b needs to say what the counterpart does with the traced intent.
6. **The idempotence claim ignores sampling variability.** PAPER §5.2 ¶1, "either way the commuter knows which
   seat changed". A different offer with the same mark has no seat to blame. Engineers will also read
   "idempotent" as a regenerate-determinism requirement.
7. **The commuter case switches scenario mid-introduction and leaves before the study.** PAPER/COURSE Intro
   ¶2–3 (the advising agent plus retail site becomes a buying agent); §7.4 / Agenda ¶3 (no commuter, no
   counterpart, no rule change). The triad's members are never drawn. Fix: one switch sentence, a four-party
   figure, and one sentence on what the triadic test would be.
8. **Propositions measure against a fixed criterion while DXD's premise is a moving goal.** PAPER §6 P1, P3a;
   COURSE Table 2. Say how decision quality is scored when the goal forms.
9. **COURSE tests what its model omits (P3b).** COURSE Table 1 row 2 has no travelling note, but Table 2 keeps
   P3b. Reconcile.
10. **No positive instruction for the stream itself.** Table 1, "Held back: pace, warmth, persona … visible
    'thinking'". What should a held-back stream look like?
11. **The incentive problem is named and dropped.** COURSE Implications ¶4; PAPER §7.1 ¶3. The designer works
    for the labeller. Say who makes the operator adopt the moves.
12. **Study design: decision-unit breaks may cue the planted errors; the manner arm bundles typing and pace.**
    PAPER §7.4; COURSE Agenda ¶3. Add a no-error decision-unit control, and split or justify the manner arm.
13. **P2a bundles "a false label is believed" with no fail condition of its own.** PAPER §6 P2a; COURSE
    Table 2. Number it separately.
14. **Lasseter misdescribed in COURSE.** COURSE Model ¶2, "left the in-betweens to others (p. 40)". The source
    says the animator "then draws the inbetweens", with an assistant as one option. Rewrite 6 above.
15. **Uncited library evidence for the commuter's own setting.** `wadi2026whom`, `eisend2020meta`,
    `wheeler2026what`. These are carded, hand-checked and on point for P2a, P4 and P6.
16. **Prose drumbeat and self-narration in drafted text.** See 5.1. MINOR, but it is where the draft reads
    machine-made.

---

## 7. Closing

**Biggest genuine strength.** The **placement rule** together with the evidence behind it: put the craft on
the decision, keep it off the system's manner. This is a rule a design team can apply tomorrow, and the paper
backs it with the right findings (Bhat; Tan et al.; García García et al.; Pak et al. as the honest
counter-case). Together with Roger's commuter, who is the most human thing in either paper, it gives a
practitioner something to argue about and something to build.

**The one thing only the author can supply.** **The commuter's screen.** Roger designs and studies these
interfaces, and only he can say what the agent actually shows at the moment the umbrella offer appears, what
the commuter taps, and what the "ranking is about to change" notice looks like. No reviewer or drafting model
should draw it for him, because the drawing *is* the claim. A sketch of three or four key frames in his hand
would do more for both papers than any further paragraph. Fittingly, it would be a storyboard.
