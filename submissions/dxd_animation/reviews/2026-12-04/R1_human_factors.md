# Reviewer 1 — Human factors and ergonomics theory (automation, trust and reliance, model evaluation)

Panel of 2026-12-04. Manuscripts: `COURSE_v2.md` and `PAPER_v2.md`, read in full, with `SKELETON_v2.md` and
`CHANGES_v2.md`. Cards read for this review: `parasuraman2010complacency`, `bo2025to`, `kahneman2009conditions`,
`poornikoo2023model`, `pak2024polite`, `takayama2011expressing`, `may2003using`, `gonzalez1996does`,
`zacks2007event` (Hand-check), `endsley2017from`, `chiou2023trusting`, `klein2007flexecution`, `sheridan2002humans`
and `norman1986cognitive` (both metadata cards). I also read the Parasuraman and Manzey text layer
(`parasuraman2010complacency.ro.txt`) for the abstract and the passages on sampling and confidence. Works I name as
missing are labelled **verified** (I found a Crossref record in this task, 2026-12-04) or **unverified — check**.
A verified record shows that the work exists. It does not show what the work says. Where I describe a missing work's
content from my own knowledge, I mark it "(content unverified — check)". My own inferences are marked "(my reading)".

---

## 1. Verdict

**Major revisions, for both versions.** The single most important fix: **give the model one proposition that only
the animation reading predicts, and test it.** At present no proposition, and no arm of the first study,
separates the animation reading from the text reading the paper argues against, or from the human factors rival
it never names: supervisory monitoring of an automated agent through a designed dynamic display. Until one does,
the thesis ("predominantly an animation problem rather than a text problem") sits outside the model that is
offered as its test. In Poornikoo and Øvergård's terms, the model has no contrastive force on its central claim.

---

## 2. Step 0: register and bar

**Register.** COURSE_v2 is an APA 7 student paper in the six required sections. It is a dissertation framework
paper with a proposed study, written in plain first person for the author's own acts and in American spelling.
PAPER_v2 is a TIES theoretical article: abstract, a "Relevance to HF/E theory" statement, propositions with fail
conditions, and a proposed first test. Unmarked text is Roger's own and is off-limits for prose criticism. So are
quotations and `~~old~~ **[C: new]**` edits. `[DRAFTED]` text is Claude's and open to criticism.

**Bar.** I hold the argument to the bar a TIES referee in automation and model evaluation would set. Are the
constructs HF/E constructs, or can they be mapped onto them? Are the propositions testable in the sense of
Poornikoo and Øvergård's (2024) criterion 1 (operationalised constructs, a research design, adequate measures),
and do their fail conditions bite? Is the cited HF evidence used for what it shows? Is the obvious HF literature
engaged? For prose I use the house bar (sciwrite): claim-first, named agents, one term per construct. I propose
rewording only where the prose hides a reasoning problem. A proposed rewrite that is more nominalised or more
agentless than the original is worse, and I have tried to offer none.

---

## 3. Part 1 — Theoretical rigour and argument structure, section by section

### 3.1 Does the model count as HF/E theory?

TIES will ask this first. The answer at present is: partly, and not where the paper says.

**What the paper offers as the HF/E link.** The Relevance statement (PAPER, after the abstract) makes three claims.
(a) The paper brings craft knowledge into HF theory "through an account of the receiver, as May, Dean and
Barnard (2003) argued such transfer requires". (b) It "extends theory on automation complacency and bias
(Parasuraman & Manzey, 2010) to intermediaries that serve a third party". (c) It offers propositions at the first
two levels of predictive power in Poornikoo and Øvergård (2024). Only (c) holds as written.

**(a) The account of the receiver is not the kind May, Dean and Barnard meant.** The `may2003using` card shows
what their "intermediate psychological account" was. It was Barnard's Interacting Cognitive Subsystems: a
processing model with four levels of representation (VIS, OBJ, PROP, IMPLIC), a "dynamic control" bottleneck,
and predictions for ten classes of cut about where the eyes go just after a cut (Figure 8, p. 355). Their account
predicts *processing signatures*. Algorithmacy, as both drafts use it, is a taxonomy of three competencies, each
paired with what a setting withholds. It names what the person must accomplish. It does not say what
perceptual or cognitive process each technique acts on, or what trace that process leaves. PAPER §5.1 says the
account "is proposed, not validated". The problem is deeper: it is not yet an account of the receiver in May et
al.'s sense at all (my reading). Two further details. First, the card's locus 7 shows that the 2003 paper reports
the argument as May and Barnard's (1995), so "May, Dean and Barnard (2003) argued" should read "May, Dean and
Barnard (2003), following May and Barnard (1995), argued". Second, the word "only" in §5.1 ("reaches interface
design 'economically' only through") is the draft's, not theirs; the source says such an account "was needed".

The fix is available inside the paper's own sources. Each move can be tied to a process account the paper
already cites. The staging move acts on event segmentation (Zacks et al., 2007) and on attentional priority
(Wolfe, 2021). The label move acts on source attribution, for which the HF/cognitive frame is source monitoring
(Johnson, Hashtroudi & Lindsay, 1993, **verified**, *Psychological Bulletin* 114, 3–28; content unverified —
check). Zindulka et al.'s misattribution result, which the course paper cites, is a source-monitoring failure (my
reading). The cognition move acts on attention allocation and on complacency potential (Parasuraman & Manzey,
2010). Stated this way, the "receiver account" becomes a set of mechanisms with measurable signatures (gaze to
boundaries, attribution errors by source, sampling against a normative rate). That is what a TIES theorist means
by HF/E theory.

**(b) The paper does not extend Parasuraman and Manzey; it crosses a boundary they drew.** The card records that
their integrated model "does not cover cases where the operator lacks the knowledge to verify the automation and
must rely on it" (locus 31, p. 405), and calls that excluded case "close to the paper's in-principle opacity". The
drafts define opacity by exactly that case: "I can tell you everything about the algorithm and you would not be
any better off" (Hunt, 2026c). So the setting that motivates DXD is the one the Parasuraman–Manzey model sets
aside. No proposition is derived from their model's terms (complacency potential, attentional bias, normative
sampling, the experience loop of Figure 6). They appear only as a contrast for P4a and as a source of design
checks for §7.4. "Extends" therefore overclaims. A defensible sentence would say that the paper carries the
attentional account into a setting the model explicitly excludes, and would state the cost of doing so: the
normative sampling model that defines complacency presupposes a verifiable source (loci 19, 32–33).

**(c) Poornikoo and Øvergård.** PAPER §6 places the propositions "at the first two" levels of predictive power.
That is accurate, and the card's verifier confirms every proposition is directional (level 2) and none reaches
level 3. But the paper engages only criterion 2. The card's lead says plainly that the criterion the authors
weight most is testability (0.392 against 0.300 for predictive power; Table 2, p. 431). It also says what
testability asks: "Can the model be operationalized? Is there a way of measuring the components and constructs
in the model?" (locus 4, p. 421). The card states the consequence: "The paper needs an operational statement of
each competency, or it should say plainly that the model would score low on the criterion these authors weight
most." Neither draft does either. §7.5 says "no instrument yet measures algorithmacy", which concedes the point
without naming it. A TIES referee who knows the article will apply criterion 1 at once, because the authors trace
conceptual models' low testability to "generic terminology" (loci 10, 11). "Decision quality", "manner",
"intuitive" and "calibrated supervisor" are exactly such terms in the propositions as written (see 3.6).

