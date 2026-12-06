# R6 — Hostile "Reviewer 2": the central claim under attack

Reviewer R6, panel of 2026-12-04. Lens: the paper's central claim, that deciding through an AI intermediary is
"predominantly an animation problem rather than a text problem", is unfalsifiable, a metaphor dressed as theory, or
a relabelling of interface-design and disclosure advice. Files read in full: `COURSE_v2.md`, `PAPER_v2.md`,
`SKELETON_v2.md`, `CHANGES_v2.md`, `BRIEF.md`. Every claim below about what a source says comes from its card in
`library/cards/` or its text layer in `~/iit-playground/dxd_animation_local/pdfs/`, read in this task, with the
locator given. My own inferences are marked "(my reading)". Literature not in the library is marked *verified*
only where I found a Crossref record in this task.

Checks I ran rather than asserted:
- Every quotation in both drafts was matched against all 246 text layers (whitespace, quote marks and ligatures
  folded; script in the scratchpad, `r6/qcheck.py`). All quotations from held sources were found. The misses are
  Roger's own unpublished texts (Hunt 2026b–d, the proposal) and five quotations whose trailing comma, soft hyphen or line break
  defeated the match; I found each of those by hand (Tan et al., `tan2026impact.txt` lines 83–84 and 704; McLaren,
  `joubertlaurencin2014andre.readorder.txt` line 348; Lasseter, `lasseter1987principles.readorder.txt` line 384;
  Pinhanez, `pinhanez2017design.txt` line 262).
  I located the proposal quotations in `../phd1750_spaces_in_stream/paper/outline.md` (lines 15, 85, 87, 102, 110)
  and the Hunt (2026b) quotation in
  `~/iit-playground/pyphi-experiments/submissions/decision_experience_design/published/2026-09-30_decision-experience-design.md`
  (line 142).
- The reference counts and word counts below were computed, not estimated.

---

## 1. Verdict

**PAPER_v2 (TIES): reject in its present form, with resubmission invited. COURSE_v2: major revision.**

**The single most important fix:** the thesis as now argued rests on one sentence, "Reading research has no seat
for the party who sets the timing; animation is defined by it" (PAPER §3.3; COURSE, "Why Animation Rather Than
Text"). Both halves of that sentence are false on the paper's own library. The reading paper the drafts cite,
Schotter, Tran and Rayner (2014), is built around display-paced reading by a commercial app and names "control over
the sequence and duration of word processing" as "the most important variable that supports reading" (p. 1218).
The paper's own §7.3 says a film's animator "is many hands … not a third party with interests". Replace the
"who sets the timing" argument with a claim that predicts something the text reading does not, and add a text-aid
arm to the proposed study so that the two readings can be told apart. Until then, "predominantly an animation
problem" is a framing preference with no observation that could refute it.

---

## 2. Step 0: register and bar

**Register.** COURSE_v2 is an APA 7 student paper in the six required sections, a dissertation-framework paper
with a proposed study, written in plain first person for the author's own acts. PAPER_v2 is a TIES theoretical
article with propositions and fail conditions. Both are claim-first and plain. Almost all of the argument is in
`[DRAFTED]` text, so almost all of it is open to criticism; Roger's own sentences (the raincoat and commuter
paragraphs, "Three baseline conditions", the DXD definition) are criticised here for fact and logic only.

**Bar.** I hold both to the standard of a hostile TIES referee who knows human factors (mode awareness, automation
bias, change detection) and HCI (human–AI guidelines, interface animation), and who asks of every claim: what
observation would show it false? On prose I apply the house passes only where the wording hides a reasoning
problem. My replacements are no more nominalised or agentless than the text they replace.

---

## 3. Part 1: theoretical rigour and argument structure

I take the five attacks the brief names first, because they decide the verdict, and then walk the sections of
both versions. For each attack I say whether it survives the papers as written and what fix would answer it.

### Attack 1. "Animation rather than text" reduces to "who sets the timing", and that does not separate the two

**The claim, after the author's own concessions.** PAPER §3.3 concedes that event segmentation "holds in both
readings" (Zacks et al., 2007, p. 282), that the regression argument "is an analogy", and, with Wolfe (2021), that
"what the animation reading adds is not a stronger perceptual effect but an agent". The abstract states what is
left: "reading research and attention research do not separate the two readings; what separates them is that the
pace, order and staging of the reply are frames set by a party with interests." Everything rests on that.

**It fails four ways.**

*(a) Reading research has exactly this seat, and the paper's own reading source occupies it.* Schotter, Tran and
Rayner (2014) open on rapid serial visual presentation, "in which words are presented briefly one at a time and
sequentially" (Abstract, p. 1218), and on Spritz, an app whose developers claimed on their blog that "every saccade
has a penalty in both time and comprehension" (p. 1218, quoting Maurer & Locke, 2014). Their thesis is that
"control over the sequence and duration of word processing is the most important variable that supports reading"
(p. 1218; card `schotter2014dont`, locus 3), and they cite Masson (1983) for comprehension under display-paced
reading (Discussion, p. 1224). So reading research names who controls the timing as its most important variable,
and it has studied a commercial party taking that control away from readers. The card's hand-check warns that the
source may not be cited for timing because the trailing mask was reader-triggered. That limits what Schotter et al.
*show*. It does not change what they *frame*, and the frame is the problem for §3.3. *Masson (1983), "Conceptual
processing of text during skimming and rapid sequential reading", Memory & Cognition, doi 10.3758/bf03196973:
verified.* *Rubin and Turano (1992), "Reading without saccadic eye movements", Vision Research, doi
10.1016/0042-6989(92)90032-e: verified* (a display-paced reading literature the paper never mentions).

*(b) The paper's own definition of animation does not contain an interested party.* PAPER §7.3: "Its 'animator' is
many hands (Frank, 2019), not a third party with interests, so the triad belongs to the interface, not to the
cartoon." COURSE repeats it. If the interested party belongs to the interface and not to animation, then
"animation is defined by it" (§3.3) contradicts §7.3. The interface-animation literature in the library agrees with
§7.3: Chevalier et al. (2016) adopt Betrancourt and Tversky's definition, in which "the sequence of frames is
determined either by the designer or the user" (card `chevalier2016animations`, locus 2, PDF p. 2). On that
definition, who sets the frames is a variable within animation, not what defines it, and a user-paced reveal is
still animation (my reading).

*(c) "A party with interests sets the presentation" is the founding claim of choice architecture, not of
animation.* Roger's own introduction cites Johnson et al. (2012) for "how options are presented systematically
shapes what people decide", and Weinmann et al. (2016) for digital nudging. A retailer's static product page, a
sponsored search result and a dark pattern are all text or layout set by an interested party. The drafted contrast
gives the text reading "a neutral typographer" (§3.3). That is a straw figure: no one in the nudging or dark-pattern
literature thinks typography is neutral. *Mathur et al. (2019), "Dark patterns at scale", PACM HCI, doi
10.1145/3359183: verified.* What "who sets the timing" picks out is *interested presentation*, which both readings
can contain (my reading).

*(d) The evidence offered for "a party with interests" shows researchers, not operators, setting the frames.* Bhat
(2025), Tan et al. (2026) and García García et al. (2021) are lab manipulations. Tan et al. varied time to first
token (2, 9 or 20 s) and held the stream itself at 25 tokens per second in every condition (card `tan2026impact`,
§3.1.2, p. 4), so their result is about a wait, not about "the pace, order and staging" of the reply. No cited study
varies order or staging of reply content at all. The one source on how products set the reveal, Wu and Masson
(2026), calls it "a happy accident resulting from the underlying technology" — evidence *against* an interested
choice, which §3.2 answers only with "Yet the frames are already being tuned, and for how the system seems". No
card shows an operator tuning the stream for its interests (my search of the cards cited for §3.2). The nearest
evidence of an operator's interest entering an agent's output is Wadi and Ma (2026; card `wadi2026whom`): a
system-prompt phrase naming the platform as employer cut a model's discount on sponsored listings from 50.2 to
29.2 points. It concerns ranking, not timing, and it is not cited.

**Does the attack survive?** Yes, in full. As written the argument for the thesis is refuted by a source the paper
cites and contradicted by a section of the paper. The `[NEEDS]` on the thesis is therefore worse than the
known-items list suggests: Roger is asked to confirm an argument that does not hold, not merely to reword it.

**What would answer it.** Three options, in order of strength.
1. *Make "animation" a claim about the unit and the timing of design, and test it against a text remedy.* For
   example: in a reply set by an interested party, interventions that the person controls in time (when a
   determination is shown, when a change lands) improve decisions more than typographic or structural reading aids
   applied to the same content. That is refutable, and the proposed study can carry it if it gains a text-aid arm
   (see Attack 6).
2. *Drop "predominantly" and claim a frame.* "Read as animation, the stream brings a craft that the text reading
   lacks: methods for placing change in time." That is defensible but much smaller.
3. *Make the interested party the thesis and animation the toolkit.* Then the paper's distinctive claim is the
   triad (P6), and it should be tested first, as `CRITIC_3.md` (lines 384–390) already advised.

### Attack 2. The competencies do not select the techniques; the mapping was fitted

**The claim.** "The animation reading gives a designer a craft, and algorithmacy says which parts of it to use"
(PAPER §5.1). The selection rule admits a technique only if at home it "does work the viewer would otherwise do"
and in the interface "does the work of one of the three competencies".

**Evidence that the mapping came first and the rule after (my reading throughout).**

- *A perfect three-by-three-by-three.* Three settings yield three withholdings, three competencies, three craft
  methods, three moves and, in COURSE, the three course headings (Table 1 is "by course heading"). Why opacity is a
  *perception* problem and triadicity a *cognition* problem is never argued; the columns are the course syllabus.
  A rule that selects would be expected to admit some techniques to two rows, or none to one.
- *The rule is applied to six of Lasseter's eleven principles.* Lasseter numbers eleven (card
  `lasseter1987principles`, p. 36). The paper admits staging, pose-to-pose and anticipation and rejects squash and
  stretch, appeal and exaggeration of a persona. Timing, follow-through and overlapping action, slow in and slow
  out, arcs, secondary action and straight-ahead action are never put through the rule. Slow in and slow out is the
  hard case: at home it helps a viewer track an object (Dragicevic et al., 2011, whom the paper cites), so it passes
  the first clause; whether it "does the work of" idempotent interpretation is undecidable from the rule as
  stated. A rule that cannot sort its own source list does not select.
- *The cognition row borrows from a principle it never selects.* Table 1 gives the row's "craft at home" as
  "anticipation; change before or after the move". "The change must come before, or after, the move" is from
  Lasseter's §2.10, *secondary action*, about a facial change during a body move (card loci 16–17, p. 42), not from
  anticipation. The row joins two principles because together they give the move the author wanted.
- *The placement rule's line between "decision" and "manner" is drawn by outcome.* García García et al. (2021)
  animated text passing word by word from input to output, with no persona. Their card notes that this animation
  "could as well be filed under row 1, whose craft is one idea at a time and 'making the passage from one state to
  the next visible'" (card `garciagarcia2018seeing`, p5 bullet). The paper files it under manner because it raised
  ratings without improving output. If a technique counts as manner when it inflates ratings and as decision craft
  when it helps, P5a and P5b cannot fail: the classification absorbs the result.
- *The rows were revised to fit evidence between v1 and v2.* CHANGES_v2 D8 changes the perception move from a seat
  label to a label that discloses whose instruction placed an item, after Rauchfleisch and Jungherr (2026) found a
  bare identity label did nothing. The cognition cue now "shows what changed on a case where old and new differ",
  which is Solomon et al.'s (2025) salient-contrast design (card `solomon2025assessing`; RUN_REPORT S10 §5, row 3),
  uncited in either draft. Revising a model to evidence is good practice. It is the opposite of a competency that
  selected the technique in advance, and the paper should say which it is doing.
- *The cognition move contradicts its own competency.* Intuitive governance tracking is "sensing that the rules …
  are changing while they change, from the feel of results rather than from announcements" (PAPER §2). The move is
  "an explicit statement that shows what changed" (§5.2). The design replaces the competency rather than serving
  it, and the move "takes anticipation's function, not its form as motion", so the animation drops out too. What is
  left is a change notice.
- *The move also contradicts the DXD test it is said to pass.* PAPER §5.2 says each move "passes the test Hunt
  (2026b) set for DXD … the cognition move changes when and how the rule changes rather than asking the person to
  read change logs". Hunt (2026b) puts change notices on the other side of that test: "Disclosing model weights,
  visualizing post-hoc feature saliency, drafting explanatory text, and issuing change alerts address legibility
  without shifting structural dynamics", and its third proposition predicts that bounding behaviour through
  "declared operating envelopes and backward-compatible updates" beats "dispatching passive change
  notifications" (published copy, lines 142 and 164). The paper quotes the first half of line 142's argument and
  inverts the second. (Roger should confirm the published Substack text matches this repo copy.)