COURSE_v2, Implications ¶1: "Following Poornikoo and Øvergård (2024), they predict direction, not size." This
misreads the source. Poornikoo and Øvergård rank direction-only predictions second of four and hold that "a model
is better the more precise predictions it makes" (locus 5, p. 422). They do not recommend directional
predictions. They grade them. The PAPER's wording ("at the first two of Poornikoo and Øvergård's (2024) levels")
is the correct one and should replace the course wording.

**The rival the paper needs is an HF rival, not a reading rival.** The thesis is set against one rival: the stream
read as text. §3.3 decides between them on one ground: "They differ on who sets the display … Reading research
has no seat for the party who sets the timing; animation is defined by it." For a TIES reader the obvious third
frame is neither reading nor animation. It is the HF frame for a human supervising an automated agent through a
display whose content, timing and salience a designer chose. That frame has a seat for the party who sets the
display. Endsley (2017), already carded in this library and full-text, names "cases where intentional design
decisions are made to remove needed information" (p. 7) and says "system developers give scant attention to
these design decisions" (p. 10). Parasuraman and Manzey list display location and salience as causes of bias:
automated cues "are very salient and draw the user's attention" (locus 17, p. 391). So the property that §3.3
says decides the argument is not unique to animation. A designer sets the display in the HF frame too. The paper
must say why the animator's craft beats HF display design as the source of techniques. It has a good answer
available: the craft has a worked vocabulary for *transitions between states* (spacing, staging, anticipation)
that static display principles lack. But that answer has HF precedents of its own (visual momentum, 3.5 below),
and the paper must meet them.

**An internal tension in the decisive argument.** §3.3 (PAPER) and "Why Animation Rather Than Text" (COURSE) say
animation "is defined by" a party who sets the timing, and that party has "interests of its own". PAPER §7.3, and
the COURSE paragraph "Where the analogy breaks", concede that a film's animator "is many hands (Frank, 2019), not
a third party with interests, so the triad belongs to the interface, not to the cartoon". Taken together, the
paper's own statements leave animation defined by *someone sets the timing*, which is true of every designed
dynamic display. The *interests* come from L. Stark's reading of chatbots and from the interface, not from
animation. So the feature that "decides the argument" is not a property of animation (my reading). This sits
inside the `[NEEDS: Roger to confirm this is his argument]` passage. The gap that NEEDS leaves is therefore
load-bearing, and it is worse than the known-items list suggests. The confirmation cannot be a re-wording; the
argument needs a premise the paper does not yet have.

### 3.2 Introduction (both versions)

Roger's raincoat case and "three baseline conditions" are off-limits for prose. On fact and logic, my lens raises
one point. The commuter's situation is ill-defined goal pursuit. The library holds a full-text HF/NDM source on
exactly this, Klein (2007), `klein2007flexecution`: goals that are revised "and even replace[d]" during execution
(locus 2, p. 79). Neither draft cites it; both rely on Lee and Ariely (2006), a consumer study. For TIES, Klein is
the natural anchor. The card also carries a direct warning for the action move: a planning tool that "required
users to assign values to the proposed requirements, values that were essentially arbitrary and unconvincing"
was rejected by its users (p. 81). The PAPER's action move already lets "commitments … follow a first provisional
output". Klein is the HF source for that clause, and he is stronger for it than Lee and Ariely.

COURSE ¶ "The argument matters for human factors because the failures it predicts are the familiar ones of
automation use: people attend to what the display makes salient, accept advice they should have checked, and grow
confident without growing accurate (Parasuraman & Manzey, 2010)." The third clause is not in that source. I
searched the text layer: "confidence" occurs six times, all about *system* confidence information displayed to
pilots (McGuirl & Sarter, 2006, as reported) or in reference titles. The review reports no measure of
participants' confidence. The card's list of measures confirms it (detection, omission and commission errors,
accuracy, sampling, fixations, processing time, recall, subjective trust). The confidence–accuracy gap belongs to
Bo et al. (2025) and Takayama et al. (2011). The sentence must be re-cited (replacement in Part 3).

### 3.3 Algorithmacy, the setting and the three competencies (COURSE Foundations; PAPER §2)

**The competencies, the design moves and function allocation.** Each design move does the competency's work *for*
the person:
- The label tells the person which party produced a determination. That is the content of idempotent
  interpretation.
- The cue announces the rule change. Intuitive governance tracking, by the paper's own definition, works "from the
  feel of results rather than from announcements".
- Only the action move leaves the person doing the competency (fixing commitments).

In HF terms, two of the three moves reallocate a monitoring function from the person to the interface. That is a
level-of-automation decision about the person's own supervisory work (my reading). It inherits the known costs of
such decisions. Bainbridge's ironies apply (Bainbridge, 1983, **verified**, *Automatica* 19, 775–779): when the
label does the interpreting, the person's interpretation skill has no practice, and fails exactly when the label
is false. P2a's false-label arm already anticipates this; the theory should own it. The construct question for a
referee is whether the competencies are *outcomes the interface should raise* (then measure them) or *functions
the interface should take over* (then this is function allocation, and the Fitts-list and levels-of-automation
literature applies; Sheridan, 2002, is carded at metadata depth only). The drafts slide between the two.

**Intuitive governance tracking contradicts its own design move.** The competency is defined as sensing change
"from the feel of results rather than from announcements" (PAPER §2; COURSE Foundations). The cognition move
supplies "an explicit statement that shows what changed" (PAPER §5.2). If the move works, the person no longer
needs the competency. If the person must still track by feel, the move has not helped that competency. A referee
will read this as a contradiction unless the paper states what the cue is *for*: training intuition (cues as
feedback during learning, later withdrawn), or replacing it.

**Governance tracking is mode awareness with an interested mode-setter.** HF has a canonical literature on
operators who fail to notice that the automation's behaviour rule has changed: mode error and automation surprises
(Sarter & Woods, 1995, **verified**, *Human Factors* 37, 5–19; Sarter & Woods, 1997, **verified**, *Human Factors*
39, 553–569). DeVito (2021) is cited as the "closest" prior account. For TIES, Sarter and Woods are closer, and the
paper's distinctive move is to put an interested party behind the mode change. I believe this literature found
that mode annunciators alone did not prevent mode errors (content unverified — check). If so, it is the most
direct evidence on P4a and cuts against it.

**Idempotent interpretation is stability, and stability is not accuracy.** PAPER §2 defines it as a reading "that a
second look, or a regenerated reply, would not change". In measurement terms that is test–retest agreement, and
P2b operationalises it that way ("agreement across two replies shown together"). That is the paper's best piece of
operationalisation, and it should say so. But a consistently wrong attribution passes P2b. The competency needs
both properties: agreement across regenerations and agreement with the known source (P2a's attribution accuracy).
State idempotent interpretation as the conjunction, and score P2b only on trials where P2a's attribution is correct
or report both.

**The situation-awareness mapping is missing.** Idempotent interpretation reads as comprehension of which agent
produced the current state. Governance tracking reads as projection of how the system will behave next. Those are
Endsley's levels 2 and 3 of situation awareness (Endsley, 1995, **verified**, *Human Factors* 37, 32–64; content
unverified — check). Endsley (2017), carded and full-text, gives the "automation conundrum": "as more autonomy is
added to a system, and its reliability and robustness increase, the lower the situation awareness of human
operators" (p. 5). The commuter's agent "ranks, chooses and commits". That puts it at the top of every stage of
automation (Parasuraman, Sheridan & Wickens, 2000, **verified**, *IEEE Trans. SMC-A* 30, 286–297). A TIES reader
will ask why the model never considers lowering the stage of automation, which is the standard HF remedy. Parasuraman
and Manzey's own conclusion offers it: "preliminary evidence that automation bias can be mitigated with aiding of
information analysis as opposed to decision support" (locus 36, p. 406). The model's moves all assume the agent
keeps decision selection and action. That is a defensible design scope, but it must be stated as one.