**Does the attack survive?** Yes. As written, the competencies name the rows; they do not select within the craft.

**What would answer it.**
- A table that puts all eleven Lasseter principles through both clauses of the selection rule, with a reason for
  each pass or fail, written before the evidence is consulted.
- A classification of each technique as "decision" or "manner" by coders blind to outcomes, fixed before P5 is
  tested. Without it, P5 is unfalsifiable.
- For the cognition row, either take Hunt (2026b)'s own structural move (backward-compatible updates; Bansal et
  al., 2019, card `bansal2019updates`, which the library holds and the drafts do not cite) as the move and the cue
  as an auxiliary, or say why the paper departs from the author's published position.
- Cite Solomon et al. (2025) for the contrast case.

### Attack 3. Twelve propositions are a wish list, not a theory

**Problems with the set.**

- *No mechanism joins them.* The twelve are, in form, design comparisons: an intervention beats a control. None is
  derived from a process account of what the person does with a frame. Poornikoo and Øvergård (2024), whom the
  paper cites as its standard, rate conceptual HF models low on testability for exactly this reason: "The use of
  general terminology in conceptual models poses a challenge for precise operationalization … there cannot be any
  observation that could possibly contradict the model's assumptions" (card `poornikoo2023model`, locus 11, p. 440).
  "Decision quality", "decision unit", "manner" and "algorithmacy" have no operational definition in either draft,
  and §7.5 concedes that "no instrument yet measures algorithmacy".
- *Directional level 2 is offered as a credential.* The Relevance statement says the propositions sit "at the first
  two levels of predictive power". Poornikoo and Øvergård's four levels run existence, direction, direction with an
  interval, and functional form (card, p. 422; Table 1). Level 2 is a low bar stated as an achievement. With no
  smallest effect of interest and no power analysis, every "Fails if … does not differ" can be rescued as
  "underpowered", and any non-zero difference confirms.
- *Several are near-tautologies.* P4a: announcing a change raises detection of the change over not announcing it.
  P3b: the counterpart, who is handed the person's note with the order, can state the person's intent. P2a's tail,
  "a false label is believed", is a second claim with no fail condition, and it predicts that the model's main
  move is a weapon for the interested party.
- *No core is named.* If P6 fails (no larger gain in the triad), is the model refuted, or only its scope? If P1 holds
  and P5b fails? The paper does not rank the propositions or say which failures would sink it. P6 is the only one
  that tests what is new (the triad), and it is untested.
- *The "Support" column understates contrary evidence that the library holds.* This is the most serious point under
  this attack, because it is a fact about the drafts, not an interpretation.

| Proposition | Drafts say | Library holds (card, hand-checked) |
|---|---|---|
| P3a key poses | "untested" | Kazemitabaar et al. (2024): editable intermediate steps against a conversational baseline gave no difference in task success, time or verification, and higher felt control (`kazemitabaar2024improving`); S10 row 2: "structure raised felt control, not quality" |
| P4a cued change | "contrast" (Parasuraman & Manzey only) | Bowden et al. (2021): the instruction in force predicted detection, .04 vs .15 missed, χ²(1) = 6.13, p = .013; Riggs & Sarter (2016): attention guidance raised hits 66% to 81%; Perry et al. (2022): a reliable cue had no significant effect, F(1,30) = 1.35, p = .255, N = 32; Vallières et al. (2016): a change log did not help under multitasking and added workload; Björklund et al. (2006): a passive 10-second box on each mode change went unlooked at by a given pilot within its 10 s in about half the cases, though the crews had no automation surprise (hand-check wording; author manuscript, so check the published text before any number is cited). Caveats from the cards: Bowden et al.'s contrast rests on small cells (about 4 and 14 misses, verifier's reconstruction); Riggs and Sarter's task is tactile, with one printed p the verifier could not reproduce |
| P6 boundary | "untested; all the evidence above is dyadic" | RUN_REPORT S10 §6: "two cards hint the gain may not be larger (`farmer2026artificial`, `wadi2026whom`)" |
| P7 designers | "untested" | S10 §6 advised dropping P7 or re-specifying its outcome; May and Gamble (2014): the collocation recommendation was in print and "the translation convention was subsequently adopted" anyway (`may2014collocating`, PDF p. 3) |
| P5a manner | "mixed (Section 7.1)" | §7.1 misdescribes two of its three "other studies" (see Finding 4) |

**Does the attack survive?** Mostly. The propositions are testable in the weak, directional sense, and P5a, P4b and
P6 are interesting. As a set they are a list of design bets with no stated core, and the support column is not an
honest summary of the library.

**What would answer it.** Name three core propositions (I would choose P5a/b, P6 and a text-versus-animation
contrast) and say what failure of each does to the model. Give a smallest effect of interest for each. Fold P3b
and P4a into measures rather than propositions. Rewrite the support column from the cards, including the evidence
against.

### Attack 4. The evidence base cannot carry the model

- *Recency and status.* The PAPER's 60 references include 15 dated 2026 and 9 dated 2025 (my count of the
  reference list), five arXiv preprints (Cavez et al.; Lewis et al.; Rauchfleisch & Jungherr; Wu & Masson;
  Vaithilingam et al.) and three of the author's own unpublished texts. Tan et al. were read in the arXiv copy and
  Pak et al. in an in-press manuscript (cards). `CRITIC_3.md` lists twelve carded preprints with no confirmed
  venue, two of which (Cavez et al.; Rauchfleisch & Jungherr) carry claims here.
- *The construct rests on the author's unpublished work.* Algorithmacy, the three competencies and the DXD test come
  from Hunt (2026b), a Substack post; Hunt (2026c), a manuscript in preparation; and Hunt (2026d), a course proposal.
  Under double-anonymous review these become "Author (2026)", and a referee sees the model's foundation cited to
  anonymous unpublished work. `CRITIC_3.md` (line 434) records that "P2–P4 and P6 restate claims from Hunt (2026b)".
- *One of three settings rests on an uncarded source.* "Co-optive" — which yields intent specification, which
  selects pose-to-pose — is sourced only to Stark and Vanden Broeck (2024), which has no card in this library (Note
  12). The known-items list treats this as housekeeping. It is load-bearing: a third of the model's derivation has
  no checked source.
- *The craft evidence is indirect and fragile.* The one test of interface animation against decisions is Gonzalez
  (1996): one F test, F(1, 78) = 5.84, p < .05, on tasks with one correct answer and one user. The "confidence
  without accuracy" claim for anticipation rests on Takayama et al. (2011) alone (conceded in §7.1). Szafir et al.
  report that Gielniak and Thomaz generated anticipation "that increased observers' abilities to accurately perceive
  intent" (card `szafir2014communication`, §2.2, p. 359, as Szafir et al. report it); that lead is unread and may cut
  the other way. *Gielniak and Thomaz (2011), "Generating anticipation in robot motion", RO-MAN, doi
  10.1109/roman.2011.6005255: verified.*
- *Printed statistics that do not reproduce, across the cards the argument uses:* Park and Lee (2024) (Note 8);
  Bo et al. (2025), text and figure disagree; Zhang and Abdullah (2026), peaks do not follow from coefficients;
  García García et al. (2021), Study 7's printed triple inconsistent; Konopka and Wiesche (2026), χ² does not
  reproduce; Farmer and Harding (2026), two p-values do not reproduce; Riggs and Sarter (2016), p mismatch (each from
  the card's hand-check). Each is flagged on its card; together they mean the model's support is thinner than the
  citations suggest.
- *All of it is dyadic* (conceded in §7.1 and P6).

**Does the attack survive?** Yes, as a limit on what the paper may claim. It does not kill a theory paper, which may
run ahead of evidence, but it does kill "predominantly", and it obliges the paper to report what the library holds
against it (Attack 3).

**What would answer it.** Card Stark and Vanden Broeck before submission. Publish or post Hunt (2026c) so the
construct has a citable home. Read Gielniak and Thomaz. Add a sentence to §1.1 stating how many cited works are
preprints and how many effects were not reproduced from printed statistics.

### Attack 5. The commuter case does too much work

- *It is hypothetical and built to have every property.* "Suppose the agent also does the shopping: it searches
  retailers, ranks their offers by rules that weigh what each retailer pays …" The case supplies the triad, the
  interest, the binding and the rule change by stipulation, then §5.2 "shows" each move on it and §8 returns to it
  as if it had shown something. No documented case is offered. Wadi and Ma (2026) would give the ranking premise a
  measured, if machine-side, footing; it is not cited.
- *The case motivates one problem and the model solves another.* Roger's DXD definition is about helping "a user
  figure out what decision to make when the finish line is still being worked out", and the drafted paragraph after
  it makes the commuter's story one of goal formation. None of the three moves addresses goal formation. The only
  trace is the clause "commitments may also follow a first provisional output" (PAPER §5.2; COURSE Table 1). The
  model is about attribution, commitment and rule change; the case is about a goal moving from raincoat to umbrella
  (my reading).
- *The reframing of the goal is contestable on the library.* The drafted text says "The commuter's goal did not
  reverse; it formed." The `kim2026discoverllm` card reads the raincoat-to-umbrella move as "closer to what the
  authors call a reversal than to what they call discovery", and in Kim et al.'s data a reversal occurred in 4 of 75
  conversations. The `lee2006shopping` hand-check says the source "shows unformed goals at the door, not a goal
  changing in one person, and its model says formed goals hold". The drafts chose the reading that keeps the case
  alive without telling the reader that the library offers the other. Kim et al.'s model-side remedy (train the
  model to support discovery) is a rival answer to the paper's interface answer and is not named.
- *The counterpart is thin.* The retailer is bound only as any seller is bound by an order. It does not decide
  through the interface, and P3b's "note that travels with the commitment" is a delivery instruction, which shops
  already carry. The triad's distinctiveness rests on "binding" alone: DeVito's (2021) users already face three
  parties (user, platform, audience), as the `devito2021adaptive` card notes (p. 5), so the number of parties
  does not distinguish the setting.
- *Farmer and Harding is cited without its exception.* "a visible profit motive lowered what customers would pay on
  an AI sales agent's advice" (PAPER §1). The card says Study 3 "is the exception and goes with any citation: there
  the AI agent drew the higher price in both conditions", and that the setting is dyadic, with the seller as
  operator.

**Does the attack survive?** Yes. The case illustrates; it is presented as if it demonstrated.

**What would answer it.** Add a second case with a different structure, ideally a documented one: a dispatch or
hiring platform that matches two parties under a rule the operator changes is the setting Stark and Vanden Broeck
theorise, and it has a counterpart who decides too. Either give the model a move for goal formation or narrow the
DXD definition in the paper to the decisions the moves serve. Cite Wadi and Ma for the ranking premise and Farmer
and Harding with Study 3.

### Attack 6. The model relabels known guidance, and the first test cannot tell the readings apart

- *Each move has a non-animation ancestor the drafts do not cite.*
  - Perception move ("placed because the retailer paid"): this is a sponsored-content label. Ad-disclosure research
    has tested exactly the P2a contrast for a decade. *Wojdynski and Evans, "Going native: effects of disclosure
    position and language on the recognition and evaluation of online native advertising", Journal of Advertising,
    doi 10.1080/00913367.2015.1115380 (Crossref issued 2015): verified.* Mandated-disclosure research predicts the
    labels' failure. *Ben-Shahar and Schneider, "The failure of mandated disclosure", in More Than You Wanted to Know
    (2014), doi 10.23943/princeton/9780691161709.003.0003: verified.* Amershi et al.'s G11, "Make clear why the
    system did what it did", is in the library (card `amershi2019guidelines`, locus 16).
  - Action move (provisional output until commit, "one more chance … to change her mind"): preview-and-commit and
    mixed initiative. Horvitz (1999) is in the library at metadata depth only (card `horvitz1999principles`);
    Buçinca et al.'s cognitive forcing functions are the structural intervention Roger's own DXD post cites. *Buçinca,
    Malaya and Gajos (2021), "To trust or to think", PACM HCI, doi 10.1145/3449287: verified.*
  - Cognition move (cue a change, limit disruption): Amershi et al.'s G18, "Notify users about changes. Inform the
    user when the AI system adds or updates its capabilities", and G14, "Update and adapt cautiously. Limit
    disruptive changes" (card loci 23a–b, Table 1, p. 3). The card's own instruction is that "P4 should not present
    the idea of telling users that the system has changed as new". In human factors this is mode annunciation:
    Björklund et al. (2006) is carded, and the canonical source is *Sarter and Woods (1995), "How in the world did we
    ever get into that mode? Mode error and awareness in supervisory control", Human Factors, doi
    10.1518/001872095779049516: verified.* Lasseter's "change before or after the move" is a craft version of change
    blindness. *Simons and Rensink (2005), "Change blindness: past, present, and future", Trends in Cognitive
    Sciences, doi 10.1016/j.tics.2004.11.006: verified.*