**The triad claim.** PAPER §2 says "none binds a counterpart together with the person, and the triad here is this
paper's construction", scoped to "the literature I reviewed". The scope saves it. Two HF items in the library bear
on it and are not cited. Endsley (2017) lists, among concepts of operation, "Automation that oversees and acts as a
limit on human performance" (p. 22), a rule-setter in the picture. Chiou and Lee (2023), carded from the abstract
only, say "automation responsivity and the ability to resolve conflicting goals may be more relevant than
reliability and reliance". Neither has an interested third party, as their cards say. Citing them would show the
reader that the paper knows where HF stops.

### 3.4 The stream as text, the stream as animation, and why animation (COURSE Foundations and Analysis; PAPER §3)

My lens has one central point here, made in 3.1: the deciding difference ("who sets the display") does not
separate animation from HF display design, and by §7.3 it does not belong to animation. Three smaller points
follow.

**"Move ratings without moving behavior."** The drafts say the manner choices "already move ratings without
moving behavior (Bhat, 2025; Tan et al., 2026)". Bhat's card-backed result is that ratings rose while "perceived
effectiveness" did not. Perceived effectiveness is a rating, not behaviour. Tan et al.'s logged behaviour is the
only behavioural null of the two. "Behavior" should be scoped to Tan et al. (my reading of the drafts against the
quoted loci).

**The P5a dissociation is an HF claim with an HF test.** Rating–performance dissociations are a familiar HF result
(preference versus performance). The paper's sharper claim is that manner raises *reliance* without raising
*discrimination*. That is a signal-detection claim, and the paper is right to use Pak et al.'s sensitivity and
bias measures. See 3.6 for why Pak et al. already put P5a in difficulty.

**Missing rival from instructional design.** The text-and-learning side has its own account of why breaking a
continuous presentation helps: segmenting, and learner control of pace (Mayer & Chandler, 2001, **verified**,
*Journal of Educational Psychology* 93, 390–397; content unverified — check). Tversky, Morrison and Bétrancourt
(2002, **verified**, *IJHCS* 57, 247–262) asked whether animation helps comprehension at all compared with
informationally equivalent static graphics. As I recall, they concluded that many reported benefits came from
extra information or interactivity rather than from the animation (content unverified — check). If that holds, it
is the strongest objection to P1 and P5b: the control must be an informationally equivalent *static* display, not
only "principles applied wholesale" or "a continuous stream".

### 3.5 What animators know, and what interface designers tested (PAPER §4; COURSE Foundations, "The Stream as Animation", second paragraph)

The section is well sourced and honest about weak evidence (Thomas & Calder's null on execution time; Dragicevic
et al.'s warning; Schulz et al.'s "not verified scientifically"). From my lens it lacks the HF ancestor of Chang
and Ungar's claim. Woods (1984, **verified**, *International Journal of Man-Machine Studies* 21, 229–244), "Visual
momentum: a concept to improve the cognitive coupling of person and computer", is the HF construct for how a user
carries understanding across a change of display. Chang and Ungar's "cognitive burden of interpreting the change"
belongs to the same problem (my reading). TIES readers will know Woods; Chang and Ungar they may not.

Gonzalez (1996) is presented accurately: "her tasks had one correct answer and one user" (PAPER §4). The card adds
that the effect was task-dependent ("seem to be more important for Physics problems", p. 33). Say that too,
because the paper leans on Gonzalez as "the one test against decisions".

Takayama et al. (2011) carries the whole "confidence without accuracy" claim for anticipation (PAPER §7.1 says so;
COURSE "What Cuts Against" fourth paragraph). The card adds three limits the drafts omit: the clips were animated
videos, not a physical robot; forethought combined three cues, so the study "cannot say which element did the
work"; and viewers could replay clips. The confidence measure was "sureness" about a description, not confidence
in a decision. The cognition move's design ("the move takes anticipation's function, not its form as motion")
rests on this one study. Say so in the cognition paragraph itself, not only in §7.1.

### 3.6 The model, the two rules and the three moves (COURSE Analysis; PAPER §5)

**The selection rule is not yet a rule a second coder could apply.** "Carries a technique … only if, at home, it
does work the viewer would otherwise do … and, in the interface, it does the work of one of the three
competencies." P1 and P7 depend on classifying techniques by this rule. A referee will ask for the coding
procedure and its reliability (two coders, a list of techniques, agreement). Without it, P1's "rule-selected
techniques" is not a manipulation anyone else can reproduce. That is Poornikoo and Øvergård's criterion 1 again.

**The placement rule's boundary between "decision" and "manner" is not defined, and the first study crosses it.**
Manner is "pace, warmth or apparent thought". But the decision-unit arm of §7.4 is itself a timing manipulation:
it pauses the stream at chosen points. A typing indicator placed at a decision unit would be manner by form and
decision by placement. A latency that signals the model's uncertainty would be "pace" carrying decision
information. The rule needs an operational test: a technique is "on the decision" if removing it removes
decision-relevant information that the person cannot otherwise get (my suggestion). Otherwise P5a and P5b cannot
be assigned conditions without judgement calls.

**The action move differs between the versions, and the course version loses the triad.** PAPER Table 1, action
column: "the person sets keys; in-betweens provisional until commit; the key's note travels to the counterpart".
COURSE Table 1: "… commitments may follow a first provisional output". The course text says the same: the person
sets keys and the generated content stays provisional "until the person commits". Nothing in the course version
carries the person's intent to the counterpart. Yet intent specification is defined in both versions by its two
audiences ("read by two audiences at once"; "evidence that two audiences read"), and COURSE Table 2 keeps P3b ("the
counterpart can trace a result to the person's intent"). In the course paper, P3b therefore has no design move
behind it, and the action move is a single-user delegation interface. Restore "the key's note travels to the
counterpart" to the course table and text.

**The action move has a close HF precedent the paper does not cite.** A person who fixes a few commitments and lets
automation fill in between them is the delegation-interface model of supervisory control (Miller & Parasuraman,
2007, **verified**, *Human Factors* 49, 57–75; content unverified — check). As I understand it, that work lets the
operator delegate at a chosen level of detail, with constraints the automation must respect. The provisional
in-betweens "until the person commits" are management by consent in Sheridan's terms (content unverified —
check). The precedents the paper does cite (Zhang & Davis, 2026; Pinhanez, 2017) are HCI. For TIES the
delegation literature is the comparison that decides whether "the model adds the counterpart" is the only addition.
I think the novelty survives, narrowed to the counterpart and the travelling note (my reading).

**The label move is agent transparency, and TIES has published that literature.** "The label says who moved and
leaves the model unexplained." That is close to the first level of the situation-awareness-based agent
transparency model, which discloses the agent's goals and purpose, as against its reasoning or projections
(Chen et al., 2018, **verified**, *Theoretical Issues in Ergonomics Science* 19, 259–282; content unverified —
check). P2a's contrast between a disclosing label and "an explanation of the model" is a contrast between
transparency levels. A systematic review exists (van de Merwe, Mallam & Nazir, 2022/2024, **verified**, *Human
Factors* 66, 180–208), as does work on transparency and multi-agent supervision (Mercado et al., 2016,
**verified**, *Human Factors* 58, 401–415). The paper's transparency stance rests on Ananny and Crawford (read in
abstract only, per Note 4/F10) and on Hunt (2026b). A TIES referee will ask why the HF transparency evidence,
which (as I understand it) often finds performance and calibration gains without workload cost (content
unverified — check), does not count against "explanation cannot be the design move". The answer may be that SAT
transparency explains the agent's *reasoning about the task*, while the paper's opacity concerns the *operator's
interest*. That is a good answer. It needs to be in the paper.