- *What is left that is animation's own?* After the drafts concede that the cue "takes anticipation's function, not
  its form as motion", the distinctively animated content of the model is (i) one determination staged at a time,
  (ii) the key/in-between division of labour, and (iii) landing changes between decisions (P4b). Of these, (iii) is
  the only one that predicts something the guidelines above do not, and the paper's own Zacks citation cuts against
  it (P4b support line). (ii) has one null in the library (Kazemitabaar et al.).
- *The first test cannot discriminate the readings.* The four arms are a continuous stream, arbitrary breaks,
  breaks at decision units, and a manner arm. Breaks at decision units are the proposal's *text* remedy: "decision
  spaces" were proposed as the word-spacing of AI output (Hunt, 2026d; proposal outline, line 85). The COURSE now
  relabels them: "A decision space is not a space between words but a boundary placed in an animation by a party
  that sets the timing". H1–H4 follow equally from the text reading, and no arm varies who sets the timing or what
  their interest is. The experiment that would test the thesis is missing two arms: a reader-controlled reveal of
  the same breaks (text reading: the reader holds the timing), and boundaries placed by an interested party to
  mislead (animation reading: the frame-setter's interest is the hazard). (My reading.)
- *The manner arm is confounded with exposure time.* "A typing indicator and slower pace" adds time on the reply; if
  detection rises, P5a "fails" because participants had longer to look. Wu and Masson's baseline showed the instant
  reply "for the same total time" as the animated one (card `wu2026ainimation`). The proposal itself foresaw the
  confound: its fail-condition row reads "Pause or reduced pace explains the gain" (proposal outline, line 110). The
  manner arm also bundles two manipulations (indicator and pace), so a null or an effect cannot be assigned.
- *Designer-placed boundaries can hurt.* COURSE cites Zacks and Tversky (2003, as cited in Zacks et al., 2007) for
  "breaks imposed elsewhere can hurt". The decision-unit breaks are imposed by the experimenter. The segmentation
  pre-test checks that the planted units are perceived as units, which is right, but it means the study tests
  boundaries that already coincide with perceived ones, not the case the thesis is about, where the interested party
  chooses them.

**Does the attack survive?** Partly. The relabelling charge survives for the perception and cognition moves; the
action move and P4b's timing claim are the paper's own. The charge that the test cannot tell the readings apart
survives in full.

**What would answer it.** Cite Amershi et al. (G11, G14, G18), the ad-disclosure and mode-awareness literatures,
and state the delta in one sentence per move. Add the reader-controlled arm and an interested-boundaries arm to the
study; equate total exposure time across arms; split the manner arm or drop pace from it.

### Attack 7 (additional). The in-principle claim undercuts the perception move

Hunt (2026c), quoted in both drafts: "I can tell you everything about the algorithm and you would not be any better
off, while people who know nothing about it successfully navigate it." The perception move's best support is
Rauchfleisch and Jungherr (2026): "disclosing an operator's persuasive instruction roughly halved persuasion"
(COURSE, "What Cuts Against"). An operator's instruction is part of the rule that produces the output. If telling
people the instruction makes them better off, the in-principle claim is false as stated; if it does not, P2a has no
support. García García et al.'s card adds that the animation effect vanished after participants wrote down how they
thought the system worked (Study 5; a single non-significant comparison), a hint that a mental model does help.
The second half of the quotation ("people who know nothing about it successfully navigate it") also sits badly with
"Current chat and AI interfaces fall well short of supporting this work" and with Zindulka et al.'s attribution
failures (my reading). **Survives.** **Fix:** distinguish "about the algorithm" (its mechanism) from "about the
coordination" (whose interest placed this), say the move gives the second, and cite Rauchfleisch and Jungherr as
support for that line rather than for "disclosure".

### Attack 8 (additional). The remedy is set by the party it indicts

The thesis indicts the party who sets the frames. The remedy (labels, staging, cues) is set by the same party: §7.1
concedes "the labeller is often the interested party" and that disclosure costs the discloser (Schilke & Reimann,
2025). Wadi and Ma's card adds that a source label can make a platform-employed agent *more* favourable to the
labelled listing (74.2% vs 54.2%, a cross-study comparison the card labels as its own). Farmer and Harding advise
firms to have the agent sometimes recommend against the firm because it "signals benevolence" (card, p. 395) — the
operator staging a cue. Neither draft says who would adopt the model or under what obligation. **Survives.**
**Fix:** a short subsection on adoption: regulated disclosure, audit (Wadi and Ma call for "prompt- and model-level
audits"), or a user-side agent; and a proposition about what happens when the labeller is interested (the false-label
arm is the start of one).

### Attack 9 (additional). "Idempotent" is the wrong word, and stability is not accuracy

In computing an operation is idempotent when applying it to its own result changes nothing. "A reading … that a
second look, or a regenerated reply, would not change" (PAPER §2) is applying the same reading to a new input, which
is consistency or invariance, not idempotence (my reading). A CS-literate referee will wince. More important, a
consistently wrong attribution is "idempotent" by this definition, and P2b measures agreement across replies, not
accuracy. **Survives.** **Fix:** call it stable or invariant attribution, define the competency over accuracy *and*
stability, and pair P2b's agreement measure with P2a's accuracy measure.

### Section-by-section, both versions

**Title and abstract (PAPER only).** "Animate the Decision, Not the Character" promises the placement rule; the
abstract promises "predominantly". The abstract's honest clause ("reading research and attention research do not
separate the two readings") is better than the body's §3.3 and should govern it. "Set against evidence that cuts
against it" overstates, given the omissions in Attack 3.

**Relevance to HF/E theory (PAPER only).** The statement says the paper transfers craft "through an account of the
receiver, as May, Dean and Barnard (2003) argued such transfer requires". May et al. report May and Barnard's (1995)
argument, and the requirement is an account that "described why the craft knowledge worked in terms of their
consequences for the viewers' mental processing" (card `may2003using`, locus 7, p. 332). §5.1 quotes "economically"
and "an intermediate psychological account" and drops that clause. Algorithmacy is a taxonomy of competencies in a
setting, not an account of mental processing, so by May et al.'s own standard it does not qualify (my reading).
Attribute the argument to May and Barnard (1995) as reported by May et al. (2003). The claim to extend Parasuraman and
Manzey "to intermediaries that serve a third party" is not delivered: no proposition about complacency or bias
involves the third party except P6, which is untested.

**Introduction (both).** Roger's three baseline conditions are carried verbatim; the factual flags (Notes 2–5 in
COURSE) are already listed. The new logical point is the one in Attack 5: the introduction motivates goal formation;
the model answers attribution, commitment and rule change. The drafted roadmap paragraph in COURSE ("The argument
matters for human factors because the failures it predicts are the familiar ones of automation use") is the best
sentence in the COURSE for the HF reader and should be kept, but it concedes that the predicted failures are the
familiar ones, which is Attack 6's point.

**Algorithmacy / The Environment and the Person (PAPER §2; COURSE Foundations).** PAPER is fuller and more careful
(Leveson, Vaithilingam, DeVito); COURSE compresses the three competencies into one paragraph with no prior-use
note. PAPER's "the triad here is this paper's construction" is honest and should be in COURSE. Leveson and
Vaithilingam are read at abstract depth only (cards). DeVito's card supplies a fact the paper should use against
itself: users perceive algorithmic change through their own use and often misfile it, because feature changes are
salient and algorithmic change may be "change-blindness-inducing" (locus 12, p. 18). That is evidence that the
intuitive tracking competency fails in practice, which is a reason for the design move and a reason to drop
"intuitive" from the competency's name.

**The stream as text (PAPER §3.1; COURSE Foundations).** Fairly stated, but it omits the one thing in Schotter et al.
that matters most for §3.3 (Attack 1a). Cho and Lim's "trust ratings did not differ between layouts" is in PAPER and
not in COURSE's version of this paragraph; COURSE puts it later.

**The stream as animation (PAPER §3.2; COURSE Foundations).** See Attack 1d. Also: Bhat measured no behaviour. The
card lists 16 rated dimensions and no behavioural measure, and says "perceived effectiveness" was a rating. So
"Those choices already move ratings without moving behavior (Bhat, 2025; Tan et al., 2026)" (PAPER §3.3; COURSE
"behaviour") is true of Tan and not of Bhat. Bhat also recommends giving users control over the display mode (card, "What it argues", §5.2), which is
the text reading's remedy: the reader takes back the timing.

**Why animation rather than text (PAPER §3.3; COURSE Analysis).** Attack 1. Same text in both versions.

**What animators know (PAPER §4 only).** This is the PAPER's best section: it reports the nulls (Thomas & Calder,
Dragicevic, Szafir) and ends on the right question, "whether it helps a decider is a separate question". COURSE
cuts it to Lasseter, McLaren, Chang and Ungar and Gonzalez, which leaves COURSE presenting interface animation as if
the one positive decision study were the field. For a course graded 25% on critical thinking, restore two sentences
of the nulls to COURSE.

**The model (PAPER §5; COURSE Analysis).** Attacks 2 and 6. PAPER §5.1's "A paper that tells designers to animate
better has to answer them; selection and placement are the answer offered here" is a good, honest sentence; it
admits that the rules exist to answer Maeda and L. Stark's guardrail objection, which supports the reading that the
rules were built to fit (my reading). PAPER's Table 1 row 2 says "the key's note travels to the counterpart";
COURSE's says "commitments may follow a first provisional output". The two tables differ in content, not only in
depth; one paper should not have two models.

**Propositions (PAPER §6; COURSE Table 2).** Attack 3. The COURSE table's "Support so far" column is shorter and
loses the reasons; COURSE's P5a reads "mixed (Pak et al., 2025, against)", which is accurate, while PAPER's P5a says
only "mixed (Section 7.1)".

**What cuts against the model (PAPER §7.1; COURSE Analysis).** The right instinct, badly executed: four bodies of
evidence are named and the library's strongest contrary items for P3a, P4a, P6 and P7 are left out (Attack 3). The
"Other studies" sentence misreports two of its three sources (Finding 4).

**The surprise gag and where the analogy breaks (PAPER §7.2–7.3; COURSE compressed).** §7.3 contains the sentence
that refutes §3.3 (Attack 1b). "The rule does not make the craft safe" is a good flat statement of limit.

**A first test (PAPER §7.4; COURSE Connection to Research Agenda).** Attack 6. COURSE's closing sentence on the
study ("The study carries the course's four topics in one design") claims integration, but the *action* topic is
carried only by "when the supervisor intervenes", which the design does not manipulate or define. For the course's
30% integration criterion, action is the weakest topic: the action column cites Lasseter and Lee and Ariely and no
human factors work on action or supervisory control (my reading).

**Limits and conclusion (both).** §7.5 lists real limits. The conclusion's novelty sentence is the known open item
(Lachman 1997 owed). It is worse than listed in one respect: Wu and Masson (2026) select animations for an LLM reply
by function, with design goals that include verifying the AI's interpretation of the prompt (card, goal G3, §3), and found
participants .62 points more confident that the AI had followed the prompt when every response had followed it
(card, Experiment 3). That is the nearest predecessor for animating an AI reply for a user's judgement, and the
drafts cite it only for "happy accident". The narrow novelty sentence survives ("through the competencies a person
needs …"), but the conclusion should name Wu and Masson beside Cavez et al. and Pinhanez.

**AI-use statements (both).** Accurate to the drafting process as recorded; Roger's own check is listed.

**Course requirements (COURSE only).** Six headings present in order; body 3,795 words by my recount (CHANGES_v2
says 3,820), about 14–15 pages, inside the 10–15. Perception, cognition and HF are integrated; action is thin (above).
"Engage critically with theory": the PAPER does this better than the COURSE (§4 nulls). One American-spelling slip:
"behaviour" in "Why Animation Rather Than Text".

---

## 4. Part 2: research gaps — missing literatures and what each would change

Status labels: *library card* (held and hand-checked unless noted); *verified* (Crossref record found in this task);
*unverified — check*.

1. **Human–AI interaction guidelines.** Amershi et al. (2019), G11, G14, G18 (*library card*, full text). Changes:
   the perception and cognition moves stop being presented as new; the paper must state its delta (timing relative
   to decision boundaries; the triad). The card also offers P7 a ready "list of principles" arm and agreement
   measures.
2. **Mode awareness and annunciation.** Sarter and Woods (1995) (*verified*); Björklund et al. (2006) (*library card*).
   Changes: the cognition move is a mode annunciation for a binding transaction; the HF finding that annunciations
   go unlooked at bears directly on P4a, and TIES readers will expect it.
3. **Change detection under automation.** Bowden et al. (2021), Riggs and Sarter (2016), Perry et al. (2022),
   Vallières et al. (2016), Solomon et al. (2025) (*library cards*, none cited). Changes: P4a's support line becomes
   mixed-positive with real numbers; Solomon et al. supply the "contrast case" cue the model already uses.
4. **Model updates and compatibility.** Bansal et al. (2019) (*library card*). Changes: names the rival cognition move
   (a compatible update rather than a cue), which is the move Roger's own DXD post favours; its card notes that a
   human-readable change summary "is often impossible to compute" for a learned model.
5. **Display-paced reading.** Masson (1983) and Rubin and Turano (1992) (*verified*); Potter's RSVP method (*verified*
   only as a 2018 chapter, doi 10.4324/9780429505379-5; the 1984 original *unverified — check*). Changes: refutes
   "reading research has no seat for the party who sets the timing" and supplies the text reading's best version.