Lee and See (2004, **verified**, *Human Factors* 46, 50–80) is the standard HF source on designing for
appropriate reliance. As I recall, it distinguishes performance, process and purpose as bases of trust, with
purpose concerning the designer's intent (content unverified — check). If so, the label that discloses "whose
interest placed an item" is a purpose display, and Lee and See are the paper's closest HF ancestor for the
perception move. Omitting them is the most visible gap a TIES reviewer will see.

**The cognition move and Kahneman and Klein: the citation cuts the other way.** PAPER §5.2: "An intermediary whose
rule drifts without notice lowers the validity of the cues a person learns from; a cue that is reliable and placed
between decisions is the condition under which tracking can be intuitive at all." Kahneman and Klein define
validity as "stable relationships between objectively identifiable cues and subsequent events" (locus 23, p. 524)
and require "adequate opportunities for learning the environment (prolonged practice and feedback that is both
rapid and unequivocal)" (locus 24). An announcement does not restore stable cue–outcome relationships. It marks
that they have changed, after which the person needs new practice under the new rule. On Kahneman and Klein's
account, an environment whose rule an interested party changes often is one where skilled intuition will not
develop (locus 5: "Skilled intuitions will only develop in an environment of sufficient regularity"). The card's
lead says the same: whether such an intermediary is a low-validity environment "is the card's reading; the
article never discusses such a case". So the citation supports a *limit* on intuitive governance tracking. It does
not show that a cue makes such tracking possible. Two parts of the source would serve the paper better.
- The anomaly-detection loci: "The ability to recognize that a situation is anomalous … is one of the
  manifestations of authentic expertise" (locus 16, p. 522); experts detect "violations of patterns" (locus 19).
  Governance tracking is anomaly detection against a learned pattern.
- Kahneman and Klein's own view that algorithms "must remain under human supervision, to provide continuous
  monitoring of their performance and of relevant changes in the environment" (locus 21, p. 524), with the
  condition "a low likelihood that changing conditions will render the algorithm obsolete" (locus 20).

The COURSE version uses Kahneman and Klein more cautiously ("the competency called intuitive has conditions"), but
its last line in "What Cuts Against" ("That is the gap Kahneman and Klein (2009) warn about, and it is why the
cognition move cues the rule, not the motion") makes the same leap.

A related scope problem: §7.5 says "the propositions concern single decisions". A competency that depends on
practice and feedback cannot be shown in single decisions. P4a–c, as stated, test detection of a cued change. They
do not test *intuitive* tracking, which by Kahneman and Klein's conditions is a learned, multi-episode skill. The
first test should be multi-episode for row 3, or row 3 should be scoped as untested by the proposed study.

**The cognition move risks the complacency it aims to prevent.** Parasuraman and Manzey report that complacency
"is largely eliminated when automation reliability is varied over time as opposed to when reliability remains
constant" (locus 16, p. 390): detection of failures was 82% under variable reliability and 33% under constant
reliability (Parasuraman, Molloy & Singh, 1993, as reported, p. 384). They also propose that uneventful use breeds
"learned carelessness" (locus 34, p. 405). A cue that reliably announces every rule change makes the unannounced
environment *look* constant. Users will then rely on the cue: silence comes to mean "no change". This is the
reliance side of Meyer's compliance–reliance distinction for alerts (Meyer, 2004, **verified**, *Human Factors* 46,
196–204; content unverified — check). And the cue is supplied by the operator, the interested party. The paper
applies the "labeller is often the interested party" objection to labels (§7.1, third point; COURSE
"What Cuts Against", third paragraph). It never applies it to the rule-change cue, where it is stronger. An
operator who wants an unnoticed change has only to stay silent, and a user trained by reliable cues will miss it
(my reading). The model needs a proposition about uncued changes after a period of reliable cueing, the
equivalent of the first-failure test.

**The paper misses the HF result that favours experienced over announced change.** The course Foundations state
it correctly: "Experience of an aid's failures raised checking more than being told that it could fail" (loci 26,
27). Neither draft connects it to the cognition move, which is an act of telling. The card's lead suggested it:
"P4 needs an arm in which the cue is stated and one in which the change is experienced". That is a cheap and
decisive addition to P4a.

### 3.7 The propositions (COURSE Implications and Table 2; PAPER §6)

General points first.

**Fail conditions are nil-hypothesis conditions.** Nearly every "fails if" is "does not differ" or "no
difference". With a directional prediction and no smallest effect of interest, an underpowered study "refutes"
every proposition and a large one confirms almost any. TIES readers who follow Poornikoo and Øvergård will want
each fail condition stated against a smallest effect size of interest, with an equivalence test for the nulls.
This matters most for P5a, whose *confirming* result is a null on discrimination. A null cannot confirm anything
without an equivalence bound.

**By its own fail condition, P5a already has a refuting instance.** P5a "Fails if discrimination rises with
manner." Pak, Rovira and McLaughlin (2025) varied only politeness markers and found "modestly higher sensitivity in
detecting hallucinations" (p. 2). The card's lead records A′ .79 against .80 with t = 3.37. The drafts call the
support "mixed" and "a bet". If politeness is manner, P5a has failed once. If politeness is not manner, the paper
must say why, and that requires the operational definition of manner asked for in 3.6. The paper cannot hold both
"manner includes politeness-like cues" (the placement rule is stated over manner "because manner without a persona
still moves judgment") and "P5a survives Pak". (SKELETON_v2 ¶3.6 still says politeness "left discrimination flat";
that line is stale against the card and the drafts.)

**"Calibration" carries three meanings.** Pick one, give its metric, and use Banana-rule consistency.
- *Trust calibration* (HF sense): trust matched to the automation's actual capability (Lee & See, 2004; content
  unverified — check).
- *Confidence–accuracy calibration* (metacognitive sense): the person's confidence in their own answers matched to
  their accuracy. This is what P4c measures ("the match between confidence and accuracy") and what COURSE
  Implications asks for ("confidence has to be scored against accuracy").
- *Bo et al.'s sense*: "the *change* in a 1–5 confidence rating between right and wrong reliance decisions within
  a condition" (card, Caution; locus 10).

COURSE Note 9 flags the third. PAPER has no such note, yet P4c's only support is Bo et al. A confidence–accuracy
measure also needs many trials per person (calibration curves, Brier scores or a type-2 discrimination measure).
Bo et al. gave two questions per task (card, Scope). The 7.4 study must say how many judgements each participant
makes. Chiou and Lee (2023; abstract only) go further. They argue the goal "is not to maximize trust, or to even
calibrate trust, but to support a process of trusting through automation responsivity". That is a live HF
objection to the paper's "measure discrimination and calibration, not ratings" implication. It should be met.

**Bo et al. is cited selectively.** Both drafts cite Bo for the null on accuracy and for confidence rising after
wrong reliance. The card also reports that the Reliance Disclaimer, one generic appended sentence ("Remember to
verify this information…"), was the only intervention to raise appropriate reliance (ARR 1.62 against 1.17, p =
.04, LSAT only) and "the only condition that achieves calibrated confidence" (locus 16). That bears on P2a
("generic disclaimers did not change the stated choice to verify", Knor et al.) and on P4a ("prompts to verify did
not reduce automation bias", Parasuraman & Manzey). On the record the paper itself uses, a generic verify-prompt
did something once. Cite it with its limits (one task of two, ratio significant but neither component alone).

**Proposition by proposition.**

- **P1.** "Decision quality against a criterion set in advance." DXD is defined for the case where "the finish line
  is still being worked out" (Roger's definition). A criterion fixed in advance assumes the goal the paper says is
  forming. This is the criterion problem for ill-defined goals (Klein, 2007, card: a goal is ill defined when
  "many or most of the goals' features can't be specified in advance", p. 79). Options: score against the
  person's own keys (as P3b does), against the person's post-decision stated goal, or by regret at a delayed
  follow-up. Also add the informationally equivalent static control (3.4).
- **P2a** bundles three predictions: (i) disclosing label beats bare label, (ii) disclosing label beats an
  explanation, (iii) a false label is believed. Only (i) has a fail condition. Give (ii) and (iii) their own.
  (iii) is the Bainbridge irony of the label move and deserves its own number.
- **P2b.** Good operationalisation of stability. Add accuracy (3.3).
- **P3a.** The fail condition "or scrutiny of the generated content falls" is the right HF instinct (out-of-the-loop
  monitoring). Name it as such and measure scrutiny against a normative sampling standard, as Parasuraman and
  Manzey ask (loci 32–33).
- **P3b.** Requires a real or confederate counterpart. That is feasible and is the only proposition that tests the
  co-optive row directly. It is absent from the first study.
- **P4a** is close to tautological as stated. If the interface announces "the ranking is about to change", the
  person "detects" the change because they were told. The informative outcomes are whether the person understands
  *what* changed and adjusts reliance to the new rule, and whether they detect *uncued* changes after a period of
  cueing (3.6). The measure "detection, scored against what a calibrated supervisor would check" mixes two
  constructs. Detection is an outcome; "what a calibrated supervisor would check" is a normative sampling model for
  complacency (loci 32–33). Choose one, or measure both and say which tests P4a. Add the stated-versus-experienced
  arm.
- **P4b** does not say whether the change is cued. If cued, detection is at ceiling in both conditions. If uncued,
  P4b is a change-detection question, and the perception literature on change blindness applies (Rensink, O'Regan
  & Clark, 1997, **verified**, *Psychological Science* 8, 368–373; Simons & Rensink, 2005, **verified**, *Trends in
  Cognitive Sciences* 9, 16–20). One title is pointed: Levin and Simons (1997, **verified**, *Psychonomic Bulletin
  & Review* 4, 501–506), "Failure to detect changes to attended objects in motion pictures". I believe their
  changes were made across cuts, that is, at event boundaries (content unverified — check). If so, a change landed
  at a boundary between decisions may be *less* detectable, not more. The draft already notes the parallel risk
  from Zacks et al. (information just before a boundary recalled less well). The interruption literature points
  the other way, for a different outcome. Iqbal and Bailey (2008, **verified**, CHI '08, 93–102) studied
  notification at task breakpoints, which I believe reduced interruption cost (content unverified — check).
  Breakpoints may lower the *cost* of a change while lowering its *detection*. P4b should name the outcome it
  predicts and cite both.
- **P4c.** See calibration above. Its support line ("confidence can rise after wrong reliance") is motivation, not
  support; label it so.
- **P5a / P5b.** See above. Add response bias as an outcome in its own right: Pak et al.'s polite arm was "more
  conservative", which matters for reliance even when sensitivity barely moves.
- **P6** is the proposition that carries the paper's novelty, and it is untested by any study the paper proposes.
  Say in §7.4 which later study tests it and what its counterpart manipulation is.
- **P7** needs a coding scheme with reliability, like P1.

### 3.8 What cuts against the model, the surprise gag, the analogy (COURSE Analysis; PAPER §7.1–7.3)

These sections are the strongest in both drafts from my lens. They report contrary evidence and change the claims
in response. Two additions. First, the "labeller is the interested party" point should extend to the rule-change
cue (3.6). Second, PAPER §7.2's sentence "a label … a preview that can be cancelled and a cue that a rule will
change are statements about the coordination that can be true or false, while a thinking indicator and a warm
voice are statements about a character" is the clearest statement of the placement rule in either draft. It also
supplies the operational definition the rule lacks: a technique is on the decision if it makes a claim with a truth
value about the coordination. Move that test into §5.1 (and into the COURSE model section), and P5a's manner
category becomes codable (my suggestion).

### 3.9 The first test (COURSE "Connection to Research Agenda"; PAPER §7.4)

The design is sensible and the checks taken from the run-6 cards are good HF practice: a segmentation pre-test, a
recall measure beside gaze ("looking is not processing"), earlier content kept on screen. Five problems.

1. **It does not discriminate the two readings.** Experimenter-placed breaks at decision units are what the text
   reading also recommends: "what structural element could do for AI output what word spacing did for reading". H1
   and H2 are predicted equally by both frames. Nothing in the design varies *who sets the timing* or whether that
   party has interests. The study tests staging. It does not test the thesis (3.1). An arm in which the breaks are
   placed by a party with a disclosed interest (for example, breaks that land on sponsored items), compared with
   breaks at decision units, would be a first contrastive test (my suggestion).
2. **H4 is mislabelled.** H4 ("calibration is best with breaks at decision units") is tagged P4c. P4c concerns cued
   *rule changes*. The study has no rule change. H4 tests a staging–calibration link that no proposition states.
   Either add a proposition for it or drop the tag.
3. **The manner arm confounds pace with time on task.** "A typing indicator and slower pace" gives participants more
   time with each part of the reply. A rise in detection could come from time, not manner, and would wrongly fail
   P5a. Hold total exposure time equal across arms, or add a time-matched continuous arm.
4. **The task is supervision of content, not deciding through an intermediary.** Participants detect planted errors
   in a reply. There is no counterpart, no operator interest and no commitment. The study is a dyadic
   automation-bias paradigm, which is fine as a first test, but §7.4 should say plainly that it bears on P5a, P5b
   and part of the perception row, and on nothing in rows 2 and 3 or P6.
5. **Calibration needs trials.** State the number of judgements per participant and the calibration measure (3.7).

COURSE quotes the proposal's fail condition: "If arbitrary breaks yield similar improvements, the benefit may be
attributed to something rather than segmentation." This is Roger's quotation from his proposal and is off-limits.
On logic only: "something rather than segmentation" reads as if a word is missing ("something *other* than"). If
the proposal of record says otherwise, quote it exactly; if it says this, keep it and add [sic].

### 3.10 Course-specific points (COURSE_v2 only)

The course is "Foundations in Human Factors". The human factors foundation in COURSE_v2 is one paragraph
("Human Factors: Attention, Reliance and Calibration") resting on two sources, Parasuraman and Manzey and Bo et al.
Against the grading weights (literature 20%; integration and synthesis 30%), this is the paper's most exposed
point from my lens. The library already holds full-text HF sources that would close most of it without new
reading: Endsley (2017) for situation awareness, the out-of-the-loop problem and levels of automation, and Klein
(2007) for ill-defined goals. Chiou and Lee (2023) is abstract-only and must be labelled so. Lee and See (2004),
Parasuraman, Sheridan and Wickens (2000), Endsley (1995) and Sarter and Woods (1995) would each need reading
before citation. The course requirement to "engage critically with theory" is best met here by the
function-allocation point (3.3) and the cue-reliance point (3.6), both of which turn the HF literature against the
model rather than recite it.

The course paper also states the Parasuraman–Manzey mechanism too broadly. "Parasuraman and Manzey (2010) integrate
the research … and argue that both arise when attention shifts away from what an aid handles, under multiple-task
load (p. 381)." The p. 381 abstract attaches multiple-task load to complacency only: "Automation complacency occurs
under conditions of multiple-task load". Of bias it says only that "it also depends on attentional processes
similar to those involved in automation-related complacency". The card's lead asks that the hedged form be cited
(attention explains "some but not all" forms of bias, locus 35). Replacement in Part 3.

---

## 4. Part 2 — Research gaps: missing literatures, and what each would change

Ranked by how much each would change the argument. "Library" means a card exists in `library/cards`.

1. **Trust in automation and appropriate reliance.** Lee and See (2004), **verified**, *Human Factors* 46(1),
   50–80, doi:10.1518/hfes.46.1.50.30392. Hoff and Bashir (2015), **verified**, *Human Factors* 57, 407–434
   (Crossref issue year 2014 online), doi:10.1177/0018720814547570. Chiou and Lee (2023), **library**
   (abstract only). *What it changes:* gives the perception move an HF ancestor (purpose-based trust, if Lee and
   See say what I recall; check). It fixes the meaning of "calibration" (3.7). Chiou and Lee supply the strongest
   HF objection to calibration as the goal. The relevance statement cannot claim to extend HF reliance theory
   without these.
2. **Levels and stages of automation; out-of-the-loop.** Parasuraman, Sheridan and Wickens (2000), **verified**,
   *IEEE Trans. SMC-A* 30(3), 286–297, doi:10.1109/3468.844354. Onnasch, Wickens, Li and Manzey (2014),
   **verified**, *Human Factors* 56(3), 476–488, doi:10.1177/0018720813501549. Endsley (2017), **library**,
   full text. Bainbridge (1983), **verified**, *Automatica* 19, 775–779. *What it changes:* the commuter's agent is
   high-stage automation, and the model never considers lowering the stage, the standard remedy, which Parasuraman
   and Manzey's own conclusion endorses (locus 36). The function-allocation reading of the label and cue moves
   (3.3) comes from this literature, as does the out-of-the-loop risk named in P3a.
3. **Mode awareness and automation surprises.** Sarter and Woods (1995), **verified**, *Human Factors* 37(1), 5–19,
   doi:10.1518/001872095779049516. Sarter and Woods (1997), **verified**, *Human Factors* 39(4), 553–569. *What it
   changes:* intuitive governance tracking is mode awareness with an interested mode-setter. This is the nearest HF
   construct and the right "closest prior account", ahead of DeVito. It also likely supplies evidence on whether
   annunciation works, which bears on P4a (check).
4. **Situation awareness.** Endsley (1995), **verified**, *Human Factors* 37(1), 32–64,
   doi:10.1518/001872095779049543. *What it changes:* maps idempotent interpretation and governance tracking onto
   SA levels 2 and 3 (my reading), which gives the competencies measurable HF analogues (for example, SAGAT-style
   probes for "which party produced this?"). That goes a long way toward Poornikoo and Øvergård's criterion 1.
5. **Agent transparency.** Chen, Lakhmani, Stowers, Selkowitz, Wright and Barnes (2018), **verified**, *TIES* 19(3),
   259–282, doi:10.1080/1463922x.2017.1315750. Mercado et al. (2016), **verified**, *Human Factors* 58(3),
   401–415. van de Merwe, Mallam and Nazir (2022 online; vol. 66, 2024), **verified**, *Human Factors* 66,
   180–208. *What it changes:* the paper rejects explanation as the design move on the strength of Ananny and
   Crawford (abstract only) and Hunt (2026b). TIES has its own transparency model, and P2a's label-versus-explanation
   contrast is a contrast between its levels. The paper must either distinguish its opacity (interest) from SAT's
   (reasoning) or test against SAT levels.
6. **Team-player principles: observability, directability, predictability.** Christoffersen and Woods (2002),
   **verified**, *Advances in Human Performance and Cognitive Engineering Research* 2, 1–12,
   doi:10.1016/s1479-3601(02)02003-9. Klien, Woods, Bradshaw, Hoffman and Feltovich (2004), **verified** (Crossref
   lists the first author as "Klein"), *IEEE Intelligent Systems* 19(6), 91–95, doi:10.1109/mis.2004.74. *What it
   changes:* the three moves line up with observability (label), directability (keys) and predictability or
   common ground (cued rule change) (my reading; content unverified — check). If they do, the novelty sentence
   narrows from "selects animation techniques through competencies" to "derives the team-player requirements for an
   agent that serves a third party, and finds animation techniques that meet them". That is still novel and is a
   better TIES contribution.
7. **Delegation interfaces.** Miller and Parasuraman (2007), **verified**, *Human Factors* 49(1), 57–75,
   doi:10.1518/001872007779598037. *What it changes:* the action move's nearest HF precedent; the paper's "the
   model adds the counterpart" must be stated against it.
8. **Situated intent in human–autonomy teaming (TIES).** Hammarbäck, Johansson, Alfredson and Lundberg (2024),
   **verified**, *TIES* 25(6), 731–752, doi:10.1080/1463922x.2024.2337683 (listed in `venue/TIES.md` §11; I
   re-checked the record). *What it changes:* the venue has published on modelling intent in human–autonomy
   teams. "Intent specification" must be placed against it, beside Leveson and Vaithilingam et al. Not citing a
   2024 TIES paper on intent will read as not knowing the venue.
9. **Visual momentum and display design.** Woods (1984), **verified**, *IJMMS* 21(3), 229–244,
   doi:10.1016/s0020-7373(84)80043-7. Vicente and Rasmussen (1992), **verified**, *IEEE Trans. SMC* 22(4),
   589–606, ecological interface design. Wickens's display principles (Wickens, Lee, Liu & Gordon-Becker,
   *An Introduction to Human Factors Engineering*, which as I recall includes a "principle of the moving part" and
   "predictive aiding"): **unverified — check** (no record sought). *What it changes:* visual momentum is the HF
   construct for transitions; ecological interface design is a principled, receiver-side account that selects
   display forms by levels of cognitive control. EID is therefore the nearest rival to the claim that no prior
   work "selects … techniques through the competencies a person needs" (my reading). The novelty sentence
   survives if it keeps "professional animation techniques" and the interested intermediary, but it should name EID
   as the precedent for selecting display techniques by a receiver account.
10. **Animation versus static displays.** Tversky, Morrison and Bétrancourt (2002), **verified**, *IJHCS* 57(4),
    247–262, doi:10.1006/ijhc.2002.1017. Mayer and Chandler (2001), **verified**, *J. Educational Psychology*
    93(2), 390–397. *What it changes:* the control condition for P1 and P5b, and a text-side rival account of why
    segmenting helps (3.4).
11. **Change detection.** Rensink, O'Regan and Clark (1997), **verified**; Levin and Simons (1997), **verified**;
    Simons and Rensink (2005), **verified**. *What it changes:* the perceptual grounding for Lasseter's "the change
    must come before, or after, the move", and a possible reversal of P4b (3.7).
12. **Interruptions at breakpoints.** Iqbal and Bailey (2008), **verified**, CHI '08, 93–102,
    doi:10.1145/1357054.1357070. *What it changes:* evidence relevant to landing changes between decisions, on cost
    rather than detection.
13. **Alerts, compliance and reliance; imperfect diagnostic aids.** Meyer (2004), **verified**, *Human Factors*
    46(2), 196–204. Wickens and Dixon (2007), **verified**, *TIES* 8(3), 201–212,
    doi:10.1080/14639220500370105. Madhavan and Wiegmann (2007), **verified**, *Human Factors* 49(5), 773–785,
    "Effects of information source, pedigree, and reliability on operator interaction with decision support
    systems". *What it changes:* the rule-change cue is an alert whose reliability the interested party controls.
    Meyer's reliance side predicts that users will read silence as "no change" (check). Wickens and Dixon is a TIES
    synthesis on imperfect aids. Madhavan and Wiegmann tested source labels on decision aids, which is P2a's
    manipulation in an HF setting (content beyond the title unverified — check).
14. **Cognitive forcing.** Buçinca, Malaya and Gajos (2021), **verified**, *PACM HCI* 5(CSCW1), 1–21,
    doi:10.1145/3449287, "To trust or to think: cognitive forcing functions can reduce overreliance on AI". Bo et
    al.'s card already cites the idea (loci 23, 25). *What it changes:* the "provisional until commit" gate in the
    action move is a cognitive forcing function. The paper should say so and predict its known cost (lower liking;
    Bo et al. report lower perceptions for every intervention, locus 19).
15. **Source monitoring.** Johnson, Hashtroudi and Lindsay (1993), **verified**, *Psychological Bulletin* 114(1),
    3–28. *What it changes:* the processing account behind idempotent interpretation and Zindulka et al.'s result
    (3.1).

Already in the library and uncited by either draft: Endsley (2017, full text), Klein (2007, full text), Chiou and
Lee (2023, abstract), Sheridan (2002, metadata), Norman (1986, metadata). The first two can be cited now within
their cards' limits.

---

## 5. Part 3 — Prose, only where it hides a reasoning problem

All replacements below are for `[DRAFTED]` text. None touches Roger's unmarked sentences or quotations.

**(1) COURSE, Introduction, HF paragraph: misattributed clause.**
- Original: "people attend to what the display makes salient, accept advice they should have checked, and grow
  confident without growing accurate (Parasuraman & Manzey, 2010)."
- Replacement: "people attend to what the display makes salient and accept advice they should have checked
  (Parasuraman & Manzey, 2010), and with language models their confidence can rise after wrong reliance (Bo et al.,
  2025)."
- Why: Parasuraman and Manzey report no measure of participants' confidence.

**(2) COURSE, Foundations, HF paragraph: mechanism overstated.**
- Original: "Parasuraman and Manzey (2010) integrate the research on automation complacency and automation bias and
  argue that both arise when attention shifts away from what an aid handles, under multiple-task load (p. 381)."
- Replacement: "Parasuraman and Manzey (2010) integrate the research on automation complacency and automation bias.
  Complacency arises under multiple-task load, when other tasks draw attention from the automated one, and they
  argue that attention also explains some, though not all, forms of automation bias (pp. 381, 406)."
- Why: the source attaches multiple-task load to complacency only and hedges the attentional account of bias
  (card, locus 35).

**(3) COURSE, Implications ¶1: Poornikoo and Øvergård misread.**
- Original: "Following Poornikoo and Øvergård (2024), they predict direction, not size; each names its measure and
  the result that would refute it."
- Replacement: "They predict direction, not size, which places them at the second of the four levels of predictive
  power that Poornikoo and Øvergård (2024) set out; each names its measure and the result that would refute it."
- Why: the source grades direction-only predictions as level 2 of 4; it does not recommend them.

**(4) PAPER, Relevance statement: "extends" overclaims.**
- Original: "It extends theory on automation complacency and bias (Parasuraman & Manzey, 2010) to intermediaries
  that serve a third party, and it offers propositions at the first two levels of predictive power that Poornikoo
  and Øvergård (2024) set out for evaluating human factors models."
- Replacement: "It carries the attentional account of automation complacency and bias (Parasuraman & Manzey, 2010)
  into a case that account sets aside, an intermediary that the person cannot verify and that serves a third party,
  and it states propositions at the second of the four levels of predictive power that Poornikoo and Øvergård
  (2024) set out for evaluating human factors models."
- Why: their model excludes operators who cannot verify the automation (locus 31). "First two levels" is accurate
  but "second" is the level the propositions reach.

**(5) PAPER, Relevance statement and §5.1: May, Dean and Barnard.**
- Original (§5.1): "May, Dean and Barnard (2003) argued that a craft reaches interface design 'economically' only
  through 'an intermediate psychological account' of what it does to the receiver (p. 332)."
- Replacement: "May, Dean and Barnard (2003, p. 332), following May and Barnard (1995), held that carrying a craft
  into interface design 'economically' needs 'an intermediate psychological account' of what the craft does to the
  receiver."
- Why: the 2003 text reports the argument as May and Barnard's (1995), and "only" is not in the source. The deeper
  problem (algorithmacy is not a processing account) needs new argument, listed under "not done" for the author.

**(6) PAPER §5.2, cognition move: the Kahneman and Klein inference.**
- Original: "An intermediary whose rule drifts without notice lowers the validity of the cues a person learns from;
  a cue that is reliable and placed between decisions is the condition under which tracking can be intuitive at
  all."
- Replacement: "An intermediary whose rule drifts without notice lowers the validity of the cues a person learns
  from, and on Kahneman and Klein's account skilled intuition will not develop there. A reliable cue placed between
  decisions does not restore that validity; it tells the person when to start learning again."
- Why: the original states as a condition what the source does not support (loci 5, 23, 24), and it hides the
  scope problem in 3.6. The author must then decide what row 3 claims ([NEEDS], below).

**(7) PAPER §6, P4a: make the proposition non-trivial.**
- Original: "*Fails if* detection does not rise. *Measure:* detection, scored against what a calibrated supervisor
  would check."
- Replacement: "*Fails if* neither understanding of what changed nor adjustment of reliance to the new rule rises.
  *Measure:* the person's account of what changed, scored against the change; reliance before and after the change;
  and, after a run of cued changes, detection of one uncued change. Arms: cued, silent, and experienced (the change
  shown through its results without a statement)."
- Why: an announced change is detected because it was announced. The experienced arm follows Parasuraman and
  Manzey's finding that experience did more than information (loci 26, 27).

**(8) COURSE §"Connection to Research Agenda" and PAPER §7.4: H4 tag.**
- Original: "and that calibration is best with breaks at decision units (H4, P4c)."
- Replacement: "and that calibration is best with breaks at decision units (H4; no proposition yet states this
  link)."