6. **Ad and sponsored-content disclosure.** Wojdynski and Evans (*verified*); Ben-Shahar and Schneider (*verified*).
   Changes: P2a's comparison (disclosing label vs bare label) has a prior literature, including position and wording
   effects the label design must use; mandated-disclosure research predicts the failure mode §7.1 names.
7. **Dark patterns and interested presentation in text.** Mathur et al. (2019) (*verified*). Changes: removes the
   "neutral typographer" foil; makes clear that interested presentation is not specific to animation.
8. **Animation's effectiveness in learning and interfaces.** Tversky, Morrison and Bétrancourt (2002), "Animation: can
   it facilitate?" (*verified*, doi 10.1006/ijhc.2002.1017); Chevalier et al. (2016) (*library card*); Heer and Robertson
   (2007) (*library card, metadata only* — read before citing). Changes: a long-standing literature asks whether
   animation beats static graphics, with mixed answers; "an animation problem" must meet it. I have not read Tversky
   et al. in this task and make no claim about its findings.
9. **Visual momentum.** Woods (1984), "Visual momentum: a concept to improve the cognitive coupling of person and
   computer" (*verified*, doi 10.1016/s0020-7373(84)80043-7). Changes: the HF concept for how display transitions
   support or break a user's orientation; the natural HF home for "staging" and "change between moves", and a TIES
   referee may ask why it is absent. Not read in this task.
10. **Structural interventions against over-reliance.** Buçinca et al. (2021) (*verified*); Bainbridge (1983),
    "Ironies of automation" (*verified*, doi 10.1016/0005-1098(83)90046-8). Both are cited in Roger's DXD post and
    absent here. Changes: the action move's "commit" step is a forcing function; the literature says such functions
    cut over-reliance and are disliked, which bears on P3a and on adoption.
11. **Trust calibration.** Lee and See (2004) (*verified*, doi 10.1518/hfes.46.1.50.30392). Changes: P4c and the HF
    practice implication ("measure discrimination and calibration") need the standard HF account of calibrated trust;
    Parasuraman and Manzey alone do not carry it.
12. **Agent-side evidence of operator interest.** Wadi and Ma (2026) (*library card*). Changes: the commuter premise gets
    a measured footing; the card also shows that a label can be read differently by an agent, which complicates the
    perception move.
13. **Anticipation raising accuracy.** Gielniak and Thomaz (2011) (*verified*; reported in Szafir et al., unread).
    Changes: may contradict the one robot result the cognition move leans on.
14. **Goal discovery in LLM interaction.** Kim et al. (2026) (*library card*). Changes: names a model-side rival to the
    interface remedy and qualifies the commuter case (Attack 5).
15. **Performative deliberation.** Tan et al. cite Shi for timing cues as "performative deliberation" (card
    `tan2026impact`, §5.5). *Unverified — check.* If it exists as cited, it is the closest prior statement of the
    paper's §3.3 claim that the stream's timing is a chosen frame, and it must be read before the thesis stands.

---

## 5. Part 3: prose, only where it hides a reasoning problem

All replacements are for `[DRAFTED]` text. Roger's unmarked sentences are not touched.

1. **PAPER §3.3 and COURSE, the decisive sentence.**
   - Original: "Reading research has no seat for the party who sets the timing; animation is defined by it."
   - Problem: false on Schotter et al. (2014, p. 1218) and contradicted by PAPER §7.3.
   - Replacement (factual; the thesis sentence remains Roger's `[NEEDS]`): "Reading research does have a seat for
     whoever sets the timing: Schotter, Tran and Rayner (2014) call the reader's control over the sequence and
     duration of words the most important variable in reading. What it lacks is a craft for setting the timing
     well, and that is what animators have."
2. **PAPER §3.3; COURSE "Why Animation Rather Than Text".**
   - Original: "Those choices already move ratings without moving behavior (Bhat, 2025; Tan et al., 2026)".
   - Replacement: "Those choices already move ratings (Bhat, 2025; Tan et al., 2026); in the one study that logged
     behavior, behavior did not move (Tan et al., 2026)." (COURSE: also "behaviour" → "behavior".)
3. **PAPER §3.2; COURSE Foundations.**
   - Original: "Yet the frames are already being tuned, and for how the system seems."
   - Replacement: "Yet the frames can be tuned, and studies that tune them change how the system seems."
4. **PAPER §7.1; COURSE "What Cuts Against".**
   - Original (PAPER): "Other studies found that persona, apology and anthropomorphic cues raised ratings but not
     reliance or accuracy, and several manipulations were not perceived (Gomez et al., 2024; Konopka & Wiesche, 2026;
     Krämer et al., 2025)."
   - Replacement: "A scripted apology raised rated trust without raising continued use (Konopka & Wiesche, 2026);
     an empathic persona changed neither ratings, reliance nor accuracy and was perceived only in part (Gomez et
     al., 2024); anthropomorphic cues that participants did not perceive as more human-like left trust unchanged and
     lowered intention to use (Krämer et al., 2025)."
5. **PAPER Relevance statement and §5.1.**
   - Original: "May, Dean and Barnard (2003) argued that a craft reaches interface design 'economically' only through
     'an intermediate psychological account' of what it does to the receiver (p. 332)."
   - Replacement: "May and Barnard (1995, as reported in May, Dean, & Barnard, 2003, p. 332) argued that craft
     knowledge transfers to interface design 'economically' only through 'an intermediate psychological account' of
     why it works on the viewer's mental processing." Then a sentence only Roger can write: `[NEEDS: whether
     algorithmacy is such an account, or a taxonomy that a processing account must still supply.]`
6. **PAPER §5.2, the Hunt (2026b) test.**
   - Original: "the cognition move changes when and how the rule changes rather than asking the person to read
     change logs."
   - Replacement: `[NEEDS: Roger to reconcile the cue with Hunt (2026b), which lists "issuing change alerts" among
     moves that "address legibility without shifting structural dynamics".]` No drafted replacement: the choice of
     move is his.
7. **PAPER §6 support lines** (P3a, P4a, P6, P7): replace each with the library's contrary and supporting items from
   the table under Attack 3, numbers as given there.

---

## 6. Findings, ranked most-damaging first

1. **The thesis argument is refuted by a cited source and contradicted inside the paper.** PAPER §3.3 and COURSE
   Analysis: "Reading research has no seat for the party who sets the timing; animation is defined by it." Against
   it: Schotter et al. (2014), p. 1218 (RSVP; "control over the sequence and duration of word processing is the most
   important variable"); PAPER §7.3 ("not a third party with interests, so the triad belongs to the interface, not
   to the cartoon"); Chevalier et al.'s definition ("determined either by the designer or the user").
2. **The proposed test cannot distinguish the two readings.** PAPER §7.4; COURSE Connection to Research Agenda: four
   arms, none reader-controlled, none with interested boundaries; H1–H4 follow from the text reading too. The manner
   arm is confounded with exposure time and bundles two manipulations.
3. **The support column omits contrary and supporting evidence the library holds.** PAPER §6 P3a "untested", P4a
   "contrast", P6 "untested", P7 "untested"; COURSE Table 2 likewise. See the table under Attack 3.
4. **A factual misreport in the evidence against the model.** PAPER §7.1 and COURSE: "persona, apology and
   anthropomorphic cues raised ratings but not reliance or accuracy". Gomez et al.: the persona changed none of
   liking, trust, confidence, weight of advice or accuracy; Krämer et al.: trust nearly equal (3.15 vs 3.19) and
   intention to use lowered (cards' hand-checks). Only Konopka and Wiesche's apology raised a rating.
5. **The cognition move contradicts its own competency and the author's DXD post.** PAPER §2 ("from the feel of
   results rather than from announcements") against §5.2 ("an explicit statement that shows what changed"); §5.2's
   claim to pass "the test Hunt (2026b) set" against Hunt (2026b), lines 142 and 164.
6. **The selection rule does not select.** PAPER §5.1, Table 1: applied to six of eleven principles; the cognition
   row's "change before or after the move" is from secondary action, not anticipation; the manner/decision line is
   drawn by outcome (García García card).
7. **The perception and cognition moves restate existing guidance without citing it.** Amershi et al. G11, G14, G18
   (library card, uncited); mode annunciation (Björklund card, uncited; Sarter & Woods verified); ad disclosure
   (verified).
8. **Bhat is cited for a behavioural result it did not measure.** PAPER §3.3, COURSE Analysis: "move ratings without
   moving behavior (Bhat, 2025; …)".
9. **The commuter case is stipulated, carries all the work, and motivates a problem (goal formation) the model does
   not address.** PAPER §1, §5.2, §8; COURSE Introduction, Analysis, Conclusion. The "formed, not reversed" reading
   is contested on the Kim and Lee–Ariely cards.
10. **May et al.'s standard is quoted without the clause the paper fails.** PAPER Relevance statement, §5.1 (p. 332,
    "in terms of their consequences for the viewers' mental processing"); also misattributed from May and Barnard
    (1995).
11. **The in-principle claim conflicts with P2a's support.** Hunt (2026c) quotation against Rauchfleisch and Jungherr
    (2026) as used in COURSE "What Cuts Against".
12. **The propositions have no core, no effect sizes and several tautologies.** PAPER §6 (P3b, P4a, P2a's tail);
    Poornikoo and Øvergård (2024), locus 11.
13. **One of three settings rests on an uncarded source** (Stark & Vanden Broeck, 2024; PAPER §2, Note 12). Worse
    than listed: the co-optive row of the model has no checked source.
14. **The nearest predecessor is cited only as a foil.** Wu and Masson (2026) cited for "happy accident"; their
    function-selected animation of LLM replies and their confidence-only result go unmentioned (PAPER §3.2, §8).
15. **"Idempotent" misnames the competency, and stability is not accuracy.** PAPER §2; P2b.
16. **The remedy is set by the indicted party; no adoption route.** PAPER §7.1; Wadi and Ma card (labels read
    differently by agents); Farmer and Harding card (operator-staged benevolence).
17. **COURSE presents interface animation more favourably than PAPER.** COURSE Foundations omits Thomas and Calder's
    null, Dragicevic's warning and the robot results that PAPER §4 reports.
18. **COURSE and PAPER carry different Table 1 contents** (row 2 design move). One model, two tables.
19. **Minor:** Farmer and Harding without the Study 3 exception (PAPER §1); "behaviour" in COURSE; Wu and Masson
    located at "pp. 1–2" where the card gives §2.1. For whoever cites Amershi et al.: the card's hand-check calls the
    "Limit disruptive changes" guideline G17; the text layer (`amershi2019guidelines.ro.txt`, line 251) and the
    card's locus 23a give G14, and G17 is "Provide global controls".

---

## 7. Closing

**The biggest genuine strength.** The paper has done the hard part that most frame-borrowing papers skip: it states
what would refute it, and its placement rule makes a prediction that could embarrass it. P5a — craft spent on manner
raises ratings without raising discrimination — is specific, measurable with Pak et al.'s signal-detection
measures, and already has a direct contrast in the literature that the drafts report honestly. PAPER §4 reports the
animation nulls instead of hiding them. A theory paper rebuilt around P5, P6 and a real text-versus-animation
contrast would be worth publishing in TIES.

**The one thing only the author can supply.** The thesis sentence is not a wording task. Roger has to decide what
"animation rather than text" claims once "who sets the timing" is gone: whether animation is the *problem* (the
reply is frames an interested party times) or the *toolkit* (a craft for placing change in time), and which
observation in his own study would show him wrong. He also has to say, against his own September post, whether a
change cue is a structural intervention or one of the "change alerts" he ruled out. No reviewer can write either
sentence for him.