**Minor (one line each).**
- PAPER §3.3 and COURSE Analysis: "move ratings without moving behavior (Bhat, 2025; Tan et al., 2026)" → "move
  ratings (Bhat, 2025; Tan et al., 2026) without moving logged behavior (Tan et al., 2026)".
- PAPER §5.2 action move and COURSE Table 1: restore "the key's note travels to the counterpart" to the course table
  and text (3.6).
- Terminology (Banana rule): "calibration" in three senses across both drafts; "detection" used for both an outcome
  and a normative sampling standard (P4a). Fix as in 3.7.

**Not done (needs new prose from the author).**
- A paragraph in §5.1 / COURSE model section naming the process each move acts on (segmentation, attentional
  priority, source monitoring, complacency potential). `[NEEDS: Roger]`
- A paragraph placing the three moves against Lee and See, the team-player principles, delegation interfaces and
  SAT transparency, after reading them.
- A proposition that separates the animation reading from the text reading and from the HF display-design reading.

---

## 6. Findings ranked, most damaging first

1. **No proposition or study arm discriminates the thesis from its rivals.** PAPER §§3.3, 6, 7.4; COURSE
   "Why Animation Rather Than Text", Table 2, "Connection to Research Agenda". The deciding argument ("They differ on
   who sets the display … Reading research has no seat for the party who sets the timing; animation is defined by
   it") is not tested by any proposition, and the first study's decision-unit breaks are what the text reading also
   recommends.
2. **The decisive feature is not a property of animation by the paper's own account.** PAPER §3.3 against §7.3
   ("Its 'animator' is many hands (Frank, 2019), not a third party with interests, so the triad belongs to the
   interface, not to the cartoon"). HF display design also has a party who sets the display (Endsley, 2017, p. 7).
   The `[NEEDS]` on §3.3 is load-bearing and needs a premise, not a re-wording.
3. **The cognition move may produce the complacency it targets, and its cue comes from the interested party.**
   PAPER §5.2 ("cue a change of rule before it lands"); P4a–c. Parasuraman and Manzey: complacency "is largely
   eliminated when automation reliability is varied over time" (locus 16), "learned carelessness" (locus 34),
   experience beats information (loci 26–27). The "labeller is the interested party" objection (§7.1) is never
   applied to the cue.
4. **Kahneman and Klein are cited for the opposite of what they support.** PAPER §5.2 ("a cue that is reliable and
   placed between decisions is the condition under which tracking can be intuitive at all"); COURSE "What Cuts
   Against", fourth paragraph. Validity means stable cue–outcome relations plus practice and rapid feedback (loci
   23–24); single-decision propositions (§7.5) cannot test a learned intuition.
5. **Testability (Poornikoo & Øvergård's heaviest criterion) is unaddressed.** PAPER §6, Relevance statement; §7.5
   ("no instrument yet measures algorithmacy"). Generic terms in the propositions ("decision quality", "manner",
   "calibrated supervisor"); no coding scheme for the selection rule (P1, P7).
6. **Intuitive governance tracking contradicts its own design move.** PAPER §2 ("from the feel of results rather
   than from announcements") against §5.2 ("an explicit statement that shows what changed").
7. **The core HF automation literature is absent.** Both drafts: no trust in automation (Lee & See; Hoff & Bashir),
   levels of automation (Parasuraman, Sheridan & Wickens; Onnasch et al.), situation awareness (Endsley 1995, 2017),
   mode awareness (Sarter & Woods), agent transparency (Chen et al., a TIES paper), team-player principles
   (Christoffersen & Woods; Klien et al.), delegation interfaces (Miller & Parasuraman), or the 2024 TIES paper on
   situated intent (Hammarbäck et al.). Endsley (2017) and Klein (2007) are carded in full text and uncited.
8. **The relevance statement overclaims on two of its three counts.** PAPER, Relevance statement: "It extends
   theory on automation complacency and bias" (the model excludes the paper's setting, locus 31); "through an
   account of the receiver, as May, Dean and Barnard (2003) argued such transfer requires" (their account was a
   processing model, ICS; algorithmacy is a competency taxonomy).
9. **P5a already has a refuting instance under its own fail condition.** PAPER §6 P5a ("Fails if discrimination rises
   with manner") and §7.1; Pak et al. (2025), "modestly higher sensitivity in detecting hallucinations". The drafts
   call this "mixed" and "a bet". Manner needs an operational definition (the §7.2 truth-value test would do).
10. **"Calibration" has three meanings, and P4c's only support uses the narrowest.** PAPER P4c; COURSE
    Implications ("confidence has to be scored against accuracy, as Bo et al. (2025) show it can move without it");
    Bo's measure is a change in a 1–5 rating (card). COURSE has Note 9; PAPER has no note. Chiou and Lee's objection
    to calibration as the goal is in the library and uncited.
11. **Nil-hypothesis fail conditions.** PAPER §6 throughout ("Fails if … does not differ"). No smallest effect of
    interest; P5a's confirming result is a null.
12. **P4a is near-tautological; P4b is unspecified on cueing and may reverse.** PAPER §6 P4a, P4b. Change-blindness
    work at cuts (Levin & Simons, 1997; check) predicts lower detection at boundaries.
13. **The first study: H4 mislabelled, manner confounded with time, dyadic only.** PAPER §7.4 and COURSE agenda
    ("calibration is best with breaks at decision units (H4, P4c)"; "a manner condition with a typing indicator and
    slower pace").
14. **COURSE drops the counterpart from the action move but keeps P3b.** COURSE Table 1 action cell and model
    paragraph against COURSE Table 2 P3b; PAPER Table 1 keeps "the key's note travels to the counterpart".
15. **COURSE misattributes "grow confident without growing accurate" to Parasuraman and Manzey.** COURSE
    Introduction, HF paragraph. The source reports no participant confidence measure.
16. **COURSE overstates the Parasuraman–Manzey mechanism.** COURSE Foundations: "both arise … under multiple-task
    load (p. 381)"; the abstract attaches load to complacency only.
17. **COURSE misreads Poornikoo and Øvergård as recommending directional predictions.** COURSE Implications:
    "Following Poornikoo and Øvergård (2024), they predict direction, not size".
18. **Bo et al. cited selectively.** Both drafts omit that the generic Reliance Disclaimer was the one intervention
    that raised appropriate reliance and calibrated confidence (LSAT only; card loci 13, 16), which bears on P2a and
    P4a.
19. **The function-allocation reading of the moves is unacknowledged.** Labels and cues do the competency's work
    for the person (level-of-automation decision; Bainbridge's ironies). PAPER §5.2, Table 1; COURSE model section.
20. **Stage of automation is never varied.** The commuter's agent "ranks, chooses and commits"; Parasuraman and
    Manzey's own remedy, aiding analysis rather than decisions (locus 36), is not considered.
21. **Takayama et al.'s limits are not stated where the cognition move rests on it.** PAPER §5.2 ("the robot
    evidence shows motion cues raising confidence without accuracy"); card: animated clips, combined cues, replays,
    "sureness" not decision confidence.
22. **Minor attribution in May et al.** PAPER §5.1: the argument is May and Barnard's (1995), as reported in 2003;
    "only" is not in the source.

---

## 7. Closing

**Biggest genuine strength.** The paper does what most HF/E design frameworks do not: it states each proposition
with a measure and a result that would refute it, and it reports the evidence that cuts against it, changing claims
in response (the manner rule after García García and Bhat; P5a demoted to "a bet"; P6 marked untested because all
the evidence is dyadic). PAPER §7.2's test, in which a label, a cancellable preview and a rule-change cue are
"statements about the coordination that can be true or false", is the paper's best theoretical idea. It gives the
placement rule an operational criterion and gives TIES something new. The triadic intermediary, a party with
interests behind the automation, is a case HF has not modelled. That is a real contribution if the paper places it
against the HF literature rather than beside the reading literature.

**The one thing only the author can supply.** What intuitive governance tracking *is* in his own experience of an
intermediary that changed its rule: a case, from his own use or his research, where he noticed a platform's rule
had moved before anyone announced it, and what told him. That case decides whether row 3 is a learned anomaly
detection that cues should train (then the model needs multi-episode tests and Kahneman and Klein support it), or a
monitoring function the interface should take over (then it is a level-of-automation choice and the cue-reliance
risk applies). No reviewer can supply it, and the cognition row cannot be fixed without it.
